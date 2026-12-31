"""Tests that the settings for forks can be applied, and let updates through.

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

# The rules a branch may have without refusing commits that come from the original
# project: they stop a branch from being deleted or overwritten, and nothing else.
# Requiring pull requests or a history without merge commits would refuse updates.
RULES_THAT_LET_UPDATES_IN: Final = {"deletion", "non_fast_forward"}

# The same for tags. "creation" isn't here: it would refuse every new version tag that
# comes with an update.
TAG_RULES_THAT_LET_UPDATES_IN: Final = {"deletion", "non_fast_forward", "update"}


def test_the_script_accepts_the_fork_settings(monkeypatch: pytest.MonkeyPatch) -> None:
    """A mistake in the files is found by CI, before anyone tries to use them."""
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

    # Assert: no error, and both files say something.
    assert wanted.repository
    assert wanted.rulesets


@pytest.mark.parametrize(
    ("target", "protected", "allowed_rules"),
    [
        pytest.param(
            "branch", "~DEFAULT_BRANCH", RULES_THAT_LET_UPDATES_IN, id="branch"
        ),
        pytest.param("tag", "refs/tags/v*", TAG_RULES_THAT_LET_UPDATES_IN, id="tag"),
    ],
)
def test_the_rules_protect_and_let_the_original_projects_updates_in(
    target: str, protected: str, allowed_rules: set[str]
) -> None:
    """A fork can always be updated from the project it was forked from.

    That's why its settings are lighter. A stricter rule could be added without noticing
    what it does, and would show only at the next update, when GitHub refuses it.

    The default branch is protected under whatever name it has, because many projects
    don't call it main.

    Args:
        target: What the ruleset is for, a branch or a tag.
        protected: The condition that says which ones it protects.
        allowed_rules: The types of rule that don't refuse an update.
    """
    # Arrange: the real rulesets.
    text = (FORK_SETTINGS_DIR / "rulesets.json").read_text(encoding="utf-8")
    rulesets = json.loads(text)

    # Act: find the one for this target, and the type of each of its rules.
    (ruleset,) = [each for each in rulesets if each["target"] == target]
    rule_types = {rule["type"] for rule in ruleset["rules"]}

    # Assert: it's switched on, for the right branch or tags, against both deleting and
    # overwriting, and none of its rules is of a kind that refuses updates.
    assert ruleset["enforcement"] == "active"
    assert ruleset["conditions"]["ref_name"] == {"include": [protected], "exclude": []}
    assert {"deletion", "non_fast_forward"} <= rule_types <= allowed_rules
