"""Tests for the Markdown checks CI runs on every tracked Markdown file.

The script decides which files unwrap-markdown reads, enforces the no-trailing-space
rule, and checks every relative link, so a mistake in it either lets broken Markdown
into the repository or fails good Markdown. These tests pin down what
``docs/style/content.md`` and ``.unwrapignore`` promise, and the cases an earlier,
regex-based version got wrong: a link with parentheses in its destination, a link
inside an HTML comment, GitHub's numbering of repeated headings, a file whose name
starts with a hyphen, and a file whose extension is in capitals.
"""

from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path
from typing import TYPE_CHECKING, Final

import pytest

# The tool is a standalone script, not an installed package, so the tests load it from
# its file, the same way it runs.
TOOL_PATH: Final = Path(__file__).resolve().parents[1] / "check_markdown.py"
_SPECIFICATION = importlib.util.spec_from_file_location("check_markdown", TOOL_PATH)
if _SPECIFICATION is None or _SPECIFICATION.loader is None:
    raise ImportError(name=TOOL_PATH.stem, path=str(TOOL_PATH))

# mypy can't see what the loading below gives, and would accept any use of it. This
# import shows it the script's real types, and never runs.
if TYPE_CHECKING:
    import check_markdown
else:
    check_markdown = importlib.util.module_from_spec(_SPECIFICATION)
    sys.modules["check_markdown"] = check_markdown
    _SPECIFICATION.loader.exec_module(check_markdown)


