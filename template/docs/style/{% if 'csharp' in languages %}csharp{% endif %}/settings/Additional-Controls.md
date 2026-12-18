# ReSharper C# options outside the EditorConfig catalog

The [setting catalogs](SettingsGuide.md) cover the 380 C# formatting and syntax preferences that ReSharper can read from `.editorconfig`. This page covers the options next to them that aren't EditorConfig settings: the switches that decide which configuration ReSharper reads at all, the indentation-source checkbox, the apply-on-completion checkbox, and the Namespace Imports page.

Most of these are personal IDE settings, so the template can't force them. The recommendations below are what each contributor should set. Two of them are stored in `Team.DotSettings` so they're shared: StyleCop support off, and the status-bar indicator on. The previews show behavior; they aren't screenshots.

## Switches that decide which configuration ReSharper reads

These sit under ReSharper's General Formatter Style options. They aren't C# settings, but they decide whether ReSharper reads the template's settings or something else wins. When formatting doesn't match `.editorconfig`, check these first, using ReSharper's File Formatting Info window.

### Read code style from `.editorconfig` files

**Template value:** not stored; ReSharper's documented default is on.

**Recommendation:** On. `.editorconfig` is the shared source for every formatting and syntax setting.

**On: the repository's rule applies.**

```editorconfig
resharper_csharp_brace_style = next_line
```

```csharp
if (hasHistory)
{
    ReadHistory();
}
```

**Off: ReSharper falls back to its other settings layers.** If someone's personal brace setting is `same_line`, the same code becomes:

```csharp
if (hasHistory) {
    ReadHistory();
}
```

That result depends on a personal setting, which is exactly why turning this off makes formatting depend on whose machine ran it.

### Read code style from StyleCop files

**Template value:** off, stored in `Team.DotSettings`.

**Recommendation:** Off for ReSharper's formatting. StyleCop.Analyzers still runs at build time and still enforces its rules; this switch only controls whether ReSharper's formatter takes its settings from StyleCop. JetBrains documents that when it's on, StyleCop's settings and defaults can take precedence over both `.editorconfig` and ReSharper's own settings. That would make an edit to `.editorconfig` look as if it had no effect, and create a second formatting authority.

**Off: the formatter uses `.editorconfig`.**

```text
Brace preference comes from: .editorconfig
```

**On: StyleCop's preferences or defaults can override it.**

```text
Brace preference comes from: StyleCop
```

These show where the decision comes from rather than a C# result, because the exact StyleCop-derived value depends on the installed analyzer and its settings.

### Read code style from `.clang-format` files

**Template value:** no `.clang-format` file exists, and the switch isn't stored.

**Recommendation:** Off, unless the repository deliberately adopts a Clang-format file. JetBrains documents Clang-format as a source with higher precedence than `.editorconfig`, so an unreviewed file would quietly override the template's settings.

### Auto-detect indent size and style

**Template value:** not stored. This applies only when formatting a selection, or edited or pasted code, in a file no `.editorconfig` section covers; `.editorconfig` prevents it.

**Recommendation:** Off, so formatting is deterministic even outside the files `.editorconfig` covers. When it's on, a formatted block may copy the indentation the file already uses instead of the shared setting.

**On: a partial format can follow tabs already in the file** (`⇥` is one tab):

```text
if (hasHistory)
⇥ReadHistory();
```

**Off: the configured four spaces.**

```csharp
if (hasHistory)
{
    ReadHistory();
}
```

### How to indent multi-language files

**Template value:** not stored. This affects code in one language embedded in a file of another, such as JavaScript inside HTML, not ordinary C#.

**Recommendation:** Keep the installed default until a real file in the repository needs a decision. With the host language's settings, embedded code follows the host file's indentation; with each language's own settings, it follows its own language's rules. A plain `.cs` method isn't affected either way.

### Provide ReSharper indent settings to Visual Studio

**Template value:** not stored; JetBrains documents it as off by default.

**Recommendation:** Off, unless a Visual Studio feature is known to generate wrongly indented code. ReSharper already formats the code it owns; this only changes what indentation information it passes to Visual Studio's own features. For C# files, `.editorconfig` sets four spaces either way.

### Default line ending and enforcing it on full reformat

**Template value:** not stored. The template's `.editorconfig` sets `end_of_line = lf` for every file (CRLF only for Windows batch files), and ReSharper honours that.

**Recommendation:** Don't set these in ReSharper. `.editorconfig` owns line endings, and a second setting here could make cleanup rewrite line endings independently of the repository's policy.

### Show a status-bar indicator when a configuration file is active

**Template value:** on, stored in `Team.DotSettings`.

**Recommendation:** On. It shows when configuration files affect formatting, and File Formatting Info then names each file and value in effect. Turning it off hides the indicator and changes nothing else.

## Indentation source

**Where:** Code Editing → C# → Formatting Style → Tabs, Indents, Alignment → **Use indent style and size from Visual Studio**.

**What it controls:** when selected, ReSharper takes tabs or spaces and the indent size from Visual Studio's editor settings; when cleared, from its own settings layers. Either way, a matching `.editorconfig` section wins: for C# files the template sets `indent_style = space` and `indent_size = 4`.

