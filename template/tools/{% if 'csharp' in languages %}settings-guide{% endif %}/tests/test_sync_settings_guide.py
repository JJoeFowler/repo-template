"""Tests for the settings-guide synchronizer.

The synchronizer copies facts from ``.editorconfig`` into the C# settings guide, and its
``--check`` mode is what stops the guide drifting from the configuration. These tests
protect the three behaviors a reader relies on: a pinned value is reported exactly, an
unpinned setting is never given an invented value, and a configuration change is
detected as drift.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from typing import TYPE_CHECKING, Final

import pytest

# The tool is a standalone script, not an installed package, so the tests load it from
# its file, the same way it runs.
TOOL_PATH: Final = Path(__file__).resolve().parents[1] / "sync_settings_guide.py"
_SPECIFICATION = importlib.util.spec_from_file_location(
    "sync_settings_guide", TOOL_PATH
)

if _SPECIFICATION is None or _SPECIFICATION.loader is None:
    raise ImportError(name=TOOL_PATH.stem, path=str(TOOL_PATH))

# mypy can't see what the loading below gives, and would accept any use of it. This
# import shows it the script's real types, and never runs.
if TYPE_CHECKING:
    import sync_settings_guide
else:
    sync_settings_guide = importlib.util.module_from_spec(_SPECIFICATION)
    sys.modules["sync_settings_guide"] = sync_settings_guide
    _SPECIFICATION.loader.exec_module(sync_settings_guide)

# One catalog entry as the guide writes it, with a value line no configuration gives.
BRACE_ENTRY: Final = """### 1. Method declaration

