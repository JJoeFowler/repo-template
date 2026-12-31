# GitHub settings for forks

These are the settings for a fork: a copy of somebody else's repository. They're lighter than the ones a repository made from this template gets, for two reasons. A fork has to be able to take in the original project's updates, whatever its history looks like. And it has the original project's workflows, so the checks that the full settings wait for may never report there.

They stay in this repository and aren't copied into the ones made from it.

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
| Tags under `archive/` can't be moved or deleted | on | off | The fork's branches are kept, so nothing is archived. |
| Only an administrator can create a version tag | on | off | A fork has no releases of its own, and usually no other people who can push. |

Nothing stops a pull request in a fork from being merged while CI is failing, so look at its checks first.

## Taking in the original project's updates

Bring them in with `git push`, not through a pull request in the fork. A pull request there can only be squashed or rebased, which makes new commits out of the original ones. Git then doesn't know that the fork has them, and offers them again at the next update, often with conflicts.

## Applying them

The same script applies both kinds of settings. It needs [uv](https://docs.astral.sh/uv/) and the [GitHub CLI](https://cli.github.com/), signed in with admin rights to the fork. From this repository's root folder, look first at what would change, with the fork's real owner and name:

```bash
uv run --no-project --python 3.12 python template/tools/github/apply_settings.py --fork --settings-dir fork-settings --repo OWNER/FORK
```

That changes nothing on GitHub. Once the maintainer has approved what it lists, run the same command with `--apply` at the end. The script reads everything back afterward, and running it again is harmless.

The script stops without changing anything if the repository isn't a fork, because the lighter rules would replace the stronger ones of the same name. It also stops if the fork has rulesets that these files don't name; [the setup guide](../template/docs/repository-setup.md) says what to do then, and what the script doesn't check.

## Changing them

Change the two files through a reviewed pull request, then apply them to each fork again. A fork that needs something else can have a folder of its own, given with `--settings-dir`. Rules that wait for a result from CI, a scan, or a deployment are refused for a fork, because the script can't tell whether the fork's own workflows would ever report one. They are `required_status_checks`, `code_scanning`, `code_quality`, `required_deployments`, and `workflows`.
