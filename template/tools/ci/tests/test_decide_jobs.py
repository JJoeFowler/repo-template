"""Tests for CI's decision of which language jobs run, and its contract checks.

A language job that doesn't run is skipped, and the ``all checks`` gate passes skipped
jobs, so every way this script can wrongly say "skip" is a way for a broken repository
to go green. These tests pin down the cases the template promises. For the layout: a
placeholder folder skips, a real project runs when its files or a shared file change,
a project missing its manifest or lockfile fails, a dropped language's leftover files
fail, a code repository with ``content/`` fails, and a missing tools project fails.
For the answers: they must match the workflow, and against a base revision a language
can't be removed, the kind and license can't change, and a whole project can't vanish,
including the cases no check of the final layout alone can see.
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
TOOL_PATH: Final = Path(__file__).resolve().parents[1] / "decide_jobs.py"
_SPECIFICATION = importlib.util.spec_from_file_location("decide_jobs", TOOL_PATH)
if _SPECIFICATION is None or _SPECIFICATION.loader is None:
    raise ImportError(name=TOOL_PATH.stem, path=str(TOOL_PATH))

# mypy can't see what the loading below gives, and would accept any use of it. This
# import shows it the script's real types, and never runs.
if TYPE_CHECKING:
    import decide_jobs
else:
    decide_jobs = importlib.util.module_from_spec(_SPECIFICATION)
    sys.modules["decide_jobs"] = decide_jobs
    _SPECIFICATION.loader.exec_module(decide_jobs)

# Every repository has its tools project; the cases below add to this.
TOOLS: Final = ["tools/pyproject.toml", "tools/uv.lock"]
PYTHON_PROJECT: Final = [
    "python/README.md",
    "python/pyproject.toml",
    "python/uv.lock",
    "python/src/example/__init__.py",
]

CSHARP_PROJECT: Final = [
    "csharp/README.md",
    "csharp/global.json",
    "csharp/Example.slnx",
    "csharp/src/Example/Example.csproj",
    "csharp/src/Example/packages.lock.json",
]

POWERSHELL_PROJECT: Final = [
    "powershell/README.md",
    "powershell/PSScriptAnalyzerSettings.psd1",
    "powershell/src/Example.psm1",
    "powershell/tests/Example.Tests.ps1",
]


@pytest.fixture(autouse=True)
def isolated_environment(
    tmp_path_factory: pytest.TempPathFactory, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Keep the computer's own Git settings and CI's outputs file away from every test.

    A developer's settings, such as signing every commit, would otherwise break the
    repositories the tests make. A test run inside CI would also write its answers into
    the real step's outputs.
    """
    empty_configuration = tmp_path_factory.mktemp("git") / "empty-config"
    empty_configuration.touch()
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(empty_configuration))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.delenv("GITHUB_OUTPUT", raising=False)


def test_placeholder_folder_skips_its_job_without_error() -> None:
    """A chosen language whose folder holds only its README has no project yet.

    This is every new repository's state, so it must pass, not fail, and its job
    must not run, since there is nothing to check.
    """
    # Arrange: a Python repository whose folder holds only its README, which is all a
    # new repository has. Python was chosen, so a rule that looks only at the answers
    # would expect a project.
    tracked_files = [*TOOLS, "python/README.md"]

    # Act: decide for a change to that README. It's inside the language's own folder, so
    # a real project would run for it, and only the missing project can explain a skip.
    decision = decide_jobs.decide(
        tracked_files, "code", ["python"], ["python/README.md"]
    )

    # Assert: no error, and the job is skipped. Both matter: an error would make every
    # new repository start red, and running would fail on a project that isn't there.
    assert decision.errors == []
    assert decision.jobs_to_run["python"] is False


# The first six could change what the Python project does or what its tests read, so
# skipping them could hide a failure. The last three can't: prose outside the project,
# and another language's folder. Each kind of path has one case.
@pytest.mark.parametrize(
    ("changed_path", "expected_to_run"),
    [
        pytest.param("python/src/example/__init__.py", True, id="own-folder"),
        pytest.param("cases/shared-data.json", True, id="shared-data"),
        pytest.param(".gitattributes", True, id="repository-setting"),
        pytest.param("docs/examples/data.json", True, id="docs-data"),
        pytest.param("content/maps/world.png", True, id="content-asset"),
        pytest.param("python/README.md", True, id="own-readme"),
        pytest.param("README.md", False, id="root-markdown"),
        pytest.param("docs/style/python.md", False, id="docs-markdown"),
        pytest.param("typescript/src/index.ts", False, id="other-language"),
    ],
)
def test_real_project_runs_for_its_own_and_shared_changes_only(
    changed_path: str, expected_to_run: bool
) -> None:
    """A project's job runs for changes that could affect it, and only those.

    Any file outside the language folders that isn't Markdown, such as test data two
    packages read or a data file in docs/, runs every language, because the script
    can't tell which one reads it. Markdown outside the language folders is prose,
    and another language's folder isn't this one's: the layout rule in
    CONTRIBUTING_AI.md says a project never reads either.
    """
    # Arrange: a complete Python project, so it can run, beside a TypeScript
    # placeholder, so there is another language's folder that a change can be in.
    tracked_files = [*TOOLS, *PYTHON_PROJECT, "typescript/README.md"]

    # Act: decide for one changed path and nothing else, so that this path alone
    # explains the answer.
    decision = decide_jobs.decide(
        tracked_files, "code", ["python", "typescript"], [changed_path]
    )

    # Assert: Python runs exactly when the path could affect it. The cases that must not
    # run rule out running for everything, and those that must rule out looking only at
    # python/. An error would hide the decision, so there must be none.
    assert decision.errors == []
    assert decision.jobs_to_run["python"] is expected_to_run