- **EditorConfig key names:** `csharp_brace_style`, `resharper_csharp_brace_style`
- **Current template value:** placeholder
"""


def write_repository(repository_root: Path, editorconfig_text: str) -> Path:
    """Create a minimal repository holding an ``.editorconfig`` and one setting catalog.

    The catalog has a single entry whose value line is a placeholder, so any test that
    finds the real value in it knows the tool wrote it.

    Args:
        repository_root: An empty directory to fill.
        editorconfig_text: The ``.editorconfig`` contents.

    Returns:
        The path of the setting catalog.

    """
    (repository_root / ".editorconfig").write_text(editorconfig_text, encoding="utf-8")
    guide_directory = repository_root / "docs/style/csharp/settings"
    guide_directory.mkdir(parents=True)
    catalog_path = guide_directory / "Formatting-Braces-Layout.md"
    catalog_path.write_text(BRACE_ENTRY, encoding="utf-8")
    return catalog_path


def test_describe_current_value_reports_the_pinned_key_and_its_section() -> None:
    """A pinned setting is reported with its exact key, value and section.

    Readers act on this line, so it must repeat the configuration verbatim and name the
    key that is actually set, rather than a synonym the template doesn't use.
    """
    # Arrange: an .editorconfig that sets only the ReSharper spelling of the brace key,
    # with a value that a synonym lookup or a default would never produce.
    values = sync_settings_guide.read_values_for_csharp(
        "[*.cs]\nresharper_csharp_brace_style = pico\n"
    )

    # Act: describe the setting from its full list of synonymous key names, as the
    # guide's entry lists them, so the tool has to pick out the one that is set.
    current_value_line = sync_settings_guide.describe_current_value(
        ["csharp_brace_style", "resharper_csharp_brace_style"], values
    )

    # Assert: only the key that is set appears, with its exact value and the section it
    # came from, which rules out listing every synonym or reporting a default.
    assert current_value_line == (
        "- **Current template value:** "
        "`resharper_csharp_brace_style = pico` "
        "in the template's `[*.cs]` section"
    )


def test_describe_current_value_never_invents_a_value_for_an_unpinned_setting() -> None:
    """A setting the template doesn't set is reported as not pinned.

    Reporting ReSharper's documented default instead would be wrong for anyone whose
    personal settings differ, so the guide must say plainly that the template makes no
    choice.
    """
    # Arrange: an .editorconfig that sets a key in the C# section, but not the brace
    # key, so the section exists and only the setting itself is missing.
    values = sync_settings_guide.read_values_for_csharp("[*.cs]\nindent_size = 4\n")

    # Act: describe the brace setting, none of whose keys is set.
    current_value_line = sync_settings_guide.describe_current_value(
        ["resharper_csharp_brace_style"], values
    )

    # Assert: the line is the fixed not-pinned wording, which names no value, so the
    # tool can't have filled in a default from anywhere.
    assert current_value_line == (
        "- **Current template value:** Not pinned. The effective value comes from "
        "ReSharper's defaults or a personal settings layer; check it in "
        "ReSharper's File Formatting Info rather than assuming one."
    )


def test_check_mode_reports_drift_after_a_configuration_change(tmp_path: Path) -> None:
    """``--check`` fails once ``.editorconfig`` changes without a regeneration.

    This is the safeguard for the rule that a configuration change updates the guide in
    the same commit.
    """
    # Arrange: a repository whose guide is regenerated for next_line braces, after which
    # the configuration changes to end_of_line braces without regenerating the guide,
    # which is exactly the mistake the check exists to catch.
    write_repository(tmp_path, "[*.cs]\nresharper_csharp_brace_style = next_line\n")
    sync_settings_guide.main(["--root", str(tmp_path)])
    (tmp_path / ".editorconfig").write_text(
        "[*.cs]\nresharper_csharp_brace_style = end_of_line\n", encoding="utf-8"
    )

    # Act: run the check through main, as CI runs it, so the exit status is the one a
    # workflow step would see.
    exit_status = sync_settings_guide.main(["--root", str(tmp_path), "--check"])

    # Assert: the check fails with status 1, which is what a CI step needs to block the
    # change; 0 would let drift through, and 2 would mean a file couldn't be read.
    assert exit_status == 1


def test_check_mode_passes_once_the_guide_is_regenerated(tmp_path: Path) -> None:
    """After regeneration the guide matches the configuration and ``--check`` passes.

    Without this, a check that always failed would also pass the drift test above.
    """
    # Arrange: a repository with a placeholder value line, regenerated once from its
    # .editorconfig, so the guide and the configuration agree.
    catalog_path = write_repository(
        tmp_path, "[*.cs]\nresharper_csharp_brace_style = next_line\n"
    )
    sync_settings_guide.main(["--root", str(tmp_path)])

    # Act: run the check against the regenerated guide, as CI would after a correct
    # commit.
    exit_status = sync_settings_guide.main(["--root", str(tmp_path), "--check"])

    # Assert: the check passes, and the catalog now states the configured value, which
    # shows the regeneration wrote it rather than the check ignoring the file.
    assert exit_status == 0
    assert "`resharper_csharp_brace_style = next_line`" in catalog_path.read_text(
        encoding="utf-8"
    )


def test_check_mode_cannot_run_without_the_guide_folder(tmp_path: Path) -> None:
    """A missing guide folder gives status 2, not "out of date".

    Status 1 tells people to regenerate the guide, which can't help when the folder was
    moved or the tool was started in the wrong place.
    """
    # Arrange: a repository with only its .editorconfig, and no guide folder.
    (tmp_path / ".editorconfig").write_text(
        "[*.cs]\nindent_size = 4\n", encoding="utf-8"
    )

    # Act: run the check, the mode in which status 1 means "out of date", so that the
    # two statuses could be confused.
    exit_status = sync_settings_guide.main(["--root", str(tmp_path), "--check"])

    # Assert: status 2, the documented status for a guide that couldn't be read. A
    # search of the missing folder finds no files and raises nothing, so a tool that
    # didn't look for the folder would give 1.
    assert exit_status == 2


def test_check_mode_cannot_run_when_a_guide_file_is_not_utf_8(tmp_path: Path) -> None:
    """A guide file saved in another encoding gives status 2, not a traceback.

    A traceback ends with status 1, which this tool uses for a guide that is out of
    date.
    """
    # Arrange: a repository whose catalog holds a byte that UTF-8 doesn't allow there,
    # as an editor set to an old Windows encoding would write it.
    catalog_path = write_repository(tmp_path, "[*.cs]\nindent_size = 4\n")
    catalog_path.write_bytes("Caf\u00e9\n".encode("latin-1"))

    # Act: run the check through main, because that's where the error has to become a
    # status.
    exit_status = sync_settings_guide.main(["--root", str(tmp_path), "--check"])

    # Assert: status 2, the documented status for a guide that couldn't be read. An
    # error that got past main would have ended the test here.
    assert exit_status == 2


def test_regenerating_cannot_run_when_a_guide_file_cannot_be_written(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """A guide file that can't be written gives status 2 and the reason.

    A traceback ends with status 1, which this tool uses for a guide that is out of
    date.
    """
    # Arrange: a guide that needs rewriting, and a stand-in for writing that is refused.
    # A file marked read-only wouldn't do, because an administrator can still write it.
    write_repository(tmp_path, "[*.cs]\nresharper_csharp_brace_style = next_line\n")

    def refuse(*_: object, **__: object) -> int:
        """Stand in for ``Path.write_text``: the system refuses to write."""
        message = "the guide is read-only"
        raise PermissionError(message)

    monkeypatch.setattr(Path, "write_text", refuse)

    # Act: regenerate, because the check alone never writes.
    exit_status = sync_settings_guide.main(["--root", str(tmp_path)])

    # Assert: status 2, and the system's own reason, which a person needs to fix it.
    assert exit_status == 2
    assert "the guide is read-only" in capsys.readouterr().err
