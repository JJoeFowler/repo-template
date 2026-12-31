# Approval and privacy (for maintainers only)

> [!CAUTION]
>
> **FOR MAINTAINERS ONLY.** That means the maintainer and the AI assistants working for him. If you're contributing, you don't need this page, and you don't have to ask before you commit or push in your own fork.

Nothing changes in this repository's branches, tags, or releases without the maintainer's explicit approval. This page says what needs approval, how to ask for it, and what to check before anything becomes public.

An assistant the maintainer has given work to asks first, every time. Such assistants also follow [AGENTS_MAINTAINER.md](../../AGENTS_MAINTAINER.md).

**Outside contributors don't need to ask first.** They, and the AI assistants they use, commit and push freely in their own forks and open pull requests. Nothing they propose is merged until the maintainer has reviewed and approved it, and the repository's protection rules enforce the rest.

## Contents

- [What needs approval](#what-needs-approval)
- [What to show when asking](#what-to-show-when-asking)
- [If anything changes](#if-anything-changes)
- [What's never done](#whats-never-done)
- [Afterward](#afterward)
- [Saving the approved text](#saving-the-approved-text)
- [Privacy before pushing](#privacy-before-pushing)
- [If a secret was pushed](#if-a-secret-was-pushed)

## What needs approval

Ask before each of these actions:

- creating a commit;
- pushing a branch or a tag;
- opening a pull request, or materially editing its description;
- merging a pull request;
- creating, pushing, or deleting a tag;
- publishing a release;
- [archiving a branch](branches.md#archiving-a-branch);
- rewriting anything that has already been pushed;
- applying GitHub settings or temporarily changing protection rules.

One approval can cover several actions in a row, such as "commit, push, and open the pull request", but only when the maintainer approves that named sequence. Approving a message or a description doesn't, on its own, authorize anything else.

## What to show when asking

Always show:

- the repository, and the target branch, pull request, or tag;
- the action;
- the exact staged changes or commit range;
- the complete message or description;
- the results of the checks.

Some actions need more. A SHA here is the ID Git gives a commit, or a tree, which is the complete set of files at one point:

- **For a merge:** the pull request number, the base and head branch names and their commit SHAs, the combined tree SHA, the merge method, and the check results for that tree. The base is the branch being merged into, and the head is the branch being merged.
- **For a tag:** the version and the exact commit it will point to.
- **For GitHub settings:** the target repository, the exact proposed files, and the current preview, including existing protection.

## If anything changes

Check everything again just before acting. If anything material has changed, such as the content, the scope, the target, or a check result, stop and ask again.

A merge approval covers exactly the approved base and head commits. If either has moved, even when the pull request's diff looks the same, check the combined result again and ask again.

## What's never done

Some things are never done, whatever is approved: deleting a branch that hasn't been [archived](branches.md#archiving-a-branch), slipping in unrelated changes, or turning on auto-merge.

**Rewriting history is a last resort.** The one routine rewrite is rebasing a feature branch onto `main`, as [Rebasing onto `main`](branches.md#rebasing-onto-main) describes. Rewriting `main` or moving a tag is only for something like a committed secret, and only when the maintainer explicitly approves it for that case, naming the commits or the tag. The rulesets, GitHub's protection rules, allow no one to do it. So an administrator:

1. records the original protection;
2. temporarily changes only the affected rulesets, with approval;
3. makes the change;
4. restores the original protection, even if the work fails;
5. verifies it in GitHub and with [the settings script](../repository-setup.md).

Nothing else gets around a ruleset. If history seems to need rewriting, stop and let the maintainer decide.

## Afterward

Report what happened: the commit SHA, the branch, the pull request number or tag, and whether verification passed. If something fails partway through, report what has already happened before attempting anything else.

## Saving the approved text

Save the complete approved message in the ignored `.local/` folder, as UTF-8 with LF line endings, no byte-order mark, and one final newline. Then commit it with:

```bash
git commit --cleanup=verbatim -F .local/<approved-message-file>
```

Plain `-F` lets Git tidy whitespace and blank lines; `--cleanup=verbatim` keeps the text exactly as approved. After committing, check the stored message and tree against what was approved before pushing, because a hook, which is a script Git runs by itself, can change either.

Merges on GitHub use the same file, split into a subject and a body, as [Merging on GitHub](merging.md#merging-on-github) shows.

## Privacy before pushing

The repository is public, and everything pushed to it stays visible, including commit metadata. Deleting something in a later commit doesn't remove it from history.

- **Commit identity.** Before making commits or annotated tags, set the public name and GitHub-provided noreply address to attach to them: `git config --local user.name "<public name>"` and `git config --local user.email "<GitHub noreply address>"`. Use another address only if its owner has deliberately made it public. The maintainer's account keeps its email private and blocks pushes that would expose it. The identity GitHub records on the commits it creates or replays when merging is checked during setup and after each merge.
- **Check the whole outgoing history, not just the final diff.** Look at every new commit's author, committer, message, trailers, and changes, including content that was added and later removed. `git log --format=fuller <base>..HEAD` shows identities and messages, and `git log -p --diff-merges=first-parent <base>..HEAD` shows each commit's changes. Check binary files and attachments separately, and for an annotated tag, check its tagger with `git cat-file -p <tag>`.
- **For a repository's setup commit**, which has no earlier history to compare against, review the whole staged tree, every staged file, and the proposed identity and message. Check the push URL too, and never show a URL containing credentials.
- **Check pull request text and attachments** for credentials, personal email addresses, private paths, and private data.
- **If something sensitive has already been pushed**, stop and tell the maintainer.

## If a secret was pushed

**Revoke it first**: someone may already have copied it.

If the maintainer then wants it out of the history, each branch that holds it is replaced, not lost. Replay its commits into a clean copy without the secret, check the copy, and update the original branch in place under the same name, without deleting it. A tag that holds the secret is replaced under the last-resort rule in [What's never done](#whats-never-done).

Never archive or push anything that still contains the secret; keep affected local backups quarantined and never reuse them. Follow [GitHub's sensitive-data removal guidance](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository), including contacting Support when its conditions apply: forks, clones, and pull request references may retain old commits.
