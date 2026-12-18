# The team settings file: member layout and cleanup profile

`eng/CodeStyle/Team.DotSettings` holds the ReSharper settings that `.editorconfig` can't express: how members are ordered inside a type, and which code-cleanup steps run. It holds no formatting or syntax value that `.editorconfig` already sets, so there's one place to look for each decision.

The repository's `<solution>.sln.DotSettings` file registers it as a shared layer; [csharp-tooling.md](../../csharp-tooling.md#registering-the-team-settings-file) explains how.

## What it contains

| Entry | What it controls |
| --- | --- |
| `/Default/CodeStyle/CSharpFileLayoutPatterns/Pattern` | The member-ordering rules and the types that keep their declared order. |
| `/Default/CodeStyle/CodeCleanup/Profiles/=Conservative_0020Layout` | The steps in the `Conservative Layout` cleanup profile (`_0020` is how ReSharper writes a space in a settings key). |
| `/Default/CodeStyle/CodeCleanup/SilentCleanupProfile` | Selects `Conservative Layout` as the profile for silent cleanup. |
| `/Default/CodeStyle/EditorConfig/EnableStyleCopSupport` | Off, so ReSharper's formatter doesn't take settings from StyleCop; see [Additional-Controls.md](Additional-Controls.md#read-code-style-from-stylecop-files). |
| `/Default/CodeStyle/EditorConfig/ShowEditorConfigStatusBarIndicator` | On, so it's visible when configuration files affect formatting. |
| `/Default/Environment/SettingsMigration/IsMigratorApplied/...` | A marker ReSharper writes once it has upgraded the layout patterns to its current format. Kept so ReSharper doesn't try to upgrade them again. |

## Member order

**Recommendation:** keep the order aligned with StyleCop's ordering rules (SA1201 to SA1214) and with `stylecop.json`, so the analyzer and the cleanup agree, and keep the exceptions only where moving members could change behavior.

**Why:** one predictable order makes every class easier to scan, and when cleanup produces exactly the order StyleCop checks, nobody has to fix ordering warnings by hand.

### The order for ordinary types

1. Fields and constants, grouped by access; within each access level, constants before other fields, static before instance, and readonly before mutable.
2. Constructors.
3. Finalizers.
4. Delegates.
5. Events.
6. Enums.
7. Nested interfaces.
8. Properties.
9. Indexers.
10. Conversion operators, then other operators.
11. Methods: public static methods first, then public instance methods that implement an interface, then other public instance methods, then the rest.
12. Nested structs.
13. Nested classes.
14. Anything else.

Within each group, access levels run `public`, `internal`, `protected internal`, `protected`, `private protected`, `private`; static comes before instance, and readonly fields before mutable ones.

The layout groups members by kind. It doesn't keep all the members of one interface together across kinds; if a type needs that, split it with a partial type or give it an explicit exception, rather than bending the general rule.

### Example

Before cleanup, members appear in the order they were written:

```csharp
internal sealed class OrderCache
{
    private Order? _currentOrder;

    public void Clear()
    {
    }

    public const int MaximumAgeSeconds = 30;

    public OrderCache()
    {
    }

    public Order? CurrentOrder => _currentOrder;
}
```

After cleanup, the same members follow the layout:

```csharp
internal sealed class OrderCache
{
    public const int MaximumAgeSeconds = 30;

    private Order? _currentOrder;

    public OrderCache()
    {
    }

    public Order? CurrentOrder => _currentOrder;

    public void Clear()
    {
    }
}
```

Only the order changes. Cleanup must never change a method body, a value or a comment as a side effect of moving members.

### Types that keep their declared order

Before the general order applies, one pattern keeps the declared order of any type where declaration order can be observable: types marked `JetBrains.Annotations.NoReorderAttribute`, all structs, and types marked `StructLayout`, `Serializable`, `XmlType`, `XmlRoot`, `DataContract`, `CollectionDataContract` or `JsonConverter`.

Serializers, interop layouts, reflection-based consumers and hashes over declared members can all depend on order, so these types are never rearranged. A type outside this list whose order matters, such as one whose serialized property order is part of a contract, should be marked `[NoReorder]` rather than added to the pattern by name.

## Cleanup profile

**Profile:** `Conservative Layout`, also selected for silent cleanup.

**Recommendation:** keep cleanup to the transformations whose effect is understood: layout, formatting, `var` preferences, modifier order and import optimization.

**Why:** reformatting and member order can safely be automated. Broader cleanup steps can rewrite documentation, change how an API is spelled, or alter declarations in ways that need their own review.

| Cleanup step | Setting | Effect |
| --- | --- | --- |
| Apply `var` preferences | On | `StringBuilder builder = new StringBuilder();` may become `var builder = new StringBuilder();`, as `.editorconfig` asks. |
| Reorder type members | On | Applies the member order above, except for types that keep their declared order. |
| Sort modifiers | On | Puts modifiers in the configured order without changing meaning. |
| Arrange type access modifiers | Off | Never changes a type's declared access. |
| Arrange member access modifiers | Off | Never adds, removes or reorders member access modifiers. |
| Remove redundant parentheses | Off | Never removes parentheses as a side effect. |
| Add missing parentheses | Off | Never adds parentheses as a side effect. |
| Arrange braces | Off | Formatting still applies the brace settings; this separate step is off. |
| Arrange attributes | Off | Never moves or regroups attributes. |
| Arrange argument style | Off | Never rewrites positional or named arguments. |
| Remove code redundancies | Off | Doesn't run the broad redundant-code pass. |
| Make fields readonly | Off | Never infers mutability and changes field declarations. |
| Arrange qualifiers | Off | Never adds or removes `this.` or type qualifiers. |
| Fix built-in type references | Off | Never rewrites `Int32` to `int` or the reverse. |
| Optimize `using` directives | On | Removes unused imports and applies the import order and grouping. It can change compilation where an import exists for an alias or extension methods, so review the diff. |
| Wrap members in a region | Off | Never creates regions. |
| Shorten references | Off | Never replaces fully qualified names with short ones. |
| Reformat code | On | Applies `.editorconfig`'s formatting to whitespace and line breaks. |
| Reformat XML documentation | Off | Leaves documentation wording and layout exactly as written. |

The steps that could rewrite documentation, shorten names, change access modifiers or remove code are all off. Import optimization and member reordering are on, and both deserve a look in the diff.

### `var` enforcement

With the `var` step on:

```csharp
StringBuilder builder = new StringBuilder();
```

becomes:

```csharp
var builder = new StringBuilder();
```

Preferring `long count = 0;` to `var count = 0L;` is a separate rule for review; no setting can enforce it.

## Ownership

- `.editorconfig` owns every C# formatting and syntax preference ReSharper exposes there; see the [setting catalogs](SettingsGuide.md).
- `Team.DotSettings` owns the member layout and the cleanup profile described here, and nothing else.
- A shared setting isn't proof of the result. Check the profile against representative code and review its output before running cleanup broadly.

## Limits

This page describes what `Team.DotSettings` contains. The behavior still has to be confirmed with the ReSharper or CleanupCode version actually in use, and a clean trial on sample code doesn't prove that every member move or generated shape is safe. Static initialization that depends on declaration order, and hashes over declared members, still need a human check.
