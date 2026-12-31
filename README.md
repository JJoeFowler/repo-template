# repo-template

The [Copier](https://copier.readthedocs.io/) template every one of Joe Fowler's repositories starts from: the documents, rules, editor settings, CI workflow, and language tooling they share, whatever they hold. Copier makes a new repository from it by asking a few questions, and later brings the template's improvements into each repository with `copier update`, keeping the repository's own changes.

Every repository made from it gets all the shared documents and rules, and the project folder, style guide, and CI job of each language it uses, chosen when it's made, so it shows no folder, guide, or job for a language it doesn't use. A few things are shared by all: the Python repository tools, and the editor settings for Python, TypeScript, PowerShell, and the data formats, which tools and data files can use anywhere. C#'s settings, tooling, and settings guide come only with C#. A language added later arrives through `copier update`; languages can't be removed.

## Contents

- [Making a repository](#making-a-repository)
- [What a repository gets](#what-a-repository-gets)
  - [The layout, and what CI does with it](#the-layout-and-what-ci-does-with-it)
  - [Adding a language to the template](#adding-a-language-to-the-template)
- [After making a repository](#after-making-a-repository)
- [Updating a repository from the template](#updating-a-repository-from-the-template)
- [Settings for a fork](#settings-for-a-fork)
- [Changing the template](#changing-the-template)
  - [Testing the template](#testing-the-template)
  - [What only GitHub can show](#what-only-github-can-show)
- [Adopting the template in an existing repository](#adopting-the-template-in-an-existing-repository)
- [License](#license)

## Making a repository

You need [uv](https://docs.astral.sh/uv/), which runs Copier without installing it, and Git. Pick the template release to use, normally the newest tag, then:

```bash
uvx copier@9.19.1 copy --vcs-ref <template-tag> gh:JJoeFowler/repo-template <new-repository-folder>
```

Copier asks the questions below, writes the files, and records the template version and the answers in `.copier-answers.yml`, which `copier update` needs later. Then make the setup commit, create an **empty** repository on GitHub with no README, license, or `.gitignore`, because the template supplies all three, and push:

```bash
cd <new-repository-folder>
git init --initial-branch=main
git add --all
git commit   # the setup commit: the maintainer approves its files and message first
git remote add origin https://github.com/JJoeFowler/<repository-name>.git
git push --no-follow-tags --set-upstream origin main
```

The setup commit is the one commit pushed straight to `main`; "Setting up a new repository" in the generated `docs/maintaining/repository.md` explains why. Once its `all checks` job passes, apply the GitHub settings as the generated `docs/repository-setup.md` describes, before any other work.

| Question | What it's for | Default |
|----------|---------------|---------|
| `project_name` | The repository's name: lowercase letters and digits, with single hyphens between words. Used in links and commands. | None |
| `project_description` | One sentence on what the repository is for, used in the README and AGENTS.md. | None |
| `repo_kind` | **Code** for libraries, tools, and applications, or **documentation** for a repository that mainly holds writing and notes, in `content/`; it may also choose languages for code beside them. It decides whether `content/` exists, the README's shape, the commit types, and a few sections. It can't be changed after creation. | Code |
| `license` | **MIT** for all of the repository's own material, or, for a documentation repository, **all rights reserved for the writing in `content/`, MIT for the rest**. It decides what `LICENSE` and the README say when they're first written, and what CONTRIBUTING.md says from then on. It can't be changed by a later update, and CI checks that `LICENSE` is still in the format the answer calls for: it catches a missing file, an incomplete MIT License, or the wrong scope. That's a consistency check, not a reading of the terms; the maintainer reviews the actual license and any notices on adoption and on any change. | MIT for code, reserved writing for documentation |
| `languages` | Any of Python, TypeScript, C#, and PowerShell, or none. Each chosen language gets its folder, guide, and CI job, and C# its settings and tooling. Languages can be added later, never removed. | Python for code, none for documentation |
| `maintainer_name` | The name in the license. | Joe Fowler |
| `github_owner` | The account that owns the repository, used in links and CODEOWNERS. | JJoeFowler |
| `contact_email` | The public address for Code of Conduct reports. | jjoefowler.dev@gmail.com |
| `copyright_year` | The year in the license, between 2000 and 2100. | None |
| `dated_file_time_zone` | Documentation only: the time zone dated file names use. | UTC |
| `maintainer_label` | Documentation only: the label that marks the maintainer's own decisions in notes. | The first name, in capitals |

**Why not GitHub's "Use this template" button.** The files a repository gets live in `template/`, and this repository's root holds the template's own README, changelog, `copier.yml`, and tests, which no repository should get. The button copies the root as it is, so it would make a copy of the template's source rather than a repository, with unrendered `{{ }}` placeholders in it. This repository is therefore not marked as a GitHub template; Copier is the only way to use it. A repository made some other way can adopt the template later; see [Adopting the template in an existing repository](#adopting-the-template-in-an-existing-repository).

## What a repository gets

| Path | What it holds |
|------|---------------|
| `COMMIT_MESSAGE_GUIDE.md` | How to write a commit message or a pull request by hand. It's short. |
| `COMMIT_MESSAGE_GUIDE_AI.md` | The full guide for AI assistants, with examples and a checklist. |
| `docs/maintaining/` | How changes get in, one page each: approval and privacy, branches and rebasing, merging, releasing, and the repository itself, with its protection, CI jobs, setup, and template updates. |
| `docs/images/` | The figures the guides show. |
| `CONTRIBUTING.md` | The short introduction for people: how to make a small fix or a larger change, and what to know about checks, licenses and privacy. |
| `CONTRIBUTING_AI.md` | The full guide for AI assistants: the repository's layout, the commands for the checks, the license rules, and the rules for Markdown. |
| `STYLE.md` | The coding standard for every language: documentation, naming, structure, and tests. |
| `docs/style/` | One guide per language: Python, TypeScript, C# with its tooling page and a settings guide that explains every analyzer and formatting setting, and PowerShell; and `content.md`, the rules for Markdown, including the backslash rule for lines that must stay separate. |
| `AGENTS.md`, `CLAUDE.md`, `AGENTS_MAINTAINER.md` | Instructions for AI assistants working in the repository, and the extra rules for one working on the maintainer's behalf. |
| `README.md`, `SECURITY.md`, `SUPPORT.md`, `CODE_OF_CONDUCT.md`, `CHANGELOG.md`, `LICENSE` | The usual community files, ready to fill in. |
| `.github/` | The CI workflow, Dependabot's configuration, the issue forms, the two pull request templates (a short default and a detailed one for substantial and AI-prepared changes), and CODEOWNERS. |
| `.github/settings/`, `docs/repository-setup.md` | The GitHub settings and rulesets, applied by a script in `tools/`, and the steps to do in the browser. |
| `.editorconfig`, `.gitattributes`, `.gitignore` | Encoding, line endings, and indentation, and what Git ignores. With C#, the `.editorconfig` also holds every C# formatting, naming, and analyzer setting. |
| `stylecop.json`, `eng/CodeStyle/Team.DotSettings` | With C# only, the rest of its tooling: StyleCop's settings, and the ReSharper and Rider member layout and cleanup profile. |
| `.unwrapignore` | The list of Markdown files exempt from the unwrap check, empty to start with. |
| `tools/` | The repository's own development tools, with a locked environment: the Markdown check (unwrapped paragraphs, trailing spaces, and links), the script that applies the GitHub settings, the script that decides which CI jobs run and checks the repository against its answers, and, with PowerShell, the script that lints and tests it, and, with C#, the settings-guide synchronizer. |
| `python/`, `typescript/`, `csharp/`, `powershell/` | One folder for each language chosen, holding a short README until its project is added. |
| `content/` | Documentation repositories only: the writing and notes the repository exists to hold, starting with `content/session-notes/`. |

### The layout, and what CI does with it

Every repository has the same top-level folders: `docs/` for its own documentation, `tools/` for its development tools, and a folder for each language it uses: `python/`, `typescript/`, `csharp/`, or `powershell/`. A documentation repository also has `content/`, for the material it exists to hold; a code repository never does. The governance files stay at the root.

The CI workflow, `.github/workflows/ci.yml`, is one file covering everything, with a job for each language the repository uses. Its first job runs `tools/ci/decide_jobs.py`, which does two things. It checks the repository against its answers, and fails if they've been broken: the answers file and the workflow disagree; a language was removed, or the kind or license changed, since the base commit; a language's folder holds code but not a complete project, such as one whose manifest was deleted; or a whole project disappeared. Then it decides which language jobs the change affects: a language runs when its project is in place and the change touches its folder, or any file outside the language folders that isn't Markdown. A language chosen before its code exists skips its job until the project is added. The Markdown and tools jobs run on every change. A final job, `all checks`, passes only when every other job passed or was skipped, and is the one check the main branch's ruleset requires.

### Adding a language to the template

More languages are expected, such as Rust and Kotlin. Adding one to the template takes, in one pull request here:

- a choice in the `languages` question in `copier.yml`, such as `Rust: rust`;
- a top-level folder named for the language, spelled out, such as `rust/` or `kotlin/`, with a placeholder README, the folder's name conditional on the choice like the other languages', and the README added to `_skip_if_exists` in `copier.yml`;
- a job in `ci.yml.jinja`, inside the language's `{% if %}` block, with an output for it in the first job and its name in `all checks`; and the language in `tools/ci/decide_jobs.py`: in `ALL_LANGUAGES`, and in `missing_project_files`, which says what a complete project needs (`Cargo.toml` and `Cargo.lock`, say), with tests;
- a guide, `docs/style/<language>.md`, its name conditional on the choice, following the others' "baseline" and "extra mile" structure, linked from STYLE.md;
- an `.editorconfig` section, conditional on the choice, with the language's conventional indentation and width;
- its commands in CONTRIBUTING_AI.md and AGENTS.md, a checkbox in the pull request template, an option in the bug report form, a scope in the commit guide and a line under "CI jobs" in `docs/maintaining/repository.md.jinja`, and its ecosystem noted in `dependabot.yml`, each conditional on the choice; and the language's paths in the template tests' `LANGUAGE_PATHS`.

## After making a repository

Fill in what's specific to the project, in pull requests after the setup commit:

- **README.md:** the project's own README, in place of the generated outline. For a documentation repository, the index of `content/`.
- **COMMIT_MESSAGE_GUIDE_AI.md, "Commit types and scopes":** the repository's own types and scopes.
- **docs/maintaining/repository.md, "CI jobs":** the supported versions each CI job tests.
- **docs/maintaining/releasing.md:** how version numbers are chosen, and how the project is released and published.
- **STYLE.md, CONTRIBUTING.md, and AGENTS.md:** each has a "This repository" section, or a note marked "This repository", for the project's own rules.
- **SECURITY.md, "What this project promises":** what the project protects against, so a reporter can tell a vulnerability from an ordinary bug.
- **The issue forms:** the project's parts in the bug report's dropdown.
- **.github/CODEOWNERS:** who reviews which parts, if anyone besides the maintainer.

To add a language the repository wasn't made with, update with a new languages answer, at the template release the repository is already on, as "Adding a language" in the generated `docs/maintaining/repository.md` shows: `uvx copier@9.19.1 update --defaults --vcs-ref <current-tag> --data 'languages=["python", "typescript", "csharp"]'`, listing every language the repository should have. The update adds the language's folder, guide, and CI job, and records the answer for later updates. Languages can only be added, and the kind and the license never change: the generated CI compares the answers with the base commit's and with the workflow, and fails on any other change to them.

## Updating a repository from the template

In a repository made from the template, from a clean checkout, on a new feature branch, named with the date because branches are never deleted:

```bash
git status --porcelain     # must print nothing
git switch -c chore/template-update-2026-01-31 origin/main
uvx copier@9.19.1 update --defaults --vcs-ref <template-tag>
git status --short         # review additions, changes, deletions, and unmerged files
git diff
```

Copier compares the template version recorded in `.copier-answers.yml` with the new one, and merges the difference into the repository's files: the template's changes arrive, and the repository's own edits, such as its filled-in "This repository" sections, are kept where they don't clash. Where both changed the same lines, Copier leaves conflict markers to resolve by hand. Copier can't know about everything a repository did, such as a file it renamed, so review the whole result, deletions included, and run every check. The result is reviewed and merged like any other change; "Updating from the template" in the generated `docs/maintaining/repository.md` has the details.

**Seeds: written once, never updated.** A few files belong to the repository outright once it exists, and are listed under `_skip_if_exists` in [copier.yml](copier.yml): `README.md` and `CHANGELOG.md`, which are the project's own from day one; `LICENSE`, which carries the year the repository was made; `.github/CODEOWNERS` and `.unwrapignore`, which are per-repository decisions; and the language folders' placeholder READMEs, which each project replaces with its own. An update never changes them, so a later template improvement to one of them doesn't arrive; copy it by hand if it's wanted. But Copier skips them only while they exist: **a deleted seed is written again** by the next update, so deleting one is no way to opt out of it. Everything else is shared and updatable: the guides, STYLE.md, the contributing guides, the commit message guides, AGENTS.md, the workflow, the settings files, and the tools.

A shared file a repository deletes stays deleted, even when the template later changes it. The template's tests check both behaviors.

An update changes files only, never the settings on GitHub. When it changes the settings files, preview and apply them separately, as the generated `docs/repository-setup.md` describes.

**The Copier version.** The template is tested with Copier 9.19.1, which `_min_copier_version` requires, and every command here pins it with `uvx copier@9.19.1`, so an update gives the same result whenever it's run. Moving to a newer Copier is a template change like any other: raise the version in `copier.yml`, the commands, and the template's own lockfile together, and release it.

## Settings for a fork

A fork of somebody else's project isn't made from this template, but it can use lighter GitHub settings from here. [fork-settings/](fork-settings/README.md) holds them, with a table that compares them with the full ones, and the command that applies them.

## Changing the template

Suggestions and fixes from anyone are welcome: [CONTRIBUTING.md](CONTRIBUTING.md) explains how, and [SECURITY.md](SECURITY.md) how to report a security problem privately. The template is changed like any other repository: a feature branch, a pull request, and the maintainer's approval, following its own [commit message guide](template/COMMIT_MESSAGE_GUIDE.md.jinja), or the [full one](template/COMMIT_MESSAGE_GUIDE_AI.md.jinja) for an AI assistant. Then:

- **Record the change** in [CHANGELOG.md](CHANGELOG.md), saying what a repository gets when it updates, and anything to do by hand.
- **Release it with a tag**, `vMAJOR.MINOR.PATCH`, on `main`. Repositories update to a tag, never to an arbitrary commit, so every repository's `.copier-answers.yml` names a release whose contents are known. A change that needs repositories to do something by hand, such as a renamed file or a new question, raises the minor version while the template is `0.x`.
- **Keep the fill-in notes stable.** A repository replaces each "This repository" note with its own text, so rewording a note makes every such repository's next update stop on a conflict there. Change a note only when its guidance really changes.
- **Keep the pinned actions current.** Dependabot proposes updates for the actions in this repository's own workflow, `.github/workflows/template.yml`, but can't see the workflows in `template/.github/workflows/`; update the same actions' pins there in the same pull request, and check for a newer CodeQL action, which only `codeql.yml` uses, so new repositories start current. Each repository's own Dependabot also proposes these updates; when it has taken the same version, `copier update` sees an identical change and merges it without a conflict. Dependabot can't see four other things, which are updated by hand: the python-text-tools commit, which appears in both workflows and in the generated CONTRIBUTING_AI.md's command; the PowerShell module versions in `tools/ci/Test-PowerShellProject.ps1`; the Copier version in the commands; and `template/tools/uv.lock`, whose project file is a `.jinja` template Dependabot doesn't recognize. `.github/dependabot.yml` says how to update that lockfile.
- **Only the kind and the languages decide which files exist**: the kind adds `content/` to a documentation repository and the release figure to a code one, and each language its own files. Every other question may change what a file says, not whether it exists, so a repository never loses a shared file because of an answer. A new question added in a later release needs a default, so `copier update --defaults` can answer it for every existing repository.

Files that need the answers end in `.jinja`, and Copier renders them with [Jinja](https://jinja.palletsprojects.com/); every other file is copied as it is. A language's own files and folders have names such as `{% if 'csharp' in languages %}csharp.md{% endif %}`, which render to nothing, and so aren't created, when the language isn't chosen. `ci.yml.jinja` is rendered too, to hold only the chosen languages' jobs; GitHub Actions' own `${{ }}` expressions sit inside `{% raw %}` blocks there, so Jinja leaves them alone.

### Testing the template

The tests generate repositories with Copier and run the generated repositories' own tools on them, so they test what a repository actually gets:

- **Rendering:** each kind with no languages, with Python and TypeScript, and with all four is complete, has exactly its languages' files, and passes its own Markdown and tools checks; and all 32 combinations of kind and languages render a workflow whose jobs, outputs, gate, and arguments match the answers.
- **Updates:** a later release's changes arrive, local edits are kept, clashes become conflicts, a deleted seed returns and a deleted shared file doesn't, a new question takes its default, and a language added at one release survives the next.
- **The rules CI enforces**, by running the generated decision script on real commits: a dropped language, a changed kind, a changed license in either direction, and a hand-edited answers file all fail.
- **The documented commands:** the two commands the generated `docs/maintaining/repository.md` gives for adding a language are read out of it and run as written.
- **Adoption:** an existing repository with its own README, license, workflow, and ignored files adopts the template and updates through two releases, keeping all of them; one whose license contradicts the answer fails CI.
- **Windows:** every template path is legal on Windows and short enough for a default checkout, and the whole suite also runs on Windows in CI, split over four runners so it takes about as long as Linux. Each runner runs one shard, balanced by the measured times in `tests/test_durations.json`, and `all checks` fails unless the shards together ran every collected test exactly once and passed (`tests/check_shards.py`). `pytest --shard 2/4` runs one shard locally; without `--shard`, every test runs.

What the tests can't show is listed under [What only GitHub can show](#what-only-github-can-show). From this repository's root:

```bash
uv sync --locked
uv run --locked ruff format --check .
uv run --locked ruff check .
uv run --locked mypy
uv run --locked pytest
```

One test also runs unwrap-markdown on a generated repository when the `UNWRAP_MARKDOWN` environment variable names `unwrap_markdown.py` in a python-text-tools checkout, and is skipped otherwise. The tools copied into every repository have a configuration that is itself a template, so they're checked in a repository generated with every language, as the template's CI does:

```bash
uv run --locked copier copy --defaults --vcs-ref HEAD --data project_name=tools-check --data 'project_description=Checks the repository tools.' --data copyright_year=2026 --data 'languages=["python", "typescript", "csharp", "powershell"]' . /tmp/tools-check
cd /tmp/tools-check/tools
uv sync --locked
uv run --locked ruff format --check . && uv run --locked ruff check . && uv run --locked mypy . && uv run --locked pytest
```

### What only GitHub can show

Nothing here runs a generated workflow on GitHub, so a few things are checked by hand, at the points named:

- **Workflow syntax.** Run [actionlint](https://github.com/rhysd/actionlint) on a rendered `ci.yml` after changing `ci.yml.jinja`; it isn't part of the test suite.
- **The template's own workflow.** `template.yml` first runs on the setup commit's push: check that its Linux and Windows jobs and `all checks` report, then turn on the ruleset.
- **The generated workflow, before the first tag.** `ci.yml.jinja` can't run in this repository. Before tagging v0.1.0, generate two throwaway repositories from the setup commit, one with Python and TypeScript (or all four languages) and one documentation repository with none, push them to GitHub, and check a first push, a small pull request, a manual run, and one pull request that drops a language, which must fail. Only then tag the release.
- **Each language's job.** A language's job first runs when its first project is added, and the PowerShell script has never run anywhere before that. The generated CONTRIBUTING_AI.md's "A language's first project" says what that pull request must show; for PowerShell, that includes installing the modules, a passing and a failing test, a run with no passing test, and an analyzer warning, in each of its three matrix cells.
- **How long the suite takes.** When tests are added or get much slower, refresh `tests/test_durations.json` from a Windows run's slowest-tests list, so the shards stay even; a test it doesn't list counts as 3 seconds. `template.yml` prints the 25 slowest tests, the reason for each skip, and the runner's environment. To compare settings, such as pytest-xdist workers or a Windows split, run `.github/workflows/benchmark.yml` by hand from the Actions tab; it runs each trial on its own runner and uploads the timings, test IDs, and outcomes. It's never part of `all checks`.
- **Before tagging a release of the template:** `git ls-remote` each pinned action's tag and the python-text-tools tag, and compare with the SHAs in both workflows.

## Adopting the template in an existing repository

A repository that predates the template, or was made without Copier, can adopt it. On a feature branch, first move the repository's files into the template's layout, such as its writing into `content/`, in a commit of its own, so the history shows the moves. Then run Copier over the checkout:

```bash
uvx copier@9.19.1 copy --vcs-ref <template-tag> gh:JJoeFowler/repo-template .
```

Copier asks the questions, and asks before overwriting each file the repository already has, except those under `_skip_if_exists`, which it leaves alone. That includes `README.md` and `LICENSE`: **Copier never brings an existing README or license into line with the answers**, so before committing, check by hand that they say what the `license` answer says. If the answer reserves the writing, `LICENSE` must reserve it, and CI fails until it does; keep an existing license as it is unless the maintainer has decided to change it. Every file the template shares is replaced with the template's version, `.gitignore` included: **save the repository's own ignore rules first, put them back before `git add`**, and check `git status --short --untracked-files=all`, since `git diff` doesn't show files that are no longer ignored. Review every difference with `git diff`, merge anything the repository's old files said that the template's don't, and commit the result with `.copier-answers.yml`; from then on, `copier update` works as for any other repository. If the repository already requires a status check, switch to `all checks` in two steps: require both until the new one has reported, then drop the old one. Rehearse an adoption on a copy first: the template's tests cover adopting a repository and updating it twice, but not your repository's own files. `copier recopy` is for a repository that already has an answers file, and discards its local changes, so it isn't the tool for adoption.

## License

[MIT](LICENSE). Copyright (c) 2026 Joe Fowler.
