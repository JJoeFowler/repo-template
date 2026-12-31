"""Tests that the template makes working repositories and keeps them up to date.

A mistake in the template reaches every repository made from it, and a mistake in how
it updates can overwrite a repository's own work. These tests generate a repository of
each kind with Copier, check that the result is complete and passes its own Markdown
checks, gets exactly the files for the languages chosen, and then release a changed
template and update a generated repository to it, checking that shared changes arrive,
the repository's own edits survive, the files it owns outright are left alone, and a
language added later arrives with all its files.

The template is copied into a temporary Git repository and tagged there, because Copier
reads a template's versions from its Git tags; the real repository and its tags are
never touched.
"""

from __future__ import annotations

import importlib.util
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
from collections.abc import Mapping
from pathlib import Path
from typing import Final

import pytest
import yaml
from copier import run_copy, run_update

TEMPLATE_ROOT: Final = Path(__file__).resolve().parents[1]

# Folders the copy of the template leaves out: Git's own data and the caches and
# environments the development tools create, none of which belong to a release.
IGNORED_WHEN_COPYING: Final = shutil.ignore_patterns(
    ".git", ".venv", ".mypy_cache", ".pytest_cache", ".ruff_cache", "__pycache__"
)

# Answers that every generated repository gets unless a test gives its own. Neither
# question has a default, so both always have to be answered.
COMMON_ANSWERS: Final = {
    "project_description": "A repository made by the template's tests.",
    "copyright_year": 2026,
}

# Every language the template offers, in the order of its question.
ALL_LANGUAGES: Final = ("python", "typescript", "csharp", "powershell")

# Files that show a language arrived: its folder's README, its guides, and its tools. A
# language that isn't chosen must bring none of them.
LANGUAGE_PATHS: Final = {
    "python": ("python/README.md", "docs/style/python.md"),
    "typescript": ("typescript/README.md", "docs/style/typescript.md"),
    "csharp": (
        "csharp/README.md",
        "docs/style/csharp.md",
        "docs/style/csharp-tooling.md",
        "docs/style/csharp/settings/SettingsGuide.md",
        "stylecop.json",
        "eng/CodeStyle/Team.DotSettings",
        "tools/settings-guide/sync_settings_guide.py",
    ),
    "powershell": ("powershell/README.md", "docs/style/powershell.md"),
}

# The two files that hold a repository's GitHub settings.
SETTINGS_FILES: Final = ("repository.json", "rulesets.json")

# Language choices the tests generate: none, a common pair, and all four.
LANGUAGE_CHOICES: Final = [
    pytest.param([], id="no-languages"),
    pytest.param(["python", "typescript"], id="python-typescript"),
    pytest.param(list(ALL_LANGUAGES), id="all-languages"),
]

# A guide with more words than this, about three screens, needs a contents list, as
# docs/style/content.md says.
LONG_GUIDE_WORDS: Final = 1200

# Git refuses to commit without a name and an address, and the tests read no settings.
GIT_IDENTITY: Final = [
    "-c",
    "user.name=Template Tests",
    "-c",
    "user.email=tests@example.com",
]


def git(repository: Path, *arguments: str) -> str:
    """Run a Git command in a repository and return its standard output.

    Args:
        repository: The repository's root folder.
        *arguments: The Git subcommand and its arguments.

    Returns:
        What Git printed on standard output.

    Raises:
        subprocess.CalledProcessError: If Git fails.

    """
    # S603, S607: Git from PATH, as a person runs it, with no shell.
    completed_process = subprocess.run(  # noqa: S603
        ["git", *GIT_IDENTITY, *arguments],  # noqa: S607
        cwd=repository,
        capture_output=True,
        text=True,
        check=True,
    )
    return completed_process.stdout


def release_template(template_copy: Path, version_tag: str) -> None:
    """Commit everything in the template copy and tag it as a release.

    Args:
        template_copy: The temporary Git repository holding the template.
        version_tag: The tag to create, such as ``v0.1.0``.

    """
    git(template_copy, "add", "--all")
    git(template_copy, "commit", "--quiet", "--allow-empty", "-m", version_tag)
    git(template_copy, "tag", version_tag)


@pytest.fixture
def template_copy(tmp_path: Path) -> Path:
    """Copy the template into a temporary Git repository and release it as v0.1.0.

    Made anew for each test, so a test can release changes to it; pytest removes it with
    ``tmp_path``.

    Returns:
        The copy's root folder.

    """
    copy_root = tmp_path / "template"
    shutil.copytree(TEMPLATE_ROOT, copy_root, ignore=IGNORED_WHEN_COPYING)
    git(copy_root, "init", "--quiet")
    release_template(copy_root, "v0.1.0")
    return copy_root


def generate(
    template_copy: Path, destination: Path, answers: Mapping[str, object]
) -> Path:
    """Make a repository from the template copy, and track its files in Git.

    The generated files are committed, as the setup commit would be, so the selection
    tool and ``copier update`` both see a real repository.

    Args:
        template_copy: The template's temporary Git repository.
        destination: The folder to create the repository in.
        answers: The answers to the questions, on top of the defaults.

    Returns:
        The generated repository's root folder.

    """
    run_copy(
        str(template_copy),
        destination,
        data={**COMMON_ANSWERS, **answers},
        defaults=True,
        vcs_ref="v0.1.0",
        quiet=True,
    )
    git(destination, "init", "--quiet")
    git(destination, "add", "--all")
    git(destination, "commit", "--quiet", "-m", "setup")
    return destination


