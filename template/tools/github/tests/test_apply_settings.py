"""Tests for apply_settings.py, against a stand-in for GitHub.

Nothing here contacts GitHub. Most tests run the whole script against ``FakeGitHub``,
which remembers what is applied to it; the few for ``gh_api`` replace the GitHub CLI
instead. Expected values come from GitHub's documentation and the fixed copy of the
settings in ``fixtures/settings``, so these tests can't show that GitHub accepts the
settings. Previewing and applying them to a real repository does that.
"""

import copy
import importlib.util
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "apply_settings.py"
SPEC = importlib.util.spec_from_file_location("apply_settings", SCRIPT)
assert SPEC is not None
assert SPEC.loader is not None
settings = importlib.util.module_from_spec(SPEC)
sys.modules["apply_settings"] = settings
SPEC.loader.exec_module(settings)

REPO = "owner/name"
# The settings this repository really uses, which anyone may change.
REPOSITORY_SETTINGS_DIR = settings.SETTINGS_DIR
# A fixed copy for testing the script, so changing the real ones can't fail a test.
SETTINGS_DIR = Path(__file__).resolve().parent / "fixtures" / "settings"


def wanted_rulesets() -> list[dict[str, Any]]:
    """Read the fixed copy's rulesets, for a test to use or to change.

    Returns:
        The decoded list from ``rulesets.json``, read anew on every call, so a test can
        change it without affecting another. The ``main`` ruleset is first.
    """
    text = (SETTINGS_DIR / "rulesets.json").read_text(encoding="utf-8")
    rulesets: list[dict[str, Any]] = json.loads(text)
    return rulesets


class FakeGitHub:
    """A stand-in for one GitHub repository, which remembers what is applied to it.

    It starts as GitHub leaves a new repository, with nothing protected, but with CI
    passed on main and an analysis ready, so that a run succeeds unless a test makes
    something wrong. It's called like ``gh_api``, so the script can't tell the two
    apart. It covers only the endpoints the script uses, and its answers follow GitHub's
    documentation; it can't show that GitHub really behaves this way.

    A test changes these attributes to set up a situation, and reads some of them to see
    what the script did.

    Attributes:
        fork, admin, default_branch: Whether it's a fork, whether the person has admin
            rights, and the default branch's name.
        head: The commit that main is at.
        check_name, check_app, check_head, check_status, check_conclusion: The one CI
            check run on that commit: its name, the ID of the app that reported it
            (15368 is GitHub Actions), its commit, and how it went.
        other_check_runs: More check runs, in GitHub's own form.
        codeql_analysis_ready: Whether there is an analysis; if False, there never is
            one.
        analysis_head, analysis_error, analysis_key: The analysis's commit, its error
            (empty for a success), and the workflow that made it.
        other_analyses: More analyses, in GitHub's own form.
        first_scan_delay: How many reads answer 404 before the analysis appears.
        code_scanning_delay: How many reads still show default setup as on after it was
            turned off.
        scan_workflow, scan_runs: The CodeQL workflow's state, or an empty string if it
            isn't on main, and its runs.
        ignored: First parts of paths where a write is accepted but does nothing.
        refused: Paths where a write fails with HTTP 422.
        reads, writes: What the script asked for, in order: each read's path, and each
            accepted write's method and path.
        rulesets, switches, repository, workflow, code_scanning: The current settings:
            rulesets by ID, the paths of the switches that are on, and the stored
            values.
    """

    def __init__(self) -> None:
        """Start as GitHub leaves a new repository: nothing protected."""
        self.fork = False
        self.admin = True
        self.check_conclusion = "success"
        self.check_app = 15368
        self.check_status = "completed"
        self.head = "a" * 40
        self.check_head = self.head
        self.check_name = "all checks"
        self.default_branch = "main"
        self.codeql_analysis_ready = True
        self.analysis_head = self.head
        self.analysis_error = ""
        self.analysis_key = ".github/workflows/codeql.yml:analyze"
        self.other_analyses: list[dict[str, Any]] = []
        self.other_check_runs: list[dict[str, Any]] = []
        self.reads: list[str] = []
        self.ignored: set[str] = set()
        self.refused: set[str] = set()
        self.code_scanning_delay = 0
        self.first_scan_delay = 0
        self.writes: list[tuple[str, str]] = []
        self.rulesets: dict[int, dict[str, Any]] = {}
        self.switches: set[str] = set()
        self.repository: dict[str, Any] = {"allow_merge_commit": True}
        self.workflow: dict[str, Any] = {"default_workflow_permissions": "write"}
        self.code_scanning: dict[str, Any] = {"state": "configured"}
        self.scan_workflow = "disabled_manually"
        self.scan_runs: list[dict[str, Any]] = []

    def __call__(self, method: str, path: str, body: Any = None) -> Any:
        """Answer one API call the way ``gh_api`` would, and record it.

        Reads go to ``reads`` and get a deep copy, as a real answer would be, so the
        script can't change the stand-in by changing what it was given. Writes go to
        ``writes`` and are then carried out by ``_write``, with two exceptions that a
        test can ask for: a path in ``refused`` raises and isn't recorded, and one whose
        first part is in ``ignored`` is recorded and accepted, but changes nothing.

        Args:
            method: The HTTP method; anything but ``GET`` counts as a write.
            path: The full API path, starting with ``repos/owner/name``.
            body: What a write sends, or None.

        Returns:
            The decoded answer to a read, and None for every write.

        Raises:
            SettingsError: The path is in ``refused``, or a read answers 404.
            AssertionError: The script used a path the stand-in doesn't know, or wrote
                something before what it depends on was ready.
        """
        rest = path.removeprefix(f"repos/{REPO}").lstrip("/")
        if method != "GET":
            if rest in self.refused:
                message = f"{method} {path} failed: HTTP 422"
                raise settings.SettingsError(message)
            self.writes.append((method, rest))
            if rest.split("/")[0] not in self.ignored:
                self._write(method, rest, body)
            return None
        self.reads.append(rest)
        return copy.deepcopy(self._read(rest))

    def _read(self, rest: str) -> Any:
        """Return what GitHub would answer to a read, in that endpoint's own shape.

        The shapes differ, and the script's decisions depend on them. Dependabot alerts
        answer with no body when on and 404 when off. Security updates answer with an
        object when on and 404 when off. Private vulnerability reporting always answers
        with an object, even when off. The list of rulesets has only each one's ID,
        name, and target; its rules come from reading it by ID.

        Two answers change with time, to imitate work GitHub does in the background.
        While ``first_scan_delay`` is above zero, each read of the analyses lowers it by
        one and answers 404, as before a first scan. Once CodeQL's default setup has
        been turned off, each read of it lowers ``code_scanning_delay`` by one and still
        says it's on, until the delay is used up.

        The query of a check-run or analysis request is accepted but not acted on, so
        these answers don't show that the script asked for the right thing.
        ``test_readiness_queries_use_the_exact_ref_and_filters`` checks that.

        Args:
            rest: The path below ``repos/owner/name``, with its query, or an empty
                string for the repository itself.

        Returns:
            The decoded answer, or None for a success with no body. It may be the
            stand-in's own object; ``__call__`` copies it.

        Raises:
            NotFoundError: GitHub would answer 404: a switch that's off, a missing
                CodeQL workflow, or no analysis yet.
            AssertionError: No answer is defined for this path, so a new or mistyped
                request fails the test instead of getting a made-up answer.
        """
        if not rest:
            permissions = {"admin": self.admin}
            info = {
                "fork": self.fork,
                "default_branch": self.default_branch,
                "full_name": REPO,
                "permissions": permissions,
            }
            return info | self.repository
        if rest == "commits/main":
            return {"sha": self.head}
        if rest.startswith(f"commits/{self.head}/check-runs?"):
            return {
                "total_count": 1 + len(self.other_check_runs),
                "check_runs": [
                    {
                        "name": self.check_name,
                        "status": self.check_status,
                        "conclusion": self.check_conclusion,
                        "head_sha": self.check_head,
                        "app": {"id": self.check_app, "slug": "github-actions"},
                    },
                    *self.other_check_runs,
                ],
            }
        if rest == "actions/workflows/codeql.yml":
            if not self.scan_workflow:
                raise settings.NotFoundError(rest)
            return {"state": self.scan_workflow}
        if (
            rest
            == f"actions/workflows/codeql.yml/runs?head_sha={self.head}&per_page=100"
        ):
            return {"workflow_runs": self.scan_runs}
        if rest.startswith("code-scanning/analyses?"):
            if self.first_scan_delay:
                self.first_scan_delay -= 1
                raise settings.NotFoundError(rest)
            if not self.codeql_analysis_ready:
                raise settings.NotFoundError(rest)
            return [
                {
                    "ref": "refs/heads/main",
                    "commit_sha": self.analysis_head,
                    "tool": {"name": "CodeQL"},
                    "error": self.analysis_error,
                    "category": "python",
                    "created_at": "2026-01-02T00:00:00Z",
                    "analysis_key": self.analysis_key,
                },
                *self.other_analyses,
            ]
        if rest.startswith("rulesets?"):
            return [
                {"id": number, "name": item["name"], "target": item["target"]}
                for number, item in self.rulesets.items()
            ]
        if rest.startswith("rulesets/"):
            return self.rulesets[int(rest.split("/")[1])]
        if rest == "private-vulnerability-reporting":
            return {"enabled": rest in self.switches}
        if rest in ("vulnerability-alerts", "automated-security-fixes"):
            if rest not in self.switches:
                raise settings.NotFoundError(rest)
            return (
                None
                if rest == "vulnerability-alerts"
                else {"enabled": True, "paused": False}
            )
        if rest == "actions/permissions/workflow":
            return self.workflow
        assert rest == "code-scanning/default-setup"
        if self.code_scanning["state"] != "configured" and self.code_scanning_delay:
            self.code_scanning_delay -= 1
            return {"state": "configured"}
        return self.code_scanning

    def _write(self, method: str, rest: str, body: Any) -> None:
        """Carry out a write, so that later reads show its effect.

        It also checks the order of the script's work, which is what keeps a real
        repository from being locked. Creating the ruleset named ``main`` fails the test
        unless CodeQL's default setup is really off, the scanning workflow is on, and
        that workflow has a successful analysis of the current commit. Asking for a scan
        fails the test unless the workflow is on and the scan is of main. Only creating
        ``main`` is checked this way, not updating it.

        A new ruleset gets the next number as its ID. An update replaces the whole
        ruleset, as GitHub's PUT does. Asking for a scan doesn't finish one: only
        ``first_scan_delay`` decides when an analysis appears.

        Args:
            method: ``DELETE`` turns a switch off, and any other method turns it on.
                Other paths don't look at it.
            rest: The path below ``repos/owner/name``, or an empty string for the
                repository itself. A path not listed here is taken to be CodeQL's
                default setup.
            body: The values to store.

        Raises:
            AssertionError: The write came before something it depends on.
        """
        if rest == "rulesets":
            if body["name"] == "main":
                assert self.code_scanning["state"] == "not-configured"
                assert self.scan_workflow == "active"
                assert self.code_scanning_delay == 0
                assert self.first_scan_delay == 0
                assert self.codeql_analysis_ready
                assert self.analysis_head == self.head
                assert self.analysis_error == ""
            self.rulesets[len(self.rulesets) + 1] = body | {
                "id": len(self.rulesets) + 1
            }
        elif rest.startswith("rulesets/"):
            self.rulesets[int(rest.split("/")[1])] = body
        elif rest in settings.SWITCHES.values():
            if method == "DELETE":
                self.switches.discard(rest)
            else:
                self.switches.add(rest)
        elif not rest:
            self.repository.update(body)
        elif rest == "actions/permissions/workflow":
            self.workflow.update(body)
        elif rest == "actions/workflows/codeql.yml/enable":
            self.scan_workflow = "active"
        elif rest == "actions/workflows/codeql.yml/dispatches":
            assert body == {"ref": "main"}
            assert self.scan_workflow == "active"
        else:
            self.code_scanning.update(body)