def test_manual_run_runs_every_language_with_a_project() -> None:
    """A manual run has no list of changes, so it checks every existing project.

    The Actions tab's "Run workflow" button is how the maintainer reruns everything;
    a placeholder still has nothing to run.
    """
    # Arrange: a real C# project and a PowerShell placeholder, so that running every
    # chosen language and running every language with a project give different answers.
    tracked_files = [*TOOLS, *CSHARP_PROJECT, "powershell/README.md"]

    # Act: pass None for the changed files, which is what a manual run has. An empty
    # list would mean something else: that nothing changed.
    decision = decide_jobs.decide(tracked_files, "code", ["csharp", "powershell"], None)

    # Assert: C# runs, although no change was named, and PowerShell doesn't, because it
    # has nothing to run. The solution's name has to come along, since every dotnet
    # command needs it.
    assert decision.errors == []
    assert decision.jobs_to_run == {
        "python": False,
        "typescript": False,
        "csharp": True,
        "powershell": False,
    }
    assert decision.csharp_solution == "Example.slnx"


# Examples of files whose loss could make a project look like none, or leave it
# untested: the manifest and lockfile for Python, the solution and lockfile for C#, and
# the tests for PowerShell, which has neither.
@pytest.mark.parametrize(
    ("language", "tracked_project", "deleted_path", "expected_message"),
    [
        pytest.param(
            "python",
            PYTHON_PROJECT,
            "python/pyproject.toml",
            "python/pyproject.toml",
            id="python-manifest",
        ),
        pytest.param(
            "python",
            PYTHON_PROJECT,
            "python/uv.lock",
            "python/uv.lock",
            id="python-lock",
        ),
        pytest.param(
            "csharp",
            CSHARP_PROJECT,
            "csharp/Example.slnx",
            "one solution file",
            id="csharp-solution",
        ),
        pytest.param(
            "csharp",
            CSHARP_PROJECT,
            "csharp/src/Example/packages.lock.json",
            "packages.lock.json",
            id="csharp-lock",
        ),
        pytest.param(
            "powershell",
            POWERSHELL_PROJECT,
            "powershell/tests/Example.Tests.ps1",
            "Pester test",
            id="powershell-tests",
        ),
    ],
)
def test_project_missing_a_required_file_fails_instead_of_skipping(
    language: str,
    tracked_project: list[str],
    deleted_path: str,
    expected_message: str,
) -> None:
    """Deleting or renaming a project's manifest, lockfile, or tests is an error.

    Before this rule, a missing manifest meant "no project", the job was skipped,
    and the gate went green with the code untested.
    """
    # Arrange: a complete project with one required file taken away. The rest stays, so
    # it's clearly a damaged project and not a placeholder.
    tracked_files = [
        *TOOLS,
        *(path for path in tracked_project if path != deleted_path),
    ]

    # Act: decide for a change inside the language's folder, so that skipping can't be
    # excused by nothing having changed there.
    decision = decide_jobs.decide(
        tracked_files, "code", [language], [f"{language}/anything"]
    )

    # Assert: exactly one error, which names what is missing. The job doesn't run
    # either, but that alone would look like a skip and pass, so the error is what
    # matters.
    assert len(decision.errors) == 1
    assert expected_message in decision.errors[0]
    assert decision.jobs_to_run[language] is False


def test_two_solutions_in_csharp_folder_fail() -> None:
    """Every dotnet command is given the one solution, so two is ambiguous.

    Choosing one would leave whatever is only in the other unbuilt and untested, with CI
    still green.
    """
    # Arrange: a complete C# project with a second solution next to the first. The two
    # have different extensions, .slnx and .sln, so looking for only one kind would miss
    # it.
    tracked_files = [*TOOLS, *CSHARP_PROJECT, "csharp/Other.sln"]

    # Act: decide for a C# change, since that is when a solution has to be chosen.
    decision = decide_jobs.decide(tracked_files, "code", ["csharp"], ["csharp/x.cs"])

    # Assert: one error that names both files, so a person can see which to remove.
    # Picking either one quietly would give no error.
    assert len(decision.errors) == 1
    assert "Example.slnx" in decision.errors[0]
    assert "Other.sln" in decision.errors[0]


def test_files_of_a_language_dropped_from_the_answers_fail() -> None:
    """Languages can only be added: a dropped language's code would go unchecked.

    An update with a shorter languages answer removes the language's CI job but
    leaves its code, so the files' presence without the answer must fail.
    """
    # Arrange: a complete C# project in a repository whose answers list only Python.
    # Python is just a placeholder, so nothing else here can cause an error.
    tracked_files = [*TOOLS, "python/README.md", *CSHARP_PROJECT]

    # Act: decide for a change to the root README, which has nothing to do with C#. The
    # leftover code must be reported whatever the change is, or it could stay unnoticed.
    decision = decide_jobs.decide(tracked_files, "code", ["python"], ["README.md"])

    # Assert: one error that names the folder and points to the section on adding a
    # language back, which is the way out.
    assert len(decision.errors) == 1
    assert "csharp/ holds files" in decision.errors[0]
    assert "Adding a language" in decision.errors[0]


def test_content_folder_in_a_code_repository_fails() -> None:
    """A repository's kind is fixed, so content/ in a code repository is a mistake.

    The kind decides the license: writing in a documentation repository can be reserved,
    but a code repository is all under MIT.
    """
    # Arrange: a code repository with one file in content/, the smallest thing that
    # breaks the rule, and no languages, so nothing else can fail.
    tracked_files = [*TOOLS, "content/notes.md"]

    # Act: decide for a change to that same file, as the pull request that adds it
    # would.
    decision = decide_jobs.decide(tracked_files, "code", [], ["content/notes.md"])

    # Assert: exactly one error, about content/. None would let writing into a
    # repository whose license gives everything away.
    assert len(decision.errors) == 1
    assert "content/ holds files" in decision.errors[0]