# Both kinds, because only documentation has content/, with none, some, and all of the
# languages, because each brings its own files.
@pytest.mark.parametrize("languages", LANGUAGE_CHOICES)
@pytest.mark.parametrize(
    ("repo_kind", "kind_only_path"),
    [
        pytest.param("code", None, id="code"),
        pytest.param(
            "documentation", "content/session-notes/.gitkeep", id="documentation"
        ),
    ],
)
def test_copy_of_each_kind_is_complete_and_fully_rendered(
    template_copy: Path,
    tmp_path: Path,
    repo_kind: str,
    kind_only_path: str | None,
    languages: list[str],
) -> None:
    """Each kind gets every shared file, and no template syntax is left behind.

    A repository gets each chosen language's folder, guide, settings, and CI job, and
    nothing at all of the others, so it shows only what it uses; and a stray ``{{``
    in a generated file would be published as it stands.
    """
    # Arrange: answers for this kind and these languages, with a name that appears in
    # the rendered text, so its absence would show that substitution failed.
    answers = {
        "project_name": f"sample-{repo_kind}",
        "repo_kind": repo_kind,
        "languages": languages,
    }

    # Act: generate the repository as a person would, from the released tag.
    repository = generate(template_copy, tmp_path / repo_kind, answers)

    # Assert: each chosen language's files are there and no other language's are,
    # CI has a job for exactly the chosen languages, the kind's own folder exists
    # only for its kind, the answers record the template version and the languages,
    # the name was substituted, and no generated text file still holds Jinja syntax.
    assert (repository / "docs/style/content.md").is_file()

    # Each language's files are there only if it was chosen.
    for language in ALL_LANGUAGES:
        assert (repository / language).exists() == (language in languages), language
        for language_path in LANGUAGE_PATHS[language]:
            path_exists = (repository / language_path).exists()
            assert path_exists == (language in languages), language_path

    if "csharp" not in languages:
        assert not (repository / "eng").exists()
        assert not (repository / "docs/style/csharp").exists()

    # CI has one job for each chosen language, and the last job waits for them all.
    workflow = yaml.safe_load(
        (repository / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    )
    expected_jobs = {"changes", "markdown", "tools", *languages, "all-checks"}
    assert set(workflow["jobs"]) == expected_jobs
    assert set(workflow["jobs"]["all-checks"]["needs"]) == expected_jobs - {
        "all-checks"
    }

    # CodeQL's results are required on every pull request, so its workflow must run on
    # all of them: nothing filtered out, and forks' changes never given extra access.
    scan = yaml.safe_load(
        (repository / ".github/workflows/codeql.yml").read_text(encoding="utf-8")
    )

    # YAML 1.1 reads the key "on" as true.
    assert scan[True] == {
        "pull_request": {"branches": ["main"]},
        "push": {"branches": ["main"]},
        "workflow_dispatch": None,
    }
    assert "if" not in scan["jobs"]["analyze"]

    # The kind's own folder is there only for that kind.
    content_folder_exists = (repository / "content").exists()
    assert content_folder_exists == (kind_only_path is not None)
    if kind_only_path:
        assert (repository / kind_only_path).is_file()

    # The answers are recorded, and the name was filled in.
    recorded_answers = yaml.safe_load(
        (repository / ".copier-answers.yml").read_text(encoding="utf-8")
    )
    assert recorded_answers["_commit"] == "v0.1.0"
    assert recorded_answers["repo_kind"] == repo_kind
    assert recorded_answers["languages"] == languages
    assert f"sample-{repo_kind}" in (repository / "CONTRIBUTING.md").read_text(
        encoding="utf-8"
    )

    # No template syntax is left in any file.
    for tracked_path in git(repository, "ls-files").splitlines():
        text = (repository / tracked_path).read_text(encoding="utf-8")

        # GitHub Actions' own ${{ }} expressions are meant to stay in the workflow.
        assert "{{" not in text.replace("${{", ""), tracked_path
        assert "{%" not in text, tracked_path
        assert "REPO_NAME" not in text, tracked_path


def run_markdown_check(
    repository: Path, *options: str
) -> subprocess.CompletedProcess[str]:
    """Run a repository's own Markdown check, as its CI does.

    Args:
        repository: The generated repository's root.
        *options: The script's options, such as ``--skip-unwrap``.

    Returns:
        The finished process, with its output captured as text.

    """
    # S603: this Python and a fixed list of arguments, with no shell.
    return subprocess.run(  # noqa: S603
        [sys.executable, "tools/markdown/check_markdown.py", *options],
        cwd=repository,
        capture_output=True,
        text=True,
        check=False,
    )


# Both kinds, because each renders different documents, with none, some, and all of the
# languages, because each brings its own guides.
@pytest.mark.parametrize("languages", LANGUAGE_CHOICES)
@pytest.mark.parametrize("repo_kind", ["code", "documentation"])
def test_copy_of_each_kind_passes_its_own_markdown_checks(
    template_copy: Path, tmp_path: Path, repo_kind: str, languages: list[str]
) -> None:
    """A freshly made repository passes the link and whitespace checks its CI runs.

    The setup commit is pushed straight to main and runs CI once; if the template's
    own files failed its checks, every new repository would start red. A link to the
    guide of a language that wasn't chosen would be a broken link, so every choice of
    languages is checked.
    """
    # Arrange: a new repository of this kind with these languages, exactly as Copier
    # makes it. The languages decide which guides exist, and so which links can break.
    repository = generate(
        template_copy,
        tmp_path / repo_kind,
        {
            "project_name": f"sample-{repo_kind}",
            "repo_kind": repo_kind,
            "languages": languages,
        },
    )

    # Act: run the repository's Markdown check without unwrap-markdown, which the
    # next test runs when it's available.
    markdown_check = run_markdown_check(repository, "--skip-unwrap")

    # Assert: the check passes and exempts nothing. A file that was quietly exempted
    # would pass as well, so the count has to be zero.
    assert markdown_check.returncode == 0, markdown_check.stdout
    assert ", 0 exempt." in markdown_check.stdout


# Both kinds, and none or all of the languages, because the kind and the languages
# decide which sections a guide has, and its contents list has to follow.
@pytest.mark.parametrize(
    "languages",
    [
        pytest.param([], id="no-languages"),
        pytest.param(list(ALL_LANGUAGES), id="all-languages"),
    ],
)
@pytest.mark.parametrize("repo_kind", ["code", "documentation"])
def test_long_guides_list_all_their_sections(
    template_copy: Path, tmp_path: Path, repo_kind: str, languages: list[str]
) -> None:
    """Every long guide has a contents list near its top that names each section.

    docs/style/content.md asks for this. The Markdown check already fails on an entry
    whose heading is gone, but it can't see a long guide with no list, or a section
    that was added and never listed, which a reader of the list would never find.
    """
    # Arrange: a new repository, and its guides: the documents a person reads, at the
    # root and in docs/. The exceptions are the ones content.md names: changelogs,
    # files that assistants load whole, and the C# settings pages, which have an index
    # page of their own.
    repository = generate(
        template_copy,
        tmp_path / repo_kind,
        {
            "project_name": f"sample-{repo_kind}",
            "repo_kind": repo_kind,
            "languages": languages,
        },
    )
    exempt_names = {"CHANGELOG.md", "AGENTS.md", "AGENTS_MAINTAINER.md", "CLAUDE.md"}
    guides = [
        path
        for path in (*repository.glob("*.md"), *repository.glob("docs/**/*.md"))
        if path.name not in exempt_names and path.parent.name != "settings"
    ]

    # Act: compare each guide's sections with its list. Code blocks are left out first,
    # because a line in one can look like a heading. A section is a line that starts
    # with "## ", and an entry in the list is a bullet that links to an anchor on the
    # page.
    problems = []
    guides_with_a_list = set()
    for guide in guides:
        guide_text = guide.read_text(encoding="utf-8")
        prose = re.sub(r"^ *```.*?^ *```$", "", guide_text, flags=re.M | re.S)
        sections = re.findall(r"^## (.+)$", prose, re.M)
        if "Contents" not in sections:
            if len(guide_text.split()) > LONG_GUIDE_WORDS:
                problems.append(f"{guide.name}: long, with no contents list")
            continue

        guides_with_a_list.add(guide.name)
        position = sections.index("Contents")
        contents = prose.split("\n## Contents\n")[1].split("\n## ")[0]
        listed_sections = re.findall(r"^- .*?\[(.+)\]\(#", contents, re.M)
        if position > 1:
            problems.append(f"{guide.name}: the contents list isn't near the top")
        if listed_sections != sections[position + 1 :]:
            problems.append(f"{guide.name}: lists {listed_sections}")

    # Assert: no problems. The two full guides are among those compared, so the search
    # can't have passed by finding nothing.
    assert problems == []
    assert {"COMMIT_MESSAGE_GUIDE_AI.md", "CONTRIBUTING_AI.md"} <= guides_with_a_list


# Both kinds, because each renders different documents.
@pytest.mark.parametrize("repo_kind", ["code", "documentation"])
def test_copy_passes_unwrap_markdown_check(
    template_copy: Path, tmp_path: Path, repo_kind: str
) -> None:
    """Every Markdown file the template generates is already unwrapped.

    Needs unwrap-markdown, from a python-text-tools checkout named by the
    UNWRAP_MARKDOWN environment variable, as the template's CI provides; without it
    the test is skipped and reported as skipped, never as passed. Every language is
    chosen, so every guide, the C# settings pages included, is checked.
    """
    # Arrange: the unwrap-markdown script, and a generated repository of this kind
    # with every language.
    unwrap_markdown = os.environ.get("UNWRAP_MARKDOWN")
    if not unwrap_markdown:
        pytest.skip("UNWRAP_MARKDOWN doesn't name unwrap_markdown.py")

    repository = generate(
        template_copy,
        tmp_path / repo_kind,
        {
            "project_name": f"sample-{repo_kind}",
            "repo_kind": repo_kind,
            "languages": list(ALL_LANGUAGES),
        },
    )

    # Act: run the whole Markdown check, unwrap-markdown included, with the same command
    # that CI uses.
    markdown_check = run_markdown_check(
        repository, "--unwrap-markdown", unwrap_markdown
    )

    # Assert: it passes. On failure the report is shown, since it names the file and the
    # line that is wrapped.
    assert markdown_check.returncode == 0, markdown_check.stdout


def test_update_brings_shared_changes_and_keeps_local_edits(
    template_copy: Path, tmp_path: Path
) -> None:
    """``copier update`` applies a template change without losing the repository's own.

    This is what lets the maintainer improve every repository from one place: a
    shared file takes the template's change, a "This repository" section filled in
    by hand survives, and a file the repository owns outright is never touched.
    """
    # Arrange: a generated repository that fills in STYLE.md's "This repository"
    # section and edits its README, committed; then a new template release that
    # changes STYLE.md elsewhere and changes the README's template too.
    repository = generate(
        template_copy, tmp_path / "code", {"project_name": "sample-code"}
    )

    style_path = repository / "STYLE.md"
    style_text = style_path.read_text(encoding="utf-8")
    section_start = style_text.index("## This repository\n")
    local_rule = "- **Supported versions:** Python 3.12 or newer, in this repository."
    style_path.write_text(
        style_text[:section_start] + f"## This repository\n\n{local_rule}\n",
        encoding="utf-8",
    )

    readme_path = repository / "README.md"
    local_readme_text = "# sample-code\n\nThe repository's own README.\n"
    readme_path.write_text(local_readme_text, encoding="utf-8")
    git(repository, "commit", "--quiet", "--all", "-m", "fill in the repository")

    shared_change = "A paragraph added to the template in its next release."
    template_style = template_copy / "template" / "STYLE.md.jinja"
    template_style.write_text(
        template_style.read_text(encoding="utf-8").replace(
            "## Before anything else: keep it simple\n",
            f"## Before anything else: keep it simple\n\n{shared_change}\n",
        ),
        encoding="utf-8",
    )

    template_readme = template_copy / "template" / "README.md.jinja"
    template_readme.write_text(
        template_readme.read_text(encoding="utf-8") + "\nA template README change.\n",
        encoding="utf-8",
    )
    release_template(template_copy, "v0.2.0")

    # Act: update the repository to the new release with its recorded answers, as
    # "Updating from the template" in docs/maintaining/repository.md describes.
    run_update(repository, defaults=True, vcs_ref="v0.2.0", overwrite=True, quiet=True)

    # Assert: STYLE.md has both the template's new paragraph and the local rule, the
    # README is exactly as the repository left it, and the answers now record the
    # new version, so the next update starts from there.
    updated_style = style_path.read_text(encoding="utf-8")
    assert shared_change in updated_style
    assert local_rule in updated_style
    assert "<<<<<<<" not in updated_style

    assert readme_path.read_text(encoding="utf-8") == local_readme_text

    recorded_answers = yaml.safe_load(
        (repository / ".copier-answers.yml").read_text(encoding="utf-8")
    )
    assert recorded_answers["_commit"] == "v0.2.0"


def test_update_marks_a_conflict_instead_of_choosing_a_side(
    template_copy: Path, tmp_path: Path
) -> None:
    """When both sides change the same lines, the update leaves conflict markers.

    A silent choice would either lose the repository's text or the template's;
    docs/maintaining/repository.md tells the maintainer to resolve these by hand, so
    they must be visible.
    """
    # Arrange: a repository that replaces STYLE.md's fill-in note with its own rule,
    # and a template release that rewords the same note.
    repository = generate(
        template_copy, tmp_path / "code", {"project_name": "sample-code"}
    )

    style_path = repository / "STYLE.md"
    style_text = style_path.read_text(encoding="utf-8")
    section_start = style_text.index("## This repository\n")
    style_path.write_text(
        style_text[:section_start] + "## This repository\n\n- A local rule.\n",
        encoding="utf-8",
    )
    git(repository, "commit", "--quiet", "--all", "-m", "fill in STYLE.md")

    template_style = template_copy / "template" / "STYLE.md.jinja"
    template_style.write_text(
        template_style.read_text(encoding="utf-8").replace(
            "> **Fill this in for each repository.**",
            "> **Fill this in for each repository, reworded.**",
        ),
        encoding="utf-8",
    )
    release_template(template_copy, "v0.2.0")

    # Act: update with the same options as an ordinary release. overwrite=True only
    # means that Copier doesn't stop to ask; it must not mean that the template wins.
    run_update(repository, defaults=True, vcs_ref="v0.2.0", overwrite=True, quiet=True)

    # Assert: STYLE.md holds both versions between Copier's markers, in the order
    # docs/maintaining/repository.md describes, and Git lists it as unmerged.
    updated_style = style_path.read_text(encoding="utf-8")
    assert "<<<<<<< before updating\n- A local rule.\n=======\n" in updated_style
    assert "reworded" in updated_style
    assert ">>>>>>> after updating" in updated_style
    assert "UU STYLE.md" in git(repository, "status", "--short")


# None, some, and all languages, because C# adds a tool and its tests.
@pytest.mark.parametrize("languages", LANGUAGE_CHOICES)
def test_copy_passes_its_own_tools_checks(
    template_copy: Path, tmp_path: Path, languages: list[str]
) -> None:
    """A fresh repository's tools job passes, whichever languages it has.

    The tools' test list and the C# settings-guide check depend on whether C# was
    chosen; a test path left pointing at a tool that wasn't generated, or a settings
    guide out of step with the generated configuration, would fail CI's tools job.
    """
    # Arrange: a new code repository with these languages. With and without C# are both
    # among the choices, because C# is what changes the tools.
    repository = generate(
        template_copy,
        tmp_path / "code",
        {"project_name": "sample-code", "languages": languages},
    )

    # Act: run the tools' tests from tools/, as CI does, with the test paths the
    # generated configuration lists; and, with C#, the settings-guide check from the
    # repository root.
    tools_tests = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
        cwd=repository / "tools",
        capture_output=True,
        text=True,
        check=False,
    )

    settings_check = None
    if "csharp" in languages:
        settings_check = subprocess.run(
            [
                sys.executable,
                "tools/settings-guide/sync_settings_guide.py",
                "--check",
            ],
            cwd=repository,
            capture_output=True,
            text=True,
            check=False,
        )

    # Assert: the tests pass, and the settings guide matches the configuration.
    assert tools_tests.returncode == 0, tools_tests.stdout
    if settings_check is not None:
        assert settings_check.returncode == 0, settings_check.stdout


