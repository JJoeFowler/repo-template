# PowerShell

This folder holds the repository's PowerShell scripts and modules, once it has some, with `PSScriptAnalyzerSettings.psd1` beside them and the Pester tests in `tests/`. CI's PowerShell job starts as soon as a `.ps1` or `.psm1` file exists here, and is skipped until then.

The rules are in [STYLE.md](../STYLE.md) and [PowerShell style](../docs/style/powershell.md); [CONTRIBUTING_AI.md](../CONTRIBUTING_AI.md#running-the-checks) has the commands CI runs. Replace this file with the project's own README when the first script is added.
