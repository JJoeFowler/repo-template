"""Tests that the settings for forks can be applied, and are the agreed ones.

They're applied with the script that every repository gets, which has its own tests with
a fixed copy of such settings. These tests look at the real files in ``fork-settings/``.
"""

import importlib.util
import json
import sys
from pathlib import Path
from typing import Final

import pytest

TEMPLATE_ROOT: Final = Path(__file__).resolve().parents[1]
FORK_SETTINGS_DIR: Final = TEMPLATE_ROOT / "fork-settings"
SCRIPT: Final = TEMPLATE_ROOT / "template" / "tools" / "github" / "apply_settings.py"


def test_the_script_accepts_the_fork_settings(monkeypatch: pytest.MonkeyPatch) -> None:
    """A mistake in the files is found by CI, before anyone tries to use them.

    The script's own tests use a fixed copy, so they would pass with a mistake here. It
    would then show only when somebody applied the settings to a fork.
    """
    # Arrange: the script, loaded from its file, because it isn't part of a package. It
    # has to be in sys.modules while it loads, or its dataclasses can't be made.
    specification = importlib.util.spec_from_file_location("apply_settings", SCRIPT)
    assert specification is not None
    assert specification.loader is not None
    script = importlib.util.module_from_spec(specification)
    monkeypatch.setitem(sys.modules, specification.name, script)
    specification.loader.exec_module(script)

    # Act: read the files with the function that a real run uses, which raises an error
    # for a mistake.
    wanted = script._load_settings(FORK_SETTINGS_DIR, for_fork=True)

    # Assert: no error, which means that the files pass every check the script makes of
    # them, including that each rule is one a fork may have. Neither part is empty, so
    # the files were really read. Whether the values are the agreed ones is for the two
    # tests below.
    assert wanted.repository
    assert wanted.rulesets


def test_the_rulesets_are_exactly_the_agreed_ones() -> None:
    """Nobody weakens a fork's protection, or blocks its updates, without noticing.

    The script itself refuses a fork's ruleset that lets somebody bypass it, that isn't
    active, or that has other rules than the agreed ones. It still accepts files that
    would be wrong here: one that renames a ruleset, which would leave the old one in
    place on every fork that has it, or one that protects other branches or tags. So the
    whole file is compared, and a change to the policy has to be made here as well,
    where a reviewer sees it.

    The default branch is protected under whatever name it has, because many projects
    don't call it main. There is no "creation" rule for tags: it would refuse every new
    version tag that comes with an update.
    """
    # Arrange: the agreed rulesets, written out here and not read from anywhere, so they
    # can't change along with the file.
    agreed_rulesets = [
        {
            "name": "main",
            "target": "branch",
            "enforcement": "active",
            "bypass_actors": [],
            "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
            "rules": [{"type": "deletion"}, {"type": "non_fast_forward"}],
        },
        {
            "name": "Release Tags",
            "target": "tag",
            "enforcement": "active",
            "bypass_actors": [],
            "conditions": {"ref_name": {"include": ["refs/tags/v*"], "exclude": []}},
            "rules": [
                {"type": "deletion"},
                {"type": "non_fast_forward"},
                {"type": "update"},
            ],
        },
    ]

    # Act: read the real file, because the script's own tests use a fixed copy and can't
    # notice a change to this one.
    text = (FORK_SETTINGS_DIR / "rulesets.json").read_text(encoding="utf-8")
    contents = json.loads(text)

    # Assert: equal in every value, so an extra rule or bypass fails as well as a
    # missing one.
    assert contents == {"fork_rulesets": agreed_rulesets}


def test_the_repository_settings_are_exactly_the_agreed_ones() -> None:
    """No setting for forks changes value without a reviewer seeing it.

    The script only checks that each value is a possible one. It would accept a file
    that stopped refusing pushes with a password in them, gave workflows a token that
    can write, or deleted merged branches, which are the backup.
    """
    # Arrange: the agreed values, written out for the same reason as the rulesets above.
    # There is no key for CodeQL's default setup, because a fork's is left as it is.
    agreed_settings = {
        "repository": {
            "allow_merge_commit": False,
            "allow_squash_merge": True,
            "allow_rebase_merge": True,
            "allow_auto_merge": False,
            "delete_branch_on_merge": False,
            "security_and_analysis": {
                "secret_scanning": {"status": "enabled"},
                "secret_scanning_push_protection": {"status": "enabled"},
            },
        },
        "vulnerability_alerts": True,
        "automated_security_fixes": False,
        "private_vulnerability_reporting": False,
        "workflow_permissions": {
            "default_workflow_permissions": "read",
            "can_approve_pull_request_reviews": False,
        },
    }

    # Act: read the real file, which is the one that people apply.
    text = (FORK_SETTINGS_DIR / "repository.json").read_text(encoding="utf-8")
    contents = json.loads(text)

    # Assert: equal in every value, with no setting missing and none added.
    assert contents == agreed_settings
