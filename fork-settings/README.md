# GitHub settings for forks

These are the settings for a fork: a copy of somebody else's repository. They're lighter than the ones a repository made from this template gets, for two reasons. A fork has to be able to take in the original project's updates, whatever its history looks like. And it has the original project's workflows, so the checks that the full settings wait for may never report there.

They stay in this repository and aren't copied into the ones made from it.

## Contents

- [What's on, and what's left off](#whats-on-and-whats-left-off)
- [Taking in the original project's updates](#taking-in-the-original-projects-updates)
- [Before applying them](#before-applying-them)
- [Applying them](#applying-them)
- [Checking the result](#checking-the-result)
- [Changing them](#changing-them)

## What's on, and what's left off

"Own repository" means one made from this template, with the settings in [template/.github/settings/](../template/.github/settings/).

| Setting | Own repository | Fork | Why, for a fork |
|---------|----------------|------|-----------------|
| `main` can't be deleted | on | **on** | Protects the work. |
| `main`'s history can't be overwritten | on | **on** | Protects the work. An update that only adds commits still gets through. |
| Version tags, `v*`, can't be moved or deleted | on | **on** | New tags from the original project can still be added. If it moves one it already published, as some projects do with a tag such as `v4`, the fork keeps the old one until the rule is switched off for a moment. |
| Pull requests are merged by squash or rebase, not with a merge commit | on | **on** | It keeps the fork's own changes readable. It's about the merge button only, so merge commits in the original project's history can still be pushed. |
| Merged branches are kept | on | **on** | Branches are the backup. |
| A push with a password or key in it is refused | on | **on** | It protects your own keys. An update can contain something that only looks like a key, such as made-up test data. If GitHub refuses the push for that, look at what it found, then allow that one through the link in its message. |
| Workflows get a read-only token by default | on | **on** | A workflow that needs more can ask for it. |
| Workflows can't approve pull requests | on | **on** | Only a person should. |
| Alerts about unsafe dependencies | on | **on** | They only inform. |
| Pull requests don't merge by themselves once their checks pass | on | **on** | A person decides when to merge. |
| Pull requests that fix those alerts by themselves | on | off | The original project usually makes the same fix, and the two would clash. |
| Private vulnerability reports | on | off | They belong with the original project. |
| A pull request for every change | on | off | It would refuse the original project's updates. |
| A history without merge commits | on | off | The original project may have some, and its updates would be refused. |
| CI must pass, and the branch must be up to date | on | off | The fork's workflows may not report `all checks`, and every merge would wait for it. |
| CodeQL must report | on | off | The same. |
| CodeQL's own default setup is switched off | on | left as it is | The original project's workflows decide whether the fork needs it. |
| Review comments must be resolved, and a new push cancels an approval | on | off | They're part of the rule that requires pull requests. |
| An automatic Copilot review | on | off | Ask for one where it's worth it. |
| Tags under `archive/` can't be moved or deleted | on | not added | The fork's branches are kept, so nothing is archived. |
| Only an administrator can create a version tag | on | not added | A fork has no releases of its own, and usually no other people who can push. |

"Off" is about these settings. They replace the rulesets that the fork has under the same names, `main` for branches and `Release Tags` for tags, and switch off the two features marked off, fixes for alerts and private reports. Any other rule that the fork already has stays in force, such as a ruleset under another name.

Nothing stops a pull request in a fork from being merged while CI is failing, so look at its checks first.

## Taking in the original project's updates

Bring them in with `git push`, not through a pull request in the fork. A pull request there can only be squashed or rebased, which makes new commits out of the original ones. Git then doesn't know that the fork has them, and offers them again at the next update, often with conflicts.

The two default branches can have different names, so look both up first: the fork's, and the original project's. From a clone of the fork that has the original project as the remote `upstream`, with the real names in place of `FORK_BRANCH` and `UPSTREAM_BRANCH`:

```bash
git switch FORK_BRANCH
git pull --ff-only origin FORK_BRANCH
git fetch upstream
git merge upstream/UPSTREAM_BRANCH
git push origin FORK_BRANCH
```

If the fork has commits of its own on that branch, `git merge` makes a merge commit, which these rules allow. Never squash the update, rebase the branch, or push it with force: the rules refuse a push that overwrites history. Push a new version tag by its name, such as `git push origin v1.2.0`.

## Before applying them

The settings are for public forks on GitHub.com; a private one may need a paid plan for some of them. Check in the browser:

- [ ] It's the right fork, and its default branch is the one to protect.
- [ ] Under Settings → Rules → Rulesets, which rules it has, including any that come from an organization. A ruleset with the name `main` or `Release Tags` is replaced as a whole.
- [ ] Under Settings → Branches, whether it has older branch protection rules. The script doesn't look at those. One that requires pull requests or a check keeps refusing updates after the script has succeeded.

If an existing rule is in the way, the maintainer decides what happens to it. Don't remove protection only because these files don't have it.

Leave out what [the setup guide](../template/docs/repository-setup.md) says about CI, CodeQL, and the four rulesets. It's for a repository made from this template. In particular, don't remove a fork's CodeQL workflow.

## Applying them

The same script applies both kinds of settings. It needs [uv](https://docs.astral.sh/uv/) and the [GitHub CLI](https://cli.github.com/), signed in with admin rights to the fork. From this repository's root folder, look first at what would change, with the fork's real owner and name:

```bash
uv run --no-project --python 3.12 python template/tools/github/apply_settings.py --fork --settings-dir fork-settings --repo OWNER/FORK
```

That changes nothing on GitHub. Once the maintainer has approved what it lists, run the same command with `--apply` at the end. The script reads everything back afterward, and running it again is harmless. Success means that the settings in these files are in place, not that every other rule on the fork fits them. If it stops partway, the changes it already made stay: look at the fork, then preview again.

Don't rename, move, or detach the fork while the script runs. It checks before every change that the name still belongs to the same fork, and stops if not, but it can't notice a change made in the moment between that check and its own.

The script stops without changing anything if the repository isn't a fork, because the lighter rules would replace the stronger ones of the same name. It also stops if the fork has rulesets that these files don't name. Look at what each one does; if the maintainer wants to keep them beside these, add `--allow-unmanaged-rulesets`.

## Checking the result

The next update from the original project shows whether it still gets through. To check the rest without risking a real fork, use one made only for this: a push of an update that has a merge commit in it and a push of a new version tag must work, and moving or deleting that tag, a forced push to the default branch, and deleting that branch must be refused.

## Changing them

Change the two files through a reviewed pull request, then apply them to each fork again. A fork that needs something else can have a folder of its own, given with `--settings-dir`. The script accepts only rules that can't refuse an update or wait for a result that never comes: `deletion` and `non_fast_forward` for a branch, and those two and `update` for a tag. It refuses any other rule, and any `bypass_actors`, before it reads anything from GitHub.

Such a folder can protect more than this one, but not less, because its rulesets replace the fork's own ones of the same name. Every ruleset has to be active, with all of the rules above for its kind, and nothing under `exclude`. One has to include the default branch, as `~DEFAULT_BRANCH`, and one the version tags, as `refs/tags/v*`. Only `~ALL` counts in place of these two; the script doesn't work out what other patterns cover. To take protection away from a fork, change it on GitHub, where you see what you're doing.

The list of rulesets is under the key `fork_rulesets`, which a repository's own `rulesets.json` doesn't have. That's how the script notices that one of the two files was copied from the wrong folder.
