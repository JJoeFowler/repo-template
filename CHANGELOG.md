# Changelog

All notable changes to the template are recorded here, for the maintainer deciding when to update each repository made from it. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and each version is a tag that repositories update to with `copier update`. An entry says what a repository gets when it updates, and anything to do by hand afterward.

## [Unreleased]

### Added

- Every repository gets its GitHub settings as files: `.github/settings/rulesets.json` and `repository.json`, `tools/github/apply_settings.py` to apply them, and `docs/repository-setup.md`. The script previews by default and reads the settings back after applying. **To do by hand after updating:** preview, reconcile existing protection, then apply, as `docs/repository-setup.md` describes.
- A CodeQL workflow, `.github/workflows/codeql.yml`, scans every pull request, including those from forks, which CodeQL's default setup leaves out. **To do by hand after updating:** remove any other CodeQL workflow. Applying the settings turns default setup off and switches this workflow on; GitHub switches the workflow off whenever default setup is turned on.
- `tools/github/apply_settings.py` can also apply lighter settings to a fork, with `--fork` and a folder given by `--settings-dir`. The template repository has such a folder, `fork-settings/`, which isn't copied into other repositories. Without `--fork`, forks are still refused, and so are files for a fork. In both cases the script checks before every write that the name still belongs to the same repository, and options must be written out in full. A fork's files can't switch its protection off. No settings file can rename the repository, archive it, switch its default branch or change who can see it. Nothing to do by hand.
- A commit message starts with a TL;DR, one to three sentences for a person who reads nothing else, and has a Background section before Why, which explains everything the message names and how it all fits together. The detailed pull request template gets the same Background section.
- The commit message guide says how to gather evidence before writing a commit message or a pull request description, and the detailed pull request template and `AGENTS.md` point to it.
- Every long guide has a contents list near the top, and `docs/style/content.md` says when a guide needs one.
- Three small figures, in `docs/images/`: how a contribution gets in, how rebasing works, and, in a code repository, what happens in a release. `docs/style/content.md` says how to draw one.

### Changed

- The commit message guide is split up. `COMMIT_MESSAGE_GUIDE.md` is now a short guide for people who write a message by hand, and says why details matter here. `COMMIT_MESSAGE_GUIDE_AI.md` is the full guide, for messages an AI assistant writes. Five new pages in `docs/maintaining/` hold the rest: `approval.md`, `branches.md`, `merging.md`, `releasing.md` and `repository.md`. The rules are the same, apart from two changes described below: lockfiles in a release, and scopes in a documentation repository. **To do by hand after updating:** if you filled in Part 2 of the old guide, the update stops on a conflict there. Move your commit types and scopes to `COMMIT_MESSAGE_GUIDE_AI.md`, move your CI versions to "CI jobs" in `repository.md`, and move your text about releases to `releasing.md`. In a documentation repository, point step 5 of the README's "How to use this repository" at `COMMIT_MESSAGE_GUIDE_AI.md`. If your own files link to a section that moved, the Markdown check lists those links; point them at the new pages.
- The contributing guide is split up in the same way. `CONTRIBUTING.md` is a short guide for people, and `CONTRIBUTING_AI.md` has all the rules and the commands for the checks. Your "This repository" section stays in `CONTRIBUTING.md`, now at the end. **To do by hand after updating:** if you filled that section in, the update stops on a conflict there. Keep only your own text for that section, and delete the note and the old sections below it, which are now in `CONTRIBUTING_AI.md`. The Markdown check also lists links of your own to a section that moved. Point them at `CONTRIBUTING_AI.md`.
- `docs/repository-setup.md` starts by saying who needs it and when. How to add a language moved from `CONTRIBUTING.md` to `docs/maintaining/repository.md`.
- Pages that are only for the maintainer and the AI assistants working for him say so in their title and in a red box at the top.
- Preparing a release also updates the lockfiles that record the package's own version, `uv.lock` and `package-lock.json`, and `releasing.md` says how for each language.
- In a documentation repository, a commit's scope names a folder under `content/`, or `docs` for the repository's own documentation. The guide used to say that scopes name folders under `docs/`, which contradicted its own example.
- A new repository's README links to the maintainer's pages. An update never changes an existing README, so nothing arrives there. **To do by hand, if you want it:** add links to `docs/maintaining/` yourself.
- The protection the commit message guide describes: a pull request's branch is rebased onto `main` and must be up to date before merging, an approval is dismissed by a new push, CodeQL's analysis of `main` is checked before its results are required, and no branch is deleted, merged ones included, unless it has first been archived under an `archive/` tag, which a new ruleset protects.
- Every rebase starts with a local copy of the branch, which is kept and never pushed. The rebase stops if the branch on GitHub holds commits the copy doesn't, and the push names both the reviewed commit it sends and the exact commit it may replace. Git settings that would move the saved copy or publish extra tags are switched off for these commands.
- Rewriting `main` or moving a tag is a last resort that needs the maintainer's explicit approval, such as for a pushed secret, where the guide said it's never done.
- The Python tools in `tools/` follow the whole Python style guide, in their code as well as their comments. Nothing to do by hand.
- Dependabot opens one pull request a month, with the updates of every language and of the actions together. It used to open one a week for each ecosystem, and one more for each new major version. A new major version of a package is no longer proposed, so the maintainer raises it by hand; security updates still open as soon as they're found. The template repository's own Dependabot changes in the same way. **To do by hand after updating:** in `.github/dependabot.yml`, give every ecosystem you added yourself the keys of the `tools/` entry: `patterns`, `multi-ecosystem-group` and `ignore`, in place of `schedule`, `commit-message` and `groups`. Then close the pull requests Dependabot opened under the old settings.

