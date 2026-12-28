"""Keep the generated parts of the C# settings guide in step with the config.

The C# settings guide in ``docs/style/csharp/settings/`` documents every ReSharper
formatting and syntax setting, every ReSharper style-inspection severity, and every
analyzer diagnostic severity. Three parts of it are facts copied from the configuration,
and a copy that drifts from the configuration misleads every reader who trusts it. This
tool regenerates exactly those parts from the repository's ``.editorconfig``:

* the "Current template value" line of each setting entry, looked up by the entry's
  EditorConfig key names;
* the "Current template state" column of the inspection-severity table; and
* the whole analyzer diagnostic inventory, ``AnalyzerDiagnosticGuide.md``.

Everything else in the guide (what a setting controls, its previews, the recommendation
and its reason) is written by people and is never touched. When a configuration change
alters a value, the person making the change also updates the recommendation and reason
for that setting by hand.

Usage, from the repository root::

    python tools/settings-guide/sync_settings_guide.py          # rewrite the parts
    python tools/settings-guide/sync_settings_guide.py --check  # report drift only

``--check`` exits with status 1 and names each file that would change, so it can run in
CI. Exit status 0 means the guide already matches the configuration; status 2 means the
guide or the configuration couldn't be read. The tool uses only the standard library.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Final

SETTINGS_GUIDE_DIRECTORY: Final = Path("docs/style/csharp/settings")
EDITORCONFIG_PATH: Final = Path(".editorconfig")
DIAGNOSTIC_GUIDE_NAME: Final = "AnalyzerDiagnosticGuide.md"
INSPECTION_GUIDE_NAME: Final = "ReSharper-Style-Inspection-Severities.md"
SECTIONS_THAT_APPLY_TO_CSHARP: Final = ("[*]", "[*.cs]")

KEY_NAMES_PREFIX: Final = "- **EditorConfig key names:**"
CURRENT_VALUE_PREFIX: Final = "- **Current template value:**"
UNPINNED_VALUE_LINE: Final = (
    f"{CURRENT_VALUE_PREFIX} Not pinned. The effective value comes from "
    "ReSharper's defaults or a personal settings layer; check it in "
    "ReSharper's File Formatting Info rather than assuming one."
)

# A severity row: "dotnet_diagnostic.<rule>.severity = <severity>".
DIAGNOSTIC_ROW: Final = re.compile(
    r"dotnet_diagnostic\.(?P<rule>\S+)\.severity\s*=\s*(?P<severity>\S+)"
)

# A key name between backticks, as the guide's key-name lines write it.
BACKTICKED_KEY: Final = re.compile(r"`([A-Za-z0-9_.]+)`")
EXIT_DRIFT_FOUND: Final = 1
EXIT_CANNOT_RUN: Final = 2


@dataclass(frozen=True)
class PinnedValue:
    """One value the ``.editorconfig`` sets for C# files.

    Attributes:
        value: The value exactly as written after ``=``, such as ``next_line`` or
            ``true:warning``.
        section: The section header it came from, ``[*]`` or ``[*.cs]``, so the guide
            can say where to find it.

    """

    value: str
    section: str


@dataclass(frozen=True)
class DiagnosticRow:
    """One explicit ``dotnet_diagnostic.<rule>.severity`` row in the ``.editorconfig``.

    Attributes:
        section: The section header the row sits under, such as ``[*.cs]`` or
            ``[tests/**.cs]``.
        rule: The diagnostic identifier in upper case, such as ``SA1101``.
        severity: The severity as written, normally ``warning`` or ``none``.
        line_number: The row's 1-based line number in the ``.editorconfig``.
        reason: The explanation shown in the inventory: the comment above a ``none`` row
            or above a row that has its own comment, and ``Enabled.`` for a row inside a
            commented group. A ``none`` row with no comment gets ``(no reason given: add
            one)``.

    """

    section: str
    rule: str
    severity: str
    line_number: int
    reason: str


def read_values_for_csharp(editorconfig_text: str) -> dict[str, PinnedValue]:
    """Collect the key-value pairs that apply to C# files.

    Only ``[*]`` and ``[*.cs]`` apply to every C# file, so only those sections are read;
    a narrower section such as ``[tests/**.cs]`` applies to some files only and would
    make "the template value" ambiguous. When both sections set a key, ``[*.cs]`` wins,
    as it does in EditorConfig itself, whichever order the sections appear in.

    Args:
        editorconfig_text: The full text of the ``.editorconfig``.

    Returns:
        A mapping from each lower-cased key to its value and the section it came from.

    """
    values: dict[str, PinnedValue] = {}
    current_section = ""
    for raw_line in editorconfig_text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith(("#", ";")):
            continue

        if line.startswith("[") and line.endswith("]"):
            current_section = line
            continue

        if current_section not in SECTIONS_THAT_APPLY_TO_CSHARP or "=" not in line:
            continue

        key, value = (part.strip() for part in line.split("=", 1))
        key = key.lower()
        already_from_csharp_section = key in values and values[key].section == "[*.cs]"
        if current_section == "[*]" and already_from_csharp_section:
            continue

        values[key] = PinnedValue(value=value, section=current_section)

    return values


def describe_current_value(key_names: list[str], values: dict[str, PinnedValue]) -> str:
    """Build the "Current template value" line for one setting entry.

    A setting usually has several synonymous EditorConfig keys (``csharp_brace_style``,
    ``resharper_csharp_brace_style`` and so on). Every key the ``.editorconfig``
    actually sets is listed, so a reader sees each spelling in use; a setting none of
    whose keys is set is reported as not pinned, never as having a default value,
    because the effective default depends on the installed ReSharper and on personal
    settings.

    Args:
        key_names: The entry's EditorConfig key names, in the order the guide lists
            them.
        values: The values that apply to C# files, from ``read_values_for_csharp``.

    Returns:
        The complete Markdown bullet line.

    """
    pinned_keys = [key for key in key_names if key.lower() in values]
    if not pinned_keys:
        return UNPINNED_VALUE_LINE

    settings = "; ".join(
        f"`{key} = {values[key.lower()].value}`" for key in pinned_keys
    )
    sections = " and ".join(
        f"`{section}`"
        for section in sorted({values[key.lower()].section for key in pinned_keys})
    )
    return f"{CURRENT_VALUE_PREFIX} {settings} in the template's {sections} section"


def sync_setting_entries(guide_text: str, values: dict[str, PinnedValue]) -> str:
    """Rewrite every "Current template value" line in one setting catalog.

    Each entry lists its key names before its current value, so the most recent key-name
    line always belongs to the value line being rewritten. Lines are otherwise copied
    unchanged.

    Args:
        guide_text: The catalog's Markdown.
        values: The values that apply to C# files.

    Returns:
        The catalog with its value lines regenerated.

    """
    output_lines = []
    key_names: list[str] = []
    for line in guide_text.splitlines():
        if line.startswith(KEY_NAMES_PREFIX):
            key_names = BACKTICKED_KEY.findall(line)

        if line.startswith(CURRENT_VALUE_PREFIX):
            line = describe_current_value(key_names, values)

        output_lines.append(line)

    return "\n".join(output_lines) + "\n"


def sync_inspection_table(guide_text: str, values: dict[str, PinnedValue]) -> str:
    """Rewrite the "Current template state" column of the inspection-severity table.

    The table's columns are: category, inspection, ID, EditorConfig property, published
    default, current template state, recommendation. Only the state column is generated;
    the recommendation is a person's judgment and stays as written. The summary line's
    override count is regenerated too.

    Args:
        guide_text: The inspection guide's Markdown.
        values: The values that apply to C# files.

    Returns:
        The guide with its state column and override count regenerated.

    """
    output_lines = []
    total_inspections = 0
    overridden_inspections = 0
    for line in guide_text.splitlines():
        if line.startswith("| Formatting Style |") or line.startswith(
            "| Syntax Style |"
        ):
            cells = line.strip().strip("|").split(" | ")
            cells = [cell.strip() for cell in cells]
            property_name = cells[3].strip("`")
            published_default = cells[4]
            pinned = values.get(property_name.lower())
            total_inspections += 1
            if pinned:
                overridden_inspections += 1
                cells[5] = f"`{pinned.value}` in `{pinned.section}`"
            else:
                cells[5] = f"ReSharper {published_default} (no template override)"

            line = "| " + " | ".join(cells) + " |"

        output_lines.append(line)

    text = "\n".join(output_lines) + "\n"
    summary = (
        f"**Inventory:** {total_inspections} inspections. "
        f"**Template overrides:** {overridden_inspections} explicit values in "
        "the template `.editorconfig`; the other "
        f"{total_inspections - overridden_inspections} use the installed "
        "ReSharper default."
    )
    return re.sub(r"^\*\*Inventory:\*\*.*$", summary, text, count=1, flags=re.MULTILINE)


def read_diagnostic_rows(editorconfig_text: str) -> list[DiagnosticRow]:
    """List every diagnostic-severity row with the reason a reader needs.

    A ``none`` row must carry a reason, so it takes the comment block above it, or above
    the run of ``none`` rows it belongs to. An enabled row takes a comment only when
    that comment sits directly above it and the row stands alone; a comment above a long
    run of enabled rows is a group heading, not a reason for its first row.

    Args:
        editorconfig_text: The full text of the ``.editorconfig``.

    Returns:
        The rows in file order.

    """
    lines = editorconfig_text.splitlines()
    rows = []
    current_section = ""
    for index, raw_line in enumerate(lines):
        line = raw_line.strip()
        if line.startswith("[") and line.endswith("]"):
            current_section = line
            continue

        match = DIAGNOSTIC_ROW.match(line)
        if not match:
            continue

        severity = match.group("severity")
        cursor = index - 1
        if severity == "none":
            while (
                cursor >= 0
                and DIAGNOSTIC_ROW.match(lines[cursor].strip())
                and lines[cursor].strip().endswith("none")
            ):
                cursor -= 1

        comment_lines: list[str] = []
        while cursor >= 0 and lines[cursor].strip().startswith("#"):
            comment_lines.insert(0, lines[cursor].strip().lstrip("#").strip())
            cursor -= 1

        next_line = lines[index + 1].strip() if index + 1 < len(lines) else ""
        directly_commented = index > 0 and lines[index - 1].strip().startswith("#")
        stands_alone = not DIAGNOSTIC_ROW.match(next_line)
        if severity == "none":
            reason = " ".join(comment_lines) or "(no reason given: add one)"
        elif comment_lines and directly_commented and stands_alone:
            reason = " ".join(comment_lines)
        else:
            reason = "Enabled."

        rows.append(
            DiagnosticRow(
                current_section,
                match.group("rule").upper(),
                severity,
                index + 1,
                reason,
            )
        )

    return rows


def render_diagnostic_guide(rows: list[DiagnosticRow]) -> str:
    """Render the analyzer diagnostic inventory.

    Sections become short scope aliases (``S1`` for ``[*.cs]`` and so on) so the table
    stays narrow. ``[*.cs]`` comes first, then the other sections alphabetically. A
    ``|`` in a reason becomes ``/``, since it would end the table cell.

    Args:
        rows: The rows from ``read_diagnostic_rows``.

    Returns:
        The complete Markdown file.

    """
    scopes = sorted(
        {row.section for row in rows},
        key=lambda section: (section != "[*.cs]", section),
    )
    aliases = {scope: f"S{number}" for number, scope in enumerate(scopes, start=1)}
    disabled_rows = sum(1 for row in rows if row.severity == "none")
    lines = [
        "# Analyzer diagnostic severity inventory",
        "",
        "Generated from the template `.editorconfig` by "
        "`tools/settings-guide/sync_settings_guide.py`; don't edit it by hand. "
        "It lists every explicit `dotnet_diagnostic.*.severity` row. Every row "
        "is explicit, as `warning` or `none`, and every `none` carries a "
        "reason. Line numbers refer to the `.editorconfig` and change when it "
        "does.",
        "",
    ]
    for scope, alias in aliases.items():
        lines += [f"## Scope {alias}", "", f"`{scope}`", ""]

    lines += [
        f"**Totals:** {len(rows)} rows, {disabled_rows} of them `none`.",
        "",
        "## Entries",
        "",
        "| Scope | Diagnostic | Severity | Line | Reason |",
        "| --- | --- | --- | --- | --- |",
    ]
    lines += [
        f"| {aliases[row.section]} | {row.rule} | {row.severity} "
        f"| {row.line_number} | {row.reason.replace('|', '/')} |"
        for row in rows
    ]
    return "\n".join(lines) + "\n"


def expected_guide_files(repository_root: Path) -> dict[Path, str]:
    """Compute what every generated part of the guide should contain.

    Args:
        repository_root: The repository root, containing ``.editorconfig`` and the guide
            directory.

    Returns:
        A mapping from each guide file that has a generated part to its expected full
        text; other files are left out.

    Raises:
        OSError: If a file can't be read, or the guide folder doesn't exist.
        UnicodeDecodeError: If a file isn't UTF-8.

    """
    editorconfig_text = (repository_root / EDITORCONFIG_PATH).read_text(
        encoding="utf-8"
    )
    values = read_values_for_csharp(editorconfig_text)
    guide_directory = repository_root / SETTINGS_GUIDE_DIRECTORY

    # A search of a missing folder finds nothing and raises nothing, so without this the
    # guide would look out of date instead of missing.
    if not guide_directory.is_dir():
        message = f"the settings guide folder doesn't exist: {guide_directory}"
        raise NotADirectoryError(message)

    expected: dict[Path, str] = {}
    for guide_path in sorted(guide_directory.glob("*.md")):
        text = guide_path.read_text(encoding="utf-8")
        if guide_path.name == DIAGNOSTIC_GUIDE_NAME:
            continue

        if guide_path.name == INSPECTION_GUIDE_NAME:
            expected[guide_path] = sync_inspection_table(text, values)
        elif CURRENT_VALUE_PREFIX in text:
            expected[guide_path] = sync_setting_entries(text, values)

    expected[guide_directory / DIAGNOSTIC_GUIDE_NAME] = render_diagnostic_guide(
        read_diagnostic_rows(editorconfig_text)
    )
    return expected


def main(arguments: list[str] | None = None) -> int:
    """Run the tool.

    Args:
        arguments: Command-line arguments, excluding the program name; ``None`` reads
            ``sys.argv``.

    Returns:
        The process exit status: 0 when nothing differs (or after rewriting), 1 when
        ``--check`` finds drift, 2 when the guide can't be read or written.

    """
    parser = argparse.ArgumentParser(
        description="Regenerate the generated parts of the C# settings guide."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path.cwd(),
        help="repository root (default: the current directory)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="report drift and exit 1 instead of rewriting files",
    )
    parsed = parser.parse_args(arguments)
    try:
        expected = expected_guide_files(parsed.root)
        drifted = [
            path
            for path, text in expected.items()
            if not path.exists() or path.read_text(encoding="utf-8") != text
        ]
        if parsed.check:
            for path in drifted:
                print(f"out of date: {path.relative_to(parsed.root)}")

            return EXIT_DRIFT_FOUND if drifted else 0

        for path in drifted:
            path.write_text(expected[path], encoding="utf-8", newline="\n")
            print(f"updated: {path.relative_to(parsed.root)}")
    except (OSError, UnicodeDecodeError) as file_error:
        print(f"error: {file_error}", file=sys.stderr)
        return EXIT_CANNOT_RUN

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
