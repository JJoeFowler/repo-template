# Changelog

All notable changes to the template are recorded here, for the maintainer deciding when to update each repository made from it. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and each version is a tag that repositories update to with `copier update`. An entry says what a repository gets when it updates, and anything to do by hand afterward.

## [Unreleased]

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