### Fixed

- The Python style guide no longer says that the checks catch the layout of a test's Arrange, Act, and Assert comments. Review does, unless a project adds that check itself.
- The Markdown guide no longer sends readers of a code repository to a time zone and labels that only a documentation repository has.
- `tools/ci/decide_jobs.py`, `tools/markdown/check_markdown.py`, and `tools/settings-guide/sync_settings_guide.py` exit with status 2 and an error message when they can't run, such as when Git fails, a file isn't UTF-8 or can't be written, or uv can't be started. They used to end with a traceback and status 1, which means that a check found a problem.
- `tools/ci/decide_jobs.py` stops when Git can't say what a pull request's merge commit is built on. It used to skip that check without a word.
- `tools/ci/decide_jobs.py` lets a pull request repair an answers file that was committed in an encoding other than UTF-8. Such a file used to block every later pull request, the repair included.

## [0.1.0] - 2026-12-21

### Added

- The first version of the template, for code and documentation repositories: the shared documents; style guides for Python, TypeScript, C#, PowerShell, and Markdown content; the C# tooling and its settings guide; one CI workflow for the chosen languages and for Markdown, whose first job fails rather than skips when a repository contradicts its template answers, or changes them in a way an update must not; two pull request templates, a short default and a detailed one; and the repository tools. A `languages` question chooses which of Python, TypeScript, C#, and PowerShell a repository gets, and languages can be added later but not removed. A `license` question chooses MIT, or, for a documentation repository, all rights reserved for the writing in `content/` with MIT for the rest, which is the default there. The kind and the license can't be changed by a later update, and CI checks that `LICENSE` agrees with the license answer.

### Changed

- The template repository's own Dependabot no longer has a job for `template/tools`, which failed on every run because that folder's project file is a `.jinja` template Dependabot doesn't recognize. `template/tools/uv.lock` is now updated by hand, as `.github/dependabot.yml` describes. Repositories made from the template are unchanged: each one's own Dependabot keeps its `tools/uv.lock` current.
- The template repository's own CI now reports its 25 slowest tests, each skip's reason, and the runner's environment, and a hand-run benchmark workflow times the suite under different settings, to make the template's checks faster without dropping any. pytest-xdist is a new development dependency of the template repository only. Repositories made from the template are unchanged.
- The template repository's own Windows checks now run the whole suite split over four runners, balanced by measured time, with two workers each, so a pull request waits about 2½ minutes instead of about 10½. The required check fails unless the four shards together ran every collected test exactly once and passed. Repositories made from the template are unchanged.
- Dependabot, in every repository made from the template and in the template repository itself, now groups each ecosystem's minor and patch updates into one pull request a week, instead of one pull request per dependency. A major update still opens a pull request of its own, and security updates, once they're turned on in a repository's settings, are neither grouped nor delayed. When a language's project is added, its ecosystem gets a group of the same kind.
- The template repository's own checks now cancel a pull request's run when a newer commit is pushed to it, as generated repositories' CI already did, so a pull request waits for one run instead of several in turn. Nothing else cancels a run in progress, so each commit on `main` still gets its own complete run.

[Unreleased]: https://github.com/JJoeFowler/repo-template/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/JJoeFowler/repo-template/releases/tag/v0.1.0