@pytest.fixture(autouse=True)
def fixed_settings(monkeypatch: pytest.MonkeyPatch) -> None:
    """Use the fixed copy of the settings in every test, unless it names another folder.

    A repository may change its own settings, and these tests expect particular values,
    so reading the real files would make an allowed change fail them. Each test gets
    this without asking, and the script's own folder is restored afterward.
    """
    monkeypatch.setattr(settings, "SETTINGS_DIR", SETTINGS_DIR)


@pytest.fixture(autouse=True)
def no_waiting(monkeypatch: pytest.MonkeyPatch) -> None:
    """Make the script's waits take no time, in every test.

    Only the pause between tries becomes zero. The number of tries stays as it is, so a
    test still shows that the script gives up when it should. The real pause is restored
    after each test.
    """
    monkeypatch.setattr(settings, "CODE_SCANNING_WAIT_SECONDS", 0)


def run(github: FakeGitHub, *extra: str) -> int:
    """Run the script's command line against the stand-in.

    It goes through ``main``, as a person's command does, so a test sees the exit code
    and the printed messages along with the writes.

    Args:
        github: The stand-in to read and change.
        extra: More arguments, such as ``--apply``; without any, it's a preview.

    Returns:
        The exit code: 0 for success, 1 when something stopped the run.
    """
    code: int = settings.main(["--repo", REPO, *extra], api=github)
    return code


def test_preview_changes_nothing(capsys: pytest.CaptureFixture[str]) -> None:
    """Looking at what would change must be safe to do on any repository.

    The preview is what a person runs first, to decide whether to go on. If it wrote
    anything, the decision would already have been made for them.
    """
    # Arrange: a new repository, where every kind of setting differs from the files.
    # With nothing to change, a preview that wrote by mistake would look harmless.
    github = FakeGitHub()

    # Act: leave out --apply, since that flag alone separates looking from changing.
    code = run(github)

    # Assert: no write of any kind was tried, which rules out a preview that applies
    # some settings while it lists them. The message matters too, because it's how a
    # person knows that nothing happened.
    assert code == 0
    assert github.writes == []
    assert "Nothing was changed" in capsys.readouterr().out


def test_apply_sets_everything_then_a_second_run_changes_nothing() -> None:
    """One run finishes the setup, and running again is harmless.

    People run the script again after each template update, or when they aren't sure the
    last run finished. If a finished repository still looked different, every run would
    rewrite its protection for no reason, and a real difference would be lost among the
    false ones.
    """
    # Arrange: a new repository, so that the first run has to create everything and
    # leaves exactly the state that the second run must recognize.
    github = FakeGitHub()

    # Act: apply once, from the starting point every new repository has.
    first = run(github, "--apply")

    # Assert: all four rulesets and all three switches are there. The names are written
    # out, so a ruleset that is skipped can't go unnoticed, and main is last because
    # it's the one that can block merging.
    assert first == 0
    assert [item["name"] for item in github.rulesets.values()] == [
        "Release Tags",
        "Archive Tags",
        "Release Tag Creation",
        "main",
    ]
    assert github.switches == set(settings.SWITCHES.values())

    # Act: apply again to the result, with the record of writes cleared so that it holds
    # only what this second run does.
    github.writes.clear()
    second = run(github, "--apply")

    # Assert: success with no writes at all. A script that sends its settings every time
    # would reach the same final state, so only the empty record tells the two apart.
    assert second == 0
    assert github.writes == []