def test_missing_tools_project_fails() -> None:
    """The repository tools are never optional, so their project must exist.

    They check the Markdown and make this very decision. Without them those checks
    couldn't run, in any kind of repository.
    """
    # Arrange: the tools' manifest without its lockfile. One of the two is still there,
    # so looking only for the folder or the manifest would find nothing wrong.
    tracked_files = ["tools/pyproject.toml"]

    # Act: decide for the plainest repository there is, documentation with no languages,
    # because even that one needs the tools.
    decision = decide_jobs.decide(tracked_files, "documentation", [], [])

    # Assert: the exact message, since it has to say both which file is missing and why
    # a repository without code needs it.
    assert decision.errors == [
        "tools/uv.lock is missing: the repository tools are needed by every repository."
    ]


def test_solution_with_an_unsafe_name_fails() -> None:
    """The solution's name is passed to dotnet and written to the step's outputs.

    A name starting with a hyphen would be read as an option, and one with a line
    break would corrupt the outputs file, so only plain names are accepted.
    """
    # Arrange: a complete C# project whose one solution starts with a hyphen. There is
    # still exactly one, so only its name can be the problem.
    tracked_files = [
        *TOOLS,
        *(path for path in CSHARP_PROJECT if path != "csharp/Example.slnx"),
        "csharp/-Example.slnx",
    ]

    # Act: decide for a C# change, since that is when the name would be passed on.
    decision = decide_jobs.decide(tracked_files, "code", ["csharp"], ["csharp/x.cs"])

    # Assert: one error that names the file, and an empty solution. The second part
    # matters most: with an error alone, the unsafe name could still reach the step's
    # outputs.
    assert len(decision.errors) == 1
    assert "'-Example.slnx'" in decision.errors[0]
    assert decision.csharp_solution == ""


def answers_text(kind: str, license_answer: str, languages: list[str]) -> str:
    """Write an answers file as Copier does, for the tests.

    Args:
        kind: The ``repo_kind`` answer.
        license_answer: The ``license`` answer.
        languages: The ``languages`` answer.

    Returns:
        The file's text, with a comment and the template's version lines.

    """
    language_lines = "".join(f"- {language}\n" for language in languages)
    return (
        "# Written by Copier.\n_commit: v0.1.0\n_src_path: gh:example/template\n"
        f"languages:{' []' if not languages else ''}\n{language_lines}"
        f"license: {license_answer}\nrepo_kind: {kind}\n"
    )


def test_answers_are_read_from_the_file_copier_writes() -> None:
    """The three answers come out of an answers file in Copier's own layout.

    Every other rule compares these answers with something, so a wrong reading would
    make all of them check the wrong thing.
    """
    # Arrange: a file with the parts Copier adds around the answers, a comment and its
    # own version lines, and a language list that isn't empty. The three values differ
    # from the most common ones, so a default can't pass for an answer that was read.
    copier_text = answers_text("documentation", "content-reserved", ["python"])

    # Act: read it as the script reads the repository's own answers file.
    answers = decide_jobs.parse_answers(copier_text)

    # Assert: exactly the three answers, with the list as a tuple. A mix-up between
    # them, or an extra value taken from Copier's own lines, would show here.
    assert answers == decide_jobs.Answers(
        "documentation", "content-reserved", ("python",)
    )


# Each case breaks the file in one way: YAML that can't be read, three kinds of YAML for
# which PyYAML raises Python's own errors instead of its own, YAML that isn't a list of
# answers, a value outside the choices, an answer left out, a license that kind can't
# have, and something given twice, where YAML would quietly keep one.
@pytest.mark.parametrize(
    ("bad_text", "expected_message"),
    [
        pytest.param("languages: [python", "isn't valid YAML", id="not-yaml"),
        pytest.param("? [a, b]\n: c\n", "isn't valid YAML", id="list-as-a-key"),
        pytest.param("when: 2026-13-45\n", "isn't valid YAML", id="impossible-date"),
        pytest.param("on: !!bool maybe\n", "isn't valid YAML", id="not-yes-or-no"),
        pytest.param("- just\n- a list\n", "doesn't hold", id="not-a-mapping"),
        pytest.param(
            "repo_kind: library\nlicense: mit\nlanguages: []\n",
            "repo_kind is 'library'",
            id="unknown-kind",
        ),
        pytest.param(
            "repo_kind: code\nlicense: mit\nlanguages: [rust]\n",
            "languages is ['rust']",
            id="unknown-language",
        ),
        pytest.param(
            "repo_kind: code\nlanguages: []\n", "license is None", id="no-license"
        ),
        pytest.param(
            "repo_kind: code\nlicense: content-reserved\nlanguages: []\n",
            "only a documentation repository",
            id="reserved-code-repository",
        ),
        pytest.param(
            "repo_kind: code\nlicense: mit\nlanguages: [python, python]\n",
            "names a language twice",
            id="repeated-language",
        ),
        pytest.param(
            "repo_kind: code\nlicense: mit\nlanguages: []\nlicense: mit\n",
            "appears twice",
            id="repeated-key",
        ),
    ],
)
def test_unusable_answers_are_refused(bad_text: str, expected_message: str) -> None:
    """A malformed answers file is an error, never treated as "no answers".

    An empty reading would look like a repository with no languages, and CI would skip
    every language job and pass.
    """
    # Arrange: nothing to add, since the table holds the whole text.

    # Act and Assert: reading the text raises the error made for this, with a message
    # that says what is wrong. Any other error would be a crash, and returning something
    # would let CI go on with answers nobody gave.
    with pytest.raises(decide_jobs.AnswersError) as error_information:
        decide_jobs.parse_answers(bad_text)

    assert expected_message in str(error_information.value)


