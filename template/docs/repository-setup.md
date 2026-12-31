# Setting up this repository on GitHub (for maintainers only)

> [!CAUTION]
>
> **FOR MAINTAINERS ONLY.** That means the maintainer and the AI assistants working for him. If you're contributing, you don't need this page.

This page turns on the protection and security settings that live on GitHub rather than in the repository's files. You need it at three moments:

- **Once, right after creating the repository**, when the setup commit is on `main` and its `all checks` job has passed. Don't begin normal work until the protection has been verified.
- **Whenever the files in `.github/settings/` change**, whether you changed them or a template update did.
- **After updating a repository made from an older template**, as [the last section](#repositories-updated-from-an-older-template) describes.

A script does most of the work: it shows what would change, and applies it once you say so. The settings are intended for public repositories on GitHub.com; private repositories may require paid features.

## Contents

- [Before applying](#before-applying)
- [Apply the settings](#apply-the-settings)
- [What is applied](#what-is-applied)
- [Settings for a fork](#settings-for-a-fork)
- [Verify the hosted behavior](#verify-the-hosted-behavior)
- [Finish in the browser](#finish-in-the-browser)
- [Repositories updated from an older template](#repositories-updated-from-an-older-template)

## Before applying

1. **Install the tools**: [uv](https://docs.astral.sh/uv/) and the [GitHub CLI](https://cli.github.com/).
2. **Sign in to GitHub.com**, with `gh auth login --hostname github.com` if needed, then check with `gh auth status --hostname github.com`. The account needs administrator access to the repository, and the token needs the permissions listed below. Never put the token in a settings file.
3. **Confirm the target on GitHub**, including that its default branch is `main` and that it isn't a fork. Make sure Actions is enabled.
4. **In an existing repository, look at the protection it already has**: Settings → Rules → Rulesets, legacy branch protection, inherited rules, and any existing CodeQL workflow or external scanner. Rulesets can overlap, and all applicable restrictions matter. Remove any other CodeQL workflow first. Agree on the change before applying, including what to preserve.
5. **Preview.** From the root folder, replace OWNER/REPOSITORY with the actual GitHub owner and repository name:

   ```bash
   uv run --locked --project tools python tools/github/apply_settings.py --repo OWNER/REPOSITORY
   ```

**The preview makes no changes.** It lists the differences, and any rulesets on GitHub that the files don't have. Updating a ruleset with the same name and target replaces its whole configuration. Review the rules it wouldn't change too: the script doesn't fully assess legacy branch protection, inherited policies, whether the repository is eligible for a feature, or settings outside the files. If you mean to keep additional rulesets, review their conditions, requirements, and bypasses, and get approval to use `--allow-unmanaged-rulesets`. Never remove existing protection merely because it isn't in these files.

**Token permissions.** The token needs what the [repository](https://docs.github.com/en/rest/repos/repos), [ruleset](https://docs.github.com/en/rest/repos/rules), [Actions permissions](https://docs.github.com/en/rest/actions/permissions), [checks](https://docs.github.com/en/rest/checks/runs), and [code scanning](https://docs.github.com/en/rest/code-scanning/code-scanning) endpoints ask for. For a fine-grained token, that's read and write access to repository administration and Actions, read access to checks and contents, and code-scanning access; each endpoint's page has the details.

**CodeQL, GitHub's security scanner.** This repository scans with its own workflow, [codeql.yml](../.github/workflows/codeql.yml). GitHub refuses the workflow's results while CodeQL's "default setup" is on, so applying turns default setup off. Turning default setup on also switches the workflow off, and turning it off again leaves the workflow off, so the script switches the workflow back on too. Never turn default setup on afterward: pull requests would wait for a scan that doesn't run.

## Apply the settings

Once the maintainer has approved the exact preview and target, add `--apply`:

```bash
uv run --locked --project tools python tools/github/apply_settings.py --repo OWNER/REPOSITORY --apply
```

**What it refuses:**

- a fork (see [Settings for a fork](#settings-for-a-fork));
- a repository you don't have administrator access to;
- a default branch other than `main`;
- a latest commit on `main` without a successful `all checks` run from GitHub Actions;
- a `main` without the CodeQL workflow.

**What it does, in order:**

1. It applies the repository's own settings first, and reads them back.
2. Before installing a changed active ruleset that requires CodeQL, it waits up to five minutes for the CodeQL workflow's successful analysis of the current commit on `main`, and starts a scan if none is running. A scan usually takes a minute or two. Results of default setup don't count.
3. It applies the tag rules, then the branch rules, and reads the managed values back. It never deletes a ruleset.

**If the CodeQL scan fails or doesn't arrive**, the script stops with the rulesets unchanged. Look at Security → Code scanning and at Actions, then preview again, and rerun after approval. The script doesn't check which languages were scanned; the workflow's log lists them.

**If CI ran more than once on the commit**, each separate run must have passed, and the script reports the ones that failed or haven't finished. Rerunning a failed run replaces its result, so fix the cause and rerun it.

**Don't edit rulesets by hand, or rename or move the repository, while it runs.** Just before writing each ruleset, the script reads GitHub again and stops if someone has changed a ruleset since the preview at the start of the run. Before every write, it also checks that the name still belongs to the same repository, and stops if not. But a change made in the moment between a check and the write isn't noticed.

**If a call fails partway**, some earlier changes may already have taken effect, because the calls to GitHub aren't one all-or-nothing step. Don't assume they were rolled back: inspect the live settings, and preview before retrying.

**Success means that the managed settings match**, not that every GitHub policy or future merge will work.

## What is applied

The files are the source of truth. [The rulesets file](../.github/settings/rulesets.json) holds the rules GitHub enforces on branches and tags:

| Ruleset | What it does |
|---------|--------------|
| `main` | A pull request for every change, no bypass, no deletion or force push, linear history, resolved review conversations and stale approvals dismissed. The GitHub Actions `all checks` check must pass and the branch must be up to date. The separate CodeQL merge-protection rule blocks relevant high-or-higher security alerts and analysis errors, subject to GitHub's [merge-protection limitations](https://docs.github.com/en/code-security/concepts/code-scanning/merge-protection). Copilot is requested when a pull request opens, drafts included, if the author has access and allowance; it is not a gate. The extra approval for unattributed Copilot changes has no effect until at least one review is required. |
| `Release Tags` | Nobody can move or delete a version tag, such as `v0.2.0`. The ruleset matches them with the pattern `v*`, a `v` followed by anything. |
| `Archive Tags` | Nobody can move or delete tags under `archive/`, including nested branch names. |
| `Release Tag Creation` | Only a repository administrator can create a version tag. |

[The repository settings file](../.github/settings/repository.json) selects:

- squash and rebase merges only, with no auto-merge;
- merged branches kept;
- secret scanning, with push protection, which refuses a push that holds a password or key;
- Dependabot alerts and security updates (its scheduled version updates come from [its own configuration file](../.github/dependabot.yml));
- private vulnerability reporting;
- a read-only token for workflows by default, though a workflow can still ask for more where that's allowed;
- CodeQL's default setup off, because the workflow scans instead.

**To change a setting**, change the file through a reviewed pull request, then run the script again. Changing the files alone, by hand or with a template update, doesn't change anything on GitHub. The three separate security switches can be set to false; Dependabot security updates require alerts.

The script's tests use their own fixed copy of these files, so a change here needs no change there. CI still checks that the script accepts the real files and that `all checks` is still required.

## Settings for a fork

These settings are for this repository, not for a fork, a copy of another project that has to take in that project's updates. The rules here would refuse many of those updates, and `main` could wait forever for a check that the other project's workflows never report.

The script applies lighter settings to a fork when it's given `--fork` and, with `--settings-dir`, the folder that holds them. [The template](https://github.com/JJoeFowler/repo-template/tree/main/fork-settings) has such a folder, and explains what it leaves out and why.

## Verify the hosted behavior

Before relying on these settings, or releasing a template change to them, try them in a disposable public repository generated from the proposed template, not in the real project. An approved trial must demonstrate:

- **Applying.** Apply the settings, preview again with no managed differences, then apply again with no writes. Inspect all four rulesets and the repository's security settings in the browser.
- **Scanning.** Check that the newly generated repository, a documentation-only one included, produces actual CodeQL analyses, and that the workflow scans each supported language once its project is added.
- **The readiness check.** On the same commit of `main`, start a separate CI run, rerun a failed attempt, and inspect the exact results the API gives with its "latest" filter. They must confirm that the script handles independent and superseded runs as intended.
- **Merging.** Open and merge an ordinary branch pull request, a fork pull request from a different account or organization, and a documentation-only pull request, all under the active rules. Rebase after `main` has moved, then merge with the approved method. Test both rebase and squash.
- **Refusing.** Confirm that direct pushes, merge commits, force pushes to `main`, and deleting or moving release or archive tags are refused. Test archive tags both directly under `archive/` and under nested names.
- **Archiving and releasing.** Archive and restore an actual branch, and check that only an administrator can create a version tag.

**Why the scan is a workflow.** CodeQL's default setup [leaves out pull requests from forks](https://docs.github.com/en/code-security/concepts/code-scanning/setup-types), and in a trial the ruleset then kept such a pull request waiting for results that never came. Keep the workflow running on every pull request, without path filters. Never move it to `pull_request_target`, which would give a contributor's code this repository's access. Don't waive the requirement without the maintainer's decision.

## Finish in the browser

- [ ] Check Rules → Rulesets and legacy or inherited policies; confirm the intended four rulesets and any explicitly retained protection.
- [ ] Check Actions → General for the policy governing [approval of workflow runs from public forks](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/approve-runs-from-forks). Review changes to workflows and tools before approving runs.
- [ ] Confirm Copilot review availability and the desired cost level for your account. Reviews depend on access and allowance; absence is not a required-check failure.
- [ ] For repositories publishing packages, set up the release environment and trusted publishing on each package registry before the first release.

## Repositories updated from an older template

1. Review the complete Copier update, and resolve any conflicts in the settings files. Keep intentional repository-specific values.
2. Merge the update through the existing protection. If the old rules require a different check, arrange an approved transition so a valid pull request can still merge.
3. Run the new preview, and reconcile the existing rules as [Before applying](#before-applying) describes. Applying is approved separately.
4. Check the effective policy on GitHub afterward.

A renamed or removed file isn't an instruction to remove a live ruleset.