@pytest.fixture(autouse=True)
def isolated_environment(
    tmp_path_factory: pytest.TempPathFactory, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Keep the computer's own Git settings away from every test.

    A developer's settings, such as signing every commit, would otherwise break the
    repositories the tests make.
    """
    empty_configuration = tmp_path_factory.mktemp("git") / "empty-config"
    empty_configuration.touch()
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(empty_configuration))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")


def make_repository(root: Path, files: dict[str, str]) -> Path:
    """Create a Git repository holding the given files, all staged.

    The script lists the index, which is all ``git ls-files --cached`` reads, so a
    commit would add nothing to the tests.

    Args:
        root: An empty folder to fill.
        files: Each file's path, relative to the root, and its contents.

    Returns:
        The repository's root, resolved.

    """
    for relative_path, text in files.items():
        file_path = root / relative_path
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(text, encoding="utf-8", newline="")

    # S607: Git from PATH, as the script itself runs it.
    subprocess.run(["git", "init", "--quiet"], cwd=root, check=True)  # noqa: S607
    subprocess.run(["git", "add", "--all"], cwd=root, check=True)  # noqa: S607
    return root.resolve()


def problems_in(root: Path, path: str) -> list[str]:
    """Run the whitespace and link checks on one file, as the script does.

    Args:
        root: The repository's root.
        path: The file to check, relative to the root.

    Returns:
        Each problem as ``line: message``.

    """
    markdown_files, _ = check_markdown.list_tracked_markdown(root)
    parser = check_markdown.make_parser()
    tokens_of = {
        markdown_file: parser.parse((root / markdown_file).read_text(encoding="utf-8"))
        for markdown_file in markdown_files
    }
    anchors_of = {
        markdown_file: check_markdown.anchors_in(tokens)
        for markdown_file, tokens in tokens_of.items()
    }
    problems = check_markdown.trailing_whitespace_problems(
        path, (root / path).read_text(encoding="utf-8"), tokens_of[path]
    ) + check_markdown.link_problems(
        path,
        tokens_of[path],
        root,
        anchors_of,
        check_markdown.tracked_paths_and_folders(root),
    )
    return [f"{problem.line_number}: {problem.message}" for problem in problems]


def test_tracked_markdown_includes_odd_names_and_capital_extensions(
    tmp_path: Path,
) -> None:
    """Every tracked .md file is found, whatever its name looks like.

    Git's own ``*.md`` pathspec is case-sensitive, so it missed ``NOTES.MD``; and a
    name that starts with a hyphen or holds a space must come through intact.
    """
    # Arrange: four Markdown files, each awkward in its own way: a leading hyphen, a
    # capital extension, a space, and a hidden folder. The Python file is there so that
    # listing everything would be wrong.
    root = make_repository(
        tmp_path,
        {
            "-h.md": "# H\n",
            "NOTES.MD": "# Notes\n",
            "with space.md": "# Space\n",
            ".hidden/inside.md": "# Hidden\n",
            "script.py": "print()\n",
        },
    )

    # Act: list the files the way every other check begins, since a file missed here is
    # never checked at all.
    markdown_files, skipped_files = check_markdown.list_tracked_markdown(root)

    # Assert: all four, with their names intact, in the sorted order the function
    # promises, and nothing set aside.
    assert markdown_files == [
        "-h.md",
        ".hidden/inside.md",
        "NOTES.MD",
        "with space.md",
    ]
    assert skipped_files == []


# The forms a pattern can take, each written as in .gitignore: a whole folder, one file,
# a pattern with an exception, and a file saved with Windows line endings, whose extra
# character must not become part of the name.
@pytest.mark.parametrize(
    ("exclusion_text", "expected_exempt"),
    [
        pytest.param(
            "# Copied verbatim from upstream.\nlegacy/\n",
            ["legacy/kept.md", "legacy/old.md"],
            id="folder",
        ),
        pytest.param(
            "# The Contributor Covenant's own text.\nCODE_OF_CONDUCT.md\n",
            ["CODE_OF_CONDUCT.md"],
            id="single-file",
        ),
        pytest.param(
            "# Verbatim.\nlegacy/*.md\n!legacy/kept.md\n",
            ["legacy/old.md"],
            id="negation",
        ),
        pytest.param(
            "# Verbatim, with Windows line endings.\r\nCODE_OF_CONDUCT.md\r\n",
            ["CODE_OF_CONDUCT.md"],
            id="crlf",
        ),
    ],
)
def test_exclusion_patterns_exempt_exactly_what_they_name(
    tmp_path: Path, exclusion_text: str, expected_exempt: list[str]
) -> None:
    """Patterns mean what they'd mean in .gitignore; unlisted files are checked.

    README.md matters most: no pattern names it, so it must always be checked.
    """
    # Arrange: files that each pattern could wrongly catch or miss, together with this
    # case's exclusion file. README.md is never named, so it must always be checked.
    root = make_repository(
        tmp_path,
        {
            "README.md": "# Readme\n",
            "CODE_OF_CONDUCT.md": "# Code\n",
            "legacy/old.md": "# Old\n",
            "legacy/kept.md": "# Kept\n",
            ".unwrapignore": exclusion_text,
        },
    )
    markdown_files, _ = check_markdown.list_tracked_markdown(root)

    # Act: split the files into checked and exempt, which is all the exclusion file is
    # for.
    checked_files, exempt_files = check_markdown.exempt_markdown_files(
        root, markdown_files
    )

    # Assert: the exempt files are the expected ones, and the two groups together are
    # the whole list. Without the second check, a file could be in neither group and go
    # unnoticed.
    assert exempt_files == expected_exempt
    assert sorted(checked_files + exempt_files) == markdown_files
    assert "README.md" in checked_files


# Three entries that look harmless: one that doesn't say why, one for a file that is
# gone, and one with a space in front, which Git takes as part of the name.
@pytest.mark.parametrize(
    ("exclusion_text", "expected_message"),
    [
        pytest.param("README.md\n", "has no comment above it", id="no-reason"),
        pytest.param("# Gone.\nmissing.md\n", "matches no tracked", id="stale"),
        pytest.param(
            "# Space.\n README.md\n", "starts or ends with whitespace", id="leading"
        ),
    ],
)
def test_bad_exclusion_entries_are_refused(
    tmp_path: Path, exclusion_text: str, expected_message: str
) -> None:
    """An entry without a reason, a stale one, or one padded with spaces is an error.

    A leading space is part of a Git pattern, so " README.md" once passed the stale
    check and then exempted nothing; it's now refused outright.
    """
    # Arrange: a repository with one file and an exclusion file whose only entry is the
    # bad one, so nothing else can raise the error.
    root = make_repository(
        tmp_path, {"README.md": "# Readme\n", ".unwrapignore": exclusion_text}
    )
    markdown_files, _ = check_markdown.list_tracked_markdown(root)

    # Act and Assert: splitting the files raises the error made for this, and its
    # message says which mistake it is. Ignoring the entry instead would leave someone
    # believing that a file is exempt, or that it is checked.
    with pytest.raises(check_markdown.ExclusionFileError, match=expected_message):
        check_markdown.exempt_markdown_files(root, markdown_files)


def test_trailing_spaces_fail_outside_code_and_pass_inside(tmp_path: Path) -> None:
    """Two trailing spaces are a hidden line break the style bans; code keeps its own.

    A backslash is the allowed way to break a line, and a code block's contents are
    examples, so neither is reported.
    """
    # Arrange: three line endings in one file: the banned two spaces, the allowed
    # backslash, and two spaces inside a code block. Only the first is wrong, so a check
    # that is too eager is caught as well.
    root = make_repository(
        tmp_path,
        {
            "note.md": (
                "# Note\n\n"
                "**Version:** 1.0  \n"
                "**Status:** beta\\\n"
                "**Owner:** me\n\n"
                "```text\n"
                "spaces kept here  \n"
                "```\n"
            )
        },
    )

    # Act: run the whitespace and link checks together, as the script does for a file.
    problems = problems_in(root, "note.md")

    # Assert: only line 3, with advice on what to write instead. A search for spaces at
    # the end of a line would report line 8 too, which is inside the code block.
    assert problems == [
        "3: ends in whitespace; for a line break, end the line with a backslash"
    ]


def test_links_follow_commonmark_and_github_anchor_numbering(tmp_path: Path) -> None:
    """The cases the regex-based checker got wrong now come out right.

    A destination with balanced parentheses is read whole, so a missing file named
    that way is reported; a link inside an HTML comment isn't a link; and the third
    heading, the second "Foo", gets "foo-2", because "foo-1" is taken by the heading
    "Foo-1".
    """
    # Arrange: one page with each case the older checker got wrong, and an HTML anchor.
    # All but one are fine, so the page as a whole should give a single problem.
    root = make_repository(
        tmp_path,
        {
            "page.md": (
                "# Foo\n\n# Foo-1\n\n# Foo\n\n"
                "[third](#foo-2) and [custom](#custom-place)\n\n"
                '<a id="custom-place"></a>\n\n'
                "<!-- [example](missing.md) -->\n\n"
                "[bad](missing(foo).md)\n"
            )
        },
    )

    # Act: check the page as the script does, so that finding the links and numbering
    # the headings are tested together.
    problems = problems_in(root, "page.md")

    # Assert: only the link whose file really is missing, with its whole name. A name
    # cut at the first closing parenthesis, or a complaint about the comment or about
    # foo-2, would show that an old mistake is back.
    assert problems == ["13: missing(foo).md: no such tracked file or folder"]


# Links that work, in each form a writer may use, and links that don't, one for each
# reason a link can fail. The website isn't visited: an outside site being down must not
# fail CI.
@pytest.mark.parametrize(
    ("link", "expected_problem"),
    [
        pytest.param("[ok](other.md#section-two)", None, id="file-and-anchor"),
        pytest.param("[ok](<folder/with space.md>)", None, id="angle-brackets"),
        pytest.param("[ok](code.py#L10)", None, id="anchor-into-code"),
        pytest.param("[ok](other.md?plain=1#section-two)", None, id="query-string"),
        pytest.param("[ok](folder/)", None, id="folder"),
        pytest.param("[ok](other.md#Section-Two)", None, id="heading-any-case"),
        pytest.param(
            "[bad](untracked.md)",
            "3: untracked.md: no such tracked file or folder",
            id="exists-but-untracked",
        ),
        pytest.param("[ok](https://example.com/missing)", None, id="website"),
        pytest.param(
            "[bad](other.md#nowhere)",
            "3: other.md#nowhere: no heading or anchor named that",
            id="bad-anchor",
        ),
        pytest.param(
            "[bad](../outside.md)",
            "3: ../outside.md: outside the repository",
            id="outside",
        ),
        pytest.param(
            "![bad](images/none.png)",
            "3: images/none.png: no such tracked file or folder",
            id="missing-image",
        ),
    ],
)
def test_each_kind_of_link_is_checked_correctly(
    tmp_path: Path, link: str, expected_problem: str | None
) -> None:
    """Paths, anchors, images, and websites are each handled as the docs say.

    A file that exists on disk but isn't tracked is broken: it would pass on the
    author's machine and fail in CI's clean checkout.
    """
    # Arrange: a page with one link, the tracked files it may point at, and one
    # file left untracked.
    root = make_repository(
        tmp_path / "repository",
        {
            "page.md": f"# Page\n\n{link}\n",
            "other.md": "# Other\n\n## Section *two*\n",
            "folder/with space.md": "# Spaced\n",
            "code.py": "x = 1\n",
        },
    )

    (root / "untracked.md").write_text("# Not added to Git\n", encoding="utf-8")

    # Act: check only the page with the link, so that every reported problem is about
    # it.
    problems = problems_in(root, "page.md")

    # Assert: nothing, or exactly the expected message with its line. Comparing the
    # whole list shows that a good link isn't reported and that a bad one is reported
    # once.
    assert problems == ([] if expected_problem is None else [expected_problem])


def test_html_anchors_stay_out_of_heading_numbering_and_comments_define_none(
    tmp_path: Path,
) -> None:
    """Custom anchors and heading anchors are separate, as on GitHub.

    An ``<a name="foo">`` before a "Foo" heading doesn't make the heading "foo-1";
    an anchor inside an HTML comment, or a ``data-id`` attribute, defines nothing;
    and a custom anchor must match exactly, while a heading matches in any case.
    """
    # Arrange: a custom anchor named like the heading after it, a commented-out
    # anchor inside an HTML block, a data-id attribute, and links to each.
    root = make_repository(
        tmp_path,
        {
            "page.md": (
                '<a name="foo"></a>\n\n'
                "# Foo\n\n"
                '<div data-id="data">\n<!-- <a id="phantom"></a> -->\n</div>\n\n'
                '<span id="Exact"></span>\n\n'
                "[heading](#foo) [custom](#Exact)\n\n"
                "[numbered](#foo-1)\n\n"
                "[commented](#phantom)\n\n"
                "[data](#data)\n\n"
                "[wrong case](#exact)\n"
            )
        },
    )

    # Act: check the page as the script does, because the headings and the HTML anchors
    # only meet when the two are put together.
    problems = problems_in(root, "page.md")

    # Assert: the first line of links works, and the other four are reported. Each of
    # the four stands for one wrong idea: numbering headings after custom anchors,
    # reading comments, taking any id-like attribute, and ignoring capitals.
    assert problems == [
        "13: #foo-1: no heading or anchor named that",
        "15: #phantom: no heading or anchor named that",
        "17: #data: no heading or anchor named that",
        "19: #exact: no heading or anchor named that",
    ]


# Nothing wrong, a formatting problem in the first batch, and the same followed by a
# crash. The crash comes second on purpose, since that is the order in which it was
# hidden.
@pytest.mark.parametrize(
    ("batch_statuses", "expected_status"),
    [
        pytest.param([0, 0], 0, id="all-pass"),
        pytest.param([3, 0], 3, id="lines-to-join"),
        pytest.param([3, 1], 1, id="tool-failure-wins"),
    ],
)
def test_unwrap_tool_failure_takes_priority_over_formatting(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    batch_statuses: list[int],
    expected_status: int,
) -> None:
    """A crash in a later batch isn't reported as "lines to join" from an earlier one.

    Status 3 means a file needs unwrapping; any other failure means the tool didn't
    run properly, which the caller reports differently.
    """
    # Arrange: batches of one file, so that two files make two runs, and a stand-in that
    # ends with this case's statuses in turn. The real tool can't be made to crash on
    # request.
    monkeypatch.setattr(check_markdown, "UNWRAP_BATCH_SIZE", 1)
    remaining_statuses = list(batch_statuses)

    def return_next_status(
        command: list[str], **_: object
    ) -> subprocess.CompletedProcess[str]:
        """Stand in for ``subprocess.run``: end with the next status, and run nothing.

        A third run would raise IndexError, so an unexpected extra one fails the test.
        """
        return subprocess.CompletedProcess(command, remaining_statuses.pop(0))

    monkeypatch.setattr(subprocess, "run", return_next_status)

    # Act: run the tool over both files, because the mistake is in how the results of
    # several runs are put together.
    exit_status = check_markdown.run_unwrap_markdown(
        tmp_path, Path("unwrap_markdown.py"), ["a.md", "b.md"]
    )

    # Assert: the one status that describes the whole. Reporting the first problem would
    # give 3 in the last case, and a crash would be shown as a formatting problem.
    assert exit_status == expected_status


def test_unwrap_markdown_gets_every_checked_file_after_double_dash(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A file named ``-h.md`` reaches unwrap-markdown as a file, not an option.

    Without ``--``, argparse read it as ``-h``, printed help, and exited 0, so the
    file was never checked and the check passed.
    """
    # Arrange: a repository with a hyphen-named file, and a stand-in for subprocess
    # that records the command instead of running unwrap-markdown.
    root = make_repository(tmp_path, {"-h.md": "# H\n", "README.md": "# R\n"})
    recorded_commands: list[list[str]] = []

    def record_command(
        command: list[str], **_: object
    ) -> subprocess.CompletedProcess[str]:
        """Stand in for ``subprocess.run``: keep the command, and report success."""
        recorded_commands.append(command)
        return subprocess.CompletedProcess(command, 0)

    monkeypatch.setattr(subprocess, "run", record_command)

    # Act: run it over both files, the awkward one first, where an option would normally
    # stand.
    exit_status = check_markdown.run_unwrap_markdown(
        root, Path("unwrap_markdown.py"), ["-h.md", "README.md"]
    )

    # Assert: one run, with "--" just before both names. After it, nothing is read as an
    # option. Checking the end of the command is enough, since everything before it is
    # the program itself.
    assert exit_status == 0
    assert len(recorded_commands) == 1
    assert recorded_commands[0][-4:] == ["--check", "--", "-h.md", "README.md"]


def test_repository_with_every_file_exempt_passes(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """With nothing to unwrap-check, the script succeeds without running the tool.

    A repository may exempt all its Markdown; that's a choice, not an error. This test
    doesn't check the links.
    """
    # Arrange: a repository whose only Markdown file is exempt, and has a wrapped
    # paragraph, so that checking it after all would fail.
    root = make_repository(
        tmp_path,
        {
            "README.md": "# Readme\n\nLine one\nline two\n",
            ".unwrapignore": "# Kept as written.\nREADME.md\n",
        },
    )

    # Act: run the script, naming an unwrap-markdown that doesn't exist, which would
    # fail if it were run.
    exit_status = check_markdown.main(
        ["--root", str(root), "--unwrap-markdown", str(root / "absent.py")]
    )

    # Assert: success, and the report names the exempt file. A check that skips
    # something should always say so, or nobody would notice what isn't checked.
    assert exit_status == 0
    assert "exempt from the unwrap and whitespace checks: README.md" in (
        capsys.readouterr().out
    )


def test_command_line_reports_a_broken_link(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """The whole script fails, with status 1, for a page with a broken link.

    The tests above call the checks one by one. CI only sees what ``main`` prints and
    returns, so a check that ``main`` forgot to call would go unnoticed without this.
    """
    # Arrange: one page whose link leads nowhere, and nothing else wrong.
    root = make_repository(tmp_path, {"page.md": "# Page\n\n[bad](missing.md)\n"})

    # Act: run the script as CI does, leaving out unwrap-markdown, which isn't needed to
    # find a link.
    exit_status = check_markdown.main(["--root", str(root), "--skip-unwrap"])

    # Assert: status 1, a problem found, and the file and line where it is.
    assert exit_status == 1
    assert "page.md:3: missing.md: no such tracked file" in capsys.readouterr().out


# The two ways a tracked file can be unreadable: deleted from the working folder while
# Git still tracks it, and saved in an encoding other than UTF-8. "None" deletes it.
@pytest.mark.parametrize(
    "page_bytes",
    [
        pytest.param(None, id="deleted"),
        pytest.param("# Caf\u00e9\n".encode("latin-1"), id="not-utf-8"),
    ],
)
def test_command_line_cannot_run_when_a_file_is_unreadable(
    tmp_path: Path, page_bytes: bytes | None, capsys: pytest.CaptureFixture[str]
) -> None:
    """A tracked file that can't be read stops the run with status 2.

    A traceback would end with status 1, which means that a check found a problem.
    """
    # Arrange: a page that Git tracks, damaged after it was added.
    root = make_repository(tmp_path, {"page.md": "# Page\n"})
    if page_bytes is None:
        (root / "page.md").unlink()
    else:
        (root / "page.md").write_bytes(page_bytes)

    # Act: run the script as CI does, without unwrap-markdown, which comes later.
    exit_status = check_markdown.main(["--root", str(root), "--skip-unwrap"])

    # Assert: status 2, and an error that names the file, since a person has to find it.
    assert exit_status == 2
    assert "page.md" in capsys.readouterr().err


# Git missing altogether, and Git failing only in its second job, listing every tracked
# path, after the first has already gone well.
@pytest.mark.parametrize(
    ("function_name", "failure"),
    [
        pytest.param(
            "list_tracked_markdown", FileNotFoundError("git"), id="not-installed"
        ),
        pytest.param(
            "tracked_paths_and_folders",
            subprocess.CalledProcessError(128, ["git"], stderr=b"broken"),
            id="second-call-fails",
        ),
    ],
)
def test_command_line_cannot_run_when_git_fails(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    function_name: str,
    failure: Exception,
) -> None:
    """Any failure to run Git gives status 2, wherever it happens.

    Without Git's list of files there is nothing to judge the Markdown by.
    """
    # Arrange: a good repository, and a stand-in that raises this case's failure in
    # place of the function that runs Git.
    root = make_repository(tmp_path, {"page.md": "# Page\n"})

    def fail(_: Path) -> None:
        """Stand in for a function that runs Git: raise this case's failure."""
        raise failure

    monkeypatch.setattr(check_markdown, function_name, fail)

    # Act: run the whole script, because it's main that has to turn the failure into a
    # status. unwrap-markdown is left out, since the run must stop before it.
    exit_status = check_markdown.main(["--root", str(root), "--skip-unwrap"])

    # Assert: status 2. A traceback would give 1 and look like broken Markdown.
    assert exit_status == 2


def test_command_line_cannot_run_when_uv_cannot_be_started(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """If uv is there but the system won't start it, the status is 2, with the reason.

    uv not being installed is only one way to fail. A traceback for the others would end
    with status 1, which means that the Markdown has a problem.
    """
    # Arrange: good Markdown, so nothing else can fail the run, and a stand-in for the
    # function that starts uv. A real file that can't be run differs between systems.
    root = make_repository(tmp_path, {"page.md": "# Page\n"})

    def refuse(*_: object) -> int:
        """Stand in for ``run_unwrap_markdown``: the system refuses to start uv."""
        message = "uv: permission denied"
        raise PermissionError(message)

    monkeypatch.setattr(check_markdown, "run_unwrap_markdown", refuse)

    # Act: run with the unwrap check, the only one that uses uv.
    exit_status = check_markdown.main(
        ["--root", str(root), "--unwrap-markdown", "unwrap_markdown.py"]
    )

    # Assert: status 2, and the system's own reason, which a person needs to fix it.
    assert exit_status == 2
    assert "uv: permission denied" in capsys.readouterr().err