def test_workflow_rendered_for_other_answers_fails() -> None:
    """A workflow left behind by a half-applied update doesn't match the answers.

    The workflow's jobs come from the answers it was rendered with; if the answers
    file moved on without it, a language could have no job.
    """
    # Arrange: answers that list C#, and a workflow made before C# was added, so C# has
    # no job. The kind and license agree, so only the languages differ.
    answers = decide_jobs.Answers("code", "mit", ("python", "csharp"))
    workflow = decide_jobs.Answers("code", "mit", ("python",))

    # Act: compare the two directly. No base commit is needed to see this, so nothing
    # else is involved.
    errors = decide_jobs.workflow_mismatch_errors(answers, workflow)

    # Assert: one error that shows the languages the answers list. More than one would
    # mean that parts that agree were reported too.
    assert len(errors) == 1
    assert "['python', 'csharp']" in errors[0]


# One allowed change, adding a language, and four refused ones: an empty language
# removed, the kind changed, the license changed, and a project deleted down to its
# placeholder.
@pytest.mark.parametrize(
    ("base", "now", "base_files", "files_now", "expected_messages"),
    [
        pytest.param(
            decide_jobs.Answers("code", "mit", ("python",)),
            decide_jobs.Answers("code", "mit", ("python", "csharp")),
            [*TOOLS, "python/README.md"],
            [*TOOLS, "python/README.md", "csharp/README.md"],
            [],
            id="language-added",
        ),
        pytest.param(
            decide_jobs.Answers("code", "mit", ("python",)),
            decide_jobs.Answers("code", "mit", ()),
            [*TOOLS, "python/README.md"],
            [*TOOLS],
            ["no longer lists python"],
            id="empty-language-removed",
        ),
        pytest.param(
            decide_jobs.Answers("code", "mit", ("python", "typescript")),
            decide_jobs.Answers("documentation", "mit", ("python", "typescript")),
            [*TOOLS, *PYTHON_PROJECT],
            [*TOOLS, *PYTHON_PROJECT],
            ["kind changed from code to documentation"],
            id="kind-changed-with-valid-layout",
        ),
        pytest.param(
            decide_jobs.Answers("documentation", "content-reserved", ()),
            decide_jobs.Answers("documentation", "mit", ()),
            [*TOOLS],
            [*TOOLS],
            ["license answer changed from content-reserved to mit"],
            id="license-changed",
        ),
        pytest.param(
            decide_jobs.Answers("code", "mit", ("python",)),
            decide_jobs.Answers("code", "mit", ("python",)),
            [*TOOLS, *PYTHON_PROJECT],
            [*TOOLS, "python/README.md"],
            ["python/ held a project before this change"],
            id="project-deleted-to-placeholder",
        ),
    ],
)
def test_transition_from_the_base_allows_only_additions(
    base: decide_jobs.Answers,
    now: decide_jobs.Answers,
    base_files: list[str],
    files_now: list[str],
    expected_messages: list[str],
) -> None:
    """Against the base revision, answers may gain a language and nothing else.

    Three of these cases leave a layout that is valid on its own, which is why the
    check needs the base: a repository that dropped an empty language looks like a
    new one, a changed kind can keep every file, and a deleted project looks like a
    placeholder that never had one.
    """
    # Arrange: nothing to add, since the table holds both states.

    # Act: compare the two. This is the check that needs both, since most of these
    # repositories look fine if only the newer one is seen.
    errors = decide_jobs.transition_errors(base, now, base_files, files_now)

    # Assert: the expected errors, in order, and no others. The added language must give
    # none, which rules out refusing every change.
    assert len(errors) == len(expected_messages)
    for error, expected_message in zip(errors, expected_messages, strict=True):
        assert expected_message in error