def test_rulesets_are_applied_after_the_features_they_require() -> None:
    """Nothing requires CodeQL's results before CodeQL can give them.

    The main ruleset blocks merging until CodeQL reports. If it came first and scanning
    didn't work, no pull request could be merged, including the one that would fix the
    scanning.
    """
    # Arrange: a new repository, where CodeQL's default setup is on and the workflow is
    # off, so both have to change before the ruleset is safe.
    github = FakeGitHub()

    # Act: apply everything in one run, because the order within that run is what is
    # being tested.
    run(github, "--apply")

    # Assert: default setup goes off, then the workflow goes on, then the rulesets
    # start. That order matters because turning default setup on is what switches the
    # workflow off. The script also asked for the analysis results, and main came
    # fourth, after the three tag rulesets.
    paths = [path for _, path in github.writes]
    setup = paths.index("code-scanning/default-setup")
    enable = paths.index("actions/workflows/codeql.yml/enable")
    assert setup < enable < paths.index("rulesets")
    assert github.rulesets[4]["name"] == "main"
    assert any(path.startswith("code-scanning/analyses?") for path in github.reads)


def test_a_changed_ruleset_is_updated_in_place() -> None:
    """A ruleset someone changed is corrected, not given a second copy.

    GitHub applies every ruleset that matches a branch, so adding a corrected copy would
    leave the unwanted rule working, and the script would then find two rulesets with
    the same name and refuse to choose.
    """
    # Arrange: a finished repository where someone added a rule by hand to main.
    # Everything else already matches, so any other write would be a mistake.
    github = FakeGitHub()
    run(github, "--apply")
    main_id = next(i for i, rule in github.rulesets.items() if rule["name"] == "main")
    github.rulesets[main_id]["rules"].append({"type": "required_signatures"})
    github.writes.clear()

    # Act: apply again, as a person would to put the settings back.
    code = run(github, "--apply")

    # Assert: one update to that same ruleset's ID, and still four rulesets. This rules
    # out both creating a second one and deleting and creating it again, which would
    # leave main unprotected in between.
    assert code == 0
    assert github.writes == [("PUT", f"rulesets/{main_id}")]
    assert len(github.rulesets) == 4


def test_an_extra_bypass_actor_is_reported() -> None:
    """Someone who was allowed to skip the rules is never overlooked.

    The script ignores extra fields that GitHub adds, so it could as easily ignore an
    extra entry in the list of who may bypass. That would report a repository as
    protected while someone could merge without any check.
    """
    # Arrange: the wanted main ruleset, which lets nobody bypass it, and a live one that
    # differs only by one entry: repository role 5, which is GitHub's number for
    # administrators.
    main = wanted_rulesets()[0]
    live = main | {"bypass_actors": [{"actor_id": 5, "actor_type": "RepositoryRole"}]}

    # Act: compare them directly, so that the result can only come from the comparison
    # and not from the rest of a run.
    lines = settings.differences(main, live, "main")

    # Assert: exactly one difference, and it names the bypass list. None would mean the
    # entry was ignored, and more would mean that equal parts were reported too.
    assert len(lines) == 1
    assert "bypass_actors" in lines[0]


def test_keys_github_adds_and_list_order_are_not_differences() -> None:
    """What GitHub adds or reorders doesn't make a ruleset look changed.

    GitHub sends a ruleset back with fields nobody set, and possibly with its rules in
    another order. If that counted as a change, the script would never finish: each run
    would write again, read the same extras back, and report a failure.
    """
    # Arrange: the wanted ruleset, as GitHub might send it back. It has extra fields
    # both at the top and inside a rule, because ignoring them in one place wouldn't
    # show that the other works, and its rules are in the opposite order.
    main = wanted_rulesets()[0]
    live: dict[str, Any] = copy.deepcopy(main)
    live.update(id=7, created_at="2026-01-01")
    live["rules"].reverse()
    live["rules"][0]["parameters"]["added_by_github_later"] = True

    # Act and assert: no differences. A plain equality check would report every one of
    # these changes.
    assert settings.differences(main, live, "main") == []


