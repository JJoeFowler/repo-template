# C#

This folder holds the repository's C# solution, once it has one: a solution file at the top of this folder, its projects, a `global.json` pinning the .NET SDK, a `Directory.Build.props` that references the analyzer packages, and each project's `packages.lock.json`. CI's C# job starts as soon as a solution or project file exists here, and is skipped until then.

The rules are in [STYLE.md](../STYLE.md), [C# style](../docs/style/csharp.md), and [C# tooling](../docs/style/csharp-tooling.md); the analyzer, formatting, and naming settings are in the repository's `.editorconfig`, `stylecop.json`, and `eng/CodeStyle/Team.DotSettings`. [CONTRIBUTING_AI.md](../CONTRIBUTING_AI.md#running-the-checks) has the commands CI runs. Replace this file with the project's own README when the solution is added.