# The MIT License's text after its copyright line, as the template writes it, typed
# out here rather than taken from the script, so the tests check the script against
# the real license.
MIT_BODY: Final = """\
Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

MIT_LICENSE: Final = "MIT License\n\nCopyright (c) 2026 A. Maintainer\n\n" + MIT_BODY

# The template's content-reserved format, as LICENSE.jinja renders it.
RESERVED_LICENSE: Final = (
    "This repository is in two parts, under different terms.\n\n"
    "1. The writing and other original material in the content/ folder\n\n"
    "Copyright (c) 2026 A. Maintainer. All rights reserved.\n\n"
    "No license is granted to copy, modify, publish, or distribute the material in\n"
    "content/, in whole or in part, except as copyright law allows without one. The\n"
    "MIT License below does not apply to it.\n\n"
    "2. The repository's own material outside content/\n\n" + MIT_LICENSE
)


# Four files that agree with their answer, one of them wrapped differently and one with
# a misleading copyright line; two that belong to the other answer; three that aren't
# the whole license; and a missing file for each answer.
@pytest.mark.parametrize(
    ("license_answer", "license_text", "expected_messages"),
    [
        pytest.param("mit", MIT_LICENSE, [], id="mit"),
        pytest.param(
            "mit",
            MIT_LICENSE.replace("A. Maintainer", "A. Maintainer. All rights reserved."),
            [],
            id="mit-with-a-reserved-copyright-line",
        ),
        pytest.param(
            "mit",
            MIT_LICENSE.replace("\n", "\r\n").replace("copy\r\nof", "copy of"),
            [],
            id="mit-wrapped-differently-with-crlf",
        ),
        pytest.param(
            "content-reserved", RESERVED_LICENSE, [], id="reserved-and-says-so"
        ),
        pytest.param(
            "mit",
            RESERVED_LICENSE,
            ["reserves the writing in content/, but the license answer is mit"],
            id="mit-answer-but-reserved-file",
        ),
        pytest.param(
            "content-reserved",
            MIT_LICENSE,
            ["doesn't reserve the writing in content/"],
            id="reserved-answer-but-mit-file",
        ),
        pytest.param(
            "mit",
            "MIT License\n\nPermission is hereby granted, free of charge.\n",
            ["doesn't hold the MIT License's whole grant"],
            id="mit-grant-phrase-only",
        ),
        pytest.param(
            "content-reserved",
            RESERVED_LICENSE.replace("NONINFRINGEMENT", "TITLE"),
            ["doesn't hold the MIT License's whole grant"],
            id="reserved-with-an-altered-disclaimer",
        ),
        pytest.param(
            "content-reserved",
            "Some other terms.\n",
            [
                "doesn't hold the MIT License's whole grant",
                "doesn't reserve the writing in content/",
            ],
            id="reserved-but-neither",
        ),
        pytest.param("mit", None, ["is missing"], id="mit-no-file"),
        pytest.param("content-reserved", None, ["is missing"], id="reserved-no-file"),
    ],
)
def test_license_file_must_agree_with_the_license_answer(
    license_answer: str, license_text: str | None, expected_messages: list[str]
) -> None:
    """LICENSE must be in the format its answer calls for, in either direction.

    LICENSE is written once and never updated, so an adopted repository, or a hand
    edit, could leave it saying something other than what CONTRIBUTING.md and the
    README tell contributors. Both of the template's formats carry the whole MIT
    License, so the check can't rest on the MIT text alone: what tells them apart is
    the reservation of content/. A copyright line saying "All rights reserved" is
    ordinary in an MIT file and must not count as that reservation, and a phrase from
    the MIT License isn't the license.
    """
    # Arrange: a documentation repository, the only kind that may have either license,
    # so every case in the table is a possible one.
    answers = decide_jobs.Answers("documentation", license_answer, ())

    # Act: check the license text against the answer directly, without any files, so
    # that nothing but the text and the answer can matter.
    errors = decide_jobs.license_errors(answers, license_text)

    # Assert: the expected errors, in order, and no others. The four good files must
    # give none: a check that is too strict would fail on another line width or Windows
    # line endings.
    assert len(errors) == len(expected_messages)
    for error, expected_message in zip(errors, expected_messages, strict=True):
        assert expected_message in error


# Git refuses to commit without a name and an address, and the tests read no settings.
GIT_IDENTITY: Final = ["-c", "user.name=Tests", "-c", "user.email=tests@example.com"]


def git(repository: Path, *arguments: str) -> str:
    """Run a Git command in a repository and return its standard output.

    Args:
        repository: The repository's root.
        *arguments: The Git subcommand and its arguments.

    Returns:
        What Git printed on standard output.

    Raises:
        subprocess.CalledProcessError: If Git fails.

    """
    # S603, S607: Git from PATH, as the script itself runs it, with no shell.
    completed_process = subprocess.run(  # noqa: S603
        ["git", *GIT_IDENTITY, *arguments],  # noqa: S607
        cwd=repository,
        capture_output=True,
        text=True,
        check=True,
    )
    return completed_process.stdout


def commit_files(repository: Path, files: dict[str, str | None], message: str) -> str:
    """Write or delete files in a Git repository, commit, and return the commit.

    Args:
        repository: The repository's root; initialized on first use.
        files: Each path and its new text, or None to delete it.
        message: The commit message.

    Returns:
        The new commit's SHA.

    """
    if not (repository / ".git").exists():
        git(repository, "init", "--quiet")

    for relative_path, text in files.items():
        file_path = repository / relative_path
        if text is None:
            file_path.unlink()
        else:
            file_path.parent.mkdir(parents=True, exist_ok=True)
            file_path.write_text(text, encoding="utf-8")

    git(repository, "add", "--all")
    git(repository, "commit", "--quiet", "-m", message)
    return git(repository, "rev-parse", "HEAD").strip()


def run_command_line(
    repository: Path,
    monkeypatch: pytest.MonkeyPatch,
    languages: list[str],
    event: str,
    base_revision: str,
) -> tuple[int, list[str]]:
    """Run the command line in a repository, as the workflow's step does.

    Args:
        repository: The repository's root.
        monkeypatch: Used to set the working directory and the outputs file.
        languages: The languages the workflow was rendered for.
        event: The event name to pass.
        base_revision: The base revision to pass.

    Returns:
        The exit status, and the lines written to the outputs file.

    """
    output_path = repository / ".git" / "github-output"
    output_path.unlink(missing_ok=True)
    monkeypatch.setenv("GITHUB_OUTPUT", str(output_path))
    monkeypatch.chdir(repository)
    exit_status = decide_jobs.main(
        [
            "--kind",
            "code",
            "--license",
            "mit",
            "--languages",
            *languages,
            "--event",
            event,
            "--base-revision",
            base_revision,
        ]
    )
    outputs = (
        output_path.read_text(encoding="utf-8").splitlines()
        if output_path.exists()
        else []
    )
    return exit_status, outputs


# A small repository that passes every check: Python only, with a complete project. The
# script looks only at the names of most files, so their contents are a placeholder;
# the answers and the license are read, so those are real.
PYTHON_REPOSITORY: Final[dict[str, str | None]] = {
    ".copier-answers.yml": answers_text("code", "mit", ["python"]),
    **dict.fromkeys([*TOOLS, *PYTHON_PROJECT], "x\n"),
    "LICENSE": MIT_LICENSE,
}


def test_command_line_runs_a_changed_project_and_writes_outputs(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A pull request that changes Python code runs the Python job.

    The workflow reads ``<language>=true|false`` and ``csharp_solution`` from the
    file named by ``GITHUB_OUTPUT``; the changed files come from Git, compared with
    the base revision.
    """
    # Arrange: a complete Python repository, then a commit that changes one line of its
    # code. Both are real Git commits, because the script finds the changed files with
    # Git.
    base_revision = commit_files(tmp_path, PYTHON_REPOSITORY, "base")
    commit_files(tmp_path, {"python/src/example/__init__.py": "y\n"}, "change")

    # Act: run as for a pull request against the first commit, the most common way CI
    # starts.
    exit_status, outputs = run_command_line(
        tmp_path, monkeypatch, ["python"], "pull_request", base_revision
    )

    # Assert: success, and the lines the workflow reads: Python runs and C# doesn't. The
    # solution's line is there though it's empty, since the workflow reads it either
    # way.
    assert exit_status == 0
    assert "python=true" in outputs
    assert "csharp=false" in outputs
    assert "csharp_solution=" in outputs