def test_update_with_a_new_language_adds_its_files(
    template_copy: Path, tmp_path: Path
) -> None:
    """Choosing another language later brings everything that language needs.

    repository.md's "Adding a language" tells a repository to update with a new
    languages answer; the update must add the language's folder, guide, settings, and
    CI job, keep the languages it had, and record the new answer for later updates.
    """
    # Arrange: a repository that already has two languages, so that the update could
    # lose one as well as add one. Its files are committed, because Copier only updates
    # a clean repository.
    repository = generate(
        template_copy,
        tmp_path / "code",
        {"project_name": "sample-code", "languages": ["python", "typescript"]},
    )

    # Act: update to the same release with C# added to the languages answer, as the
    # command in repository.md does.
    run_update(
        repository,
        data={"languages": ["python", "typescript", "csharp"]},
        defaults=True,
        vcs_ref="v0.1.0",
        overwrite=True,
        quiet=True,
    )

    # Assert: C#'s files and CI job are there, Python's and TypeScript's are still
    # there, PowerShell's still aren't, and the answers record all three languages.
    for language in ("python", "typescript", "csharp"):
        for language_path in LANGUAGE_PATHS[language]:
            assert (repository / language_path).exists(), language_path

    for language_path in LANGUAGE_PATHS["powershell"]:
        assert not (repository / language_path).exists(), language_path

    workflow = yaml.safe_load(
        (repository / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    )
    assert "csharp" in workflow["jobs"]
    assert "csharp" in workflow["jobs"]["all-checks"]["needs"]
    recorded_answers = yaml.safe_load(
        (repository / ".copier-answers.yml").read_text(encoding="utf-8")
    )
    assert recorded_answers["languages"] == ["python", "typescript", "csharp"]


def decision_arguments(repository: Path) -> list[str]:
    """Read the decision script's arguments from a repository's rendered workflow.

    The tests run the script with exactly the kind, license, and languages the
    workflow passes, so a workflow rendered with the wrong ones fails here as it
    would on GitHub.

    Args:
        repository: The generated repository's root.

    Returns:
        The arguments after the script's path, with ``$EVENT_NAME`` and
        ``$BASE_REVISION`` still in place.

    """
    workflow = yaml.safe_load(
        (repository / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    )
    commands = [
        step["run"]
        for step in workflow["jobs"]["changes"]["steps"]
        if "decide_jobs.py" in step.get("run", "")
    ]
    assert len(commands) == 1, commands
    words = shlex.split(commands[0])
    return words[words.index("tools/ci/decide_jobs.py") + 1 :]


def run_decision(
    repository: Path, event: str = "workflow_dispatch", base_revision: str = ""
) -> subprocess.CompletedProcess[str]:
    """Run a repository's CI decision script, as its first CI job does.

    The arguments come from the rendered workflow. On GitHub, the shell replaces
    ``$EVENT_NAME`` and ``$BASE_REVISION`` in them; here, ``event`` and
    ``base_revision`` take their place. The defaults are a manual run, which has no base
    to compare with, so only the repository as it is now gets checked.

    Args:
        repository: The generated repository's root.
        event: What started the run: ``workflow_dispatch``, ``pull_request``, or
            ``push``.
        base_revision: The commit to compare with, for a pull request or a push.

    Returns:
        The finished process, with its output captured as text.

    """
    environment_values = {"$EVENT_NAME": event, "$BASE_REVISION": base_revision}
    arguments = [
        environment_values.get(argument, argument)
        for argument in decision_arguments(repository)
    ]

    # S603: this Python and a fixed list of arguments, with no shell.
    return subprocess.run(  # noqa: S603
        [sys.executable, "tools/ci/decide_jobs.py", *arguments],
        cwd=repository,
        capture_output=True,
        text=True,
        check=False,
    )


def head_revision(repository: Path) -> str:
    """Return the SHA of a repository's current commit.

    Args:
        repository: The repository's root.

    Returns:
        The full SHA of ``HEAD``.

    """
    return git(repository, "rev-parse", "HEAD").strip()


# Characters Windows allows in no file name.
WINDOWS_FORBIDDEN_CHARACTERS: Final = set('<>:"\\|?*')

# Device names, which Windows reserves with any extension.
WINDOWS_RESERVED_NAMES: Final = {
    "con",
    "prn",
    "aux",
    "nul",
    *(f"com{number}" for number in range(1, 10)),
    *(f"lpt{number}" for number in range(1, 10)),
}


# Windows refuses a path longer than 260 characters unless long paths are turned on,
# and Copier checks the template out under the user's temporary folder, which uses
# about 80 of them. Keeping every template path at or below this length leaves room
# without asking anyone to change a Windows or Git setting.
LONGEST_TEMPLATE_PATH: Final = 150


def test_template_source_paths_can_be_checked_out_on_windows() -> None:
    """Every tracked path in the template is legal on Windows.

    Copier first checks the template out, so one path Windows can't create breaks
    the template for every Windows user, even when the file would never be rendered:
    a conditional folder name once held double quotes.
    """
    # Arrange: every path Git tracks in the real template, since a made-up list would
    # show nothing about it.
    tracked_paths = git(TEMPLATE_ROOT, "ls-files").splitlines()

    # Act: collect each path with a forbidden character, a reserved name, a trailing
    # dot or space, or a clash with another path that differs only in case, and
    # find the longest path.
    bad_paths = [
        path
        for path in tracked_paths
        if WINDOWS_FORBIDDEN_CHARACTERS & set(path)
        or any(
            part.split(".")[0].lower() in WINDOWS_RESERVED_NAMES
            or part.endswith((".", " "))
            for part in path.split("/")
        )
    ]
    lowercase_paths = [path.lower() for path in tracked_paths]
    case_clashes = sorted(
        {path for path in tracked_paths if lowercase_paths.count(path.lower()) > 1}
    )

    longest_path = max(tracked_paths, key=len)

    # Assert: no illegal path, no two that differ only in case, and none too long. Each
    # breaks the checkout on Windows in its own way, so each is checked by itself.
    assert bad_paths == []
    assert case_clashes == []
    assert len(longest_path) <= LONGEST_TEMPLATE_PATH, longest_path


# Every combination, because a condition can be wrong for just one.
@pytest.mark.parametrize("repo_kind", ["code", "documentation"])
@pytest.mark.parametrize(
    "language_mask", range(2 ** len(ALL_LANGUAGES)), ids=lambda mask: f"mask{mask:04b}"
)
def test_every_language_combination_renders_a_valid_layout(
    template_copy: Path, tmp_path: Path, repo_kind: str, language_mask: int
) -> None:
    """All 32 combinations of kind and languages render cleanly and pass CI's layout.

    The rendering and the CI decision are cheap, so every combination is checked,
    not just a sample: a conditional that breaks only for one combination, such as
    a C# repository without PowerShell, is caught here.
    """
    # Arrange: the languages this number stands for. Each of its four binary digits is
    # one language, so counting from 0 to 15 gives every combination once.
    languages = [
        language
        for index, language in enumerate(ALL_LANGUAGES)
        if language_mask & (1 << index)
    ]

    # Act: generate the repository, read its workflow, and run CI's decision on it.
    repository = generate(
        template_copy,
        tmp_path / "repository",
        {"project_name": "sample", "repo_kind": repo_kind, "languages": languages},
    )

    workflow = yaml.safe_load(
        (repository / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    )
    recorded_answers = yaml.safe_load(
        (repository / ".copier-answers.yml").read_text(encoding="utf-8")
    )

    arguments = decision_arguments(repository)
    layout_check = run_decision(repository)

    # Assert: the workflow has a job for exactly these languages; the first job
    # reports exactly these languages; each language's job waits for that report;
    # the gate waits for every other job; the workflow passes the script the
    # recorded answers; and the fresh repository passes the script.
    jobs = workflow["jobs"]
    assert set(jobs) == {"changes", "markdown", "tools", *languages, "all-checks"}
    expected_outputs = {
        *languages,
        *(["csharp_solution"] if "csharp" in languages else []),
    }
    assert set(jobs["changes"].get("outputs", {})) == expected_outputs

    for language in languages:
        assert jobs[language]["needs"] == "changes"
        assert jobs[language]["if"] == f"needs.changes.outputs.{language} == 'true'"

    assert set(jobs["all-checks"]["needs"]) == set(jobs) - {"all-checks"}
    assert jobs["all-checks"]["if"] == "always()"
    assert arguments == [
        "--kind",
        recorded_answers["repo_kind"],
        "--license",
        recorded_answers["license"],
        "--languages",
        *recorded_answers["languages"],
        "--event",
        "$EVENT_NAME",
        "--base-revision",
        "$BASE_REVISION",
    ]

    assert recorded_answers["languages"] == languages
    assert layout_check.returncode == 0, layout_check.stdout


# Both kinds, because every repository gets its GitHub settings, whatever it's for.
@pytest.mark.parametrize(
    "repo_kind",
    [
        pytest.param("code", id="code"),
        pytest.param("documentation", id="documentation"),
    ],
)
def test_generated_settings_files_match_the_script_and_the_workflow(
    template_copy: Path, tmp_path: Path, repo_kind: str
) -> None:
    """The settings, the script that applies them, and CI agree in a new repository.

    They're separate files that have to name the same things. If main required a check
    that the workflow doesn't report, no pull request could ever be merged. And the
    script's tests use a fixed copy of the settings, so a repository can change its own;
    if the template's copy fell behind, those tests would pass without covering the
    settings that every new repository gets.
    """
    # Arrange: a new repository without any language, since none of this depends on one.
    repository = generate(
        template_copy,
        tmp_path / "repository",
        {"project_name": "sample", "repo_kind": repo_kind, "languages": []},
    )

    # Act: read what each part says as a repository really gets it, after rendering.
    workflow = yaml.safe_load(
        (repository / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    )

    rulesets = json.loads(
        (repository / ".github/settings/rulesets.json").read_text(encoding="utf-8")
    )

    settings_texts, fixture_texts = (
        [(repository / folder / name).read_bytes() for name in SETTINGS_FILES]
        for folder in (".github/settings", "tools/github/tests/fixtures/settings")
    )

    # Assert: the script, its tests, and its guide are there. The fixed copy is the same
    # as the settings, byte for byte. And main requires exactly the check that the
    # workflow's last job reports, from app 15368, which is GitHub Actions.
    for path in (
        "docs/repository-setup.md",
        "tools/github/apply_settings.py",
        "tools/github/tests/test_apply_settings.py",
    ):
        assert (repository / path).is_file(), path

    assert fixture_texts == settings_texts

    main_ruleset = next(ruleset for ruleset in rulesets if ruleset["name"] == "main")
    required_checks = next(
        rule["parameters"]["required_status_checks"]
        for rule in main_ruleset["rules"]
        if rule["type"] == "required_status_checks"
    )

    assert workflow["jobs"]["all-checks"]["name"] == "all checks"
    assert required_checks == [{"context": "all checks", "integration_id": 15368}]


# One case for each kind, because the kind alone decides the default.
@pytest.mark.parametrize(
    ("repo_kind", "expected_license", "expected_text"),
    [
        pytest.param("code", "mit", "MIT License", id="code"),
        pytest.param(
            "documentation",
            "content-reserved",
            "All rights reserved.",
            id="documentation",
        ),
    ],
)
def test_license_defaults_to_mit_for_code_and_reserved_writing_for_documentation(
    template_copy: Path,
    tmp_path: Path,
    repo_kind: str,
    expected_license: str,
    expected_text: str,
) -> None:
    """A writing repository never gets an MIT grant over its writing by default.

    The license is a publication decision, so it's an answer with a safe default,
    not something to exclude by hand after the fact.
    """
    # Arrange: nothing beyond the template copy, since a new repository starts from it.

    # Act: generate a repository of this kind and give no license answer, as a person
    # does who accepts the suggestion. The default is what is being tested.
    repository = generate(
        template_copy,
        tmp_path / repo_kind,
        {"project_name": f"sample-{repo_kind}", "repo_kind": repo_kind},
    )

    # Assert: the recorded answer, the license file, and the README all say the same.
    # Checking only the answer would miss a file that was made from something else.
    recorded_answers = yaml.safe_load(
        (repository / ".copier-answers.yml").read_text(encoding="utf-8")
    )
    assert recorded_answers["license"] == expected_license
    license_text = (repository / "LICENSE").read_text(encoding="utf-8")
    assert expected_text in license_text
    readme_text = (repository / "README.md").read_text(encoding="utf-8")
    if expected_license == "content-reserved":
        assert "all rights reserved" in readme_text
        assert "The MIT License below does not apply to it." in " ".join(
            license_text.split()
        )
    else:
        assert "all rights reserved" not in readme_text.lower()


# One case for each rule: a name that can't be used in links and packages, an address
# nobody can write to, and a license that would reserve writing in a repository that has
# none.
@pytest.mark.parametrize(
    ("answers", "expected_message"),
    [
        pytest.param({"project_name": "Bad.Name"}, "lowercase", id="name"),
        pytest.param(
            {"project_name": "fine", "contact_email": "not-an-address"},
            "email address",
            id="email",
        ),
        pytest.param(
            {"project_name": "fine", "license": "content-reserved"},
            "Only a documentation repository",
            id="reserved-code",
        ),
    ],
)
def test_bad_answers_are_refused(
    template_copy: Path,
    tmp_path: Path,
    answers: dict[str, object],
    expected_message: str,
) -> None:
    """Answers that would produce broken links or a wrong license are refused.

    Copier asks once, at the start, and the answers end up in many files. A bad one is
    far easier to correct before anything is written.
    """
    # Arrange: nothing to add, since the table holds the one bad answer.

    # Act and Assert: generating with it among good answers raises Copier's error for a
    # refused answer, with a message about that answer. Any other message would mean
    # that something else went wrong.
    with pytest.raises(ValueError, match=expected_message):
        run_copy(
            str(template_copy),
            tmp_path / "repository",
            data={**COMMON_ANSWERS, **answers},
            defaults=True,
            vcs_ref="v0.1.0",
            quiet=True,
        )


def test_update_restores_a_deleted_seed_but_not_a_deleted_shared_file(
    template_copy: Path, tmp_path: Path
) -> None:
    """Pins down what Copier does to a file a repository deleted.

    A deleted shared file stays deleted, but a deleted seed, a file listed in
    _skip_if_exists such as the changelog, is written again, because Copier only
    skips it while it exists. The README and docs/maintaining/repository.md promise
    exactly this.
    """
    # Arrange: a repository that deleted SUPPORT.md (shared) and CHANGELOG.md (a
    # seed), and a template release that changes both.
    repository = generate(
        template_copy, tmp_path / "code", {"project_name": "sample-code"}
    )
    git(repository, "rm", "--quiet", "SUPPORT.md", "CHANGELOG.md")
    git(repository, "commit", "--quiet", "-m", "delete two files")
    for template_file in ("SUPPORT.md.jinja", "CHANGELOG.md.jinja"):
        template_path = template_copy / "template" / template_file
        template_path.write_text(
            template_path.read_text(encoding="utf-8") + "\nA later line.\n",
            encoding="utf-8",
        )

    release_template(template_copy, "v0.2.0")

    # Act: update to the release that changes both files, since an unchanged file would
    # give Copier nothing to do and show nothing.
    run_update(repository, defaults=True, vcs_ref="v0.2.0", overwrite=True, quiet=True)

    # Assert: the shared file is still gone and the seed is back. If Copier ever treats
    # the two alike, this fails, and the README's promise has to change.
    assert not (repository / "SUPPORT.md").exists()
    assert (repository / "CHANGELOG.md").exists()


def test_update_that_drops_a_language_leaves_ci_failing(
    template_copy: Path, tmp_path: Path
) -> None:
    """An update with a language left out can't quietly stop checking its code.

    Copier removes the dropped language's CI job and guide, but not code the
    repository added, so CI's first job must fail until the language is back.
    """
    # Arrange: a committed Python and C# repository with C# code of its own, because
    # Copier removes only its own files, and the leftover code is what must not go
    # unchecked.
    repository = generate(
        template_copy,
        tmp_path / "code",
        {"project_name": "sample-code", "languages": ["python", "csharp"]},
    )
    code_path = repository / "csharp/src/Example/Example.cs"
    code_path.parent.mkdir(parents=True)
    code_path.write_text("namespace Example;\n", encoding="utf-8")
    git(repository, "add", "--all")
    git(repository, "commit", "--quiet", "-m", "add C# code")

    # Act: update with C# left out of the answer, then run CI's decision as a pull
    # request based on the commit before the update.
    base_revision = head_revision(repository)
    run_update(
        repository,
        data={"languages": ["python"]},
        defaults=True,
        vcs_ref="v0.1.0",
        overwrite=True,
        quiet=True,
    )
    git(repository, "add", "--all")
    layout_check = run_decision(repository, "pull_request", base_revision)

    # Assert: the C# job is gone from the workflow, the code remains, and the
    # decision fails twice over: the answers dropped a language, and its folder
    # still holds files.
    workflow = yaml.safe_load(
        (repository / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    )
    assert "csharp" not in workflow["jobs"]
    assert code_path.exists()
    assert layout_check.returncode == 1
    assert "no longer lists csharp" in layout_check.stdout
    assert "csharp/ holds files" in layout_check.stdout


def test_update_that_changes_documentation_to_code_leaves_ci_failing(
    template_copy: Path, tmp_path: Path
) -> None:
    """The kind is fixed: a documentation repository updated as code fails CI.

    Copier removes the template's own file in content/, but the writing stays, and
    a code repository's CI must refuse it.
    """
    # Arrange: a committed documentation repository with a note of its own, which Copier
    # won't remove, so the writing is still there after the change.
    repository = generate(
        template_copy,
        tmp_path / "documentation",
        {"project_name": "sample-notes", "repo_kind": "documentation"},
    )
    note_path = repository / "content/notes.md"
    note_path.write_text("# Notes\n", encoding="utf-8")
    git(repository, "add", "--all")
    git(repository, "commit", "--quiet", "-m", "add a note")

    # Act: update with the kind changed to code, then run CI's decision as a pull
    # request based on the commit before the update.
    base_revision = head_revision(repository)
    run_update(
        repository,
        data={"repo_kind": "code", "license": "mit"},
        defaults=True,
        vcs_ref="v0.1.0",
        overwrite=True,
        quiet=True,
    )
    git(repository, "add", "--all")
    layout_check = run_decision(repository, "pull_request", base_revision)

    # Assert: the note remains, and the decision fails on the changed kind, the
    # changed license, and content/.
    assert note_path.exists()
    assert layout_check.returncode == 1
    assert "The kind changed from documentation to code" in layout_check.stdout
    assert "The license answer changed" in layout_check.stdout
    assert "content/ holds files" in layout_check.stdout


# Both directions, because each leaves LICENSE contradicting the answer in its own way.
@pytest.mark.parametrize(
    ("license_before", "license_after", "expected_messages"),
    [
        pytest.param(
            "content-reserved",
            "mit",
            [
                "The license answer changed from content-reserved to mit",
                "reserves the writing in content/, but the license answer is mit",
            ],
            id="reserved-to-mit",
        ),
        pytest.param(
            "mit",
            "content-reserved",
            [
                "The license answer changed from mit to content-reserved",
                "LICENSE doesn't reserve the writing in content/",
            ],
            id="mit-to-reserved",
        ),
    ],
)
def test_update_that_changes_only_the_license_leaves_ci_failing(
    template_copy: Path,
    tmp_path: Path,
    license_before: str,
    license_after: str,
    expected_messages: list[str],
) -> None:
    """A license answer changed by an update is refused, in either direction.

    Copier never rewrites LICENSE, which the repository owns, but it does re-render
    CONTRIBUTING.md and the workflow from the new answer. Without the check, an
    update could leave the documents telling contributors the writing is under MIT
    while LICENSE reserves it, or the reverse.
    """
    # Arrange: a committed documentation repository with the first license. No other
    # kind may have either license, so only the change can be wrong.
    repository = generate(
        template_copy,
        tmp_path / "documentation",
        {
            "project_name": "sample-notes",
            "repo_kind": "documentation",
            "license": license_before,
        },
    )
    license_text = (repository / "LICENSE").read_text(encoding="utf-8")
    base_revision = head_revision(repository)

    # Act: update with only the license answer changed, then run CI's decision as
    # a pull request based on the commit before the update.
    run_update(
        repository,
        data={"license": license_after},
        defaults=True,
        vcs_ref="v0.1.0",
        overwrite=True,
        quiet=True,
    )
    git(repository, "add", "--all")
    layout_check = run_decision(repository, "pull_request", base_revision)

    # Assert: Copier left LICENSE alone, the workflow now passes the new answer,
    # and the decision fails, saying why.
    assert (repository / "LICENSE").read_text(encoding="utf-8") == license_text
    assert f"--license {license_after}" in " ".join(decision_arguments(repository))
    assert layout_check.returncode == 1
    for expected_message in expected_messages:
        assert expected_message in layout_check.stdout


def test_answers_edited_by_hand_disagree_with_the_workflow(
    template_copy: Path, tmp_path: Path
) -> None:
    """An answers file changed without an update is caught, even with no base.

    The workflow is rendered from the answers, so they differ only after a hand edit or
    a half-applied update. The check doesn't need a base commit, so it also runs on a
    manual run.
    """
    # Arrange: a Python repository whose answers file gains TypeScript by hand, which is
    # an easy mistake to make. The first assert makes sure the text to replace was
    # there, so the test can't pass on an unchanged file.
    repository = generate(
        template_copy,
        tmp_path / "code",
        {"project_name": "sample-code", "languages": ["python"]},
    )

    answers_path = repository / ".copier-answers.yml"
    answers_text = answers_path.read_text(encoding="utf-8")
    assert "languages:\n- python\n" in answers_text
    answers_path.write_text(
        answers_text.replace(
            "languages:\n- python\n", "languages:\n- python\n- typescript\n"
        ),
        encoding="utf-8",
    )
    git(repository, "add", "--all")

    # Act: run CI's decision as for a manual run, which has no base to compare with, so
    # only the workflow can contradict the answers.
    layout_check = run_decision(repository)

    # Assert: it fails and says what the workflow was made for. That tells a person that
    # the two files disagree, and not that the new language is wrong.
    assert layout_check.returncode == 1
    assert "ci.yml was rendered for" in layout_check.stdout


def fenced_blocks(markdown_text: str, language: str) -> list[str]:
    """Return the contents of a document's fenced code blocks in one language.

    Args:
        markdown_text: The Markdown document.
        language: The fence's language, such as ``bash``.

    Returns:
        Each block's text, without its fences, in document order.

    """
    return re.findall(rf"^```{language}\n(.*?)^```$", markdown_text, re.M | re.S)


def test_release_guide_says_what_happens_with_an_old_package_lock(
    template_copy: Path, tmp_path: Path
) -> None:
    """The release guide warns that an old package-lock.json stops the release.

    ``npm ci`` accepts a lockfile with the old version, so CI is green, and the mistake
    only shows once the tag is pushed. The guide has to say so where the version is set,
    while it can still be avoided.
    """
    # Arrange: a TypeScript repository, the only kind with a package-lock.json.
    repository = generate(
        template_copy,
        tmp_path / "code",
        {"project_name": "sample-code", "languages": ["typescript"]},
    )

    # Act: take the section on preparing a release and the one on publishing.
    guide = (repository / "docs/maintaining/releasing.md").read_text(encoding="utf-8")
    preparing = guide.split("\n## Preparing a release\n")[1].split("\n## ")[0]
    publishing = guide.split("\n## Publishing the packages\n")[1].split("\n## ")[0]

    # Assert: the first says that the release stops and what to do then, and the second
    # that the workflow's check covers the lockfile.
    assert "The release workflow does, and stops before it publishes" in preparing
    assert "the fix is a new patch release" in preparing
    assert "in the manifest and in the lockfile that records it too" in publishing


# The two ways the guide documents, since either example can go wrong alone.
@pytest.mark.parametrize("option", ["--data", "--data-file"])
def test_documented_commands_for_adding_a_language_work_as_written(
    template_copy: Path, tmp_path: Path, option: str
) -> None:
    """The commands repository.md gives for adding a language keep the others.

    The commands are read out of the generated document and run through Copier's
    command line, so an example that lists the wrong languages, as one once did,
    fails here: it would have dropped a language the repository already had.
    """
    # Arrange: a Python and TypeScript repository, and the command and answer file
    # its guide to looking after the repository documents for this option.
    repository = generate(
        template_copy,
        tmp_path / "code",
        {"project_name": "sample-code", "languages": ["python", "typescript"]},
    )
    base_revision = head_revision(repository)

    guide = (repository / "docs/maintaining/repository.md").read_text(encoding="utf-8")
    commands = [
        block.strip()
        for block in fenced_blocks(guide, "bash")
        if "copier" in block and f"{option} " in block
    ]
    assert len(commands) == 1, commands
    words = shlex.split(commands[0])
    assert words[:2] == ["uvx", "copier@9.19.1"]

    if option == "--data-file":
        answer_files = [
            block
            for block in fenced_blocks(guide, "yaml")
            if block.startswith("languages:")
        ]
        assert len(answer_files) == 1, answer_files
        answer_path = repository / words[words.index("--data-file") + 1]
        answer_path.parent.mkdir(parents=True, exist_ok=True)
        answer_path.write_text(answer_files[0], encoding="utf-8")

    # Act: run the documented command, with this environment's Copier and the
    # release the repository is on, then run CI's decision as a pull request.
    arguments = ["v0.1.0" if word == "<current-tag>" else word for word in words[2:]]

    # S603: this Python and the arguments our own document gives, with no shell.
    update = subprocess.run(  # noqa: S603
        [sys.executable, "-m", "copier", *arguments],
        cwd=repository,
        capture_output=True,
        text=True,
        check=False,
    )

    git(repository, "add", "--all")
    layout_check = run_decision(repository, "pull_request", base_revision)

    # Assert: the update worked on a clean checkout, the answers hold both old
    # languages and the new one, their files are all there, and CI accepts it.
    assert update.returncode == 0, update.stderr

    recorded_answers = yaml.safe_load(
        (repository / ".copier-answers.yml").read_text(encoding="utf-8")
    )
    assert recorded_answers["languages"] == ["python", "typescript", "csharp"]

    for language in ("python", "typescript", "csharp"):
        assert (repository / language / "README.md").exists()

    assert layout_check.returncode == 0, layout_check.stdout


# The MIT License after its copyright line, typed out in full: CI checks for the
# whole license, so an abbreviated fixture would fail for the wrong reason.
MIT_BODY: Final = (
    "Permission is hereby granted, free of charge, to any person obtaining a copy\n"
    'of this software and associated documentation files (the "Software"), to deal\n'
    "in the Software without restriction, including without limitation the rights\n"
    "to use, copy, modify, merge, publish, distribute, sublicense, and/or sell\n"
    "copies of the Software, and to permit persons to whom the Software is\n"
    "furnished to do so, subject to the following conditions:\n\n"
    "The above copyright notice and this permission notice shall be included in all\n"
    "copies or substantial portions of the Software.\n\n"
    'THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR\n'
    "IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,\n"
    "FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE\n"
    "AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER\n"
    "LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,\n"
    "OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE\n"
    "SOFTWARE.\n"
)

EXISTING_MIT_LICENSE: Final = (
    "MIT License\n\nCopyright (c) 2021 An Earlier Author\n\n" + MIT_BODY
)

# An existing repository's own license in the template's reserved format, written
# by hand before adoption: the writing reserved, the rest under MIT.
EXISTING_RESERVED_LICENSE: Final = (
    "The writing in content/ is Copyright (c) 2021 An Earlier Author. "
    "All rights reserved.\n\n"
    "No license is granted to copy, modify, publish, or distribute the material in\n"
    "content/, in whole or in part. The MIT License below does not apply to it.\n\n"
    + EXISTING_MIT_LICENSE
)


def make_existing_repository(repository: Path, license_text: str) -> str:
    """Make a repository that predates the template, already in its layout.

    It has its own README and license, writing in ``content/``, a workflow of its
    own, and an ignored folder holding a private file.

    Args:
        repository: The folder to create it in.
        license_text: The text of its ``LICENSE``.

    Returns:
        The SHA of its one commit.

    """
    files = {
        "README.md": "# Old notes\n\nWritten long before the template.\n",
        "LICENSE": license_text,
        "content/notes.md": "# Notes\n\nA paragraph of the writing.\n",
        ".github/workflows/old.yml": "name: old\non: push\njobs: {}\n",
        ".gitignore": "private/\n",
        "private/draft.md": "Not for publication.\n",
    }
    for relative_path, text in files.items():
        file_path = repository / relative_path
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(text, encoding="utf-8")

    git(repository, "init", "--quiet")
    git(repository, "add", "--all")
    git(repository, "commit", "--quiet", "-m", "before the template")
    return head_revision(repository)


def adopt_template(
    template_copy: Path, repository: Path, license_answer: str = "content-reserved"
) -> None:
    """Run Copier over an existing repository, as the README's adoption steps do.

    Copier overwrites the files it shares and leaves the ones the repository owns;
    the adopter reviews the difference with Git before committing.

    Args:
        template_copy: The template's temporary Git repository.
        repository: The existing repository's root.
        license_answer: The license answer to adopt with.

    """
    run_copy(
        str(template_copy),
        repository,
        data={
            **COMMON_ANSWERS,
            "project_name": "old-notes",
            "repo_kind": "documentation",
            "license": license_answer,
        },
        defaults=True,
        overwrite=True,
        vcs_ref="v0.1.0",
        quiet=True,
    )


def test_adopting_an_existing_repository_then_updating_twice_keeps_its_own_files(
    template_copy: Path, tmp_path: Path
) -> None:
    """A repository that predates the template can adopt it and keep updating.

    Its files weren't generated from the release its answers record, which is the
    case an ordinary update test doesn't cover. Its README, license, writing, and
    old workflow must come through adoption and two later releases untouched, a
    shared file it then edits must keep the edit, and CI must accept each step.
    """
    # Arrange: an existing repository, adopted at v0.1.0 with its ignore rule put
    # back, as the README tells the adopter to do, and committed; then an edit to
    # a shared file, committed; and two later releases, each changing a shared
    # file, the second adding a file.
    repository = tmp_path / "existing"
    before_adoption = make_existing_repository(repository, EXISTING_RESERVED_LICENSE)
    kept_paths = ["README.md", "LICENSE", "content/notes.md", "private/draft.md"]
    kept_paths.append(".github/workflows/old.yml")
    kept_texts = {
        path: (repository / path).read_text(encoding="utf-8") for path in kept_paths
    }

    # Adopting replaces .gitignore, so its rule is put back.
    adopt_template(template_copy, repository)
    ignore_path = repository / ".gitignore"
    ignore_rule_survived = "private/" in ignore_path.read_text(encoding="utf-8")
    ignore_path.write_text(
        ignore_path.read_text(encoding="utf-8")
        + "\n# This repository's own\nprivate/\n",
        encoding="utf-8",
    )
    git(repository, "add", "--all")

    # CI's decision runs before the commit, as it would on the pull request.
    adoption_check = run_decision(repository, "pull_request", before_adoption)
    git(repository, "commit", "--quiet", "-m", "adopt the template")

    # The repository's own edit to a file that the template also has.
    support_path = repository / "SUPPORT.md"
    support_path.write_text(
        support_path.read_text(encoding="utf-8") + "\nA local line.\n",
        encoding="utf-8",
    )
    git(repository, "add", "--all")
    git(repository, "commit", "--quiet", "-m", "local edit")

    # The second release changes one shared file.
    template_style = template_copy / "template" / "STYLE.md.jinja"
    template_style.write_text(
        template_style.read_text(encoding="utf-8") + "\nFrom the second release.\n",
        encoding="utf-8",
    )
    release_template(template_copy, "v0.2.0")

    # The third release changes the file that has the local edit, and adds a file.
    template_support = template_copy / "template" / "SUPPORT.md.jinja"
    template_support.write_text(
        "<!-- From the third release. -->\n"
        + template_support.read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    (template_copy / "template" / "NEW.md").write_text("# New\n", encoding="utf-8")
    release_template(template_copy, "v0.3.0")

    # Act: update to each release in turn, running CI's decision as a pull
    # request before committing each one.
    update_checks = []
    for version_tag in ("v0.2.0", "v0.3.0"):
        base_revision = head_revision(repository)
        run_update(
            repository, defaults=True, vcs_ref=version_tag, overwrite=True, quiet=True
        )
        git(repository, "add", "--all")
        update_checks.append(run_decision(repository, "pull_request", base_revision))
        git(repository, "commit", "--quiet", "-m", f"update to {version_tag}")

    # Assert: first, adoption really did replace the repository's .gitignore, which is
    # why the README says to put its rules back.
    assert not ignore_rule_survived

    # CI accepted the adoption and both updates.
    assert adoption_check.returncode == 0, adoption_check.stdout
    assert "adopting the template" in adoption_check.stdout
    for update_check in update_checks:
        assert update_check.returncode == 0, update_check.stdout

    # The repository's own files are the same, and the private one stayed out of Git.
    for path, text in kept_texts.items():
        assert (repository / path).read_text(encoding="utf-8") == text, path

    assert "private/draft.md" not in git(repository, "ls-files").splitlines()

    # The edited file has both its local line and the template's change.
    support_text = support_path.read_text(encoding="utf-8")
    assert "A local line." in support_text
    assert "From the third release." in support_text
    assert "<<<<<<<" not in support_text

    # Everything else from both releases arrived.
    assert "From the second release." in (repository / "STYLE.md").read_text(
        encoding="utf-8"
    )
    assert (repository / "NEW.md").exists()

    # The answers say where the next update starts.
    recorded_answers = yaml.safe_load(
        (repository / ".copier-answers.yml").read_text(encoding="utf-8")
    )
    assert recorded_answers["_commit"] == "v0.3.0"
    assert recorded_answers["license"] == "content-reserved"


# Both ways an existing license can contradict the answer.
@pytest.mark.parametrize(
    ("existing_license", "license_answer", "expected_message"),
    [
        pytest.param(
            EXISTING_MIT_LICENSE,
            "content-reserved",
            "LICENSE doesn't reserve the writing in content/",
            id="reserved-answer-mit-license",
        ),
        pytest.param(
            EXISTING_RESERVED_LICENSE,
            "mit",
            "reserves the writing in content/, but the license answer is mit",
            id="mit-answer-reserved-license",
        ),
    ],
)
def test_adopting_with_a_license_that_contradicts_the_answer_fails_ci(
    template_copy: Path,
    tmp_path: Path,
    existing_license: str,
    license_answer: str,
    expected_message: str,
) -> None:
    """An adopted repository's own license must agree with the license answer.

    Copier keeps the existing LICENSE, so an answer that disagrees with it, in
    either direction, would leave CONTRIBUTING.md and the README describing terms
    the license doesn't grant, or granting what it reserves. CI refuses it until the
    maintainer makes them agree.
    """
    # Arrange: an existing repository with its own complete license, so only its
    # disagreement with the answer can fail.
    repository = tmp_path / "existing"
    before_adoption = make_existing_repository(repository, existing_license)

    # Act: adopt the template with the contradicting answer, and run CI's decision
    # as a pull request.
    adopt_template(template_copy, repository, license_answer)
    git(repository, "add", "--all")
    adoption_check = run_decision(repository, "pull_request", before_adoption)

    # Assert: LICENSE is still the repository's own, and the decision fails on it.
    assert (repository / "LICENSE").read_text(encoding="utf-8") == existing_license
    assert adoption_check.returncode == 1
    assert expected_message in adoption_check.stdout


def test_update_adding_a_language_then_a_release_keeps_local_work(
    template_copy: Path, tmp_path: Path
) -> None:
    """A language added at the same release survives the next release's update.

    Adding a language is an update to the current tag with a new answer; the next
    ordinary update must keep it, keep the repository's own README and code, and a
    second run of the same update must change nothing.
    """
    # Arrange: a Python repository with its own README and code, then C# added at
    # the same release, committed; then a new release that changes STYLE.md.
    repository = generate(
        template_copy,
        tmp_path / "code",
        {"project_name": "sample-code", "languages": ["python"]},
    )

    readme_text = "# sample-code\n\nThe project's own README.\n"
    (repository / "README.md").write_text(readme_text, encoding="utf-8")
    code_path = repository / "python/src/example/__init__.py"
    code_path.parent.mkdir(parents=True)
    code_path.write_text('"""Example."""\n', encoding="utf-8")
    git(repository, "add", "--all")
    git(repository, "commit", "--quiet", "-m", "own work")

    run_update(
        repository,
        data={"languages": ["python", "csharp"]},
        defaults=True,
        vcs_ref="v0.1.0",
        overwrite=True,
        quiet=True,
    )
    git(repository, "add", "--all")
    git(repository, "commit", "--quiet", "-m", "add C#")

    template_style = template_copy / "template" / "STYLE.md.jinja"
    template_style.write_text(
        template_style.read_text(encoding="utf-8") + "\nA later paragraph.\n",
        encoding="utf-8",
    )
    release_template(template_copy, "v0.2.0")

    # Act: update to the new release, commit, and update to it again, since a second run
    # shows whether the first one finished.
    run_update(repository, defaults=True, vcs_ref="v0.2.0", overwrite=True, quiet=True)
    git(repository, "add", "--all")
    git(repository, "commit", "--quiet", "-m", "update to v0.2.0")
    run_update(repository, defaults=True, vcs_ref="v0.2.0", overwrite=True, quiet=True)
    status_after_second_update = git(repository, "status", "--porcelain")

    # Assert: C# is still there, the README and code are untouched, the shared
    # change arrived, and the second update changed nothing.
    recorded_answers = yaml.safe_load(
        (repository / ".copier-answers.yml").read_text(encoding="utf-8")
    )
    assert recorded_answers["languages"] == ["python", "csharp"]
    assert (repository / "stylecop.json").exists()

    assert (repository / "README.md").read_text(encoding="utf-8") == readme_text
    assert code_path.read_text(encoding="utf-8") == '"""Example."""\n'
    assert "A later paragraph." in (repository / "STYLE.md").read_text(encoding="utf-8")

    assert status_after_second_update == ""


def test_update_answers_a_question_added_in_a_later_release_with_its_default(
    template_copy: Path, tmp_path: Path
) -> None:
    """A release that adds a question can update every repository unattended.

    The README requires every new question to have a default, so that
    ``copier update --defaults`` answers it and records the answer.
    """
    # Arrange: a repository, then a release adding a question with a default and a file
    # that uses it, so an answer that is recorded but never used would show.
    repository = generate(
        template_copy, tmp_path / "code", {"project_name": "sample-code"}
    )
    copier_configuration = template_copy / "copier.yml"
    copier_configuration.write_text(
        copier_configuration.read_text(encoding="utf-8")
        + "\nsupport_channel:\n  type: str\n  help: Where to ask questions\n"
        + "  default: issues\n",
        encoding="utf-8",
    )
    (template_copy / "template" / "SUPPORT_CHANNEL.md.jinja").write_text(
        "# Support\n\nAsk in {{ support_channel }}.\n", encoding="utf-8"
    )
    release_template(template_copy, "v0.2.0")

    # Act: update without giving the new answer, as an unattended update would.
    run_update(repository, defaults=True, vcs_ref="v0.2.0", overwrite=True, quiet=True)

    # Assert: the answer is recorded, so later updates keep it, and used in the new
    # file.
    recorded_answers = yaml.safe_load(
        (repository / ".copier-answers.yml").read_text(encoding="utf-8")
    )
    assert recorded_answers["support_channel"] == "issues"
    assert "Ask in issues." in (repository / "SUPPORT_CHANNEL.md").read_text(
        encoding="utf-8"
    )


def test_changelog_made_before_the_guide_was_split_keeps_its_link(
    template_copy: Path, tmp_path: Path
) -> None:
    """A changelog written by an older release still links to a place that exists.

    The changelog is written once and never updated, and v0.1.0 made it link to the
    commit message guide's section on version numbers, which has since moved to a page
    of its own. Without an anchor left in the guide, updating would break that link
    and turn the repository's own Markdown check red.
    """
    # Arrange: a new repository whose changelog has the link that v0.1.0 wrote.
    repository = generate(
        template_copy, tmp_path / "code", {"project_name": "sample-code"}
    )
    changelog = repository / "CHANGELOG.md"
    changelog.write_text(
        "# Changelog\n\nThe version numbers follow [the commit guide]"
        "(COMMIT_MESSAGE_GUIDE.md#choosing-the-version-number).\n",
        encoding="utf-8",
    )

    # Act: run the repository's own Markdown check, which follows links and anchors.
    markdown_check = run_markdown_check(repository, "--skip-unwrap")

    # Assert: it passes, so the anchor is still there.
    assert markdown_check.returncode == 0, markdown_check.stdout


def test_template_root_documents_have_working_links(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The template repository's own Markdown at its root has no broken links.

    The root documents are what a visitor reads first, and they aren't generated,
    so the generated repositories' checks never see them.
    """
    # Arrange: the Markdown check's module, loaded from the template's tools, and
    # the root's tracked Markdown files.
    module_path = TEMPLATE_ROOT / "template/tools/markdown/check_markdown.py"
    specification = importlib.util.spec_from_file_location(
        "template_check_markdown", module_path
    )
    assert specification is not None
    assert specification.loader is not None
    check_markdown = importlib.util.module_from_spec(specification)

    # Registered first, as Python's own import does: its dataclasses look it up.
    # monkeypatch takes it out again, so no other test can find it there.
    monkeypatch.setitem(sys.modules, "template_check_markdown", check_markdown)
    specification.loader.exec_module(check_markdown)

    root_markdown = [
        path
        for path in git(TEMPLATE_ROOT, "ls-files", "--", "*.md").splitlines()
        if "/" not in path
    ]

    tracked_paths = check_markdown.tracked_paths_and_folders(TEMPLATE_ROOT)
    parser = check_markdown.make_parser()
    tokens_of = {
        path: parser.parse((TEMPLATE_ROOT / path).read_text(encoding="utf-8"))
        for path in root_markdown
    }

    # Act: check links and whitespace with the functions the generated repositories use,
    # so both follow the same rules.
    problems = [
        f"{problem.path}:{problem.line_number}: {problem.message}"
        for path in root_markdown
        for problem in [
            *check_markdown.link_problems(
                path,
                tokens_of[path],
                TEMPLATE_ROOT,
                {
                    name: check_markdown.anchors_in(tokens_of[name])
                    for name in tokens_of
                },
                tracked_paths,
            ),
            *check_markdown.trailing_whitespace_problems(
                path,
                (TEMPLATE_ROOT / path).read_text(encoding="utf-8"),
                tokens_of[path],
            ),
        ]
    ]

    # Assert: no problems at all. The list holds each problem's file and line, so a
    # failure shows what to fix.
    assert problems == []
