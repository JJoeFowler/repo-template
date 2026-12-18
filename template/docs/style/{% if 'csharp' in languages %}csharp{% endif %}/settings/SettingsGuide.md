# C# settings guide

This guide documents every ReSharper C# formatting and syntax-style setting, the related ReSharper options that aren't EditorConfig settings, the team settings file, and every analyzer diagnostic severity. For each setting it says what it controls, what the template pins (or that it pins nothing), what we recommend and why, and what each choice looks like in code.

Read [csharp-tooling.md](../../csharp-tooling.md) first for how the tools fit together. Come here when you need the detail of one setting: why it's set the way it is, or what changing it would do.

## What's in it

The ReSharper C# EditorConfig catalog has **380 formatting and syntax preferences**: 325 Formatting Style settings and 55 Syntax Style settings, including three nested Syntax Style parentheses controls. That's the full catalog, not the number the template pins. Each entry shows the setting's EditorConfig key names, its documented choices, the current template value, a recommendation with its reason, and a preview of every choice.

### Formatting Style

- [Blank Lines: 38 settings](Formatting-Blank-Lines.md)
- [Braces Layout: 12 settings](Formatting-Braces-Layout.md)
- [Line Breaks and Wrapping: 99 settings](Formatting-Line-Breaks-and-Wrapping.md)
- [Other: 1 setting](Formatting-Other.md)
- [Spaces: 105 settings](Formatting-Spaces.md)
- [Tabs, Indents, Alignment: 70 settings](Formatting-Tabs-Indents-Alignment.md)

### Syntax Style

- [Syntax Style: 55 settings](SyntaxStyle.md)

### Everything else

- [ReSharper options that aren't EditorConfig settings](Additional-Controls.md): the switches that decide which configuration ReSharper reads at all, and the namespace-import controls.
- [The team settings file](DotSettings.md): the member layout and the code-cleanup profile.
- [ReSharper style-inspection severities](ReSharper-Style-Inspection-Severities.md): how loudly ReSharper reports a departure from each preference.
- [Analyzer diagnostic severities](AnalyzerDiagnosticGuide.md): every `dotnet_diagnostic` row in `.editorconfig`, with the reason for each one that's turned off.

## Reading an entry

**Current template value** is the value the template's `.editorconfig` actually sets, copied from it by a script (see [Keeping this guide in step](#keeping-this-guide-in-step)). "Not pinned" means the template makes no choice: the effective value comes from the installed ReSharper's default or a personal settings layer, so don't assume one.

**Recommendation** is a proposal with its reason. "Keep the template value" means the setting is pinned and should stay as it is. "Proposed value" means a candidate that isn't pinned yet; it should be added only after its preview and a cleanup trial on real code agree. A few proposals give ReSharper's internal setting name rather than the EditorConfig key; pin the matching EditorConfig key.

**Previews** show each documented choice as code. They explain the setting; they weren't each produced by running cleanup, and numeric settings use representative values because their range isn't a finite list.

## Who owns which setting

- **`.editorconfig`** owns every formatting and syntax preference that ReSharper exposes as an EditorConfig key, and every diagnostic severity. JetBrains documents that a matching EditorConfig value overrides the same setting in ReSharper's own settings layers.
- **`eng/CodeStyle/Team.DotSettings`** owns only what EditorConfig can't express: the member layout and the cleanup profile. It never repeats a value that `.editorconfig` sets.
- **`stylecop.json`** owns StyleCop.Analyzers' own settings: which elements need documentation and how members and `using` directives are ordered.
- ReSharper's "read code style from StyleCop files" option stays off, because when it's on, StyleCop's settings can take precedence over `.editorconfig` and make an edit there look ineffective. See [Additional-Controls.md](Additional-Controls.md).

## Keeping this guide in step

Any change to `.editorconfig`, `Team.DotSettings` or `stylecop.json` updates this guide in the same commit. The parts that are facts copied from the configuration are generated:

```
python tools/settings-guide/sync_settings_guide.py
```

That rewrites every "Current template value" line, the state column of the inspection table, and the whole analyzer diagnostic inventory. Everything else is written by people, so when you change a setting, also update its recommendation and reason by hand, and the [DotSettings guide](DotSettings.md) if you changed the member layout or cleanup profile.

To check without changing anything, add `--check`: it lists the files that are out of date and exits with status 1.

## Official sources

- [ReSharper C# Formatting Style EditorConfig properties](https://www.jetbrains.com/help/resharper/EditorConfig_Properties.html)
- [ReSharper C# Syntax Style options](https://www.jetbrains.com/help/resharper/Reference__Code_Style.html)
- [ReSharper C# Namespace Imports options](https://www.jetbrains.com/help/resharper/Reference__Options__Languages__CSharp__Namespace_Imports.html)
- [ReSharper C# code inspections](https://www.jetbrains.com/help/resharper/Reference__Code_Inspections_CSHARP.html)
- [How EditorConfig interacts with ReSharper](https://www.jetbrains.com/help/resharper/Using_EditorConfig.html)
- [Configure formatting rules and inspect their source](https://www.jetbrains.com/help/resharper/Configure_Code_Formatting_Rules.html)

## `var` preferences

Three Roslyn `var` preferences work alongside ReSharper's. They're pinned in `.editorconfig` as `true:warning` and aren't part of the 380-setting count.

### csharp_style_var_for_built_in_types

When the type is built in, `var count = 0;` is preferred over `int count = 0;`, so the analyzer never asks for an explicit `int`. Where `var` would change the type, state it: `long count = 0;`.

### csharp_style_var_when_type_is_apparent

When the initializer shows the type, `var builder = new StringBuilder();` is preferred over repeating the type on both sides of the assignment.

### csharp_style_var_elsewhere

Everywhere else `var` is legal, `var snapshot = CreateSnapshot();` is preferred. Choose a meaningful variable name and factory name rather than switching between explicit and inferred declarations by feel.

The tools accept both `long count = 0;` and `var count = 0L;`. Preferring the first, so the type isn't hidden in an easily missed suffix, is a rule for review, not something a setting can enforce. And where inference is impossible, or a different target type is intended, the type has to be stated anyway.
