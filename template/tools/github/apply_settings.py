"""Apply this repository's GitHub settings from the files in .github/settings/.

Without ``--apply`` it only reads GitHub and lists what differs. With ``--apply``
it changes what differs, reads everything back, and fails if anything still
differs. It never deletes a ruleset. See docs/repository-setup.md.

With ``--fork`` it applies another folder's lighter settings to a fork instead. A fork
has the original project's workflows, not this repository's, so nothing is asked of CI
or CodeQL there.

The repository is asked for by name, and a name can come to mean another repository. So
the script remembers which one answered first, checks that before every write, and stops
if it changed. A change in the moment between that check and the write can't be noticed,
so don't rename, move, or detach a repository while this runs.

Everything goes through ``gh api``, so the GitHub CLI's sign-in is used and no
token is read or stored here.

The exit status is 0 when GitHub matches the files or only a preview was asked for, 1
when something stopped the run or a setting didn't take, and 2 when the command itself
is wrong, such as a missing ``--repo``. What the script found and did goes to standard
output; warnings, and why a run stopped, go to standard error.
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
import time
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Final, Literal, TextIO
from urllib.parse import urlencode

SETTINGS_DIR: Final = Path(__file__).resolve().parents[2] / ".github" / "settings"

# The CI check that main requires, and the ID of the app that must report it: 15368 is
# GitHub Actions. rulesets.json asks for the same two, and _check_required_checks
# refuses the file if it doesn't.
REQUIRED_CHECK: Final = "all checks"
REQUIRED_CHECK_APP: Final = 15368

# The version of GitHub's API that this script was written for. Naming it keeps a later
# version from changing the answers' form.
API_VERSION: Final = "2026-03-10"

# How long one call may take, in seconds, before it counts as failed.
CALL_TIMEOUT_SECONDS: Final = 60

# The workflow that scans every pull request, forks' included. CodeQL's default setup
# doesn't scan those, so it's switched off and its results don't count.
CODEQL_WORKFLOW: Final = ".github/workflows/codeql.yml"
CODEQL_WORKFLOW_API: Final = "actions/workflows/codeql.yml"

# GitHub changes CodeQL's setup, and the workflow scans main, in the background. Each
# is waited for this many times, this many seconds apart: five minutes in all, where a
# scan usually takes one or two.
CODE_SCANNING_ATTEMPTS: Final = 30
CODE_SCANNING_WAIT_SECONDS: Final = 10

# What CodeQL's default setup is called in repository.json and in the report.
CODE_SCANNING_NAME: Final = "code_scanning_default_setup"

# Settings switched on with PUT and off with DELETE, and the path of each.
SWITCHES: Final = {
    "vulnerability_alerts": "vulnerability-alerts",
    "automated_security_fixes": "automated-security-fixes",
    "private_vulnerability_reporting": "private-vulnerability-reporting",
}

# The keys that say which item of a list an object is, so the same item is compared
# field by field: a rule, a required check, a scanning tool, or a bypass actor.
IDENTIFYING_KEYS: Final = (
    ("type",),
    ("context",),
    ("tool",),
    ("actor_type", "actor_id"),
)

# The rules of a fork's ruleset, by its target: it needs all of them, and may have no
# others. They stop work from being deleted or overwritten, and never refuse a commit or
# a new tag from the original project, or wait for a result that its workflows may not
# report. Others are refused by default, because GitHub keeps adding kinds of rules.
# "update" is only for tags: on a branch it would refuse every push.
FORK_RULES: Final = {
    "branch": ("deletion", "non_fast_forward"),
    "tag": ("deletion", "non_fast_forward", "update"),
}

# What a fork's rulesets have to protect, by target: the pattern for it, which "~ALL"
# covers too.
FORK_PROTECTS: Final = {"branch": "~DEFAULT_BRANCH", "tag": "refs/tags/v*"}

# Fields that GitHub takes along with the settings, but that change which repository it
# is, who can see it, or which branch the rulesets protect. Those are decisions to make
# on GitHub, not side effects of applying a file.
NOT_SETTINGS: Final = ("name", "default_branch", "archived", "private", "visibility")

# The key that holds the list of rulesets in a fork's rulesets.json. A repository's own
# file is only the list, so neither file can be taken for the other.
FORK_RULESETS_NAME: Final = "fork_rulesets"

# Any value JSON can hold, which is all that the files and GitHub can give. Its real
# shape is unknown until it has been checked.
type JsonValue = (
    bool | int | float | str | list[JsonValue] | dict[str, JsonValue] | None
)

type JsonObject = dict[str, JsonValue]
type HttpMethod = Literal["GET", "POST", "PUT", "PATCH", "DELETE"]

# A call to GitHub's REST API: method, path, and a JSON body or None. It returns the
# decoded answer, or None when there is no body, and raises SettingsError when it fails.
type Api = Callable[[HttpMethod, str, JsonValue], JsonValue]

# What tells one ruleset from another: its name and its target, "branch" or "tag".
type RulesetKey = tuple[str, str]


class SettingsError(Exception):
    """A problem that stops the run, with a message for the person running it.

    ``main`` prints the message, says whether anything may already have been changed,
    and ends with status 1. It covers mistakes in the files as well as refusals by
    GitHub, so any other exception is a bug in the script.
    """


class NotFoundError(SettingsError):
    """GitHub answered 404; only specific endpoints define this as off.

    The code that calls such an endpoint catches this error and decides what it means
    there: a feature that's off, a workflow that isn't on main, or no analysis yet.
    Anywhere else it stops the run like any other ``SettingsError``, because GitHub also
    answers 404 for something the sign-in isn't allowed to see.
    """


@dataclass(frozen=True)
class Ruleset:
    """One ruleset from rulesets.json, already checked.

    Attributes:
        name: Its name, which with the target is how it's found on GitHub.
        target: What it protects: ``branch`` or ``tag``.
        body: The whole ruleset, as the file has it and as GitHub is sent it.
        requires_codeql: Whether it's active and requires CodeQL's results, so writing
            it before CodeQL has scanned main could block every merge.
    """

    name: str
    target: str
    body: JsonObject
    requires_codeql: bool

    @property
    def key(self) -> RulesetKey:
        """The name and target together, to look the ruleset up by."""
        return (self.name, self.target)


@dataclass(frozen=True)
class WantedSettings:
    """Everything the two settings files ask for, already checked.

    Attributes:
        repository: The fields to set on the repository itself.
        switches: Whether each feature in ``SWITCHES`` should be on, by its key there.
        workflow_permissions: What GitHub Actions workflows may do by default.
        code_scanning: The state of CodeQL's default setup, which must be off, or None
            for a fork, where neither it nor the CodeQL workflow is looked at.
        rulesets: The rulesets, in the file's order, each with a different key.
        for_fork: Whether the settings are for a fork, so nothing in them depends on
            this repository's workflows.
    """

    repository: JsonObject
    switches: dict[str, bool]
    workflow_permissions: JsonObject
    code_scanning: JsonObject | None
    rulesets: list[Ruleset]
    for_fork: bool


@dataclass(frozen=True)
class RepositoryIdentity:
    """What must stay the same about the repository during a run, besides its name.

    Attributes:
        number: GitHub's ID for it, which it keeps when it's renamed, and which another
            repository that takes over its name doesn't get.
        is_fork: Whether it's a fork, which decides the kind of settings it may get.
    """

    number: int
    is_fork: bool


@dataclass(frozen=True)
class LiveRulesets:
    """The rulesets that GitHub has for the repository now.

    Attributes:
        ids: GitHub's number for each ruleset, managed by the files or not.
        unmanaged: A description of each ruleset the files don't name, in GitHub's
            order, for a person to read. Comparing two of these lists shows whether one
            was added, removed, or switched on or off, but not a change to its rules.
    """

    ids: dict[RulesetKey, int]
    unmanaged: list[str]


@dataclass(frozen=True)
class Change:
    """One setting that differs, and the call that would fix it.

    Attributes:
        name: What the setting is called in the report.
        details: One line for each difference between GitHub and the file.
        method: The HTTP method of the call that fixes it.
        path: The API path of that call.
        body: The JSON to send, or None to send nothing.
        ruleset: The ruleset the call creates or replaces, or None when the change is to
            a repository setting.
    """

    name: str
    details: list[str]
    method: HttpMethod
    path: str
    body: JsonObject | None
    ruleset: Ruleset | None = None


def gh_api(method: HttpMethod, path: str, body: JsonValue = None) -> JsonValue:
    """Call GitHub's REST API with the GitHub CLI.

    It runs ``gh api``, so the CLI's own sign-in is used and this script never sees a
    token. The host is always github.com, even for somebody whose CLI is also signed in
    to a company's GitHub, and the API version is always ``API_VERSION``. A body is sent
    as JSON on standard input.

    Each call is tried once. A write that failed or took too long may still have reached
    GitHub, so the caller can't take an error to mean that nothing changed.

    A 404 has an error of its own, because a few endpoints use it to say that a feature
    is off. The CLI's exit status doesn't give the HTTP status, only its message does,
    so the 404 is recognized by the text ``HTTP 404`` there.

    Args:
        method: The HTTP method.
        path: The path below the API's root, such as ``repos/owner/name``.
        body: A value to send as JSON, or None to send nothing.

    Returns:
        The decoded answer, or None when GitHub sent no body.

    Raises:
        NotFoundError: GitHub answered 404.
        SettingsError: The GitHub CLI is missing, the call failed or took longer than
            ``CALL_TIMEOUT_SECONDS``, or the answer isn't JSON.
    """
    gh = shutil.which("gh")
    if gh is None:
        message = "The GitHub CLI (gh) isn't installed or isn't on PATH."
        raise SettingsError(message)

    command = [
        gh,
        "api",
        "--method",
        method,
        path,
        "--hostname",
        "github.com",
        "--header",
        "Accept: application/vnd.github+json",
        "--header",
        f"X-GitHub-Api-Version: {API_VERSION}",
    ]
    if body is not None:
        command += ["--input", "-"]

    try:
        completed_process = subprocess.run(  # noqa: S603 - fixed program, no shell
            command,
            input=None if body is None else json.dumps(body),
            capture_output=True,
            encoding="utf-8",
            check=False,
            timeout=CALL_TIMEOUT_SECONDS,
        )
    except (OSError, subprocess.TimeoutExpired, UnicodeError) as run_error:
        message = f"{method} {path}: GitHub CLI failed: {run_error}"
        raise SettingsError(message) from run_error

    if completed_process.returncode != 0:
        message = f"{method} {path} failed: {completed_process.stderr.strip()}"

        # The CLI's exit status doesn't say which HTTP status GitHub gave; only its
        # message does.
        if "HTTP 404" in completed_process.stderr:
            raise NotFoundError(message)

        raise SettingsError(message)

    if not completed_process.stdout.strip():
        return None

    try:
        answer: JsonValue = json.loads(completed_process.stdout)
    except ValueError as value_error:
        message = f"{method} {path}: GitHub CLI did not return valid JSON."
        raise SettingsError(message) from value_error

    return answer


def _as_object(value: JsonValue, source: str) -> JsonObject:
    """Check that part of an answer from GitHub is an object, before reading it.

    An answer of another shape means that the script no longer understands GitHub, so
    the run has to stop: guessing could report a setting as right when it isn't.

    Args:
        value: The answer, or the part of it to check.
        source: What it is, for the message, such as ``the check runs``.

    Returns:
        The same value.

    Raises:
        SettingsError: It isn't an object.
    """
    if not isinstance(value, dict):
        message = f"Unexpected answer from GitHub for {source}: expected an object."
        raise SettingsError(message)

    return value


def _as_objects(value: JsonValue, source: str) -> list[JsonObject]:
    """Check that part of an answer from GitHub is a list of objects.

    Args:
        value: The answer, or the part of it to check.
        source: What it is, for the message.

    Returns:
        A new list of the same objects, in the same order.

    Raises:
        SettingsError: It isn't a list, or something in it isn't an object.
    """
    if not isinstance(value, list):
        message = f"Unexpected answer from GitHub for {source}: expected a list."
        raise SettingsError(message)

    return [_as_object(item, source) for item in value]


def _field[Kind: (str, int, bool)](
    item: JsonObject, name: str, kind: type[Kind], source: str
) -> Kind:
    """Read one field that GitHub always sends, and check what kind of value it is.

    Args:
        item: The object from GitHub.
        name: The field's name.
        kind: The type its value must have, exactly: true isn't accepted as a number,
            although Python counts ``bool`` as a kind of ``int``.
        source: What the object is, for the message.

    Returns:
        The field's value.

    Raises:
        SettingsError: The field is missing or holds another kind of value.
    """
    value = item.get(name)
    if not isinstance(value, kind) or type(value) is not kind:
        message = f"Unexpected answer from GitHub for {source}: no valid {name!r}."
        raise SettingsError(message)

    return value


def differences(wanted: JsonValue, actual: JsonValue, where: str) -> list[str]:
    """List how a live setting differs from the wanted one.

    Keys GitHub adds that the file doesn't name are ignored. Lists must hold the
    same items, in any order, so an extra rule or bypass actor is a difference.

    Args:
        wanted: The value from the settings file.
        actual: The value read from GitHub.
        where: What is being compared, used to name each difference.

    Returns:
        One line for each difference, or an empty list when there is none. A field
        that is missing differs even from a wanted null, and true differs from 1.
    """
    if isinstance(wanted, dict):
        if not isinstance(actual, dict):
            return [f"{where}: {actual!r} should be {wanted!r}"]

        lines = []
        for key, value in wanted.items():
            if key in actual:
                lines += differences(value, actual[key], f"{where}.{key}")
            else:
                lines.append(f"{where}.{key}: missing")

        return lines

    if isinstance(wanted, list):
        if not isinstance(actual, list):
            return [f"{where}: {actual!r} should be {wanted!r}"]

        return _list_differences(wanted, actual, where)

    # The types too, because Python counts true as equal to 1.
    if type(wanted) is not type(actual) or wanted != actual:
        return [f"{where}: {actual!r} should be {wanted!r}"]

    return []


def _item_key(item: JsonValue) -> str:
    """Name a list item by its identifying keys, or by its whole value.

    Two different items can get the same name, such as one check required from two
    apps. The caller has to look for that, or one would hide the other.

    Args:
        item: One item of a list, from a settings file or from GitHub.

    Returns:
        The values of the first set in ``IDENTIFYING_KEYS`` that the item has, separated
        by spaces; for any other item, all of it as JSON.
    """
    if isinstance(item, dict):
        for keys in IDENTIFYING_KEYS:
            if all(key in item for key in keys):
                return " ".join(str(item[key]) for key in keys)

    return json.dumps(item, sort_keys=True)


def _list_differences(
    wanted: list[JsonValue], actual: list[JsonValue], where: str
) -> list[str]:
    """Compare two lists whose order doesn't matter.

    Items are matched by ``_item_key`` and then compared field by field, so a changed
    item is reported by what changed in it. An item repeated in either list is itself a
    difference, since only one of its versions could be compared.

    Args:
        wanted: The list from the settings file.
        actual: The list read from GitHub.
        where: What is being compared, used to name each difference.

    Returns:
        One line for each difference: repeats, then missing items, then extra ones, then
        changed ones.
    """
    live = {_item_key(item): item for item in actual}
    expected = {_item_key(item): item for item in wanted}
    lines = []
    if len(live) != len(actual) or len(expected) != len(wanted):
        lines.append(f"{where}: duplicate list item identifiers")

    lines += [f"{where}: missing {key}" for key in expected if key not in live]
    extra = [key for key in live if key not in expected]
    lines += [f"{where}: has {key}, which the file doesn't" for key in extra]
    for key, item in expected.items():
        if key in live:
            lines += differences(item, live[key], f"{where}[{key}]")

    return lines


def _live_rulesets(api: Api, repo: str, wanted: list[Ruleset]) -> LiveRulesets:
    """Find local rulesets by name and target; never select an ambiguous match.

    When two have the same name and target, correcting one would leave the other, with
    its own rules, in force. A person has to settle that, so the run stops. It also does
    for two that the file doesn't name.

    Extra rulesets are not owned by these files and can still restrict merging.
    GitHub permits at most 75 repository-level rulesets, so one page of 100 covers them.

    Args:
        api: How to call GitHub.
        repo: The repository, as ``owner/name``.
        wanted: The rulesets from the file, which are the managed ones.

    Returns:
        Every ruleset of the repository itself, and which of them aren't managed.
        Rulesets that come from an organization are left out.

    Raises:
        SettingsError: Two rulesets share a name and target, or GitHub can't be read.
    """
    source = "the list of rulesets"
    listed = api(
        "GET", f"repos/{repo}/rulesets?includes_parents=false&per_page=100", None
    )
    ids: dict[RulesetKey, int] = {}
    wanted_keys = {ruleset.key for ruleset in wanted}
    unmanaged = []
    for item in _as_objects(listed, source):
        key = (_field(item, "name", str, source), _field(item, "target", str, source))
        if key in ids:
            message = f"Ambiguous existing ruleset {key!r}; reconcile it on GitHub."
            raise SettingsError(message)

        ids[key] = _field(item, "id", int, source)
        if key not in wanted_keys:
            unmanaged.append(
                f"{key[0]!r} ({key[1]}, id {ids[key]}, "
                f"{item.get('enforcement', 'unknown')})"
            )

    return LiveRulesets(ids, unmanaged)


def _ruleset_changes(
    api: Api, repo: str, wanted: list[Ruleset], ids: dict[RulesetKey, int]
) -> list[Change]:
    """Find local rulesets to create or replace; never delete other rulesets.

    A ruleset GitHub doesn't have is created with POST. One it has is read by its
    number, since GitHub's list leaves out the rules, and compared with the file as
    ``differences`` describes. If anything differs, PUT replaces it as a whole under the
    same number, so there is never a second copy, and the ruleset is never deleted. A
    ruleset that the file doesn't name isn't looked at.

    Args:
        api: How to call GitHub.
        repo: The repository, as ``owner/name``.
        wanted: The rulesets from the file.
        ids: GitHub's number for each ruleset it has now.

    Returns:
        One change for each ruleset that is missing or differs, in the file's order.

    Raises:
        SettingsError: GitHub can't be read.
    """
    changes = []
    for ruleset in wanted:
        name = f"ruleset {ruleset.name!r}"
        if ruleset.key not in ids:
            path = f"repos/{repo}/rulesets"
            lines = ["doesn't exist yet"]
            changes.append(Change(name, lines, "POST", path, ruleset.body, ruleset))
            continue

        path = f"repos/{repo}/rulesets/{ids[ruleset.key]}"
        actual = _as_object(api("GET", path, None), name)
        lines = differences(ruleset.body, actual, name)
        if lines:
            changes.append(Change(name, lines, "PUT", path, ruleset.body, ruleset))

    return changes


def _switch_is_on(api: Api, repo: str, setting: str) -> bool:
    """Read the endpoint's documented status, not a guessed truthy value.

    Alerts return 204/404, security updates 200/404, and private reporting
    returns an enabled boolean even when off. A private-reporting 404 is
    an error, not evidence of a disabled feature.

    Args:
        api: How to call GitHub.
        repo: The repository, as ``owner/name``.
        setting: Which feature, as a key of ``SWITCHES``.

    Returns:
        Whether the feature is on. Security updates that GitHub has paused count as on,
        with a warning on standard error.

    Raises:
        SettingsError: GitHub can't be read, or its answer isn't one of those above.
    """
    path = SWITCHES[setting]
    try:
        answer = api("GET", f"repos/{repo}/{path}", None)
    except NotFoundError:
        if setting == "private_vulnerability_reporting":
            raise

        return False

    if setting == "vulnerability_alerts" and answer is None:
        return True

    if setting != "vulnerability_alerts" and isinstance(answer, dict):
        enabled = answer.get("enabled")
        if isinstance(enabled, bool):
            if setting == "automated_security_fixes" and answer.get("paused") is True:
                print(
                    "Warning: Dependabot security updates are enabled but paused.",
                    file=sys.stderr,
                )

            return enabled

    message = f"Unexpected response from {path}; cannot determine its status."
    raise SettingsError(message)


def _repository_changes(api: Api, repo: str, wanted: WantedSettings) -> list[Change]:
    """Find settings changes in dependency order; disable updates before alerts.

    Some settings need another one first, so the order of the changes matters:

    - Dependabot's security updates need its alerts. Features are therefore turned on in
      the order of ``SWITCHES``, alerts first, and turned off in the opposite order.
    - The CodeQL workflow comes after CodeQL's default setup, and is the last of these
      changes. Turning default setup on switches the workflow off, and turning it off
      again doesn't switch the workflow back on.

    Nothing is written here. A CodeQL workflow that isn't on main is listed as a
    difference and not raised as an error, so that a preview can still show everything
    that is missing; ``check_ready`` refuses to apply without it.

    Args:
        api: How to call GitHub.
        repo: The repository, as ``owner/name``.
        wanted: What the settings files ask for; its rulesets aren't looked at.

    Returns:
        One change for each setting that differs, in the order to make them: the
        repository's own fields, features to turn on, features to turn off, workflow
        permissions, CodeQL's default setup, and the CodeQL workflow. The last two are
        left out for a fork.

    Raises:
        SettingsError: GitHub can't be read, or gives an unexpected answer.
    """
    changes = []
    base = f"repos/{repo}"
    actual = _as_object(api("GET", base, None), "repository")
    lines = differences(wanted.repository, actual, "repository")
    if lines:
        changes.append(Change("repository", lines, "PATCH", base, wanted.repository))

    enables = []
    disables = []
    for setting, path in SWITCHES.items():
        is_on = _switch_is_on(api, repo, setting)
        if wanted.switches[setting] and not is_on:
            detail = [f"{setting}: off should be on"]
            enables.append(Change(setting, detail, "PUT", f"{base}/{path}", None))
        elif is_on and not wanted.switches[setting]:
            detail = [f"{setting}: on should be off"]
            disables.append(Change(setting, detail, "DELETE", f"{base}/{path}", None))

    changes.extend(enables)
    changes.extend(reversed(disables))
    url = f"{base}/actions/permissions/workflow"
    permissions = wanted.workflow_permissions
    actual = _as_object(api("GET", url, None), "workflow_permissions")
    lines = differences(permissions, actual, "workflow_permissions")
    if lines:
        changes.append(Change("workflow_permissions", lines, "PUT", url, permissions))

    # A fork keeps whatever scanning the original project has set up.
    if wanted.code_scanning is None:
        return changes

    url = f"{base}/code-scanning/default-setup"
    actual = _as_object(api("GET", url, None), CODE_SCANNING_NAME)
    lines = differences(wanted.code_scanning, actual, CODE_SCANNING_NAME)
    if lines:
        changes.append(
            Change(CODE_SCANNING_NAME, lines, "PATCH", url, wanted.code_scanning)
        )

    # Last: turning default setup on switches this workflow off, and turning it off
    # again doesn't switch the workflow back on.
    url = f"{base}/{CODEQL_WORKFLOW_API}"
    try:
        workflow = _as_object(api("GET", url, None), CODEQL_WORKFLOW)
        state = _field(workflow, "state", str, CODEQL_WORKFLOW)
    except NotFoundError:
        state = "missing from main"

    if state != "active":
        lines = [f"{CODEQL_WORKFLOW}: {state!r} should be 'active'"]
        changes.append(Change("codeql_workflow", lines, "PUT", f"{url}/enable", None))

    return changes


def _read_settings(path: Path) -> JsonValue:
    """Read a settings file, naming the file if it can't be read as JSON.

    A template update can leave conflict markers in either file. JSON's own error gives
    only a position, so the message adds which file it is and mentions the markers.

    Args:
        path: The file, which must be UTF-8.

    Returns:
        The decoded contents. Only the JSON is checked, not what it says.

    Raises:
        SettingsError: The file can't be read, isn't JSON, or gives a key twice in one
            object.
    """

    def unique_object(pairs: list[tuple[str, JsonValue]]) -> JsonObject:
        """Reject ambiguous settings before JSON decoding discards a value.

        Python's decoder calls this for every object in the file, in place of keeping
        the last of two equal keys without a word.

        Args:
            pairs: The object's keys and values, in order, repeated keys included.

        Returns:
            The object.

        Raises:
            SettingsError: A key appears twice.
        """
        values: JsonObject = {}
        for key, value in pairs:
            if key in values:
                message = f"{path}: duplicate JSON key {key!r}."
                raise SettingsError(message)

            values[key] = value

        return values

    try:
        contents: JsonValue = json.loads(
            path.read_text(encoding="utf-8"), object_pairs_hook=unique_object
        )
    except (OSError, ValueError) as read_error:
        message = (
            f"Can't read {path}: {read_error}. "
            "After a template update, look for conflict markers in it."
        )
        raise SettingsError(message) from read_error

    return contents


def _load_settings(settings_dir: Path, for_fork: bool) -> WantedSettings:
    """Read and validate the local configuration before any write.

    Check the shapes this script depends on, not GitHub's entire evolving API
    schema. GitHub still validates rule parameters and feature availability.

    ``repository.json`` must be an object with exactly these keys, since a missing one
    would never be compared and an unknown one would be ignored without a word:

    - ``repository`` and ``workflow_permissions``, both objects, whose values
      ``_check_managed_values`` checks. ``repository`` may hold none of the fields in
      ``NOT_SETTINGS``, which decide what the repository is and not how it's set up.
    - Each key of ``SWITCHES``, with true or false. Text such as "false" is refused,
      because Python would count it as true. Security updates can't be on while the
      alerts they need are off.
    - ``code_scanning_default_setup``, an object, but only when it isn't for a fork.

    ``_parse_rulesets`` checks ``rulesets.json``. The first mistake found stops the run,
    and nothing has been asked of GitHub by then.

    Args:
        settings_dir: The folder holding ``repository.json`` and ``rulesets.json``.
        for_fork: Whether the files are for a fork. ``repository.json`` must then leave
            out CodeQL's default setup, and ``rulesets.json`` must hold its list under
            ``FORK_RULESETS_NAME``. Each file is checked by itself, so one file of each
            kind is refused, whichever way they're mixed.

    Returns:
        What the two files ask for.

    Raises:
        SettingsError: A file can't be read, repeats a key, or has a missing or invalid
            setting.
    """
    contents = _read_settings(settings_dir / "repository.json")
    rulesets = _read_settings(settings_dir / "rulesets.json")
    message = "repository.json: expected settings objects and boolean switches."
    expected_keys = {"repository", "workflow_permissions"}
    if for_fork:
        message += f" A fork's file has no {CODE_SCANNING_NAME!r}."
    else:
        expected_keys.add(CODE_SCANNING_NAME)

    if not isinstance(contents, dict) or set(contents) != expected_keys | set(SWITCHES):
        raise SettingsError(message)

    repository = contents["repository"]
    workflow_permissions = contents["workflow_permissions"]
    if not isinstance(repository, dict) or not isinstance(workflow_permissions, dict):
        raise SettingsError(message)

    # With another name, for example, the next check would stop the run halfway. With
    # another default branch, the one that people work on would lose its protection.
    for field_name in NOT_SETTINGS:
        if field_name in repository:
            message = (
                f"repository.json: {field_name!r} can't be changed with this file. "
                "Take it out, and change it on GitHub if it needs to be."
            )
            raise SettingsError(message)

    code_scanning: JsonObject | None = None
    if not for_fork:
        default_setup = contents[CODE_SCANNING_NAME]
        if not isinstance(default_setup, dict):
            raise SettingsError(message)

        code_scanning = default_setup

    switches = {}
    for setting in SWITCHES:
        is_wanted_on = contents[setting]
        if not isinstance(is_wanted_on, bool):
            raise SettingsError(message)

        switches[setting] = is_wanted_on

    _check_managed_values(repository, workflow_permissions, code_scanning)
    if switches["automated_security_fixes"] and not switches["vulnerability_alerts"]:
        message = "repository.json: security updates require Dependabot alerts."
        raise SettingsError(message)

    parsed_rulesets = _parse_rulesets(rulesets, for_fork)
    return WantedSettings(
        repository=repository,
        switches=switches,
        workflow_permissions=workflow_permissions,
        code_scanning=code_scanning,
        rulesets=parsed_rulesets,
        for_fork=for_fork,
    )


def _check_managed_values(
    repository: JsonObject,
    workflow_permissions: JsonObject,
    code_scanning: JsonObject | None,
) -> None:
    """Check that repository.json gives every setting the guides rely on a valid value.

    A setting that was left out would never be compared, so GitHub could have it either
    way and the run would still report success.

    These are required:

    - in ``repository``, true or false for ``allow_merge_commit``,
      ``allow_squash_merge``, ``allow_rebase_merge``, ``allow_auto_merge``, and
      ``delete_branch_on_merge``;
    - in its ``security_and_analysis``, a ``status`` of ``enabled`` or ``disabled`` for
      ``secret_scanning`` and ``secret_scanning_push_protection``;
    - in ``workflow_permissions``, ``read`` or ``write`` for
      ``default_workflow_permissions``, and true or false for
      ``can_approve_pull_request_reviews``; and
    - CodeQL's default setup as exactly ``{"state": "not-configured"}``, because GitHub
      refuses the CodeQL workflow's results while default setup is on.

    All of these share one message, which doesn't say which value is wrong.

    Args:
        repository: The file's fields for the repository itself. Other fields than the
            required ones are allowed, and left for GitHub to check.
        workflow_permissions: The file's workflow permissions.
        code_scanning: The file's state for CodeQL's default setup, or None for a fork,
            whose file doesn't have one.

    Raises:
        SettingsError: A value is missing or isn't one of those allowed.
    """
    flags = (
        "allow_merge_commit",
        "allow_squash_merge",
        "allow_rebase_merge",
        "allow_auto_merge",
        "delete_branch_on_merge",
    )
    valid = all(isinstance(repository.get(flag), bool) for flag in flags)
    security = repository.get("security_and_analysis")
    for feature_name in ("secret_scanning", "secret_scanning_push_protection"):
        feature = security.get(feature_name) if isinstance(security, dict) else None
        if not isinstance(feature, dict) or feature.get("status") not in (
            "enabled",
            "disabled",
        ):
            valid = False

    if (
        not valid
        or workflow_permissions.get("default_workflow_permissions")
        not in ("read", "write")
        or not isinstance(
            workflow_permissions.get("can_approve_pull_request_reviews"), bool
        )
        or code_scanning not in (None, {"state": "not-configured"})
    ):
        message = "repository.json: missing or invalid managed setting."
        if code_scanning is not None:
            message += (
                " CodeQL's default setup must be not-configured, because "
                f"{CODEQL_WORKFLOW} scans instead."
            )

        raise SettingsError(message)


def _parse_rulesets(contents: JsonValue, for_fork: bool) -> list[Ruleset]:
    """Check everything in rulesets.json.

    A fork's rulesets have the same names as a repository's own, so using them by
    mistake would replace stronger rules without a warning. That's why the two kinds of
    file have different shapes: a list for a repository's own, and an object with that
    list under ``FORK_RULESETS_NAME`` for a fork.

    How strict the rules are doesn't tell the kinds apart, because a repository may
    choose fewer rules for itself on purpose. The list can't be empty, and
    ``_parse_ruleset`` checks each entry. A fork's rulesets are then checked together by
    ``_check_fork_is_protected``.

    Args:
        contents: The decoded file.
        for_fork: Whether it has to be a fork's file.

    Returns:
        The rulesets, in the file's order.

    Raises:
        SettingsError: It's the other kind of file, it has no list with at least one
            ruleset, a ruleset is invalid, two have the same name and target, or a
            fork's rulesets leave its default branch or its version tags unprotected.
    """
    if for_fork:
        if not isinstance(contents, dict) or set(contents) != {FORK_RULESETS_NAME}:
            message = (
                "rulesets.json: this isn't a fork's file, which has only a list of "
                f"rulesets under {FORK_RULESETS_NAME!r}."
            )
            raise SettingsError(message)

        contents = contents[FORK_RULESETS_NAME]
    elif isinstance(contents, dict) and FORK_RULESETS_NAME in contents:
        message = (
            "rulesets.json: these rulesets are for a fork, and would replace stronger "
            "ones here. They need --fork."
        )
        raise SettingsError(message)

    if not isinstance(contents, list) or not contents:
        message = "rulesets.json: expected a list of rulesets."
        raise SettingsError(message)

    rulesets: list[Ruleset] = []
    keys: set[RulesetKey] = set()
    for item in contents:
        ruleset = _parse_ruleset(item, for_fork)
        if ruleset.key in keys:
            message = f"rulesets.json: duplicate ruleset {ruleset.key!r}."
            raise SettingsError(message)

        keys.add(ruleset.key)
        rulesets.append(ruleset)

    if for_fork:
        _check_fork_is_protected(rulesets)

    return rulesets


def _check_fork_is_protected(rulesets: Sequence[Ruleset]) -> None:
    """Check that a fork's rulesets cover its default branch and its version tags.

    A ruleset replaces the fork's own one of the same name as a whole. One that points
    somewhere else would therefore take the protection away, and the run would still
    report success.

    For each target in ``FORK_PROTECTS``, some ruleset for that target must include its
    pattern, or ``~ALL``. The patterns are compared as text, so another one that happens
    to cover the same branch or tags isn't recognized. More patterns may be included,
    and aren't checked.

    Args:
        rulesets: The file's rulesets, each already checked by itself.

    Raises:
        SettingsError: No ruleset covers one of the two.
    """
    for target, pattern in FORK_PROTECTS.items():
        covered: list[JsonValue] = []
        for ruleset in rulesets:
            if ruleset.target == target:
                covered += _fork_patterns(ruleset.body, ruleset.key)

        if pattern not in covered and "~ALL" not in covered:
            message = (
                f"rulesets.json: a fork needs a {target} ruleset that includes "
                f"{pattern!r}, written like this, or '~ALL'. Other patterns may be "
                "added, but aren't checked."
            )
            raise SettingsError(message)


def _fork_patterns(ruleset: JsonObject, key: RulesetKey) -> list[JsonValue]:
    """Read which branches or tags a fork's ruleset is for.

    Its conditions must be exactly ``{"ref_name": {"include": [...], "exclude": []}}``.
    Something excluded could be the very branch or tags the ruleset has to protect, and
    another kind of condition could narrow it in a way this script doesn't know.

    Args:
        ruleset: The ruleset, as the file has it.
        key: Its name and target.

    Returns:
        The patterns it includes.

    Raises:
        SettingsError: It has another kind of condition, or leaves something out.
    """
    conditions = ruleset.get("conditions")
    names = conditions.get("ref_name") if isinstance(conditions, dict) else None
    include = names.get("include") if isinstance(names, dict) else None
    if not isinstance(include, list) or conditions != {
        "ref_name": {"include": include, "exclude": []}
    }:
        message = (
            f"rulesets.json: the fork ruleset {key[0]!r} must say what it's for with "
            "only 'ref_name', and exclude nothing."
        )
        raise SettingsError(message)

    return include


def _parse_ruleset(item: JsonValue, for_fork: bool) -> Ruleset:
    """Check one ruleset from rulesets.json.

    The rules' own contents are checked only where the script depends on them, and only
    in an active ruleset, since one that isn't enforced can't block anything.

    These are always checked, in this order:

    1. Its parts: a ``name``; a ``target`` of ``branch`` or ``tag``; an ``enforcement``
       of ``active``, ``disabled``, or ``evaluate``; ``conditions``, an object;
       ``rules``, a list of objects that each have a ``type``; and ``bypass_actors``, a
       list of objects.
    2. That no list in it holds two items with the same ``_item_key``, because items are
       matched by it, and one version would hide the other.
    3. For a fork, everything in ``_check_fork_ruleset``.

    Last, and only in an active ruleset, ``_scan_tool_names`` checks each
    ``code_scanning`` rule and ``_check_required_checks`` each
    ``required_status_checks`` rule.

    Args:
        item: One entry of the file's list.
        for_fork: Whether it's for a fork, which may have only some rules.

    Returns:
        The ruleset.

    Raises:
        SettingsError: A part is missing or has the wrong shape, a list in it names the
            same item twice, an active rule isn't one the script supports, or a fork
            can't have the ruleset.
    """
    message = "rulesets.json: invalid ruleset structure."
    if not isinstance(item, dict):
        raise SettingsError(message)

    name = item.get("name")
    target = item.get("target")
    enforcement = item.get("enforcement")
    rules = item.get("rules")
    bypass_actors = item.get("bypass_actors")
    if (
        not isinstance(name, str)
        or not isinstance(target, str)
        or target not in ("branch", "tag")
        or enforcement not in ("active", "disabled", "evaluate")
        or not isinstance(item.get("conditions"), dict)
        or not isinstance(rules, list)
        or not isinstance(bypass_actors, list)
        or any(not isinstance(actor, dict) for actor in bypass_actors)
    ):
        raise SettingsError(message)

    rule_types: list[str] = []
    for rule in rules:
        rule_type = rule.get("type") if isinstance(rule, dict) else None
        if not isinstance(rule_type, str):
            raise SettingsError(message)

        rule_types.append(rule_type)

    key = (name, target)

    # Compared with itself, a ruleset can differ only where a list repeats an item.
    if differences(item, item, f"ruleset {key!r}"):
        message = f"rulesets.json: duplicate list identifiers in {key!r}."
        raise SettingsError(message)

    # Before the rules' values are checked, or a rule that a fork can't have at all
    # could be reported as one with a wrong value.
    if for_fork:
        _check_fork_ruleset(
            key,
            rule_types,
            has_bypass=bool(bypass_actors),
            is_active=enforcement == "active",
        )

    scan_tools: list[str] = []
    for rule in rules:
        # They're all objects, as checked above; this tells the type checker so.
        if enforcement != "active" or not isinstance(rule, dict):
            continue

        if rule["type"] == "code_scanning":
            scan_tools += _scan_tool_names(rule, key)
        elif rule["type"] == "required_status_checks":
            _check_required_checks(rule)

    return Ruleset(name, target, item, requires_codeql="CodeQL" in scan_tools)


def _check_fork_ruleset(
    key: RulesetKey, rule_types: Sequence[str], has_bypass: bool, is_active: bool
) -> None:
    """Check that a ruleset lets the original project's updates in, and protects.

    It replaces the fork's own ruleset of the same name. One that is switched off, or
    has fewer rules, would take protection away while the run reports success.

    It must have every rule in ``FORK_RULES`` for its target and no other, let nobody
    bypass them, and be active. A rule that doesn't belong is reported first, and is
    refused in a ruleset that's switched off too, because it could refuse the original
    project's updates as soon as somebody switched it on.

    Args:
        key: The ruleset's name and target; the target is ``branch`` or ``tag``.
        rule_types: The type of each of its rules.
        has_bypass: Whether it names anyone who may bypass its rules.
        is_active: Whether its rules are enforced.

    Raises:
        SettingsError: Its rules aren't those in ``FORK_RULES`` for its target, it lets
            somebody bypass them, or it isn't active.
    """
    name, target = key
    allowed_rules = FORK_RULES[target]
    for rule_type in rule_types:
        if rule_type not in allowed_rules:
            message = (
                f"rulesets.json: the rule {rule_type!r} can't be used in a fork's "
                f"{target} ruleset {name!r}, because it could refuse the original "
                "project's updates, or wait for a result that never comes. Allowed: "
                f"{', '.join(allowed_rules)}."
            )
            raise SettingsError(message)

    if has_bypass:
        message = (
            f"rulesets.json: the fork ruleset {name!r} must have no bypass_actors, "
            "because its rules are for everyone."
        )
        raise SettingsError(message)

    missing_rules = [rule for rule in allowed_rules if rule not in rule_types]
    if missing_rules or not is_active:
        message = (
            f"rulesets.json: the fork ruleset {name!r} must be active and have all of "
            f"these rules, or it would protect less: {', '.join(allowed_rules)}."
        )
        raise SettingsError(message)


def _scan_tool_names(rule: JsonObject, key: RulesetKey) -> list[str]:
    """Read which scanning tools a rule requires results from.

    Args:
        rule: A rule of type ``code_scanning``.
        key: The ruleset it's in, for the message.

    Returns:
        The tools' names, in the rule's order; at least one.

    Raises:
        SettingsError: The rule names no tool, or one of its entries has no name.
    """
    message = f"rulesets.json: invalid scan tools in {key!r}."
    parameters = rule.get("parameters")
    tools = (
        parameters.get("code_scanning_tools") if isinstance(parameters, dict) else None
    )
    if not isinstance(tools, list) or not tools:
        raise SettingsError(message)

    names = []
    for tool in tools:
        name = tool.get("tool") if isinstance(tool, dict) else None
        if not isinstance(name, str) or not name.strip():
            raise SettingsError(message)

        names.append(name)

    return names


def _check_required_checks(rule: JsonObject) -> None:
    """Check that a rule requires exactly the check that ``check_ready`` looks for.

    Main could otherwise require a check that nobody has made sure exists, and every
    merge would wait for it. So the rule's list must hold one entry, with
    ``REQUIRED_CHECK`` as its name, ``REQUIRED_CHECK_APP`` as its app, and nothing else.

    Args:
        rule: A rule of type ``required_status_checks``.

    Raises:
        SettingsError: It requires anything else, or nothing.
    """
    parameters = rule.get("parameters")
    checks = (
        parameters.get("required_status_checks")
        if isinstance(parameters, dict)
        else None
    )
    if checks != [{"context": REQUIRED_CHECK, "integration_id": REQUIRED_CHECK_APP}]:
        message = (
            "rulesets.json: check readiness only supports the "
            "GitHub Actions 'all checks' requirement; update the "
            "script before changing that requirement."
        )
        raise SettingsError(message)


def _repo_info(api: Api, repo: str) -> JsonObject:
    """Verify the explicit GitHub.com target and administrative access.

    The name becomes part of every API path, so its form is checked before GitHub is
    asked anything: an owner, one slash, and a name, in the characters GitHub allows.
    Anything else could turn a request for one thing into a request for another. Then
    the repository is read, and ``_check_target`` checks the answer.

    Args:
        api: How to call GitHub.
        repo: The repository, as ``owner/name``. Nothing about it is checked before.

    Returns:
        GitHub's answer about the repository.

    Raises:
        SettingsError: The name isn't of that form, GitHub answers for another
            repository, such as one that was renamed, or the sign-in has no admin
            rights.
    """
    # The owner, one slash, and the name, in the characters GitHub allows in each, so
    # the name can't add anything to the API paths it becomes part of.
    if not re.fullmatch(r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+", repo):
        message = "--repo must be an explicit GitHub.com owner/name."
        raise SettingsError(message)

    return _check_target(api("GET", f"repos/{repo}", None), repo)


def _check_target(answer: JsonValue, repo: str) -> JsonObject:
    """Check that an answer is about the named repository, and that it can be changed.

    GitHub sends requests for a renamed repository on to its new name. The person may
    not know about that, so an answer with another name stops the run instead of being
    followed. Names are compared without regard to letter case, as GitHub does.

    Args:
        answer: What GitHub answered when asked for the repository.
        repo: The repository, as ``owner/name``.

    Returns:
        The same answer.

    Raises:
        SettingsError: It's about another repository, such as one that was renamed, or
            the sign-in has no admin rights.
    """
    info = _as_object(answer, "the repository")
    if str(info.get("full_name", "")).casefold() != repo.casefold():
        message = f"GitHub returned a different repository for {repo}; stop and verify."
        raise SettingsError(message)

    permissions = info.get("permissions")
    if not isinstance(permissions, dict) or permissions.get("admin") is not True:
        message = f"Your GitHub sign-in has no admin rights to {repo}."
        raise SettingsError(message)

    return info


def _guard_target(api: Api, repo: str) -> Api:
    """Make every write depend on the repository still being the one read at first.

    Settings are planned for one repository, but each request finds it by name. Someone
    could rename it, give its name to another one, or detach a fork while the script
    runs, and the lighter settings for forks would then replace stronger ones.

    So the repository is read again just before each write. Reads that the run makes of
    it anyway are checked too, the last one included, so a run doesn't report success
    about another repository. GitHub has no way to check and write in one step, so a
    change between the two isn't noticed.

    Args:
        api: How to call GitHub.
        repo: The repository, as ``owner/name``, which ``_repo_info`` has to check
            before it's used in a write.

    Returns:
        A function to call GitHub with instead, for one run. Besides ``api``'s own
        errors, it raises SettingsError, before writing, when the repository is no
        longer the same one or the sign-in no longer has admin rights.
    """
    first_identity: RepositoryIdentity | None = None

    def check_identity(info: JsonObject) -> None:
        """Remember the first answer about the repository, and compare later ones.

        Args:
            info: GitHub's answer, whose name and admin rights have been checked.

        Raises:
            SettingsError: It's another repository, or it became a fork or stopped being
                one.
        """
        # nonlocal, so that the first answer is still there at the next call.
        nonlocal first_identity
        source = "the repository"
        identity = RepositoryIdentity(
            _field(info, "id", int, source), _field(info, "fork", bool, source)
        )
        if first_identity is None:
            first_identity = identity

        if identity != first_identity:
            message = (
                f"{repo} is no longer the repository it was when this run started, or "
                "it became a fork or stopped being one. Look at it on GitHub, then "
                "preview again."
            )
            raise SettingsError(message)

    def guarded_api(method: HttpMethod, path: str, body: JsonValue) -> JsonValue:
        """Call GitHub, checking the repository before a write or in a read of it.

        Args:
            method: The HTTP method; anything but ``GET`` counts as a write.
            path: The path below the API's root.
            body: A value to send as JSON, or None.

        Returns:
            The answer from ``api``.

        Raises:
            SettingsError: The repository isn't the same any more, or the call failed.
        """
        if method != "GET":
            check_identity(_repo_info(api, repo))

        answer = api(method, path, body)
        if method == "GET" and path == f"repos/{repo}":
            check_identity(_check_target(answer, repo))

        return answer

    return guarded_api


def _check_is_fork(api: Api, repo: str) -> None:
    """Check that the lighter settings are about to be used on a fork.

    On any other repository they would replace stronger rules of the same name, and main
    would lose its protection without anyone asking for that.

    Args:
        api: How to call GitHub.
        repo: The repository, as ``owner/name``.

    Raises:
        SettingsError: The repository isn't a fork or isn't the one asked for, or the
            sign-in has no admin rights.
    """
    info = _repo_info(api, repo)
    if not _field(info, "fork", bool, "the repository"):
        message = f"{repo} isn't a fork; --fork is only for the lighter fork settings."
        raise SettingsError(message)


def check_ready(api: Api, repo: str) -> str:
    """Require a successful GitHub Actions gate on the current main commit.

    A check from a different app or an old commit, or one that hasn't finished,
    can't satisfy the configured requirement. CI can run more than once on one
    commit, such as by hand from the Actions tab, and filter=latest returns
    each separate run, so every one it returns must have passed.

    Args:
        api: How to call GitHub.
        repo: The repository, as ``owner/name``.

    Returns:
        The SHA of main's current commit, for the code-scanning readiness check.

    Raises:
        SettingsError: The repository is a fork, isn't the one asked for, or its default
            branch isn't main; the sign-in has no admin rights; a run of the check is
            missing, unfinished, or not passed; or the CodeQL workflow isn't on main.
    """
    info = _repo_info(api, repo)
    if _field(info, "fork", bool, "the repository"):
        message = (
            f"{repo} is a fork, without the workflows these settings require. Use "
            "--fork with the folder that has the settings for forks."
        )
        raise SettingsError(message)

    if _field(info, "default_branch", str, "the repository") != "main":
        message = f"{repo}: the generated CI requires the default branch to be main."
        raise SettingsError(message)

    commit = _as_object(api("GET", f"repos/{repo}/commits/main", None), "main")
    head = _field(commit, "sha", str, "main")

    query = urlencode(
        {
            "check_name": REQUIRED_CHECK,
            "app_id": REQUIRED_CHECK_APP,
            "filter": "latest",
            "per_page": 100,
        }
    )

    source = "the check runs"
    answer = _as_object(
        api("GET", f"repos/{repo}/commits/{head}/check-runs?{query}", None), source
    )
    runs = _as_objects(answer.get("check_runs"), source)

    matching = []
    for run in runs:
        name = _field(run, "name", str, source)
        run_head = _field(run, "head_sha", str, source)
        if name != REQUIRED_CHECK or run_head != head:
            continue

        # GitHub documents null here, and GitHub Actions always names itself. Anything
        # else that can't be read stops the run, because it could be a failed run of CI.
        if "app" in run and run["app"] is None:
            continue

        app = _as_object(run.get("app"), source)
        if _field(app, "id", int, source) == REQUIRED_CHECK_APP:
            matching.append(run)

    incomplete = _field(answer, "total_count", int, source) > len(runs)

    bad_runs = [
        run
        for run in matching
        if run.get("status") != "completed" or run.get("conclusion") != "success"
    ]

    if not matching or bad_runs or incomplete:
        details = [
            f"check run {run.get('id', 'unknown')}: "
            f"{run.get('status')}/{run.get('conclusion')}"
            for run in bad_runs
        ]
        if incomplete:
            details.append("the check response was incomplete")

        diagnostic = "; ".join(details) or "no matching check run"
        message = (
            f"main has no passing {REQUIRED_CHECK!r} run from GitHub Actions on its "
            "current commit, or not every matching run returned by GitHub passed. "
            f"Details: {diagnostic}. Fix the cause or rerun that run, then try again."
        )
        raise SettingsError(message)

    try:
        api("GET", f"repos/{repo}/{CODEQL_WORKFLOW_API}", None)
    except NotFoundError as not_found_error:
        message = f"{CODEQL_WORKFLOW} isn't on main; merge it there first."
        raise SettingsError(message) from not_found_error

    return head


def _codeql_analyzed(api: Api, repo: str, head: str) -> bool:
    """Say whether this repository's CodeQL workflow has analyzed ``head``.

    GitHub answers 404 while there is no analysis at all. Results of CodeQL's
    default setup don't count: it leaves out pull requests from forks. This
    doesn't show that every language was scanned.

    One page is read, with at most 100 analyses. One of them counts when it's of main,
    of exactly this commit, by the tool CodeQL, and its ``analysis_key`` starts with the
    workflow's path and a colon. These are checked in that order. If one of them can't
    be read before the analysis has been ruled out, the run stops, because it could be a
    failed one that counts.

    GitHub keeps old results, so only the newest analysis in each category decides. One
    bad scan that a later one replaced doesn't matter, but a category whose newest scan
    failed does, even if another category was scanned later. An analysis failed unless
    its ``error`` is an empty text.

    Args:
        api: How to call GitHub.
        repo: The repository, as ``owner/name``.
        head: The SHA of main's current commit.

    Returns:
        Whether there is at least one analysis of that commit by that workflow.

    Raises:
        SettingsError: The newest analysis in some category failed, or GitHub can't be
            read. A category is what was scanned, usually one language.
    """
    query = urlencode(
        {"ref": "refs/heads/main", "tool_name": "CodeQL", "per_page": 100}
    )
    try:
        answer = api("GET", f"repos/{repo}/code-scanning/analyses?{query}", None)
    except NotFoundError:
        return False

    source = "the CodeQL analyses"
    newest_times: dict[str, str] = {}
    newest_errors: dict[str, JsonValue] = {}
    for analysis in _as_objects(answer, source):
        ref = _field(analysis, "ref", str, source)
        commit_sha = _field(analysis, "commit_sha", str, source)
        if ref != "refs/heads/main" or commit_sha != head:
            continue

        tool = _as_object(analysis.get("tool"), source)
        if _field(tool, "name", str, source) != "CodeQL":
            continue

        analysis_key = _field(analysis, "analysis_key", str, source)
        if not analysis_key.startswith(f"{CODEQL_WORKFLOW}:"):
            continue

        category = _field(analysis, "category", str, source)
        created_at = _field(analysis, "created_at", str, source)

        # GitHub writes every time in UTC in one format, so text order is time order.
        if category not in newest_times or created_at > newest_times[category]:
            newest_times[category] = created_at
            newest_errors[category] = analysis.get("error")

    # An empty text is a success. No error field at all counts as a failure, because it
    # doesn't show that the analysis succeeded.
    if any(error != "" for error in newest_errors.values()):
        message = (
            "CodeQL's analysis of current main failed. Repository settings may be "
            "applied, but rulesets were not changed. Look at Code scanning on "
            "GitHub, fix the cause, then run again."
        )
        raise SettingsError(message)

    return bool(newest_times)


def _wait_for_codeql(
    api: Api, repo: str, head: str, sleep: Callable[[float], None]
) -> None:
    """Refuse to require CodeQL's results before it has analyzed main.

    Otherwise a scan that never works would block the very pull request that
    would fix it. A scan takes a minute or two, so wait for it, and start one if
    none is running: the workflow may have been off when main was pushed.

    If main has been analyzed already, it returns at once. A run counts as running when
    it's for main at this commit and isn't completed; one for another branch at the same
    commit never gives a result for main. Then the analyses are read up to
    ``CODE_SCANNING_ATTEMPTS`` times, with a pause of ``CODE_SCANNING_WAIT_SECONDS``
    before each. A failed analysis ends the wait at once.

    Args:
        api: How to call GitHub.
        repo: The repository, as ``owner/name``.
        head: The SHA of main's current commit.
        sleep: How to wait, given a number of seconds.

    Raises:
        SettingsError: The analysis failed, or none appeared in the time allowed by
            ``CODE_SCANNING_ATTEMPTS`` and ``CODE_SCANNING_WAIT_SECONDS``.
    """
    if _codeql_analyzed(api, repo, head):
        return

    url = f"repos/{repo}/{CODEQL_WORKFLOW_API}"
    query = urlencode({"head_sha": head, "per_page": 100})
    source = "the CodeQL workflow's runs"
    answer = _as_object(api("GET", f"{url}/runs?{query}", None), source)
    runs = _as_objects(answer.get("workflow_runs"), source)
    if not any(
        run.get("head_branch") == "main" and run.get("status") != "completed"
        for run in runs
    ):
        print("Starting a CodeQL scan of main ...")
        api("POST", f"{url}/dispatches", {"ref": "main"})

    print("Waiting for CodeQL to scan main; a scan takes a minute or two ...")
    for _ in range(CODE_SCANNING_ATTEMPTS):
        sleep(CODE_SCANNING_WAIT_SECONDS)
        if _codeql_analyzed(api, repo, head):
            return

    message = (
        f"No successful CodeQL analysis of current main from {CODEQL_WORKFLOW}. "
        "Repository settings may be applied, but rulesets were not changed. "
        "Look at that workflow's runs, rerun it on main, then run this again."
    )
    raise SettingsError(message)


def _write_changes(api: Api, changes: Sequence[Change]) -> None:
    """Apply an already planned group, reporting progress before each write.

    Args:
        api: How to call GitHub.
        changes: The changes to make, in this order.

    Raises:
        SettingsError: A call failed. The changes before it have been made, and the
            ones after it haven't been tried.
    """
    for change in changes:
        print(f"Applying {change.name} ...")
        api(change.method, change.path, change.body)


def apply(
    api: Api,
    repo: str,
    wanted: WantedSettings,
    repository_changes: Sequence[Change],
    ruleset_changes: Sequence[Change],
    approved_unmanaged: Sequence[str],
    sleep: Callable[[float], None] = time.sleep,
) -> list[Change]:
    """Write and verify prerequisite settings before changing any ruleset.

    The rulesets come last because main's can block every merge, including the one that
    would repair what it waits for. The steps, in order:

    1. Make the changes to the repository's settings, and read them all back. GitHub
       accepts a change to CodeQL's default setup before it's done, so while that one
       still differs, read again up to ``CODE_SCANNING_ATTEMPTS`` times, with a pause of
       ``CODE_SCANNING_WAIT_SECONDS`` before each. If anything still differs, return it,
       with the rulesets unchanged.
    2. Read the rulesets again. Stop if the managed ones no longer lead to the plan the
       person approved, or if an unmanaged one was added, removed, or switched on or
       off. A changed rule inside an unmanaged ruleset isn't noticed.
    3. If a ruleset has to change, make sure that main is ready, with ``check_ready``.
       If one of those rulesets requires CodeQL's results, wait until CodeQL has
       analyzed that commit.
    4. Write the rulesets, those for tags first and those for branches last, otherwise
       in the file's order. Before each one for branches, check main again, and stop if
       it has moved, because nothing is known about the new commit. Then, right before
       every write, read the rulesets once more and repeat step 2's checks against the
       changes that are still to make, so that nobody's edit is overwritten.
    5. Repeat step 2's check of the unmanaged rulesets. Then read back every setting and
       managed ruleset, and return what still differs.

    A fork's rulesets wait for no workflow, so CI, CodeQL, and the commit that main is
    at aren't looked at there.

    GitHub's REST API can't make several changes as one. When a step fails, the changes
    before it stay. Nothing is undone automatically; ``main`` tells the person that some
    settings may already be applied.

    Args:
        api: How to call GitHub.
        repo: The repository, as ``owner/name``.
        wanted: What the settings files ask for.
        repository_changes: The planned changes to repository settings, in the order to
            make them.
        ruleset_changes: The planned changes to rulesets, as the person was shown them.
        approved_unmanaged: The descriptions of the rulesets the files don't name, which
            the person has already accepted.
        sleep: How to wait, given a number of seconds.

    Returns:
        The changes that are still needed after writing; empty when all took effect. If
        a repository setting didn't take, no ruleset has been written.

    Raises:
        SettingsError: A call failed, main isn't ready, the rulesets or main changed
            since they were last looked at, or CodeQL never analyzed main.
    """
    _write_changes(api, repository_changes)
    remaining = _repository_changes(api, repo, wanted)
    for _ in range(CODE_SCANNING_ATTEMPTS):
        if not any(change.name == CODE_SCANNING_NAME for change in remaining):
            break

        sleep(CODE_SCANNING_WAIT_SECONDS)
        remaining = _repository_changes(api, repo, wanted)

    if remaining:
        print(
            "Repository settings did not take; rulesets were left unchanged.",
            file=sys.stderr,
        )
        return remaining

    live = _live_rulesets(api, repo, wanted.rulesets)
    if set(live.unmanaged) != set(approved_unmanaged):
        message = "Unmanaged rulesets changed; preview again before applying."
        raise SettingsError(message)

    current = _ruleset_changes(api, repo, wanted.rulesets, live.ids)
    if current != list(ruleset_changes):
        message = "Rulesets changed since planning; preview and approve again."
        raise SettingsError(message)

    if current:
        head = None if wanted.for_fork else check_ready(api, repo)
        if head is not None and any(
            change.ruleset is not None and change.ruleset.requires_codeql
            for change in current
        ):
            _wait_for_codeql(api, repo, head, sleep)

        # Install the non-main rules first; the merge-blocking rule comes last.
        # False sorts before True, and equal ones keep the file's order.
        ordered = sorted(current, key=_is_for_branches)
        pending = list(current)
        for change in ordered:
            if (
                head is not None
                and _is_for_branches(change)
                and check_ready(api, repo) != head
            ):
                message = "main moved during apply; preview and verify the new commit."
                raise SettingsError(message)

            # A scan or an earlier write can leave the approved plan stale.
            live = _live_rulesets(api, repo, wanted.rulesets)
            if set(live.unmanaged) != set(approved_unmanaged) or (
                _ruleset_changes(api, repo, wanted.rulesets, live.ids) != pending
            ):
                message = "Rulesets changed during apply; preview and approve again."
                raise SettingsError(message)

            _write_changes(api, [change])
            pending.remove(change)

    live = _live_rulesets(api, repo, wanted.rulesets)
    if set(live.unmanaged) != set(approved_unmanaged):
        message = "Unmanaged rulesets changed during apply; inspect them."
        raise SettingsError(message)

    return _repository_changes(api, repo, wanted) + _ruleset_changes(
        api, repo, wanted.rulesets, live.ids
    )


def _is_for_branches(change: Change) -> bool:
    """Say whether a change is to a ruleset for branches, which can block merging.

    Args:
        change: The change to look at.

    Returns:
        True for a branch ruleset, and False for a tag ruleset or another setting.
    """
    return change.ruleset is not None and change.ruleset.target == "branch"


def _report_unmanaged(
    unmanaged: Sequence[str], applying: bool, allow_unmanaged: bool
) -> None:
    """List untouched local policies and require explicit consent to coexist.

    GitHub enforces all active rulesets together, so one that the files don't name can
    still block merging. The script doesn't own it and never changes it, but a person
    has to have looked at it. A run with ``--apply`` therefore stops without
    ``--allow-unmanaged-rulesets``, even if no managed setting differs.

    Args:
        unmanaged: The descriptions of the rulesets the files don't name.
        applying: Whether this run will write; a preview only lists them.
        allow_unmanaged: Whether the person has accepted them.

    Raises:
        SettingsError: There are some, the run will write, and they weren't accepted.
    """
    if unmanaged:
        print("Unmanaged local rulesets (not changed; may also restrict merges):")
        for item in unmanaged:
            print(f"  {item}")

        if applying and not allow_unmanaged:
            message = (
                "Review the unmanaged rulesets before applying; use "
                "--allow-unmanaged-rulesets only if their combination is intended."
            )
            raise SettingsError(message)


def _report(changes: Sequence[Change], stream: TextIO) -> None:
    """Print each change's name, with its differences indented below it.

    Args:
        changes: The changes, in the order to print them.
        stream: Where to print: standard output for a preview, which is the result the
            person asked for, or standard error for what went wrong.
    """
    for change in changes:
        print(f"{change.name}:", file=stream)
        for line in change.details:
            print(f"  {line}", file=stream)


def main(argument_list: Sequence[str] | None = None, api: Api = gh_api) -> int:
    """Compare GitHub with the settings files, and apply them if asked to.

    Every problem the script expects, from a mistake in a file to a refusal by GitHub,
    ends as a message that also says whether anything may have been written. Any other
    error is a bug in the script, so it isn't caught.

    The files are read and checked first, before GitHub is asked anything. What the
    repository must then be depends on the options:

    - ``--fork``, with or without ``--apply``: a fork, because the lighter rules would
      replace stronger ones of the same name anywhere else. It needs ``--settings-dir``,
      since the default folder holds this repository's own settings, which a fork can't
      meet.
    - ``--apply`` alone: ready for the full settings, as ``check_ready`` describes.
    - Neither, a plain preview: only the repository that was named, with admin rights.
      It still works where applying would be refused, because it's how a person finds
      out what is missing.

    Next it reads the live settings, lists the rulesets that the files don't name, and
    prints every difference. A preview ends there, and so does a run with ``--apply``
    when nothing differs. Otherwise ``apply`` makes the changes and reads them back, and
    whatever still differs is a failure.

    Every call goes through ``_guard_target``, which checks before each write that the
    name still means the same repository.

    Args:
        argument_list: The arguments, or None to use the command line's.
        api: How to call GitHub.

    Returns:
        0 when GitHub matches the files or only a preview was asked for, 1 when
        something stopped the run or a setting didn't take.

    Raises:
        SystemExit: The arguments are wrong, with status 2, or ``--help`` was given,
            with status 0.
    """
    parser = argparse.ArgumentParser(
        description="Apply the settings in .github/settings/.",
        # Otherwise "--f" would mean --fork, which has to be asked for in full.
        allow_abbrev=False,
    )
    parser.add_argument("--repo", required=True, help="the repository, as owner/name")
    parser.add_argument("--apply", action="store_true", help="make the changes")
    parser.add_argument(
        "--settings-dir",
        type=Path,
        help="the folder with repository.json and rulesets.json "
        "(default: this repository's .github/settings)",
    )
    parser.add_argument(
        "--allow-unmanaged-rulesets",
        action="store_true",
        help="apply after explicitly reviewing additional local rulesets",
    )
    parser.add_argument(
        "--fork",
        action="store_true",
        help="the repository is a fork; needs --settings-dir with settings for forks",
    )
    arguments = parser.parse_args(argument_list)
    if arguments.fork and arguments.settings_dir is None:
        parser.error("--fork needs --settings-dir with the settings for forks")

    writing = False

    def tracked_api(method: HttpMethod, path: str, body: JsonValue) -> JsonValue:
        """Remember attempted writes, including requests whose outcome is unknown.

        Args:
            method: The HTTP method; anything but ``GET`` counts as a write.
            path: The path below the API's root.
            body: A value to send as JSON, or None.

        Returns:
            The answer from ``api``.

        Raises:
            SettingsError: The call failed. A failed write is remembered too, since
                GitHub may have made the change before the connection was lost.
        """
        # nonlocal sets main's own variable; a plain assignment would make a new one
        # here, and main would always say that nothing was changed.
        nonlocal writing
        if method != "GET":
            writing = True

        return api(method, path, body)

    # Outside the function above, so a write that the guard stops isn't remembered as
    # attempted.
    guarded_api = _guard_target(tracked_api, arguments.repo)

    try:
        settings_dir = arguments.settings_dir or SETTINGS_DIR
        wanted = _load_settings(settings_dir, arguments.fork)
        if arguments.fork:
            _check_is_fork(guarded_api, arguments.repo)
        elif arguments.apply:
            check_ready(guarded_api, arguments.repo)
        else:
            _repo_info(guarded_api, arguments.repo)

        live = _live_rulesets(guarded_api, arguments.repo, wanted.rulesets)
        repository_changes = _repository_changes(guarded_api, arguments.repo, wanted)
        ruleset_changes = _ruleset_changes(
            guarded_api, arguments.repo, wanted.rulesets, live.ids
        )
        changes = repository_changes + ruleset_changes
        _report_unmanaged(
            live.unmanaged, arguments.apply, arguments.allow_unmanaged_rulesets
        )
        if not changes:
            print(f"{arguments.repo} already matches the managed settings files.")
            return 0

        _report(changes, sys.stdout)
        if not arguments.apply:
            print(
                f"\n{len(changes)} setting(s) differ. Nothing was changed; add --apply."
            )
            return 0

        remaining = apply(
            guarded_api,
            arguments.repo,
            wanted,
            repository_changes,
            ruleset_changes,
            live.unmanaged,
        )
    except SettingsError as settings_error:
        print(f"Stopped: {settings_error}", file=sys.stderr)
        if writing:
            outcome = "Some settings may already be applied; run again to see."
        else:
            outcome = "Nothing was changed."

        print(outcome, file=sys.stderr)
        return 1

    if remaining:
        print("\nThese did not take:", file=sys.stderr)
        _report(remaining, sys.stderr)
        return 1

    print(
        f"\nApplied and verified: {arguments.repo} matches the managed settings files."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
