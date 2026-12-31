# Contributing to repo-template

This repository is the [Copier](https://copier.readthedocs.io/) template the maintainer's own repositories are made from. It's public so anyone can read it, borrow from it, or suggest an improvement, but it's tuned to one maintainer's way of working, so the most useful contributions are bug reports and small fixes: a broken link, a wrong command, a check that passes when it shouldn't, or a generated file that comes out wrong.

## Reporting a problem

Open an issue saying what you ran, what you expected, and what happened, with the template release (the tag) and Copier version you used. Please report a security problem privately instead, as [SECURITY.md](SECURITY.md) describes.

## Changing the template

The files every generated repository gets are under `template/`; the rest of this repository is the template's own README, changelog, configuration, and tests. [README.md](README.md#changing-the-template) explains how the template is changed and released, and [AGENTS.md](AGENTS.md) lists the checks to run. In short:

1. Fork the repository, and make your change on a branch named for it, such as `fix/broken-link`.
2. Run the template's tests and the tools' checks, as AGENTS.md shows. They generate repositories from your copy of the template and check the result, so a change that breaks a generated repository fails them.
3. Add a line to [CHANGELOG.md](CHANGELOG.md) under "Unreleased", saying what a repository gets when it updates.
4. Open a pull request into `main`, saying what changed, why, and what you ran.

The rules for writing, testing, and commit messages are the ones every generated repository follows: read the rendered versions in any repository made from the template, or their sources in `template/`, such as the commit message guides for [people](template/COMMIT_MESSAGE_GUIDE.md.jinja) and for [AI assistants](template/COMMIT_MESSAGE_GUIDE_AI.md.jinja). Required checks use only free tools, so nothing needs a paid license or an account.

## Code of conduct

Be respectful and constructive. The [Contributor Covenant](https://www.contributor-covenant.org/version/2/1/code_of_conduct/), version 2.1, applies here as in every repository made from the template; report a problem to jjoefowler.dev@gmail.com.

## License

By contributing, you agree that your contribution is licensed under the repository's [MIT License](LICENSE).
