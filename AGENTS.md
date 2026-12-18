# AGENTS.md

This repository is a [Copier](https://copier.readthedocs.io/) template: the files under `template/` are what every one of the maintainer's repositories is made from, and the rest is the template's own README, changelog, configuration, and tests. Read [README.md](README.md) first.

The rules for working here are the template's own rules, so follow [template/AGENTS.md.jinja](template/AGENTS.md.jinja), [template/AGENTS_MAINTAINER.md](template/AGENTS_MAINTAINER.md) when working on the maintainer's behalf, and the documents they link to, as if this were a repository made from the template. Where they say "this repository", read "the template". Three things differ:

- **A change here reaches every repository** that updates to the next release. Say in each commit message and pull request what a repository gets when it updates, and add an entry to [CHANGELOG.md](CHANGELOG.md).
- **Files ending in `.jinja` are templates.** Copier renders them with the answers to its questions; every other file under `template/` is copied as it is. Never put `{{` or `{%` in a file that isn't meant to be rendered. A language's own files have names that render to nothing when it isn't chosen, such as `{% if 'csharp' in languages %}csharp.md{% endif %}`; and in `ci.yml.jinja`, GitHub Actions' `${{ }}` expressions stay inside `{% raw %}` blocks.
- **Run the template's tests as well as the tools' checks**, from the repository root:

  ```bash
  uv run --locked ruff format --check .
  uv run --locked ruff check .
  uv run --locked mypy
  uv run --locked pytest
  # The repository tools, in a repository generated with every language
  uv run --locked copier copy --defaults --vcs-ref HEAD --data project_name=tools-check --data 'project_description=Checks the repository tools.' --data copyright_year=2026 --data 'languages=["python", "typescript", "csharp", "powershell"]' . /tmp/tools-check
  (cd /tmp/tools-check/tools && uv sync --locked && uv run --locked ruff format --check . && uv run --locked ruff check . && uv run --locked mypy . && uv run --locked pytest)
  ```

Never create or move a release tag without the maintainer's approval: repositories update to tags, so a tag is a release.