**Template value:** not stored.

**Recommendation:** Leave `.editorconfig` as the authority and don't add a second indentation value to `Team.DotSettings`. The checkbox only matters for files no `.editorconfig` section covers, and every file type in the template has one.

**Checkbox selected, Visual Studio set to tabs, no matching `.editorconfig` section:**

```text
if (hasHistory)
⇥ReadHistory();
```

**A C# file in this repository, whatever the checkbox says:**

```csharp
if (hasHistory)
{
    ReadHistory();
}
```

## Apply syntax style on completion

**Where:** Code Editing → C# → Syntax Style → **Apply syntax style on completion**.

**What it controls:** whether ReSharper applies the configured syntax preferences to code it inserts when you accept a completion. It's separate from the analyzers and from cleanup, which transform existing code.

**Template value:** not stored.

**Recommendation:** Consider turning it on: inserting code in the agreed form up front means smaller cleanup diffs later. Try it in your IDE before relying on it.

**On, with target-typed `new()` preferred and the target type visible:**

```csharp
Order order = new();
```

**Off: completion may insert the explicit form.**

```csharp
Order order = new Order();
```

What completion offers depends on the symbol and context; these show the syntax choice the option applies, not every completion list.

## Namespace Imports

**Where:** Code Editing → C# → Namespace Imports.

These controls affect how cleanup optimizes `using` directives, which the template's cleanup profile does. They're separate from the Syntax Style choice between `using` directives and fully qualified names.

| Option | Template value | Recommendation and reason |
| --- | --- | --- |
| **Remove only unused aliases** | Not stored. | Don't choose a value yet. JetBrains lists the control without documenting its exact behavior, so compare both states in your ReSharper version first. |
| **Keep if the alias name differs from the symbol name** | Not stored. | Test together with the option above. JetBrains says it keeps non-trivial aliases ReSharper would otherwise call redundant; turn it on only if such aliases should survive cleanup. |
| **Namespaces that should not be removed** | Empty. | Leave it empty unless a real file shows an import that's needed but reported as redundant; then add just that namespace. |
| **Namespaces that should always be imported** | Empty. | Leave it empty. Adding a namespace to every matching file needs a real convention to justify it. |
| **Namespaces that should never be removed from fully qualified type names** | Empty. | Leave it empty unless a namespace must stay visible to tell apart two types with the same name. |

### The two alias options

Take an alias that the code doesn't use:

```csharp
using OrderDto = Example.Contracts.OrderDto;
```

JetBrains documents that the second option can keep a non-trivial alias whose name differs from its target when alias-only cleanup is on. The first option's full behavior isn't documented, so treat the example below as a test to run, not a claim about which line ReSharper removes.

**Test input: run cleanup once with the first checkbox cleared and once selected.**

```csharp
using Order = Example.Contracts.Order;
using Example.Diagnostics;

internal sealed class OrderReadDiagnostics
{
    private static Order CreateOrder() => new();
}
```

The alias is used, the diagnostics import isn't, and the code compiles either way. Record what cleanup does in both states before choosing a shared value. The second option only matters when the first is selected.

### Protecting a specific import

If cleanup removes an import that's actually needed, and you can reproduce it, add only that namespace to the protected list:

```text
Example.Orders.Extensions
```

With the entry, ReSharper keeps the matching `using` directive; without it, the directive goes through the normal unused-import analysis. Don't fill this list speculatively.

### Always adding a specific import

An entry in the always-import list makes cleanup add that namespace even to files that don't use it. The list is empty, and this is only an illustration:

```text
Example.Orders
```

### Keeping a namespace on a fully qualified type

With no entry, cleanup may shorten a fully qualified type and add an import:

```csharp
Example.Contracts.OrderDto order;
```

Adding `Example.Contracts` to the "never removed from fully qualified type names" list keeps the qualified form.

## What this page doesn't cover

The 380 EditorConfig settings, including "Revert to old formatting engine" and "How to align when tabs are used for indents", are in the [setting catalogs](SettingsGuide.md). How severely ReSharper reports a departure from a preference ("Notify with") is in the [inspection-severity list](ReSharper-Style-Inspection-Severities.md); that decides how a mismatch is reported, not what the code looks like. The member layout and cleanup profile are in the [DotSettings guide](DotSettings.md).

## Official references

- [C# Syntax Style options](https://www.jetbrains.com/help/resharper/Reference__Code_Style.html)
- [Tabs, Indents, Alignment options](https://www.jetbrains.com/help/resharper/Reference__Options__Languages__CSharp__Formatting_Style_Tabs_and_Indents.html)
- [Namespace Imports options](https://www.jetbrains.com/help/resharper/Reference__Options__Languages__CSharp__Namespace_Imports.html)
- [Namespace-import syntax style and cleanup](https://www.jetbrains.com/help/resharper/Namespace_Imports_Style.html)
- [How EditorConfig interacts with ReSharper](https://www.jetbrains.com/help/resharper/Using_EditorConfig.html)
