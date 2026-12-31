# Branches (mostly for maintainers)

> [!CAUTION]
>
> **MOSTLY FOR MAINTAINERS.** That means the maintainer and the AI assistants working for him. If you're contributing, you need only [Rebasing onto `main`](#rebasing-onto-main), and only when `main` has moved while you worked.

This page follows a change from a new branch to `main`: how to start a branch, how to keep it up to date by rebasing, and how old branches are kept or archived.

Placeholders in angle brackets, such as `<number>`, stand for real values; they're never typed literally.

## Contents

- [The branches](#the-branches)
- [The workflow](#the-workflow)
- [Branches are never deleted](#branches-are-never-deleted)
- [Temporary copies](#temporary-copies)
- [Rebasing onto `main`](#rebasing-onto-main)
- [Archiving a branch](#archiving-a-branch)

## The branches

The repository has one permanent branch, **`main`**, which always holds finished, reviewed work. Every change reaches it through a pull request, and a release is an annotated tag (a named, dated mark with a message) on a commit of `main`, such as `v0.2.0`.

There's no `develop` branch and no release branch. For a repository with one maintainer, a second long-lived branch only adds a pull request and a merge commit to every release, without adding a review the maintainer hasn't already done. A tag marks a release just as precisely.

Nobody commits directly to `main`. The one exception is the setup commit of a new repository (see [Setting up a new repository](repository.md#setting-up-a-new-repository)).

## The workflow

1. **Start a feature branch from the latest `main`.** Name it with the commit type, a slash, and a short lowercase description with dashes, such as `feat/python-package`, `fix/tofixed-halfway-rounding`, or `docs/contributing-guide`. Don't reuse a branch after it has been merged; start a new one.
2. **Commit on the feature branch.** Make each commit one logical step with its own full message, as the [commit message guide](../../COMMIT_MESSAGE_GUIDE_AI.md) describes, because the commits are what lands on `main`. Work done in the repository on the maintainer's behalf is [approved](approval.md) commit by commit.
3. **Rebase onto `main`, then open a pull request into `main`**, as [Rebasing onto `main`](#rebasing-onto-main) shows. The maintainer reviews it and chooses how it's merged:
   - A **rebase merge** is the normal method. GitHub replays the branch's commits onto `main` one by one, so each commit, with its approved message, becomes part of `main`'s history, and no merge commit is added. Every commit on the branch must therefore already meet the commit message guide.
   - A **squash merge** is used only when the maintainer chooses it, for a branch of rough, work-in-progress commits that aren't worth keeping one by one. They become one commit on `main`, with a new message written for it (see [Squash merges](../../COMMIT_MESSAGE_GUIDE_AI.md#squash-merges)).
4. **Release, when the maintainer decides**, by tagging a commit on `main` (see [Releasing](releasing.md)).

## Branches are never deleted

A branch is a backup of history. A rebase merge or a squash merge puts new commits on `main`, and a rebased branch replaces its own commits. So a kept branch can be the only place where the work still exists as it was written. Deleting branches looks tidy until something has to be traced or recovered, and by then it's gone.

So no branch is deleted, merged or abandoned, unless it has first been [archived](#archiving-a-branch), and GitHub's automatic deletion of merged branches is off. Two kinds of branch are outside this rule: Dependabot, GitHub's tool that proposes updates, manages its own branches and may delete them, and a branch in a contributor's fork belongs to them.

## Temporary copies

Before every rebase, and before any merge or cherry-pick (copying single commits to another branch) whose outcome is in doubt, make a local copy of the branch. Name it after the branch, what it was made before, and the date and time. Then it's plainly a temporary copy and never clashes with an earlier one:

```bash
git branch feat/python-package--before-rebase--2026-01-31--14-30 HEAD
```

The copy keeps the original commits easy to find and compare while you work, and afterward it stays as a backup. It lives only on your computer: don't push it, and don't delete it. A local branch costs almost nothing, so there's never a need to decide whether it's safe to remove.

## Rebasing onto `main`

Rebasing takes a branch's own commits and replays them on top of the latest `main`, so they follow everything already there, in order, with no merge commit.

![Three steps. Before: main has gained commit C since the branch started from B with commits 1 and 2. After the rebase: the branch's commits, now 1' and 2', follow C, and a local copy keeps the originals. After the merge: main holds A, B and C, then the same changes as new commits 1'' and 2'', in one line.](../images/rebasing-a-branch.svg)

The replayed commits, 1' and 2' in the figure, hold the same changes as 1 and 2, but they're new commits. GitHub makes new ones once more when it merges, 1'' and 2''. The [local copy](#temporary-copies) keeps the originals.

A pull request's branch is rebased before the pull request is opened, and again before it merges if `main` has moved. **Never merge `main` into a branch**, including with GitHub's "Update branch" button, which makes a merge commit by default.

**Approval.** A rebase gives the commits new SHAs, the IDs Git gives them. In this repository it therefore needs the maintainer's approval like any push, CI (the automatic checks) runs again, and the new head and base are approved before merging. Ask again if resolving a conflict changed any commit. In their own fork, a contributor needs no approval to rebase.

### Before you start

Use a clean checkout of the feature branch, not of `main`, and check the remotes with `git remote -v`. In the maintainer's repository, both remotes below are normally `origin`. In a fork, the base is normally `upstream`, and the branch is published to `origin`. The commands need Git 2.38 or newer, for `--no-update-refs`.

**There may be nothing to rebase.** If the latest `main` is already an ancestor of the branch, meaning the branch contains all of it, and the branch holds no merge commits, skip the rebase. If such a branch hasn't been published yet, check it, get approval where it's required, and push it as [A branch that was never published](#a-branch-that-was-never-published) shows.

**Keep the values between blocks.** The steps here and under [Archiving a branch](#archiving-a-branch) are Bash, and pass values such as SHAs from one block to the next in variables. A new shell has none of them, and AI assistants often run each block in a new one. So each later block starts with a `:` line that stops it if a value is missing. Set the missing ones again from what the earlier blocks printed, never by looking them up again: a branch may have moved since, and the new value is one nobody has checked.

### Step 1: copy and rebase

This block is for a branch that's already on GitHub. Put in the actual remote names, the branch name, and a unique name for the local copy. Stop if any command fails:

```bash
base_remote=upstream   # origin in the maintainer's repository
head_remote=origin
branch=feat/python-package
copy=feat/python-package--before-rebase--2026-01-31--14-30
test "$branch" != main &&
test "$(git symbolic-ref -q HEAD)" = "refs/heads/$branch" &&
worktree_status=$(git status --porcelain) &&
test -z "$worktree_status" &&
git fetch "$base_remote" refs/heads/main &&
base_sha=$(git rev-parse --verify FETCH_HEAD) &&
git fetch "$head_remote" "refs/heads/$branch" &&
remote_tip=$(git rev-parse --verify FETCH_HEAD) &&
git branch "$copy" HEAD &&
git merge-base --is-ancestor "$remote_tip" "$copy" &&
old_base=$(git merge-base "$base_sha" "$copy") &&
printf '%s\n' "branch=$branch" "head_remote=$head_remote" "copy=$copy" "base_sha=$base_sha" "remote_tip=$remote_tip" "old_base=$old_base" &&
merge_commits=$(git rev-list --merges "$old_base..$copy") &&
test -z "$merge_commits" &&
git rebase --no-rebase-merges --no-update-refs "$base_sha"
```

What stops it, and why:

- **`git merge-base --is-ancestor` prints nothing and stops the chain** if the branch on GitHub holds commits your copy doesn't, such as someone else's. Bring them in, then start again.
- **The merge-commit check stops it** if the branch contains a merge commit, because a rebase would drop how its conflicts were resolved.
- **`--no-update-refs`** prevents Git from moving the saved copy or other kept branches, even if your Git configuration turns that on.

If the rebase goes wrong, `git rebase --abort` stops it, and the copy still holds the original.

### Step 2: compare, then check

Once the rebase has succeeded, conflicts included, compare the old and new commits, and record the result's SHA before running the checks and asking for approval where it's required:

```bash
: "${old_base:?}" "${copy:?}" "${base_sha:?}" "${branch:?}" &&
test "$(git symbolic-ref -q HEAD)" = "refs/heads/$branch" &&
git range-diff "$old_base..$copy" "$base_sha..HEAD" &&
rebased_sha=$(git rev-parse --verify HEAD) &&
printf '%s\n' "rebased_sha=$rebased_sha"
```

`git range-diff` pairs the old and new commits:

- `=` marks a commit whose message and changes are the same.
- `!` marks one that differs, with the difference shown.
- `<` marks an old commit and `>` a new one that it couldn't pair, because the commit changed too much, or was dropped or added. Compare those by hand.

Run the checks on that SHA.

### Step 3: push

After approval where it's required, push only the exact commit you checked, over only the exact commit you inspected on GitHub. Don't fetch again, and don't push a plain `HEAD`. First verify that the remote still names the approved repository:

```bash
: "${branch:?}" "${head_remote:?}" "${remote_tip:?}" "${rebased_sha:?}" &&
test "$branch" != main &&
test "$(git rev-parse --verify "refs/heads/$branch")" = "$rebased_sha" &&
git push --no-follow-tags --force-with-lease="refs/heads/$branch:$remote_tip" "$head_remote" "$rebased_sha:refs/heads/$branch"
```

This is a force push: it replaces the branch's commits on GitHub. It's allowed only on the pull request's own branch, never on `main` or a tag in normal work. The options make it safe:

- **The lease**, `--force-with-lease` with the exact commit, refuses the push if the branch on GitHub changed after you inspected it, even if a background fetch updated your computer's record of it. If it's refused, fetch, inspect, and start again.
- **The explicit SHA** prevents pushing a different checkout.
- **`--no-follow-tags`** prevents publishing an unrelated annotated tag.

Never use a bare `--force`, or `--force-with-lease` without the commit, even together with `--force-if-includes`: both can overwrite commits your branch no longer contains. None of this proves that the rebase preserved every change; the saved copy, the ancestry check, the range-diff, and the checks do that together.

### A branch that was never published

In step 1, leave out the fetch of the branch and the ancestry check. Save the copy before any rebase that's needed, then compare and test as above. Record the approved SHA as `rebased_sha`, even if no rebase was needed, and use a normal first push that names it:

```bash
: "${branch:?}" "${head_remote:?}" "${rebased_sha:?}" &&
test "$branch" != main &&
test "$(git rev-parse --verify "refs/heads/$branch")" = "$rebased_sha" &&
git push --no-follow-tags "$head_remote" "$rebased_sha:refs/heads/$branch"
```

### Rebasing on GitHub instead

Prefer the steps above to GitHub's "Update with rebase". If you use the web option, first fetch the published branch and save a local copy of it. Afterward, fetch and inspect the new commits, and don't force-push a stale checkout.

For a contributor's fork, ask the contributor to update the branch if you lack permission. Commenting `@dependabot rebase` asks Dependabot to rebase its own pull request, which needs no copy.

## Archiving a branch

Archiving is for when old branches have piled up enough to get in the way. It's never automatic: the maintainer asks for it, or approves it, naming the branches. A tag under `archive/` keeps the branch's commits, tags don't show in the branch list, and the `Archive Tags` ruleset stops anyone moving or deleting it. Never archive a local copy made before a rebase.

### Step 1: check, and record the commit

For each approved branch, use its exact name and a unique archive tag. If a branch is restored and archived again, choose a new tag name, for example by adding a timestamp. Check that there is:

- no open pull request;
- no checked-out copy of the branch in any worktree (an extra working folder of the same repository);
- no local-only work.

Verify that `origin` is the approved repository. Then fetch the branch and record its last commit:

```bash
branch=feat/python-package
archive=archive/feat/python-package
git fetch origin "refs/heads/$branch" &&
archived_sha=$(git rev-parse --verify FETCH_HEAD) &&
printf '%s\n' "branch=$branch" "archive=$archive" "archived_sha=$archived_sha"
```

Stop if any command fails. Verify that the local branch, if one exists, has no commits of its own, for example with `git log "$archived_sha..refs/heads/$branch"`. Show the tag name, the message, and the exact commit for approval.

### Step 2: create and push the tag

Once approved, create and push the tag, then verify what GitHub has:

```bash
: "${branch:?}" "${archive:?}" "${archived_sha:?}" &&
git tag -a "$archive" "$archived_sha" -m "Archive $branch" &&
tag_sha=$(git rev-parse --verify "refs/tags/$archive") &&
printf '%s\n' "tag_sha=$tag_sha" &&
git push --no-follow-tags origin "$tag_sha:refs/tags/$archive" &&
git ls-remote --exit-code origin "refs/tags/$archive" "refs/tags/$archive^{}"
```

The first SHA GitHub lists must be `tag_sha`, the tag itself, and the second `archived_sha`, the commit it points to.

### Step 3: delete the branch

Repeat the worktree, local-only-work, and pull request checks. Deleting the branch needs approval that names it and that commit, which can be given together with the tag's. The next block checks the tag on GitHub once more, then deletes the branch only if it's still at the archived commit:

```bash
: "${branch:?}" "${archive:?}" "${archived_sha:?}" &&
peeled=$(git ls-remote --exit-code origin "refs/tags/$archive^{}") &&
test "$peeled" = "$archived_sha"$'\t'"refs/tags/$archive^{}" &&
git push --no-follow-tags --force-with-lease="refs/heads/$branch:$archived_sha" origin ":refs/heads/$branch"
```

If that succeeds, delete the local branch too, if there is one, as long as it still has no local-only commits and isn't checked out in any worktree:

```bash
: "${branch:?}" "${archived_sha:?}" &&
git merge-base --is-ancestor "refs/heads/$branch" "$archived_sha" &&
git branch -D "$branch"
```

### Restoring an archived branch

Set the original branch name, the archive tag's name, and the verified commit SHA from the archive record. Then fetch the actual tag, verify its commit, and create a branch from it:

```bash
: "${branch:?}" "${archive:?}" "${archived_sha:?}" &&
git fetch origin "refs/tags/$archive:refs/tags/$archive" &&
test "$(git rev-parse --verify "refs/tags/$archive^{commit}")" = "$archived_sha" &&
git switch -c "$branch" "refs/tags/$archive"
```

GitHub also keeps the last commit of every pull request, under `refs/pull/<number>/head`, which `git fetch origin refs/pull/<number>/head` retrieves. That's a second way back, not a replacement for the tag: it covers only branches that had a pull request, and only the commits the branch ended with.