# One case for each kind of item with its own way of being recognized: a required check
# by its context, a scanning tool by its name, and a bypass actor by its type and ID
# together. Rules, recognized by their type, are covered by the test above.
@pytest.mark.parametrize(
    "item",
    [
        {"context": "all checks", "integration_id": 1},
        {"tool": "CodeQL", "alerts_threshold": "errors"},
        {"actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "always"},
    ],
)
def test_a_key_github_adds_to_a_list_item_is_not_a_difference(
    item: dict[str, Any],
) -> None:
    """A new field on a known list item doesn't make it a different item.

    Items are matched by the fields that identify them. If a kind were missing from that
    list, it would be matched by its whole value instead, so one field added by GitHub
    would make it look both missing and unwanted.
    """
    # Arrange: the same item with one more field, which is what a later version of
    # GitHub's API could send.
    live = item | {"added_by_github_later": True}

    # Act and assert: no differences, inside a list because that's where the matching
    # happens. Matching by the whole value would report two.
    assert settings.differences([item], [live], "items") == []


def test_a_changed_field_of_a_list_item_is_named() -> None:
    """A changed list item is reported by the field that changed.

    The person running the preview has to decide whether the change is right. A message
    saying that one actor is missing and another is extra would hide that it's the same
    actor with different rights.
    """
    # Arrange: one bypass actor whose mode went from always to pull requests only. The
    # type and ID are the same, so it has to be recognized as the same actor.
    actor = {"actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "always"}
    live = actor | {"bypass_mode": "pull_request"}

    # Act: compare lists rather than single items, since the item's name in the message
    # comes from the list comparison.
    lines = settings.differences([actor], [live], "bypass_actors")

    # Assert: one line, with both the actor and the field in it. Treating them as two
    # different actors would give two lines and name no field.
    assert len(lines) == 1
    assert "[RepositoryRole 5].bypass_mode" in lines[0]


def test_a_feature_the_file_turns_off_is_turned_off(tmp_path: Path) -> None:
    """Setting a feature to false turns it off on GitHub.

    Turning things on is the usual direction, so it's easy to write a script that treats
    false as nothing to do. Someone who turned a feature off in the file would then be
    told that all was well while it kept running.
    """
    # Arrange: a finished repository, then files that differ in one switch. Security
    # updates can be off while everything else stays on, so nothing else has a reason to
    # change.
    github = FakeGitHub()
    run(github, "--apply")
    github.writes.clear()
    for name in ("repository.json", "rulesets.json"):
        text = (SETTINGS_DIR / name).read_text(encoding="utf-8")
        changed = text.replace(
            '"automated_security_fixes": true', '"automated_security_fixes": false'
        )
        (tmp_path / name).write_text(changed, encoding="utf-8")

    # Act: apply from a separate folder with --settings-dir, so the fixed copy that the
    # other tests use isn't changed.
    code = run(github, "--apply", "--settings-dir", str(tmp_path))

    # Assert: exactly one write, and the feature is really off. This rules out both
    # ignoring false and turning off more than was asked.
    assert code == 0
    assert github.writes == [("DELETE", "automated-security-fixes")]
    assert "automated-security-fixes" not in github.switches


def test_a_settings_file_with_conflict_markers_is_named(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """A half-merged settings file stops the run and says which file it is.

    A template update can leave conflict markers in either file. The person needs to
    know which one to open; a bare JSON error gives only a position in a file it doesn't
    name.
    """
    # Arrange: a good repository.json and a rulesets.json that starts with a conflict
    # marker. The good one is read first, so naming whichever file comes first would be
    # wrong here.
    text = (SETTINGS_DIR / "repository.json").read_text(encoding="utf-8")
    (tmp_path / "repository.json").write_text(text, encoding="utf-8")
    (tmp_path / "rulesets.json").write_text("<<<<<<< before\n[]", encoding="utf-8")

    # Act: preview, because the files are read before anything else in either mode, and
    # a preview is where a person would first meet this.
    code = run(FakeGitHub(), "--settings-dir", str(tmp_path))

    # Assert: the run failed and named the broken file. This doesn't check the rest of
    # the message.
    assert code == 1
    assert "rulesets.json" in capsys.readouterr().err


# Each case takes a repository that is ready and makes one thing wrong, so only that
# check can be what stops it. The check on main must be the right one (its name and its
# app), for the right commit, finished, and passed; skipped is there because it is
# finished without having tested anything.
@pytest.mark.parametrize(
    ("attribute", "value", "message"),
    [
        ("fork", True, "is a fork"),
        ("admin", False, "no admin rights"),
        ("check_conclusion", "failure", "no passing 'all checks' run"),
        ("check_conclusion", "skipped", "no passing"),
        ("check_app", 999, "no passing"),
        ("check_status", "in_progress", "no passing"),
        ("check_head", "b" * 40, "no passing"),
        ("check_name", "other check", "no passing"),
        ("default_branch", "develop", "default branch to be main"),
    ],
)
def test_apply_refuses_a_repository_that_is_not_ready(
    attribute: str, value: object, message: str, capsys: pytest.CaptureFixture[str]
) -> None:
    """Protection is never applied where it would lock people out.

    Once main requires a passing check, a repository without one can't merge anything. A
    fork, another default branch, or a missing right would also fail, but only after
    some settings had been changed.
    """
    # Arrange: a repository that would be accepted, apart from the one attribute that
    # this case changes.
    github = FakeGitHub()
    setattr(github, attribute, value)

    # Act: use --apply, because these conditions only have to hold before writing; a
    # preview may look at a repository that isn't ready yet.
    code = run(github, "--apply")

    # Assert: refused before the first write, with this case's own reason. Without
    # checking the reason, a run stopped by something else would pass as well.
    assert code == 1
    assert github.writes == []
    error = capsys.readouterr().err
    assert message in error
    assert "Nothing was changed" in error


def test_a_failure_partway_says_settings_may_be_applied(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """After a partial failure, the message doesn't claim nothing happened.

    GitHub can't undo a group of settings together, so a run can stop halfway. Being
    told that nothing was changed would leave a person believing that the old settings
    were still in place.
    """
    # Arrange: GitHub refuses new rulesets. They are written last, so the repository's
    # own settings have already gone through by then.
    github = FakeGitHub()
    github.refused = {"rulesets"}

    # Act: apply, and let it reach the refusal in the normal order.
    code = run(github, "--apply")

    # Assert: there were writes before the failure, which shows the run really stopped
    # partway, and the message warns about them. The refusals in the test above cover
    # the opposite message.
    assert code == 1
    assert github.writes != []
    assert "may already be applied" in capsys.readouterr().err


def test_apply_waits_for_code_scanning_to_finish() -> None:
    """A change GitHub makes in the background gets time to finish.

    GitHub accepts the request to turn CodeQL's default setup off before it's really
    off. Reading it once, straight away, could report a failure although nothing is
    wrong.
    """
    # Arrange: default setup still reads as on twice after it was turned off, so a
    # script that looks once, or tries again only once, gives up too early.
    github = FakeGitHub()
    github.code_scanning_delay = 2

    # Act: apply once, since a person shouldn't have to run it again for this.
    code = run(github, "--apply")

    # Assert: the run succeeded, and both of the late answers were used up, so it kept
    # reading until the change was real instead of trusting the request.
    assert code == 0
    assert github.code_scanning_delay == 0


def test_apply_waits_for_the_first_scan(capsys: pytest.CaptureFixture[str]) -> None:
    """One run is enough even when CodeQL hasn't scanned main yet.

    A new repository has no results when the script first runs, and GitHub answers 404
    until it does. Stopping there would make every first setup fail, and going on would
    require results that might never come.
    """
    # Arrange: four 404 answers before the first analysis appears, so the script has to
    # come back several times and not just once.
    github = FakeGitHub()
    github.first_scan_delay = 4

    # Act: apply once, because finishing in the same run is the point.
    code = run(github, "--apply")

    # Assert: all the 404 answers were used up before the four rulesets were in place,
    # and the person was told why it was taking so long. The stand-in itself fails the
    # test if main is created any earlier.
    assert code == 0
    assert github.first_scan_delay == 0
    assert "Waiting for CodeQL" in capsys.readouterr().out
    assert len(github.rulesets) == 4


# The three situations that decide it: main's scan is under way, so wait for it; main's
# scan is over but left no analysis, so start another; and a scan is under way, but for
# another branch at the same commit, which will never give a result for main.
@pytest.mark.parametrize(
    ("branch", "status", "starts"),
    [
        ("main", "in_progress", False),
        ("main", "completed", True),
        ("other", "in_progress", True),
    ],
)
def test_a_scan_is_started_only_when_none_is_running(
    branch: str, status: str, starts: bool
) -> None:
    """The script starts a missing scan, but not a second one.

    If the workflow was off when main was last pushed, no scan is coming, and waiting
    for one would only run out of time. If one is already running, another would waste
    minutes and add a second result.
    """
    # Arrange: no analysis for the first two reads, so the script has to decide whether
    # to start a scan, and one run of the workflow in this case's state.
    github = FakeGitHub()
    github.first_scan_delay = 2
    github.scan_runs = [{"head_branch": branch, "status": status}]

    # Act: apply, since only a run that is about to require CodeQL looks at its scans.
    code = run(github, "--apply")

    # Assert: the run succeeded either way, and a scan was requested only where none was
    # coming. Success alone wouldn't show this, because the stand-in's analysis appears
    # whether or not a scan was started.
    assert code == 0
    started = ("POST", "actions/workflows/codeql.yml/dispatches") in github.writes
    assert started is starts


def test_a_switched_off_scan_workflow_is_switched_on() -> None:
    """A CodeQL workflow that was switched off is found and switched on.

    Turning CodeQL's default setup on switches this workflow off, and turning it off
    again doesn't switch it back. Every setting then looks right, but no scan runs, so
    every pull request waits for a result that never comes.
    """
    # Arrange: a finished repository where only the workflow's state is wrong, so
    # nothing else could lead the script to it.
    github = FakeGitHub()
    run(github, "--apply")
    github.scan_workflow = "disabled_manually"
    github.writes.clear()

    # Act: apply again, which is how a person would repair it.
    code = run(github, "--apply")

    # Assert: exactly one write, the one that switches the workflow on. No writes would
    # mean that the state isn't compared at all.
    assert code == 0
    assert github.writes == [("PUT", "actions/workflows/codeql.yml/enable")]


def test_a_missing_scan_workflow_stops_before_any_change(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Without a CodeQL workflow on main, nothing is applied.

    Main would require results that nothing can produce, and the pull request that adds
    the workflow couldn't be merged either.
    """
    # Arrange: a repository that is ready except that the workflow file hasn't been
    # merged, which is how it looks before the first pull request.
    github = FakeGitHub()
    github.scan_workflow = ""

    # Act: preview and then apply. The preview has to keep working here, because it's
    # how a person finds out what is missing.
    preview = run(github)
    listed = capsys.readouterr().out
    code = run(github, "--apply")

    # Assert: the preview listed the missing workflow and succeeded, and applying was
    # refused for that reason with nothing written.
    assert preview == 0
    assert "missing from main" in listed
    assert code == 1
    assert github.writes == []
    assert "isn't on main" in capsys.readouterr().err


def test_a_setting_that_does_not_take_fails_the_run(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """A setting GitHub accepts but doesn't make is reported as a failure.

    GitHub can answer a request with success and still not change anything. Trusting
    that answer would report a repository as protected when it isn't.
    """
    # Arrange: GitHub accepts the change to CodeQL's default setup and does nothing, for
    # as long as the script asks. Two tries are enough to show that it gives up, and
    # there's no pause between them.
    github = FakeGitHub()
    github.ignored = {"code-scanning"}
    monkeypatch.setattr(settings, "CODE_SCANNING_ATTEMPTS", 2)

    # Act: apply, since the check being tested is the reading back after a write.
    code = run(github, "--apply")

    # Assert: the run failed, said why, and wrote no ruleset. A script that trusts the
    # answer would have gone on to the rulesets.
    assert code == 1
    output = capsys.readouterr()
    assert "did not take" in output.err
    assert "rulesets were left unchanged" in output.out
    assert not github.rulesets


def test_a_failed_call_stops_the_run(capsys: pytest.CaptureFixture[str]) -> None:
    """An error from GitHub is shown as a message, not as a Python traceback.

    Being signed out or lacking a permission is ordinary, and GitHub's own words say
    what to do about it. A traceback would bury them.
    """

    # Arrange: every call is refused with 403, so the very first request fails. 403
    # rather than 404, because 404 can have the normal meaning that a feature is off.
    def failing(method: str, path: str, body: Any = None) -> Any:
        """Refuse any call, as GitHub does without the needed permission.

        Raises:
            SettingsError: Always, with the same wording as ``gh_api``.
        """
        message = f"{method} {path} failed: HTTP 403"
        raise settings.SettingsError(message)

    # Act: preview, which shows that even a run that only reads handles the error.
    code = settings.main(["--repo", REPO], api=failing)

    # Assert: the exit code says it failed, and GitHub's status reached the person. An
    # error that got past main would have ended the test here.
    assert code == 1
    assert "HTTP 403" in capsys.readouterr().err


def test_the_required_check_is_the_one_the_workflow_reports() -> None:
    """The check that main requires is one that CI really reports.

    GitHub keeps waiting for a required check whose name never appears. Renaming the job
    in the workflow, or the check in the ruleset, without the other would block every
    merge, and nothing else would point to the cause. And if no active ruleset required
    the check on main, a pull request could be merged while CI was failing.
    """
    # Arrange: this repository's own files, not the fixed copy, because those are the
    # ones that have to agree with each other.
    workflow = SCRIPT.parents[2] / ".github" / "workflows" / "ci.yml"
    text = (REPOSITORY_SETTINGS_DIR / "rulesets.json").read_text(encoding="utf-8")

    # The ways a ruleset can name main directly: every branch, the default branch, which
    # the script requires to be main, or main itself. A pattern that only happens to
    # match main, such as refs/heads/m*, isn't recognized.
    main_refs = {"~ALL", "~DEFAULT_BRANCH", "refs/heads/main"}

    # Act: collect the required names from every active ruleset that covers main, since
    # a second one requiring another name would block merging just the same. One that's
    # switched off, or that's only for other branches, neither protects main nor blocks
    # it, so it doesn't count.
    contexts = {
        check["context"]
        for ruleset in json.loads(text)
        if ruleset["target"] == "branch" and ruleset["enforcement"] == "active"
        for refs in [ruleset["conditions"]["ref_name"]]
        if main_refs.intersection(refs["include"])
        and not main_refs.intersection(refs["exclude"])
        for rule in ruleset["rules"]
        if rule["type"] == "required_status_checks"
        for check in rule["parameters"]["required_status_checks"]
    }

    # Assert: the script's name for the check appears as a name in the workflow, and
    # it's the only one that main requires. This doesn't show that the job runs, only
    # that the names agree.
    assert f"name: {settings.REQUIRED_CHECK}" in workflow.read_text(encoding="utf-8")
    assert contexts == {settings.REQUIRED_CHECK}


def test_this_repositorys_own_settings_are_accepted() -> None:
    """A mistake in this repository's settings is found by CI, before it's used.

    The other tests use a fixed copy, so that a repository can change its settings
    (repo-template's pull request 9, finding M2). Without this one, a mistake in the
    real files would pass CI and appear only when someone tried to apply them.
    """
    # Act and assert: the real files, read by the same function that a run uses, raise
    # no error, and neither is empty. Nothing is expected of the values, because
    # choosing those is up to the repository.
    repository, rulesets = settings._load_settings(REPOSITORY_SETTINGS_DIR)
    assert repository
    assert rulesets


def fake_gh(
    monkeypatch: pytest.MonkeyPatch, returncode: int, stdout: str, stderr: str
) -> list[dict[str, Any]]:
    """Replace the GitHub CLI with a fixed answer, and record how it's called.

    This is one level below ``FakeGitHub``: it lets a test run the real ``gh_api``
    without a network, a sign-in, or an installed ``gh``. The replacements last until
    the test ends, when ``monkeypatch`` undoes them.

    Args:
        monkeypatch: The calling test's own fixture.
        returncode: The exit code; anything but 0 is a failure.
        stdout: What the CLI prints as its answer.
        stderr: What the CLI prints as its error message.

    Returns:
        A list that gets one entry for each call, in order, with its ``command`` and the
        ``input`` text, which is None when nothing is sent.
    """
    calls: list[dict[str, Any]] = []

    def fake_run(command: list[str], **options: Any) -> Any:
        """Stand in for ``subprocess.run``: record the call and start nothing.

        Only ``input`` is looked at. The other options, such as the timeout, are
        accepted without being recorded, so no test here covers them.

        Args:
            command: The program and its arguments.
            options: The keyword arguments; ``input`` must be one of them.

        Returns:
            A finished process with the exit code and output given to ``fake_gh``,
            whatever the command was. A failure isn't raised, just as with
            ``check=False``.
        """
        calls.append({"command": command, "input": options["input"]})
        return subprocess.CompletedProcess(command, returncode, stdout, stderr)

    monkeypatch.setattr(settings.shutil, "which", lambda _: "gh")
    monkeypatch.setattr(settings.subprocess, "run", fake_run)
    return calls


def test_gh_api_sends_json_and_decodes_the_answer(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """What the script asks for is what the GitHub CLI is told to do.

    Every other test replaces this function, so a wrong method or a body that never
    arrives would pass all of them and fail only against the real GitHub.
    """
    # Arrange: a CLI that answers with an object, so that decoding it can be told apart
    # from handing back the text.
    calls = fake_gh(monkeypatch, 0, '{"id": 7}', "")

    # Act: create a ruleset, a call that uses everything at once: a method that isn't
    # the default, a path, and a body.
    answer = settings.gh_api("POST", "repos/owner/name/rulesets", {"name": "main"})

    # Assert: each part arrived where the CLI expects it. The host is named so that a
    # person signed in to a company's GitHub can't change the wrong one, and the API
    # version is written out so that changing it has to be a decision.
    assert answer == {"id": 7}
    command = calls[0]["command"]
    assert command[1:5] == ["api", "--method", "POST", "repos/owner/name/rulesets"]
    assert json.loads(calls[0]["input"]) == {"name": "main"}
    assert "--hostname" in command
    assert command[command.index("--hostname") + 1] == "github.com"
    assert "X-GitHub-Api-Version: 2026-03-10" in command


def test_gh_api_returns_none_for_an_empty_answer(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A success without a body is a success, not broken JSON.

    GitHub answers this way when Dependabot alerts are on. Decoding the empty text would
    raise an error, and the script could never read that setting.
    """
    # Arrange: exit code 0 and no output, which is how the CLI shows an answer without a
    # body.
    fake_gh(monkeypatch, 0, "", "")

    # Act and assert: None, read from the alerts endpoint because that's where the
    # script depends on it. An error, or an empty string, would be wrong.
    assert settings.gh_api("GET", "repos/owner/name/vulnerability-alerts") is None


# 404 is the one status with a meaning of its own. 403 is its counterpart because a
# missing permission is an ordinary failure that must not be mistaken for a feature that
# is off.
@pytest.mark.parametrize(
    ("status", "is_not_found"), [("HTTP 404", True), ("HTTP 403", False)]
)
def test_gh_api_tells_not_found_from_other_failures(
    monkeypatch: pytest.MonkeyPatch, status: str, is_not_found: bool
) -> None:
    """Only a 404 can mean that a feature is off.

    If every failure counted as off, a missing permission would look like a setting to
    turn on. If none did, a feature that is off would stop the run.
    """
    # Arrange: a CLI that fails and gives the status in its error text, which is the
    # only place gh reports it.
    fake_gh(monkeypatch, 1, "", f"gh: no ({status})")

    # Act: make a call that both cases share, so that the status is all that differs.
    # Catching the general error lets both kinds through to the check below.
    with pytest.raises(settings.SettingsError) as caught:
        settings.gh_api("GET", "repos/owner/name")

    # Assert: the special error for 404 and only for 404, with GitHub's own status still
    # in the message for the person to read.
    assert isinstance(caught.value, settings.NotFoundError) is is_not_found
    assert status in str(caught.value)


# Five ways for a result to be missing or useless: there is none; there is none within
# the time the script waits, since 1000 is far more than its 30 tries; it is for an
# older commit; it came from default setup, which doesn't scan pull requests from forks;
# or the analysis itself failed.
@pytest.mark.parametrize(
    ("attribute", "value", "reason"),
    [
        ("codeql_analysis_ready", False, "No successful CodeQL analysis"),
        ("first_scan_delay", 1000, "No successful CodeQL analysis"),
        ("analysis_head", "b" * 40, "No successful CodeQL analysis"),
        (
            "analysis_key",
            "dynamic/github-code-scanning/codeql:analyze",
            "No successful CodeQL analysis",
        ),
        ("analysis_error", "extraction failed", "analysis of current main failed"),
    ],
)
def test_no_main_analysis_leaves_rulesets_unwritten(
    attribute: str, value: object, reason: str, capsys: pytest.CaptureFixture[str]
) -> None:
    """Nothing requires CodeQL until it has succeeded on the current main.

    Accepting any old result would turn the requirement on while scanning is broken, and
    then block the pull request that would repair it.
    """
    # Arrange: a repository that passes every other check, with this case's one problem
    # in its analysis.
    github = FakeGitHub()
    setattr(github, attribute, value)

    # Act: apply, because an analysis is only needed when rulesets are about to be
    # written.
    code = run(github, "--apply")

    # Assert: the settings before this point went through, which shows the run got far
    # enough to look at the analysis, but no ruleset was written, and the message gives
    # this case's reason.
    assert code == 1
    assert github.code_scanning["state"] == "not-configured"
    assert github.rulesets == {}
    assert reason in capsys.readouterr().err


# The same second run, passing and failing. Together they rule out refusing whenever
# there are two runs, and looking at only one of them.
@pytest.mark.parametrize(("conclusion", "code"), [("success", 0), ("failure", 1)])
def test_every_run_of_the_check_on_main_must_pass(
    conclusion: str, code: int, capsys: pytest.CaptureFixture[str]
) -> None:
    """A second CI run on the same commit counts, and doesn't confuse the script.

    Starting CI by hand gives a commit two results for one check. Expecting exactly one
    would refuse a healthy repository, and reading only the first would miss a failure.
    """
    # Arrange: a second finished run on the same commit, next to the passing one that
    # the stand-in always has. Its ID is a number that appears nowhere else, so it can
    # be recognized in the message.
    github = FakeGitHub()
    github.other_check_runs = [
        {
            "id": 123456,
            "name": "all checks",
            "status": "completed",
            "conclusion": conclusion,
            "head_sha": github.head,
            "app": {"id": 15368, "slug": "github-actions"},
        }
    ]

    # Act: apply, since only applying needs main to have passed.
    result = run(github, "--apply")

    # Assert: two passing runs are accepted, and one failure stops everything before the
    # first write. The message gives the failing run's ID, so that a person knows which
    # one to open.
    assert result == code
    assert bool(github.writes) is (code == 0)
    if conclusion == "failure":
        assert "check run 123456: completed/failure" in capsys.readouterr().err


def test_unmanaged_ruleset_requires_explicit_acknowledgement(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A ruleset the files don't mention needs a person's decision.

    GitHub adds the rulesets together, so an old one can block merging in ways that the
    files don't show. The script must neither remove something it doesn't own nor
    pretend it isn't there.
    """
    # Arrange: an active ruleset with a name that isn't in the files, and a rule that
    # the files don't use, so any change to it would be visible.
    github = FakeGitHub()
    legacy = {
        "name": "Legacy",
        "target": "branch",
        "enforcement": "active",
        "rules": [{"type": "required_signatures"}],
    }
    github.rulesets[1] = copy.deepcopy(legacy)

    # Act: preview, which has to show it, and then apply without the flag, as someone
    # who missed that line would do.
    assert run(github) == 0
    assert "Legacy" in capsys.readouterr().out
    code = run(github, "--apply")

    # Assert: nothing was written, the old ruleset is as it was, and the output says why
    # the run stopped.
    assert code == 1
    assert github.writes == []
    assert github.rulesets[1] == legacy
    assert "Unmanaged" in capsys.readouterr().out

    # Act and assert: with the flag, the same run succeeds, which shows that the ruleset
    # itself was the only obstacle. The old ruleset is still equal to what it was, so
    # agreeing to keep it doesn't let the script change it.
    assert run(github, "--apply", "--allow-unmanaged-rulesets") == 0
    assert github.rulesets[1] == legacy


def test_duplicate_live_rulesets_refuse_ambiguous_update() -> None:
    """With two rulesets of the same name, the script refuses to guess.

    The script finds rulesets by name and target, and can't count on those being unique.
    Collecting them by name would quietly keep the last one, so the script could correct
    one and leave the other, with different rules, still working.
    """
    # Arrange: two rulesets that both match the wanted main by name and target, the two
    # things the script matches by.
    github = FakeGitHub()
    github.rulesets[1] = {"name": "main", "target": "branch"}
    github.rulesets[2] = {"name": "main", "target": "branch"}

    # Act: apply, because writing to the wrong one is the danger.
    code = run(github, "--apply")

    # Assert: refused with nothing written. Keeping either one would have led to writes,
    # so this rules out both guesses.
    assert code == 1
    assert github.writes == []


def test_duplicate_list_items_do_not_compare_equal() -> None:
    """A list entry that appears twice can't hide its other version.

    Matching items by name keeps one of each. A check required from an unknown app would
    disappear behind the right one, and the ruleset would look correct.
    """
    # Arrange: the wanted check, and before it one with the same name from another app.
    # The right one is last because that's the one a dictionary keeps, so only looking
    # for repeats can find the other.
    wanted = [{"context": "all checks", "integration_id": 15368}]
    actual = [{"context": "all checks", "integration_id": 1}, *wanted]

    # Act: compare the lists directly, where such a loss would happen.
    lines = settings.differences(wanted, actual, "checks")

    # Assert: the repeat was reported. Without the check for repeats, there would be no
    # differences at all.
    assert any("duplicate" in line for line in lines)


def test_missing_null_is_not_equal() -> None:
    """A field that is missing isn't the same as one that is empty.

    Looking a field up in the usual forgiving way gives None for both. The script would
    then accept an answer that leaves a setting out as proof that it's right.
    """
    # Arrange and act: null is the one wanted value for which the two would look alike,
    # so any other value would miss the mistake.
    lines = settings.differences({"field": None}, {}, "settings")

    # Assert: the exact line, which says that the field is missing. An empty list would
    # mean the two were treated as equal.
    assert lines == ["settings.field: missing"]


def test_private_reporting_404_is_an_error(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A 404 from private reporting stops the run instead of meaning off.

    For the other two switches, 404 is how GitHub says off. This one always answers with
    a value, so a 404 means that something is wrong, and treating it as off would lead
    the script to write on top of an unknown state.
    """
    # Arrange: a repository where every other call works, so that this one answer is all
    # that can stop the run.
    github = FakeGitHub()

    def api(method: str, path: str, body: Any) -> Any:
        """Answer 404 for private reporting, and pass every other call on.

        Raises:
            NotFoundError: For a read of private vulnerability reporting. Writing it
                still goes to the stand-in, so a script that carried on would leave a
                record.
        """
        if method == "GET" and path.endswith("/private-vulnerability-reporting"):
            message = "HTTP 404"
            raise settings.NotFoundError(message)
        return github(method, path, body)

    # Act: apply, to show that the problem is met while planning, before the first
    # write.
    code = settings.main(["--repo", REPO, "--apply"], api=api)

    # Assert: the run failed, wrote nothing, and showed the status.
    assert code == 1
    assert github.writes == []
    assert "HTTP 404" in capsys.readouterr().err


def test_disable_updates_before_alerts(tmp_path: Path) -> None:
    """Features are turned off in the order GitHub needs.

    Security updates depend on alerts. Turning alerts off first would leave updates
    without what they need, and the run could stop halfway.
    """
    # Arrange: a finished repository with all three switches on, and files that turn all
    # three off, so that the order has to be chosen.
    github = FakeGitHub()
    assert run(github, "--apply") == 0
    github.writes.clear()
    configuration = json.loads((SETTINGS_DIR / "repository.json").read_text())
    for key in (
        "vulnerability_alerts",
        "automated_security_fixes",
        "private_vulnerability_reporting",
    ):
        configuration[key] = False
    (tmp_path / "repository.json").write_text(
        json.dumps(configuration), encoding="utf-8"
    )
    (tmp_path / "rulesets.json").write_bytes(
        (SETTINGS_DIR / "rulesets.json").read_bytes()
    )

    # Act: apply from a separate folder, all in one run, because the order only matters
    # within a run.
    code = run(github, "--apply", "--settings-dir", str(tmp_path))

    # Assert: the exact list, with updates before alerts and nothing else written. The
    # place of private reporting isn't important, since it depends on neither. In the
    # end all three are off.
    assert code == 0
    assert github.writes == [
        ("DELETE", "private-vulnerability-reporting"),
        ("DELETE", "automated-security-fixes"),
        ("DELETE", "vulnerability-alerts"),
    ]
    assert github.switches == set()


# Three mistakes that are valid JSON, so only the script's own checks can catch them:
# updates on without the alerts they need; the text "false", which Python counts as true
# and so would turn the feature on; and default setup on, which would switch off the
# workflow that main depends on.
@pytest.mark.parametrize(
    "changes",
    [
        {"vulnerability_alerts": False, "automated_security_fixes": True},
        {"vulnerability_alerts": "false"},
        {"code_scanning_default_setup": {"state": "configured"}},
    ],
)
def test_invalid_switch_settings_refuse_every_write(
    tmp_path: Path, changes: dict[str, Any]
) -> None:
    """A mistake in the settings is found before anything is changed.

    Finding it halfway would leave the repository with some of the new settings and some
    of the old ones.
    """
    # Arrange: files that are right apart from this case's one mistake, and a new
    # repository, where there is plenty that could be written.
    github = FakeGitHub()
    configuration = json.loads((SETTINGS_DIR / "repository.json").read_text())
    configuration.update(changes)
    (tmp_path / "repository.json").write_text(
        json.dumps(configuration), encoding="utf-8"
    )
    (tmp_path / "rulesets.json").write_bytes(
        (SETTINGS_DIR / "rulesets.json").read_bytes()
    )

    # Act: use --apply, since a preview never writes and so would prove nothing.
    code = run(github, "--apply", "--settings-dir", str(tmp_path))

    # Assert: refused with nothing written. This doesn't check which message is shown.
    assert code == 1
    assert github.writes == []


# Each case leaves the tool out one level deeper: no parameters at all, no list, an
# empty list, an entry that isn't an object, an object without a name, and a name that
# is only a space.
@pytest.mark.parametrize(
    "parameters",
    [
        None,
        {},
        {"code_scanning_tools": []},
        {"code_scanning_tools": [None]},
        {"code_scanning_tools": [{"alerts_threshold": "errors"}]},
        {"code_scanning_tools": [{"tool": " "}]},
    ],
)
def test_an_incomplete_scan_rule_refuses_every_write(
    tmp_path: Path,
    parameters: dict[str, Any] | None,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A scan rule that names no tool stops the run at the start.

    The review of repo-template's pull request 9 (finding S1) found that such a rule got
    past the check of the files. Half of these cases then failed after other settings
    had been changed, and the other half were applied as if nothing were wrong.
    """
    # Arrange: files that are right except for this rule, in main's ruleset, which is
    # active, so the rule would really be used.
    github = FakeGitHub()
    rulesets = wanted_rulesets()
    rule = next(r for r in rulesets[0]["rules"] if r["type"] == "code_scanning")
    rule["parameters"] = parameters
    (tmp_path / "rulesets.json").write_text(json.dumps(rulesets), encoding="utf-8")
    (tmp_path / "repository.json").write_bytes(
        (SETTINGS_DIR / "repository.json").read_bytes()
    )

    # Act: use --apply on a new repository, where a late refusal would leave writes
    # behind.
    code = run(github, "--apply", "--settings-dir", str(tmp_path))

    # Assert: nothing was written, and the message names the ruleset, so a person knows
    # where to look. It also shows that this check stopped the run, and not a later
    # error.
    assert code == 1
    assert github.writes == []
    assert "invalid scan tools in ('main', 'branch')" in capsys.readouterr().err


# A repeat at each level of the files where it could weaken protection: inside a
# ruleset, inside a nested group, and at the top. The first value is always the safe one
# and the second the unsafe one, which is the order that does harm.
@pytest.mark.parametrize(
    ("name", "first", "second"),
    [
        ("rulesets.json", '"enforcement": "active"', '"enforcement": "disabled"'),
        ("repository.json", '"status": "enabled"', '"status": "disabled"'),
        (
            "repository.json",
            '"private_vulnerability_reporting": true',
            '"private_vulnerability_reporting": false',
        ),
    ],
)
def test_a_setting_given_twice_refuses_every_write(
    tmp_path: Path,
    name: str,
    first: str,
    second: str,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A setting that appears twice is refused, not quietly settled.

    Python's JSON reader keeps the last of two values without a word. The review of
    repo-template's pull request 9 (finding S2) pointed out that a badly resolved merge
    could therefore turn protection off, while the file still seemed to say that it's
    on.
    """
    # Arrange: copies of the good files, with one setting given again right after
    # itself, as a merge that kept both sides would leave it. The first assert makes
    # sure the text was found, so the test can't pass on an unchanged file.
    github = FakeGitHub()
    for path in SETTINGS_DIR.iterdir():
        (tmp_path / path.name).write_bytes(path.read_bytes())
    text = (tmp_path / name).read_text(encoding="utf-8")
    assert first in text
    changed = text.replace(first, f"{first}, {second}", 1)
    (tmp_path / name).write_text(changed, encoding="utf-8")

    # Act: use --apply, because applying the second value is the harm.
    code = run(github, "--apply", "--settings-dir", str(tmp_path))

    # Assert: nothing was written, and the message gives the file and the setting. The
    # setting's name is taken from between the first two quotation marks, whose
    # character number is 34.
    assert code == 1
    assert github.writes == []
    error = capsys.readouterr().err
    assert name in error
    assert f"duplicate JSON key '{first.split(chr(34))[1]}'" in error


# The two ways someone else can change the picture: editing the ruleset that is about to
# be corrected, or adding one that nobody has been shown.
@pytest.mark.parametrize("change", ["edited", "added"])
def test_a_ruleset_changed_during_the_scan_is_not_overwritten(
    change: str, capsys: pytest.CaptureFixture[str]
) -> None:
    """Someone else's change during the wait is not overwritten.

    Waiting for CodeQL can take minutes. The review of repo-template's pull request 9
    (finding M1) found that the script then wrote what it had planned before the wait,
    which would erase an edit made meanwhile without anyone knowing.
    """
    # Arrange: a finished repository whose main ruleset needs one correction, so there
    # is something to write, and no analysis yet, so the script has to wait first. The
    # ruleset is copied before it's changed because the stand-in still holds the
    # script's own object.
    github = FakeGitHub()
    assert run(github, "--apply") == 0
    main_id = next(i for i, rule in github.rulesets.items() if rule["name"] == "main")
    github.rulesets[main_id] = copy.deepcopy(github.rulesets[main_id])
    github.rulesets[main_id]["enforcement"] = "evaluate"
    github.first_scan_delay = 2
    github.writes.clear()

    def api(method: str, path: str, body: Any = None) -> Any:
        """Make the other person's change while the script waits for the scan.

        The first read of the analyses lowers the delay from 2 to 1, and the second read
        is the first one after the wait has begun, so that is when the change is made.
        Every call, that one included, is then answered by the stand-in.
        """
        if "/code-scanning/analyses?" in path and github.first_scan_delay == 1:
            if change == "edited":
                github.rulesets[main_id]["rules"].append(
                    {"type": "required_signatures"}
                )
            else:
                github.rulesets[99] = {"name": "Theirs", "target": "branch"}
        return github(method, path, body)

    # Act: apply through the function above, which makes the other person's change
    # during the wait. Any earlier, and the check before the wait would find it instead.
    code = settings.main(["--repo", REPO, "--apply"], api=api)

    # Assert: the run stopped for this reason and wrote no ruleset. In the edited case,
    # the other person's rule is still there, which an overwrite would have removed.
    assert code == 1
    assert not any(path.startswith("rulesets") for _, path in github.writes)
    if change == "edited":
        assert {"type": "required_signatures"} in github.rulesets[main_id]["rules"]
    assert "Rulesets changed during apply" in capsys.readouterr().err


def test_gh_api_invalid_json_stops_cleanly(monkeypatch: pytest.MonkeyPatch) -> None:
    """An answer that isn't JSON is a failure, even if the CLI reports success.

    A proxy or a sign-in page can answer in GitHub's place. Without this, the person
    would get a decoding error that doesn't say which request went wrong.
    """
    # Arrange: exit code 0 with a piece of HTML, so only reading the answer can show
    # that something is wrong.
    fake_gh(monkeypatch, 0, "<html>", "")

    # Act and assert: the script's own kind of error, which main turns into a message. A
    # plain decoding error is a different kind, so it would fail here.
    with pytest.raises(settings.SettingsError, match="did not return valid JSON"):
        settings.gh_api("GET", "repos/owner/name")


def test_readiness_queries_use_the_exact_ref_and_filters() -> None:
    """The checks before applying ask GitHub the right questions.

    The stand-in gives the same answer whatever the query says, so a wrong branch or a
    missing filter would pass every other test. On the real GitHub, it could accept a
    result from another branch.
    """
    # Arrange and act: a full run on a new repository, because it has to ask both
    # questions: whether main's check passed, and whether main was scanned.
    github = FakeGitHub()
    assert run(github, "--apply") == 0

    # Assert: the whole requests, written out by hand and not built from the script's
    # constants, so that a mistake in a constant shows up here.
    assert (
        "commits/"
        + "a" * 40
        + "/check-runs?check_name=all+checks&app_id=15368&filter=latest&per_page=100"
    ) in github.reads
    assert (
        "code-scanning/analyses?ref=refs%2Fheads%2Fmain&tool_name=CodeQL&per_page=100"
    ) in github.reads


# The stand-in always has a good Python result from January 2, and each case adds one
# failure. An older one for Python has been replaced by the good result, a newer one for
# Python hasn't, and one for another language counts whatever its date, because nothing
# newer replaces it.
@pytest.mark.parametrize(
    ("created_at", "error", "category", "result"),
    [
        ("2026-01-01T00:00:00Z", "old failure", "python", 0),
        ("2026-01-03T00:00:00Z", "new failure", "python", 1),
        ("2026-01-01T00:00:00Z", "failed extraction", "actions", 1),
    ],
)
def test_analysis_readiness_checks_the_latest_result_per_category(
    created_at: str, error: str, category: str, result: int
) -> None:
    """Only the newest scan of each language decides whether main is ready.

    GitHub keeps old results. Counting every failure would block a repository for good
    after one bad scan, and looking only at the newest result overall would hide a
    language whose scan is failing.
    """
    # Arrange: one failed analysis of the same commit from the same workflow, so that
    # its date and its category are all that can decide the result.
    github = FakeGitHub()
    github.other_analyses = [
        {
            "ref": "refs/heads/main",
            "commit_sha": "a" * 40,
            "tool": {"name": "CodeQL"},
            "created_at": created_at,
            "error": error,
            "category": category,
            "analysis_key": ".github/workflows/codeql.yml:analyze",
        }
    ]

    # Act and assert: the rulesets are written only when the failure has been replaced.
    # The third case is the one that catches a script that looks at the newest result
    # overall, because its failure is the older of the two.
    assert run(github, "--apply") == result
    assert bool(github.rulesets) is (result == 0)


def test_incomplete_check_run_response_refuses_apply() -> None:
    """A list of checks with something missing isn't accepted as a pass.

    GitHub sends long lists in pages. If the failing run were on a page the script
    didn't read, it would see only passing ones.
    """
    # Arrange: the usual passing run, in an answer that says there is one more. Nothing
    # on the page itself has failed, so only the count can give it away.
    github = FakeGitHub()

    def partial_api(method: str, path: str, body: Any = None) -> Any:
        """Answer as the stand-in does, but say that one more check run exists.

        Only the total in the list of check runs is changed, as if the rest were on a
        page that wasn't read.
        """
        response = github(method, path, body)
        if method == "GET" and "/check-runs?" in path:
            response["total_count"] += 1
        return response

    # Act and assert: refused with nothing written. A script that looks only at the runs
    # it was given would have gone ahead.
    assert settings.main(["--repo", REPO, "--apply"], api=partial_api) == 1
    assert github.writes == []