def test_command_line_skips_languages_for_a_prose_only_change(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A change to root Markdown alone runs no language job.

    The language jobs are the slow ones, and prose can't break them. This is the saving
    that makes deciding worthwhile at all.
    """
    # Arrange: the same complete Python repository, then a commit that adds only a root
    # README. The project is there to run, so skipping it is a decision.
    base_revision = commit_files(tmp_path, PYTHON_REPOSITORY, "base")
    commit_files(tmp_path, {"README.md": "# Readme\n"}, "docs")

    # Act: run as for a push, the other event that has a base, so both events are
    # covered.
    exit_status, outputs = run_command_line(
        tmp_path, monkeypatch, ["python"], "push", base_revision
    )

    # Assert: success, and Python is skipped. Together with the test above, this shows
    # that the answer follows the change and isn't always the same.
    assert exit_status == 0
    assert "python=false" in outputs


# The two runs that have nothing to compare with: one started by hand, and the first
# push of a branch, for which GitHub gives a base of 40 zeros.
@pytest.mark.parametrize(
    ("event", "base_revision"),
    [
        pytest.param("workflow_dispatch", "", id="manual"),
        pytest.param("push", "0" * 40, id="first-push"),
    ],
)
def test_command_line_runs_every_project_when_there_is_no_base(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, event: str, base_revision: str
) -> None:
    """With no change to list, every project runs, rather than none.

    A missing list must never be read as "nothing changed".
    """
    # Arrange: a Python repository with a single commit, which is all that exists on a
    # first push.
    commit_files(tmp_path, PYTHON_REPOSITORY, "setup")

    # Act: run with this case's event and no commit to compare with.
    exit_status, outputs = run_command_line(
        tmp_path, monkeypatch, ["python"], event, base_revision
    )

    # Assert: success, and Python runs. Reading the missing list as an empty one would
    # also succeed, but with Python skipped.
    assert exit_status == 0
    assert "python=true" in outputs


def test_command_line_fails_when_an_update_drops_a_language(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Dropping an empty language leaves a valid layout, and still fails.

    After the update, the answers, the workflow, and the files all agree with each
    other; only the comparison with the base shows a language was removed.
    """
    # Arrange: a repository with Python and an empty C#, then a commit that removes
    # C# from the answers and deletes its placeholder, as a copier update would.
    base_revision = commit_files(
        tmp_path,
        {
            **PYTHON_REPOSITORY,
            ".copier-answers.yml": answers_text("code", "mit", ["python", "csharp"]),
            "csharp/README.md": "x\n",
        },
        "base",
    )
    commit_files(
        tmp_path,
        {
            ".copier-answers.yml": answers_text("code", "mit", ["python"]),
            "csharp/README.md": None,
        },
        "drop csharp",
    )

    # Act: run as for a pull request, with the workflow made for Python alone, as the
    # update would have left it. Nothing in the newer commit is inconsistent.
    exit_status, _ = run_command_line(
        tmp_path, monkeypatch, ["python"], "pull_request", base_revision
    )

    # Assert: status 1, which means that a rule was broken. Looking only at the newer
    # commit would give 0, and so would a run that couldn't read the base's answers and
    # carried on.
    assert exit_status == 1


def test_command_line_fails_when_answers_and_workflow_disagree(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Answers changed without the workflow fail, even on a manual run.

    The language that is in one but not the other would have no job, and nothing would
    say that it isn't being checked.
    """
    # Arrange: answers that list Python and TypeScript, with no typescript/ folder,
    # because leftover files would fail the layout check and hide whether this one
    # works.
    commit_files(
        tmp_path,
        {
            **PYTHON_REPOSITORY,
            ".copier-answers.yml": answers_text(
                "code", "mit", ["python", "typescript"]
            ),
        },
        "setup",
    )

    # Act: run by hand, where there is no base, with a workflow made for Python alone.
    # This shows that the check doesn't depend on a comparison.
    exit_status, _ = run_command_line(
        tmp_path, monkeypatch, ["python"], "workflow_dispatch", ""
    )

    # Assert: status 1, a broken rule. TypeScript has no job in that workflow, so status
    # 0 would mean that its code never gets checked.
    assert exit_status == 1


def test_command_line_cannot_run_without_the_base_commit(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A base revision that isn't in the checkout stops the run with status 2.

    Carrying on without it would silently skip the transition checks.
    """
    # Arrange: a repository that is fine by itself, so that nothing but the missing base
    # can stop the run.
    commit_files(tmp_path, PYTHON_REPOSITORY, "setup")

    # Act: run as for a pull request against 40 ones, which has the form of a commit but
    # doesn't exist. A shallow checkout, without the older history, looks the same.
    exit_status, _ = run_command_line(
        tmp_path, monkeypatch, ["python"], "pull_request", "1" * 40
    )

    # Assert: status 2, which means that the script couldn't do its work. Status 1 would
    # blame the change, and 0 would let it through unchecked.
    assert exit_status == 2


def test_command_line_shows_earlier_problems_when_the_base_cannot_be_used(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """A base that can't be used doesn't hide the problems found before it.

    The checks of the answers and ``LICENSE`` need no base. If the run showed only the
    base, the person would repair that and then meet the other problem on the next run.
    """
    # Arrange: a repository whose LICENSE is missing, a problem that is found before the
    # script looks at the base.
    commit_files(tmp_path, {**PYTHON_REPOSITORY, "LICENSE": "x\n"}, "setup")
    commit_files(tmp_path, {"LICENSE": None}, "remove the license")

    # Act: run as for a pull request against a commit that doesn't exist.
    exit_status, outputs = run_command_line(
        tmp_path, monkeypatch, ["python"], "pull_request", "1" * 40
    )

    # Assert: both problems are shown as errors. The status is still 2 and there is no
    # decision, because the comparison with the base was never made.
    output = capsys.readouterr().out
    assert f"::error::The base commit {'1' * 40} isn't available" in output
    assert "::error::LICENSE is missing" in output
    assert exit_status == 2
    assert outputs == []


def test_command_line_accepts_a_repository_adopting_the_template(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A base with no answers file is an adoption, with nothing to compare.

    Existing repositories can start using the template, and their first pull request
    must be able to pass.
    """
    # Arrange: a repository that had only a README, then a commit that adds everything
    # from the template, including the answers file, as adoption does.
    base_revision = commit_files(tmp_path, {"README.md": "# Old\n"}, "before")
    commit_files(tmp_path, PYTHON_REPOSITORY, "adopt the template")

    # Act: run as for the pull request that adopts the template, whose base has no
    # answers at all.
    exit_status, outputs = run_command_line(
        tmp_path, monkeypatch, ["python"], "pull_request", base_revision
    )

    # Assert: success, and Python runs, since its project is new in this change.
    # Refusing here would make adoption impossible.
    assert exit_status == 0
    assert "python=true" in outputs


# A pull request with no base or an all-zero one, and a push with no base or a shortened
# one. The one allowed case, a push from all zeros, is in the test above on runs with no
# base.
@pytest.mark.parametrize(
    ("event", "base_revision"),
    [
        pytest.param("pull_request", "", id="pull-request-empty"),
        pytest.param("pull_request", "0" * 40, id="pull-request-zeros"),
        pytest.param("push", "", id="push-empty"),
        pytest.param("push", "abc123", id="push-short-sha"),
    ],
)
def test_command_line_refuses_a_missing_base_except_on_a_first_push(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, event: str, base_revision: str
) -> None:
    """Only a push whose base is all zeros is a first push; nothing else is.

    A pull request always has a base, so an empty or zero one means the workflow is
    wired wrong, and treating it as a first push would skip every transition check.
    """
    # Arrange: a repository that would pass every rule, so a refusal can only be about
    # the base.
    commit_files(tmp_path, PYTHON_REPOSITORY, "setup")

    # Act: run with this case's event and a base that can't be used.
    exit_status, outputs = run_command_line(
        tmp_path, monkeypatch, ["python"], event, base_revision
    )

    # Assert: the script reports that it can't run and writes no decision. An output
    # file with any answer in it could be taken for a real one.
    assert exit_status == 2
    assert outputs == []


# Answers that differ from PYTHON_REPOSITORY's in all three ways an update must not
# change: another kind, another license, and no Python.
DOCUMENTATION_ANSWERS: Final = answers_text("documentation", "content-reserved", [])


# Two kinds of damage, text that isn't YAML and a byte that isn't UTF-8, each followed
# by an honest repair and by a change that uses the damage to get around the rules.
@pytest.mark.parametrize(
    "damaged_answers",
    [
        pytest.param(b"repo_kind: [broken\n", id="not-yaml"),
        pytest.param(b"\xff\n", id="not-utf-8"),
    ],
)
@pytest.mark.parametrize(
    ("final_answers", "final_files", "expected_status"),
    [
        pytest.param(
            answers_text("code", "mit", ["python"]),
            {},
            0,
            id="answers-restored",
        ),
        pytest.param(
            DOCUMENTATION_ANSWERS,
            {
                "LICENSE": RESERVED_LICENSE,
                "content/notes.md": "# Notes\n",
                "python/README.md": None,
                **dict.fromkeys(["python/pyproject.toml", "python/uv.lock"]),
                "python/src/example/__init__.py": None,
            },
            1,
            id="answers-replaced",
        ),
    ],
)
def test_command_line_compares_with_the_last_usable_answers_after_damage(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    damaged_answers: bytes,
    final_answers: str,
    final_files: dict[str, str | None],
    expected_status: int,
) -> None:
    """Damaging the answers file can't be used to slip past the rules.

    A valid Python repository's answers file is broken in one commit, and a later
    change compares with that broken base. Restoring the same answers is a repair and
    passes; replacing them with another kind, license, and no languages, while
    deleting the Python project, must fail as it would have from the valid base.
    """
    # Arrange: three commits: a good repository, then the answers file broken, then this
    # case's change. The base will be the broken one, which has no answers to compare
    # with.
    commit_files(tmp_path, PYTHON_REPOSITORY, "setup")
    (tmp_path / ".copier-answers.yml").write_bytes(damaged_answers)
    git(tmp_path, "commit", "--quiet", "--all", "-m", "damage")
    damaged_revision = git(tmp_path, "rev-parse", "HEAD").strip()

    final_languages = decide_jobs.parse_answers(final_answers).languages
    commit_files(
        tmp_path, {".copier-answers.yml": final_answers, **final_files}, "change"
    )

    # Act: run with the workflow as the final answers would make it, so the workflow and
    # the answers agree, and only the history can show what was lost.
    monkeypatch.chdir(tmp_path)
    answers = decide_jobs.parse_answers(final_answers)
    exit_status = decide_jobs.main(
        [
            "--kind",
            answers.kind,
            "--license",
            answers.license,
            "--languages",
            *final_languages,
            "--event",
            "pull_request",
            "--base-revision",
            damaged_revision,
        ]
    )

    # Assert: the repair passes and the replacement fails. Treating a broken base as an
    # adoption would pass both, and refusing every broken base would fail both.
    assert exit_status == expected_status


def test_command_line_compares_with_the_answers_before_they_were_deleted(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A base whose answers file was deleted isn't an adoption when history had one.

    Only a repository whose history never had the answers file is adopting the
    template; one that lost it compares with the last answers it had.
    """
    # Arrange: a Python and TypeScript repository, then its answers file deleted, then
    # the answers back without TypeScript, so only the history shows it was ever there.
    commit_files(
        tmp_path,
        {
            **PYTHON_REPOSITORY,
            ".copier-answers.yml": answers_text(
                "code", "mit", ["python", "typescript"]
            ),
        },
        "setup",
    )
    deleted_revision = commit_files(
        tmp_path, {".copier-answers.yml": None}, "answers deleted"
    )
    commit_files(
        tmp_path,
        {".copier-answers.yml": answers_text("code", "mit", ["python"])},
        "answers back, one language short",
    )

    # Act: run as for a pull request based on the commit without the file. Seen from
    # there, it looks just like a repository adopting the template.
    exit_status, _ = run_command_line(
        tmp_path, monkeypatch, ["python"], "pull_request", deleted_revision
    )

    # Assert: a broken rule, because TypeScript is gone. A script that looks only at the
    # base would call it an adoption and pass.
    assert exit_status == 1


def test_command_line_refuses_a_merge_commit_built_on_another_base(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A pull request run must compare with the base its merge commit is built on.

    GitHub checks out a merge commit whose first parent is the base. If the run's
    base and that parent differ, the comparison would describe a different change, so
    the script stops and asks for a new run.
    """
    # Arrange: a base, a branch, and a merge commit built on an older base commit.
    older_base = commit_files(tmp_path, PYTHON_REPOSITORY, "setup")
    newer_base = commit_files(tmp_path, {"README.md": "# Readme\n"}, "main moves")
    git(tmp_path, "switch", "--quiet", "-c", "topic", older_base)
    commit_files(tmp_path, {"python/src/example/__init__.py": "y\n"}, "topic")
    git(tmp_path, "switch", "--quiet", "--detach", older_base)
    git(tmp_path, "merge", "--quiet", "--no-ff", "-m", "merge", "topic")

    # Act: run with the newer base, as happens when main moves after GitHub has built
    # the merge commit.
    exit_status, outputs = run_command_line(
        tmp_path, monkeypatch, ["python"], "pull_request", newer_base
    )

    # Assert: the script reports that it can't run and writes no decision. Going on
    # would compare two states that this merge never joined, and could report changes
    # that aren't in the pull request.
    assert exit_status == 2
    assert outputs == []


def test_command_line_cannot_run_outside_a_repository(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """A failing Git command stops the run with status 2, not a traceback.

    A traceback ends with status 1, which this script uses for a broken rule, so the
    change would be blamed for a problem with the checkout.
    """
    # Arrange: an empty folder that isn't a Git repository, so the very first Git
    # command fails.
    monkeypatch.chdir(tmp_path)

    # Act: run by hand, where there is no base, so only that first command matters.
    exit_status = decide_jobs.main(
        ["--kind", "code", "--license", "mit", "--event", "workflow_dispatch"]
    )

    # Assert: status 2, and an error GitHub shows on the run, naming what failed.
    assert exit_status == 2
    assert "::error::Git failed" in capsys.readouterr().out


# The two ways a tracked file can be unreadable: deleted from the working folder while
# Git still tracks it, and saved in an encoding other than UTF-8. "None" deletes it.
@pytest.mark.parametrize(
    "license_bytes",
    [
        pytest.param(None, id="deleted"),
        pytest.param("Copyright \u00e9".encode("latin-1"), id="not-utf-8"),
    ],
)
def test_command_line_cannot_run_when_a_file_is_unreadable(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, license_bytes: bytes | None
) -> None:
    """A tracked file that can't be read stops the run with status 2.

    Nothing is known about the file's contents, so calling it a broken rule would be a
    guess.
    """
    # Arrange: a good repository, then its LICENSE damaged without a commit, so Git
    # still lists it.
    commit_files(tmp_path, PYTHON_REPOSITORY, "setup")
    license_path = tmp_path / "LICENSE"
    if license_bytes is None:
        license_path.unlink()
    else:
        license_path.write_bytes(license_bytes)

    # Act: run by hand, where there is no base, so only the damaged file matters.
    exit_status, outputs = run_command_line(
        tmp_path, monkeypatch, ["python"], "workflow_dispatch", ""
    )

    # Assert: status 2, and no decision that a later job could act on.
    assert exit_status == 2
    assert outputs == []


def test_command_line_cannot_run_when_the_merge_parents_are_unknown(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """If Git can't list the checked-out commit's parents, the run stops.

    Those parents show whether a merge commit is built on this run's base. An empty
    answer once looked like an ordinary commit, so the check was skipped in silence.
    """
    # Arrange: a pull request that would pass, and a stand-in for run_git that fails
    # only for "rev-list", the command that lists the parents.
    base_revision = commit_files(tmp_path, PYTHON_REPOSITORY, "base")
    commit_files(tmp_path, {"README.md": "# Readme\n"}, "docs")
    real_run_git = decide_jobs.run_git

    def fail_rev_list(
        repository_root: Path, *arguments: str
    ) -> subprocess.CompletedProcess[bytes]:
        """Stand in for ``run_git``: fail for ``rev-list``, and run the rest."""
        if arguments[0] == "rev-list":
            return subprocess.CompletedProcess(["git", *arguments], 128, b"", b"broken")

        completed: subprocess.CompletedProcess[bytes] = real_run_git(
            repository_root, *arguments
        )
        return completed

    monkeypatch.setattr(decide_jobs, "run_git", fail_rev_list)

    # Act: run as for a pull request, the only event that has a merge commit.
    exit_status, outputs = run_command_line(
        tmp_path, monkeypatch, ["python"], "pull_request", base_revision
    )

    # Assert: status 2 and no decision. Status 0 would mean that the check was skipped.
    assert exit_status == 2
    assert outputs == []
