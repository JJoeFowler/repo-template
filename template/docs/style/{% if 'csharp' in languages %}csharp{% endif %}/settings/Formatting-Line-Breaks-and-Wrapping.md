# ReSharper C# settings: Line Breaks and Wrapping

**Documented settings:** 99\
**Official reference:** [Line Breaks and Wrapping](https://www.jetbrains.com/help/resharper/EditorConfig_CSHARP_LineBreaksPageSchema.html)

Each entry gives the setting's EditorConfig key names, what it controls, its documented choices, the value the template pins (or that it isn't pinned), a recommendation with its reason, and a preview of each choice. Synonymous EditorConfig spellings are grouped under one choice, and numeric settings use representative values. The previews explain the setting; they weren't each produced by running ReSharper's cleanup.

### 1. Keep existing line breaks

- **EditorConfig key names:** `csharp_keep_user_linebreaks`, `resharper_csharp_keep_user_linebreaks`, `csharp_keep_existing_arrangement`, `resharper_csharp_keep_existing_arrangement`, `csharp_keep_existing_linebreaks`, `resharper_csharp_keep_existing_linebreaks`, `keep_user_linebreaks`, `resharper_keep_user_linebreaks`, `keep_existing_arrangement`, `resharper_keep_existing_arrangement`, `keep_existing_linebreaks`, `resharper_keep_existing_linebreaks`
- **What this controls:** Controls whether cleanup preserves line breaks already present in declarations and expressions instead of reflowing them.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_keep_existing_linebreaks = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_keep_existing_linebreaks = true`.

**Reason:** Preserving existing breaks keeps a deliberately grouped expression or call readable during cleanup; indentation can still be normalized without flattening that grouping.

**Preview: what each distinct option value produces**

**true**

Before formatting:

```csharp
int result = condition
  ? SomeFunc1()
  : SomeFunc2();
```

After formatting:

```csharp
int result = condition
    ? SomeFunc1()
    : SomeFunc2();
```

**false**

Before formatting:

```csharp
int result = condition
  ? SomeFunc1()
  : SomeFunc2();
```

After formatting:

```csharp
int result = condition ? SomeFunc1() : SomeFunc2();
```

### 2. Hard wrap at

- **EditorConfig key names:** `max_line_length`, `csharp_max_line_length`, `resharper_csharp_max_line_length`
- **What this controls:** Sets the preferred column where ReSharper wraps long C# lines. The candidate value is coordinated with the hard 150-column check.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** `max_line_length = 150` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `max_line_length = 150`.

**Reason:** The repository treats 150 columns as a hard limit for C# files. This gives ReSharper the same target used by the formatter and line-length diagnostic, so cleanup does not produce lines that the build policy rejects.

**Preview: what each distinct option value produces**

**40 columns — with the current Simple wrap argument style, the call wraps only where the limit requires it**

```csharp
var result = ReadOrder(customerId,
    historicalStart, historicalEnd);
```

**80 columns — the same expression may fit on one line**

```csharp
var result = ReadOrder(customerId, historicalStart, historicalEnd);
```

### 3. Prefer to wrap before ','

- **EditorConfig key names:** `csharp_wrap_before_comma`, `resharper_csharp_wrap_before_comma`, `wrap_before_comma`, `resharper_wrap_before_comma`
- **What this controls:** When a declaration or expression wraps, controls whether the line break is placed before comma punctuation.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_wrap_before_comma = false`; `resharper_wrap_before_comma = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_wrap_before_comma = false`.

**Reason:** Keeping each comma at the end of the line it separates follows conventional C# punctuation and avoids continuation lines that begin with a comma.

**Preview: what each distinct option value produces**

**true**

```csharp
CallMethod(arg1
    , arg2
    , arg3
    , arg4
    , arg5
    , arg6
    , arg7);
```

**false**

```csharp
CallMethod(arg1,
    arg2,
    arg3,
    arg4,
    arg5,
    arg6,
    arg7);
```

### 4. Prefer to wrap before '='

- **EditorConfig key names:** `csharp_wrap_before_eq`, `resharper_csharp_wrap_before_eq`, `wrap_before_eq`, `resharper_wrap_before_eq`
- **What this controls:** When a declaration or expression wraps, controls whether the line break is placed before the assignment operator `=`.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_wrap_before_eq = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_wrap_before_eq = false`.

**Reason:** Setting this to false keeps the assignment operator with the wrapped expression on the line before it. Setting it to true moves `=` to the next line, separating the operator from the expression it joins.

**Preview: what each distinct option value produces**

**true**

```csharp
myObject.ImportantField
    += someRatherLongExpression;
```

**false**

```csharp
myObject.ImportantField +=
    someRatherLongExpression;
```

### 5. Special 'else if' treatment

- **EditorConfig key names:** `csharp_special_else_if_treatment`, `resharper_csharp_special_else_if_treatment`, `special_else_if_treatment`, `resharper_special_else_if_treatment`
- **What this controls:** Controls whether `else if` remains a single conditional branch or is formatted as an `else` block containing a nested `if`.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_special_else_if_treatment = true`; `resharper_special_else_if_treatment = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_special_else_if_treatment = true`.

**Reason:** Keeping this enabled formats `else if` as one continuing conditional chain. Disabling it nests a separate `if` under `else`, adding indentation and making the same decision chain harder to scan.

**Preview: what each distinct option value produces**

**true**

```csharp
if (condition)
{
    foo();
}
else if (condition)
{
}
```

**false**

```csharp
if (condition)
{
    foo();
}
else
    if (condition)
    {
    }
```

### 6. Line feed at end of file

- **EditorConfig key names:** `insert_final_newline`, `csharp_insert_final_newline`, `resharper_csharp_insert_final_newline`
- **What this controls:** Controls whether ReSharper adds a final newline character after the last line of the source file.
- **Documented choices:** `true` or `false`
- **Current template value:** `insert_final_newline = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `insert_final_newline = true`.

**Reason:** A final newline gives every source file the same text-file ending, avoids end-of-file diff noise, and matches the repository’s EditorConfig requirement.

**Preview: what each distinct option value produces**

**true — one final newline follows the closing brace**

```text
class OrderReader
{
}
␊  ← final line-feed is present
```

**false — the file ends immediately after the closing brace**

```text
class OrderReader
{
}⟂  ← end-of-file immediately follows the brace
```

### 7. Place attribute section list on separate line if it is longer than

- **EditorConfig key names:** `csharp_max_attribute_length_for_same_line`, `resharper_csharp_max_attribute_length_for_same_line`, `max_attribute_length_for_same_line`, `resharper_max_attribute_length_for_same_line`
- **What this controls:** Sets the length threshold at which a sequence of attributes moves above its declaration instead of sharing that line.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_max_attribute_length_for_same_line = 38`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** A threshold of 38 keeps short attribute lists compact while moving a genuinely long list above its declaration before the metadata becomes difficult to read.

**Preview: what each distinct option value produces**

**threshold 20 — the long attribute list moves above the declaration**

```csharp
[CustomerOperation(
    Name = "ReadHistoricalOrders",
    RequiresAuthorization = true)]
public void Read() { }
```

**threshold 80 — the shorter attribute list can remain with the declaration**

```csharp
[CustomerOperation(Name = "Read", RequiresAuthorization = true)] public void Read() { }
```

### 8. Keep existing arrangement of attributes

- **EditorConfig key names:** `csharp_keep_existing_attribute_arrangement`, `resharper_csharp_keep_existing_attribute_arrangement`, `csharp_keep_existing_arrangement`, `resharper_csharp_keep_existing_arrangement`, `keep_existing_attribute_arrangement`, `resharper_keep_existing_attribute_arrangement`, `keep_existing_arrangement`, `resharper_keep_existing_arrangement`
- **What this controls:** Controls whether cleanup preserves the current grouping and line breaks between attributes.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_keep_existing_attribute_arrangement = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Not preserving the existing arrangement lets the selected wrapping rule normalize code consistently, but can move intentionally grouped items.

**Preview: what each distinct option value produces**

**true**

Before formatting:

```csharp
[Attribute]
class C {}
[Attribute] class C1 {}
```

After formatting:

```csharp
[Attribute]
class C { }

[Attribute] class C1 { }
```

**false**

Before formatting:

```csharp
[Attribute]
class C {}
[Attribute] class C1 {}
```

After formatting:

```csharp
[Attribute]
class C { }

[Attribute]
class C1 { }
```

### 9. Place type attribute on the same line

- **EditorConfig key names:** `csharp_place_type_attribute_on_same_line`, `resharper_csharp_place_type_attribute_on_same_line`, `csharp_place_attribute_on_same_line`, `resharper_csharp_place_attribute_on_same_line`, `place_type_attribute_on_same_line`, `resharper_place_type_attribute_on_same_line`, `place_attribute_on_same_line`, `resharper_place_attribute_on_same_line`
- **What this controls:** Controls whether an attribute and its type declaration share a line, or the attribute stays on its own preceding line.
- **Documented choices:** Never (EditorConfig values: `false`, `never`); If owner is singleline (EditorConfig value: `if_owner_is_single_line`); Always (EditorConfig values: `always`, `true`)
- **Current template value:** `resharper_csharp_place_type_attribute_on_same_line = never` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_place_type_attribute_on_same_line = never`.

**Reason:** Putting attributes on preceding lines keeps metadata visually separate from the declaration it annotates.

**Preview: what each distinct option value produces**

**Never (EditorConfig aliases: `false`, `never`)**

```csharp
[Attribute]
class C { }

[Attribute]
class C1
{
    // comment 
}
```

**If owner is singleline**

```csharp
[Attribute] class C { }

[Attribute]
class C1
{
    // comment 
}
```

**Always (EditorConfig aliases: `always`, `true`)**

```csharp
[Attribute] class C { }

[Attribute] class C1
{
    // comment 
}
```

### 10. Place method attribute on the same line

- **EditorConfig key names:** `csharp_place_method_attribute_on_same_line`, `resharper_csharp_place_method_attribute_on_same_line`, `csharp_place_attribute_on_same_line`, `resharper_csharp_place_attribute_on_same_line`, `place_method_attribute_on_same_line`, `resharper_place_method_attribute_on_same_line`, `place_attribute_on_same_line`, `resharper_place_attribute_on_same_line`
- **What this controls:** Controls whether an attribute and its method declaration share a line, or the attribute stays on its own preceding line.
- **Documented choices:** Never (EditorConfig values: `false`, `never`); If owner is singleline (EditorConfig value: `if_owner_is_single_line`); Always (EditorConfig values: `always`, `true`)
- **Current template value:** `resharper_csharp_place_method_attribute_on_same_line = never` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_place_method_attribute_on_same_line = never`.

**Reason:** Putting attributes on preceding lines keeps metadata visually separate from the declaration it annotates.

**Preview: what each distinct option value produces**

**Never (EditorConfig aliases: `false`, `never`)**

```csharp
interface I
{
    [Attribute]
    void foo();
}

class C
{
    [Attribute]
    void foo()
    {
        // comment
    }
}
```

**If owner is singleline**

```csharp
interface I
{
    [Attribute] void foo();
}

class C
{
    [Attribute]
    void foo()
    {
        // comment
    }
}
```

**Always (EditorConfig aliases: `always`, `true`)**

```csharp
interface I
{
    [Attribute] void foo();
}

class C
{
    [Attribute] void foo()
    {
        // comment
    }
}
```

### 11. Place property/indexer/event attribute on the same line

- **EditorConfig key names:** `csharp_place_accessorholder_attribute_on_same_line`, `resharper_csharp_place_accessorholder_attribute_on_same_line`, `csharp_place_attribute_on_same_line`, `resharper_csharp_place_attribute_on_same_line`, `place_accessorholder_attribute_on_same_line`, `resharper_place_accessorholder_attribute_on_same_line`, `place_attribute_on_same_line`, `resharper_place_attribute_on_same_line`
- **What this controls:** Controls whether an attribute and its property, indexer, or event declaration share a line.
- **Documented choices:** Never (EditorConfig values: `false`, `never`); If owner is singleline (EditorConfig value: `if_owner_is_single_line`); Always (EditorConfig values: `always`, `true`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `PLACE_ACCESSORHOLDER_ATTRIBUTE_ON_SAME_LINE_EX = NEVER`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Putting attributes on preceding lines keeps metadata visually separate from the declaration it annotates.

**Preview: what each distinct option value produces**

**Never (EditorConfig aliases: `false`, `never`)**

```csharp
interface I
{
    [Attribute]
    int Property { get; }
}

class C
{
    [Attribute]
    int Property
    {
        get
        {
            // comment
            return x;
        }
    }
}
```

**If owner is singleline**

```csharp
interface I
{
    [Attribute] int Property { get; }
}

class C
{
    [Attribute]
    int Property
    {
        get
        {
            // comment
            return x;
        }
    }
}
```

**Always (EditorConfig aliases: `always`, `true`)**

```csharp
interface I
{
    [Attribute] int Property { get; }
}

class C
{
    [Attribute] int Property
    {
        get
        {
            // comment
            return x;
        }
    }
}
```

### 12. Place accessor attribute on the same line

- **EditorConfig key names:** `csharp_place_accessor_attribute_on_same_line`, `resharper_csharp_place_accessor_attribute_on_same_line`, `csharp_place_attribute_on_same_line`, `resharper_csharp_place_attribute_on_same_line`, `place_accessor_attribute_on_same_line`, `resharper_place_accessor_attribute_on_same_line`, `place_attribute_on_same_line`, `resharper_place_attribute_on_same_line`
- **What this controls:** Controls whether an attribute and its `get`, `set`, `init`, or event accessor share a line.
- **Documented choices:** Never (EditorConfig values: `false`, `never`); If owner is singleline (EditorConfig value: `if_owner_is_single_line`); Always (EditorConfig values: `always`, `true`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `PLACE_ACCESSOR_ATTRIBUTE_ON_SAME_LINE_EX = NEVER; PLACE_SIMPLE_ACCESSOR_ATTRIBUTE_ON_SAME_LINE = False`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Keeping an attribute beside its owner reduces vertical height; the preview makes the denser multiline form visible for review.

**Preview: what each distinct option value produces**

**Never (EditorConfig aliases: `false`, `never`)**

```csharp
interface I
{
    int Property
    {
        [Attribute]
        get;
    }
}

class C
{
    int Property
    {
        [Attribute]
        get { return x; }
        [Attribute]
        set
        {
            x = value;
            NotifySomething();
        }
    }
}
```

**If owner is singleline**

```csharp
interface I
{
    int Property { [Attribute] get; }
}

class C
{
    int Property
    {
        [Attribute] get { return x; }
        [Attribute]
        set
        {
            x = value;
            NotifySomething();
        }
    }
}
```

**Always (EditorConfig aliases: `always`, `true`)**

```csharp
interface I
{
    int Property { [Attribute] get; }
}

class C
{
    int Property
    {
        [Attribute] get { return x; }
        [Attribute] set
        {
            x = value;
            NotifySomething();
        }
    }
}
```

### 13. Place field attribute on the same line

- **EditorConfig key names:** `csharp_place_field_attribute_on_same_line`, `resharper_csharp_place_field_attribute_on_same_line`, `csharp_place_attribute_on_same_line`, `resharper_csharp_place_attribute_on_same_line`, `place_field_attribute_on_same_line`, `resharper_place_field_attribute_on_same_line`, `place_attribute_on_same_line`, `resharper_place_attribute_on_same_line`
- **What this controls:** Controls whether an attribute and its field declaration share a line.
- **Documented choices:** Never (EditorConfig values: `false`, `never`); If owner is singleline (EditorConfig value: `if_owner_is_single_line`); Always (EditorConfig values: `always`, `true`)
- **Current template value:** `resharper_csharp_place_field_attribute_on_same_line = never` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_place_field_attribute_on_same_line = never`.

**Reason:** Putting attributes on preceding lines keeps metadata visually separate from the declaration it annotates.

**Preview: what each distinct option value produces**

**Never (EditorConfig aliases: `false`, `never`)**

```csharp
class C
{
    [Attribute]
    int x;

    [Attribute]
    MyObj y = // comment 
        new MyObj();
}
```

**If owner is singleline**

```csharp
class C
{
    [Attribute] int x;

    [Attribute]
    MyObj y = // comment 
        new MyObj();
}
```

**Always (EditorConfig aliases: `always`, `true`)**

```csharp
class C
{
    [Attribute] int x;

    [Attribute] MyObj y = // comment 
        new MyObj();
}
```

### 14. Place record field attribute on the same line

- **EditorConfig key names:** `csharp_place_record_field_attribute_on_same_line`, `resharper_csharp_place_record_field_attribute_on_same_line`, `csharp_place_attribute_on_same_line`, `resharper_csharp_place_attribute_on_same_line`, `place_record_field_attribute_on_same_line`, `resharper_place_record_field_attribute_on_same_line`, `place_attribute_on_same_line`, `resharper_place_attribute_on_same_line`
- **What this controls:** Controls whether an attribute and its record parameter or field declaration share a line.
- **Documented choices:** Never (EditorConfig values: `false`, `never`); If owner is singleline (EditorConfig value: `if_owner_is_single_line`); Always (EditorConfig values: `always`, `true`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_place_record_field_attribute_on_same_line = if_owner_is_single_line`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** An attribute can share a line with a compact owner, but moves above a multiline declaration so it remains easy to associate with its target.

**Preview: what each distinct option value produces**

**Never — put each field attribute on its own preceding line**

```csharp
public record Order(
    [Range(1, 100)]
    int CustomerId);

public record Snapshot(
    [Required]
    string Name,
    [Range(0, 10)]
    int Quality);
```

**If owner is singleline — keep the attribute with a single-line record field, but separate it in a multiline record**

```csharp
public record Order([Range(1, 100)] int CustomerId);

public record Snapshot(
    [Required]
    string Name,
    [Range(0, 10)]
    int Quality);
```

**Always — keep each field attribute beside its field, even in a multiline record**

```csharp
public record Order([Range(1, 100)] int CustomerId);

public record Snapshot(
    [Required] string Name,
    [Range(0, 10)] int Quality);
```

### 15. Wrap formal parameters

- **EditorConfig key names:** `csharp_wrap_parameters_style`, `resharper_csharp_wrap_parameters_style`, `wrap_parameters_style`, `resharper_wrap_parameters_style`
- **What this controls:** Controls where ReSharper breaks method and constructor parameter lists when they exceed the selected wrapping conditions.
- **Documented choices:** Simple wrap (EditorConfig value: `wrap_if_long`); Chop if long or multiline (EditorConfig value: `chop_if_long`); Chop always (EditorConfig value: `chop_always`)
- **Current template value:** `resharper_csharp_wrap_parameters_style = chop_if_long` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_wrap_parameters_style = chop_if_long`.

**Reason:** Short declarations remain compact, while a long or already-multiline signature puts one parameter on each line. This balances concise everyday APIs with reviewable larger APIs.

**Preview: the same declarations under each choice**

**Simple wrap — short declarations stay together; a long declaration wraps only as much as needed**

```csharp
Order? ReadCurrentOrder(int customerId, bool includeStale);

IReadOnlyList<Order> ReadHistoricalOrders(int customerId,
    DateTimeOffset historicalStart, DateTimeOffset historicalEnd,
    CancellationToken cancellationToken);
```

**Chop if long or multiline — short declarations stay together; once wrapped, each parameter gets its own line**

```csharp
Order? ReadCurrentOrder(int customerId, bool includeStale);

IReadOnlyList<Order> ReadHistoricalOrders(
    int customerId,
    DateTimeOffset historicalStart,
    DateTimeOffset historicalEnd,
    CancellationToken cancellationToken);
```

**Chop always — every parameter gets its own line, including in the short declaration**

```csharp
Order? ReadCurrentOrder(
    int customerId,
    bool includeStale);

IReadOnlyList<Order> ReadHistoricalOrders(
    int customerId,
    DateTimeOffset historicalStart,
    DateTimeOffset historicalEnd,
    CancellationToken cancellationToken);
```

### 16. Max formal parameters on a single line

- **EditorConfig key names:** `csharp_max_formal_parameters_on_line`, `resharper_csharp_max_formal_parameters_on_line`, `max_formal_parameters_on_line`, `resharper_max_formal_parameters_on_line`
- **What this controls:** Sets the maximum number of method or constructor parameters ReSharper tries to keep on one declaration line.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_max_formal_parameters_on_line = 10000`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** The high threshold prevents a count-based rule from forcing short code to wrap; the 150-column margin and the related wrap style still determine when a line must break.

**Preview: what each distinct option value produces**

**value: 1 — allow at most one declared parameter on each line**

```csharp
void ReadHistory(
    int customerId,
    DateTime historicalStart,
    DateTime historicalEnd,
    CancellationToken cancellationToken);
```

**value: 2 — allow at most two declared parameters on each line**

```csharp
void ReadHistory(int customerId, DateTime historicalStart,
    DateTime historicalEnd, CancellationToken cancellationToken);
```

**value: 3 — allow at most three declared parameters on each line**

```csharp
void ReadHistory(int customerId, DateTime historicalStart, DateTime historicalEnd,
    CancellationToken cancellationToken);
```

### 17. Keep existing arrangement of parenthesis in declaration

- **EditorConfig key names:** `csharp_keep_existing_declaration_parens_arrangement`, `resharper_csharp_keep_existing_declaration_parens_arrangement`, `csharp_keep_existing_arrangement`, `resharper_csharp_keep_existing_arrangement`, `keep_existing_declaration_parens_arrangement`, `resharper_keep_existing_declaration_parens_arrangement`, `keep_existing_arrangement`, `resharper_keep_existing_arrangement`
- **What this controls:** Controls whether cleanup preserves the current opening/closing-parenthesis line layout in a declaration.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_keep_existing_declaration_parens_arrangement = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Not preserving the existing arrangement lets the selected wrapping rule normalize code consistently, but can move intentionally grouped items.

**Preview: what each distinct option value produces**

**true**

Before formatting:

```csharp
void SomeMethod
(
int p1, int p2,
int p3, int p4
) {}
```

After formatting:

```csharp
void SomeMethod
(
    int p1, int p2,
    int p3, int p4
)
{
}
```

**false**

Before formatting:

```csharp
void SomeMethod
(
int p1, int p2,
int p3, int p4
) {}
```

After formatting:

```csharp
void SomeMethod(int p1, int p2,
    int p3, int p4)
{
}
```

### 18. Prefer to wrap before '(' in declaration

- **EditorConfig key names:** `csharp_wrap_before_declaration_lpar`, `resharper_csharp_wrap_before_declaration_lpar`, `wrap_before_declaration_lpar`, `resharper_wrap_before_declaration_lpar`
- **What this controls:** When a declaration or expression wraps, controls whether the line break is placed before the opening parenthesis in a declaration.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_wrap_before_declaration_lpar = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_wrap_before_declaration_lpar = false`.

**Reason:** Keeping `(` beside the method name makes the parameter list visibly belong to that declaration or call; moving it to a new line separates the delimiter from its owner.

**Preview: what each distinct option value produces**

**true**

```csharp
void SomeMethod
(int p1, int p2,
    int p3, int p4)
{
}
```

**false**

```csharp
void SomeMethod(int p1, int p2,
    int p3, int p4)
{
}
```

### 19. Prefer to wrap after '(' in declaration

- **EditorConfig key names:** `csharp_wrap_after_declaration_lpar`, `resharper_csharp_wrap_after_declaration_lpar`, `wrap_after_declaration_lpar`, `resharper_wrap_after_declaration_lpar`
- **What this controls:** When a declaration or expression wraps, controls whether the line break is placed after the opening parenthesis in a declaration.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_wrap_after_declaration_lpar = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_wrap_after_declaration_lpar = true`.

**Reason:** Keeping the first parameter or argument beside `(` avoids an empty-looking start to the continuation; moving it below can make long lists easier to scan when every item is separated.

**Preview: what each distinct option value produces**

**true**

```csharp
void SomeMethod(
    int p1, int p2,
    int p3, int p4)
{
}
```

**false**

```csharp
void SomeMethod(int p1, int p2,
    int p3, int p4)
{
}
```

### 20. Prefer to wrap before ')' in declaration

- **EditorConfig key names:** `csharp_wrap_before_declaration_rpar`, `resharper_csharp_wrap_before_declaration_rpar`, `wrap_before_declaration_rpar`, `resharper_wrap_before_declaration_rpar`
- **What this controls:** When a declaration or expression wraps, controls whether the line break is placed before the closing parenthesis in a declaration.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_before_declaration_rpar = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping `)` beside the final parameter or argument avoids a delimiter-only line; a separate closing line can make a very long list boundary more visible.

**Preview: what each distinct option value produces**

**true**

```csharp
void SomeMethod(int p1, int p2,
    int p3, int p4
)
{
}
```

**false**

```csharp
void SomeMethod(int p1, int p2,
    int p3, int p4)
{
}
```

### 21. Allow constructor initializer on the same line

- **EditorConfig key names:** `csharp_place_constructor_initializer_on_same_line`, `resharper_csharp_place_constructor_initializer_on_same_line`, `place_constructor_initializer_on_same_line`, `resharper_place_constructor_initializer_on_same_line`
- **What this controls:** Controls whether a constructor’s `: this(...)` or `: base(...)` initializer stays beside the constructor signature or moves to a separate line.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `PLACE_CONSTRUCTOR_INITIALIZER_ON_SAME_LINE = False`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Keeping **allow constructor initializer on the same line** on separate lines makes the declaration and its body easier to distinguish even when the expression is short.

**Preview: what each distinct option value produces**

**true**

```csharp
class C
{
    public C() : base()
    {
    }
}
```

**false**

```csharp
class C
{
    public C()
        : base()
    {
    }
}
```

### 22. Wrap primary constructor parameters

- **EditorConfig key names:** `csharp_wrap_primary_constructor_parameters_style`, `resharper_csharp_wrap_primary_constructor_parameters_style`, `wrap_primary_constructor_parameters_style`, `resharper_wrap_primary_constructor_parameters_style`
- **What this controls:** Controls where ReSharper breaks primary-constructor parameter lists when they exceed the selected wrapping conditions.
- **Documented choices:** Simple wrap (EditorConfig value: `wrap_if_long`); Chop if long or multiline (EditorConfig value: `chop_if_long`); Chop always (EditorConfig value: `chop_always`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_primary_constructor_parameters_style = chop_if_long`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Short declarations remain compact, while a long or already-multiline signature puts one parameter on each line. This balances concise everyday APIs with reviewable larger APIs.

**Preview: the same primary-constructor declarations under each choice**

**Simple wrap — keep the short record compact and break the long class signature only as needed**

```csharp
public sealed record OrderSnapshot(int customerId, DateTimeOffset observedAt);

public sealed class HistoricalOrderReader(int representativeCustomerId,
    IOrderStore positionStore, TimeProvider timeProvider)
    : IOrderReader;
```

**Chop if long or multiline — the short record stays compact; the long signature has one parameter per line**

```csharp
public sealed record OrderSnapshot(int customerId, DateTimeOffset observedAt);

public sealed class HistoricalOrderReader(
    int representativeCustomerId,
    IOrderStore positionStore,
    TimeProvider timeProvider) : IOrderReader;
```

**Chop always — even the short record has one parameter per line**

```csharp
public sealed record OrderSnapshot(
    int customerId,
    DateTimeOffset observedAt);

public sealed class HistoricalOrderReader(
    int representativeCustomerId,
    IOrderStore positionStore,
    TimeProvider timeProvider) : IOrderReader;
```

### 23. Max primary constructor parameters on a single line

- **EditorConfig key names:** `csharp_max_primary_constructor_parameters_on_line`, `resharper_csharp_max_primary_constructor_parameters_on_line`, `max_primary_constructor_parameters_on_line`, `resharper_max_primary_constructor_parameters_on_line`
- **What this controls:** Sets the maximum number of primary-constructor parameters ReSharper tries to keep on one declaration line.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_max_primary_constructor_parameters_on_line = 10000`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** The high threshold prevents a count-based rule from forcing short code to wrap; the 150-column margin and the related wrap style still determine when a line must break.

**Preview: what each distinct option value produces**

**value: 1 — allow at most one primary-constructor parameter on each line**

```csharp
public sealed class OrderReadRequest(
    int customerId,
    DateTime historicalStart,
    DateTime historicalEnd,
    CancellationToken cancellationToken);
```

**value: 2 — allow at most two primary-constructor parameters on each line**

```csharp
public sealed class OrderReadRequest(int customerId, DateTime historicalStart,
    DateTime historicalEnd, CancellationToken cancellationToken);
```

**value: 3 — allow at most three primary-constructor parameters on each line**

```csharp
public sealed class OrderReadRequest(int customerId, DateTime historicalStart, DateTime historicalEnd,
    CancellationToken cancellationToken);
```

### 24. Keep existing arrangement of parenthesis in declaration

- **EditorConfig key names:** `csharp_keep_existing_primary_constructor_declaration_parens_arrangement`, `resharper_csharp_keep_existing_primary_constructor_declaration_parens_arrangement`, `csharp_keep_existing_arrangement`, `resharper_csharp_keep_existing_arrangement`, `keep_existing_primary_constructor_declaration_parens_arrangement`, `resharper_keep_existing_primary_constructor_declaration_parens_arrangement`, `keep_existing_arrangement`, `resharper_keep_existing_arrangement`
- **What this controls:** Controls whether cleanup preserves the current opening- and closing-parenthesis line layout in a primary-constructor declaration.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_keep_existing_primary_constructor_declaration_parens_arrangement = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Not preserving the existing arrangement lets the selected wrapping rule normalize code consistently, but can move intentionally grouped items.

**Preview: what each distinct option value produces**

**true**

Before formatting:

```csharp
public record Person(string Name, int Age);
public partial class Parameter(
  string name, IParametersOwner owner, int parameterIndex, ParameterKind kind, ScopedKind parameterScope, IType type
) : IParameter;
```

After formatting:

```csharp
public record Person(string Name, int Age);

public partial class Parameter(
    string name,
    IParametersOwner owner,
    int parameterIndex,
    ParameterKind kind,
    ScopedKind parameterScope,
    IType type
) : IParameter;
```

**false**

Before formatting:

```csharp
public record Person(string Name, int Age);
public partial class Parameter(
  string name, IParametersOwner owner, int parameterIndex, ParameterKind kind, ScopedKind parameterScope, IType type
) : IParameter;
```

After formatting:

```csharp
public record Person(string Name, int Age);

public partial class Parameter(
    string name,
    IParametersOwner owner,
    int parameterIndex,
    ParameterKind kind,
    ScopedKind parameterScope,
    IType type) : IParameter;
```

### 25. Prefer to wrap before '(' in declaration

- **EditorConfig key names:** `csharp_wrap_before_primary_constructor_declaration_lpar`, `resharper_csharp_wrap_before_primary_constructor_declaration_lpar`, `wrap_before_primary_constructor_declaration_lpar`, `resharper_wrap_before_primary_constructor_declaration_lpar`
- **What this controls:** When a declaration or expression wraps, controls whether the line break is placed before the opening parenthesis in a declaration.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_before_primary_constructor_declaration_lpar = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping `(` beside the method name makes the parameter list visibly belong to that declaration or call; moving it to a new line separates the delimiter from its owner.

**Preview: what each distinct option value produces**

**true**

```csharp
public record Person(string Name, int Age);

public partial class Parameter
(
    string name,
    IParametersOwner owner,
    int parameterIndex,
    ParameterKind kind,
    ScopedKind parameterScope,
    IType type) : IParameter;
```

**false**

```csharp
public record Person(string Name, int Age);

public partial class Parameter(
    string name,
    IParametersOwner owner,
    int parameterIndex,
    ParameterKind kind,
    ScopedKind parameterScope,
    IType type) : IParameter;
```

### 26. Prefer to wrap after '(' in declaration

- **EditorConfig key names:** `csharp_wrap_after_primary_constructor_declaration_lpar`, `resharper_csharp_wrap_after_primary_constructor_declaration_lpar`, `wrap_after_primary_constructor_declaration_lpar`, `resharper_wrap_after_primary_constructor_declaration_lpar`
- **What this controls:** When a declaration or expression wraps, controls whether the line break is placed after the opening parenthesis in a declaration.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_after_primary_constructor_declaration_lpar = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping the first parameter or argument beside `(` avoids an empty-looking start to the continuation; moving it below can make long lists easier to scan when every item is separated.

**Preview: what each distinct option value produces**

**true**

```csharp
public record Person(string Name, int Age);

public partial class Parameter(
    string name,
    IParametersOwner owner,
    int parameterIndex,
    ParameterKind kind,
    ScopedKind parameterScope,
    IType type) : IParameter;
```

**false**

```csharp
public record Person(string Name, int Age);

public partial class Parameter(string name,
    IParametersOwner owner,
    int parameterIndex,
    ParameterKind kind,
    ScopedKind parameterScope,
    IType type) : IParameter;
```

### 27. Prefer to wrap before ')' in declaration

- **EditorConfig key names:** `csharp_wrap_before_primary_constructor_declaration_rpar`, `resharper_csharp_wrap_before_primary_constructor_declaration_rpar`, `wrap_before_primary_constructor_declaration_rpar`, `resharper_wrap_before_primary_constructor_declaration_rpar`
- **What this controls:** When a declaration or expression wraps, controls whether the line break is placed before the closing parenthesis in a declaration.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_before_primary_constructor_declaration_rpar = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping `)` beside the final parameter or argument avoids a delimiter-only line; a separate closing line can make a very long list boundary more visible.

**Preview: what each distinct option value produces**

**true**

```csharp
public record Person(string Name, int Age);

public partial class Parameter(
    string name,
    int parameterIndex,
    ParameterKind kind,
    IType type
) : IParameter;
```

**false**

```csharp
public record Person(string Name, int Age);

public partial class Parameter(
    string name,
    int parameterIndex,
    ParameterKind kind,
    IType type) : IParameter;
```

### 28. Keep existing arrangement of expression bodied members

- **EditorConfig key names:** `csharp_keep_existing_expr_member_arrangement`, `resharper_csharp_keep_existing_expr_member_arrangement`, `csharp_keep_existing_arrangement`, `resharper_csharp_keep_existing_arrangement`, `keep_existing_expr_member_arrangement`, `resharper_keep_existing_expr_member_arrangement`, `keep_existing_arrangement`, `resharper_keep_existing_arrangement`
- **What this controls:** Controls whether existing line breaks around expression-bodied members are preserved during cleanup.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `KEEP_EXISTING_EXPR_MEMBER_ARRANGEMENT = False`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Not preserving the existing arrangement lets the selected wrapping rule normalize code consistently, but can move intentionally grouped items.

**Preview: what each distinct option value produces**

**true**

Before formatting:

```csharp
class A
{
  public int Foo() => 0;
  public int Foo1()
    => 1;
  public int Foo2() =>
    2;
}
```

After formatting:

```csharp
class A
{
    public int Foo() => 0;

    public int Foo1()
        => 1;

    public int Foo2() =>
        2;
}
```

**false**

Before formatting:

```csharp
class A
{
  public int Foo() => 0;
  public int Foo1()
    => 1;
  public int Foo2() =>
    2;
}
```

After formatting:

```csharp
class A
{
    public int Foo() => 0;
    public int Foo1() => 1;
    public int Foo2() => 2;
}
```

### 29. Place method expression body on the same line

- **EditorConfig key names:** `csharp_place_expr_method_on_single_line`, `resharper_csharp_place_expr_method_on_single_line`, `place_expr_method_on_single_line`, `resharper_place_expr_method_on_single_line`
- **What this controls:** Controls whether a method’s `=> expression` appears beside its signature or on a following line.
- **Documented choices:** Never (EditorConfig values: `false`, `never`); If owner is singleline (EditorConfig value: `if_owner_is_single_line`); Always (EditorConfig values: `always`, `true`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_place_expr_method_on_single_line = if_owner_is_single_line`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** A compact owner can stay on one line; structurally split declarations keep their breaks, avoiding forced compression.

**Preview: the same three expression-bodied methods under each choice**

**Never — keep each expression body below its method declaration**

```csharp
internal sealed class OrderReader
{
    public int GetDefaultCustomerId() =>
        1;

    public int // fallback for the default fleet
        GetFallbackCustomerId() =>
        120;

    public int GetCombinedCustomerId() =>
        1 + // level-one customer count
        120;
}
```

**If owner is singleline — put a simple body beside its declaration; preserve breaks needed by comments and expressions**

```csharp
internal sealed class OrderReader
{
    public int GetDefaultCustomerId() => 1;

    public int // fallback for the default fleet
        GetFallbackCustomerId() =>
        120;

    public int GetCombinedCustomerId() =>
        1 + // level-one customer count
        120;
}
```

**Always — place the expression beside the declaration when the expression can stay together; a comment or wrapped expression can still require another line**

```csharp
internal sealed class OrderReader
{
    public int GetDefaultCustomerId() => 1;

    public int // fallback for the default fleet
        GetFallbackCustomerId() => 120;

    public int GetCombinedCustomerId() => 1 + // level-one customer count
                                             120;
}
```

### 30. Place property expression body on the same line

- **EditorConfig key names:** `csharp_place_expr_property_on_single_line`, `resharper_csharp_place_expr_property_on_single_line`, `place_expr_property_on_single_line`, `resharper_place_expr_property_on_single_line`
- **What this controls:** Controls whether a property’s `=> expression` appears beside the property declaration or on a following line.
- **Documented choices:** Never (EditorConfig values: `false`, `never`); If owner is singleline (EditorConfig value: `if_owner_is_single_line`); Always (EditorConfig values: `always`, `true`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_place_expr_property_on_single_line = if_owner_is_single_line`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** A compact owner can stay on one line; structurally split declarations keep their breaks, avoiding forced compression.

**Preview: what each distinct option value produces**

**Never (EditorConfig aliases: `false`, `never`)**

```csharp
class A
{
    public int Foo =>
        0;

    public int // comment
        Foo1 =>
        1;

    public int Foo2 =>
        1 + // comment
        2;
}
```

**If owner is singleline**

```csharp
class A
{
    public int Foo => 0;

    public int // comment
        Foo1 =>
        1;

    public int Foo2 =>
        1 + // comment
        2;
}
```

**Always (EditorConfig aliases: `always`, `true`)**

```csharp
class A
{
    public int Foo => 0;

    public int // comment
        Foo1 => 1;

    public int Foo2 => 1 + // comment
                       2;
}
```

### 31. Place property accessor expression body on the same line

- **EditorConfig key names:** `csharp_place_expr_accessor_on_single_line`, `resharper_csharp_place_expr_accessor_on_single_line`, `place_expr_accessor_on_single_line`, `resharper_place_expr_accessor_on_single_line`
- **What this controls:** Controls whether an accessor’s `=> expression` appears beside `get` or `set` or on a following line.
- **Documented choices:** Never (EditorConfig values: `false`, `never`); If owner is singleline (EditorConfig value: `if_owner_is_single_line`); Always (EditorConfig values: `always`, `true`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_place_expr_accessor_on_single_line = if_owner_is_single_line`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** A compact owner can stay on one line; structurally split declarations keep their breaks, avoiding forced compression.

**Preview: what each distinct option value produces**

**Never (EditorConfig aliases: `false`, `never`)**

```csharp
class A
{
    public int Foo
    {
        get =>
            0;
    }

    public int Foo1
    {
        get =>
            1 + // comment
            2;
    }
}
```

**If owner is singleline**

```csharp
class A
{
    public int Foo
    {
        get => 0;
    }

    public int Foo1
    {
        get =>
            1 + // comment
            2;
    }
}
```

**Always (EditorConfig aliases: `always`, `true`)**

```csharp
class A
{
    public int Foo
    {
        get => 0;
    }

    public int Foo1
    {
        get => 1 + // comment
               2;
    }
}
```

### 32. Prefer to wrap before '=>' followed by expressions

- **EditorConfig key names:** `csharp_wrap_before_arrow_with_expressions`, `resharper_csharp_wrap_before_arrow_with_expressions`, `wrap_before_arrow_with_expressions`, `resharper_wrap_before_arrow_with_expressions`
- **What this controls:** When a declaration or expression wraps, controls whether the line break is placed before the expression-bodied member arrow `=>`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_before_arrow_with_expressions = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping the operator with the preceding expression follows conventional C# punctuation placement and avoids a line that begins with an operator.

**Preview: what each distinct option value produces**

**true**

```csharp
class A
{
    public int Foo(int y)
        => Br(y * y + y <<
              y + y);

    Func<int, int, int>
        Method2()
    {
        return (xxx, yyy)
            => Br(xxx * yyy);
    }
}
```

**false**

```csharp
class A
{
    public int Foo(int y) =>
        Br(y * y + y << y + y);

    Func<int, int, int>
        Method2()
    {
        return (xxx, yyy) =>
            Br(xxx * yyy);
    }
}
```

### 33. Allow type constraints on the same line

- **EditorConfig key names:** `csharp_place_type_constraints_on_same_line`, `resharper_csharp_place_type_constraints_on_same_line`, `place_type_constraints_on_same_line`, `resharper_place_type_constraints_on_same_line`
- **What this controls:** Controls whether a type or method declaration keeps its `where` constraints on its declaration line or starts them on following lines.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `PLACE_TYPE_CONSTRAINTS_ON_SAME_LINE = False`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Keeping **allow type constraints on the same line** on separate lines makes the declaration and its body easier to distinguish even when the expression is short.

**Preview: what each distinct option value produces**

**true**

```csharp
class C<T> where T : IEnumerable
{
}
```

**false**

```csharp
class C<T>
    where T : IEnumerable
{
}
```

### 34. Prefer to wrap before first constraint

- **EditorConfig key names:** `csharp_wrap_before_first_type_parameter_constraint`, `resharper_csharp_wrap_before_first_type_parameter_constraint`, `wrap_before_first_type_parameter_constraint`, `resharper_wrap_before_first_type_parameter_constraint`
- **What this controls:** When a declaration or expression wraps, controls whether the line break is placed before the first `where` constraint.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `WRAP_BEFORE_FIRST_TYPE_PARAMETER_CONSTRAINT = True`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Starting the constraints on their own continuation separates the type declaration from the requirements that follow; keeping the first constraint beside the declaration is more compact.

**Preview: what each distinct option value produces**

**true**

```csharp
class C<T1, T2, T3>
    where T1 : I1
    where T2 : new()
    where T3 : class
```

**false**

```csharp
class C<T1, T2, T3> where T1 : I1
    where T2 : new()
    where T3 : class
```

### 35. Wrap multiple type parameter constraints

- **EditorConfig key names:** `csharp_wrap_multiple_type_parameter_constraints_style`, `resharper_csharp_wrap_multiple_type_parameter_constraints_style`, `wrap_multiple_type_parameter_constraints_style`, `resharper_wrap_multiple_type_parameter_constraints_style`
- **What this controls:** Controls where ReSharper breaks lists of constraints in `where` clauses when they exceed the selected wrapping conditions.
- **Documented choices:** Simple wrap (EditorConfig value: `wrap_if_long`); Chop if long or multiline (EditorConfig value: `chop_if_long`); Chop always (EditorConfig value: `chop_always`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `WRAP_MULTIPLE_TYPE_PARAMEER_CONSTRAINTS_STYLE = CHOP_ALWAYS`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Chopping **wrap multiple type parameter constraints** unconditionally puts each item on its own line. This favors one-item-per-line review and stable diffs when items are added, while the preview shows the extra height.

**Preview: what each distinct option value produces**

**Simple wrap — only add the line breaks needed by the configured width**

```csharp
class OrderCache<T> where T : class, IComparable<T>
{
}

class HistoricalOrderCache<TValue, TKey> where TValue : class, IComparable<TValue>, IDisposable where TKey : notnull, IComparable<TKey>
{
}
```

**Chop if long or multiline — keep short declarations compact and put each long constraint clause on its own line**

```csharp
class OrderCache<T> where T : class, IComparable<T>
{
}

class HistoricalOrderCache<TValue, TKey> where TValue : class, IComparable<TValue>, IDisposable
    where TKey : notnull, IComparable<TKey>
{
}
```

**Chop always — put every constraint clause on its own line, even when the declaration is short**

```csharp
class OrderCache<T>
    where T : class, IComparable<T>
{
}

class HistoricalOrderCache<TValue, TKey>
    where TValue : class, IComparable<TValue>, IDisposable
    where TKey : notnull, IComparable<TKey>
{
}
```

### 36. Prefer to wrap before opening angle bracket in type parameters list

- **EditorConfig key names:** `csharp_wrap_before_type_parameter_langle`, `resharper_csharp_wrap_before_type_parameter_langle`, `wrap_before_type_parameter_langle`, `resharper_wrap_before_type_parameter_langle`
- **What this controls:** When a declaration or expression wraps, controls whether the line break is placed before the opening `<` in a generic type-parameter list.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_before_type_parameter_langle = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping `<` with the type name makes the generic type-parameter list read as part of that declaration; moving it to a continuation makes the list boundary more prominent but separates it from its owner.

**Preview: what each distinct option value produces**

**true**

```csharp
class C
<Type1, Type2,
    Type3, Type4>
{
}
```

**false**

```csharp
class C<Type1, Type2,
    Type3, Type4>
{
}
```

### 37. Prefer to wrap before ':'

- **EditorConfig key names:** `csharp_wrap_before_extends_colon`, `resharper_csharp_wrap_before_extends_colon`, `wrap_before_extends_colon`, `resharper_wrap_before_extends_colon`
- **What this controls:** When a declaration or expression wraps, controls whether the line break is placed before the colon before base types and implemented interfaces.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `WRAP_BEFORE_EXTENDS_COLON = True`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Starting a continuation with the operator makes the relationship visible at the left edge of the new line.

**Preview: what each distinct option value produces**

**true**

```csharp
class Derived
    : BaseClass, I1, I2,
        I3, I4
{
}
```

**false**

```csharp
class Derived : BaseClass, I1,
    I2,
    I3, I4
{
}
```

### 38. Wrap extends/implements list

- **EditorConfig key names:** `csharp_wrap_extends_list_style`, `resharper_csharp_wrap_extends_list_style`, `wrap_extends_list_style`, `resharper_wrap_extends_list_style`
- **What this controls:** Controls where ReSharper breaks base-type and implemented-interface lists when they exceed the selected wrapping conditions.
- **Documented choices:** Simple wrap (EditorConfig value: `wrap_if_long`); Chop if long or multiline (EditorConfig value: `chop_if_long`); Chop always (EditorConfig value: `chop_always`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `WRAP_EXTENDS_LIST_STYLE = CHOP_IF_LONG`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Chop-if-long keeps short **wrap extends/implements list** constructs compact and gives each item its own line when the construct is long or already multiline.

**Preview: what each distinct option value produces**

**Simple wrap — keep short base/interface lists together and wrap a long list as needed**

```csharp
internal sealed class OrderReader : ReaderBase, IReader
{
}

internal sealed class HistoricalOrderReader : ReaderBase, IOrderReader, IHistoricalReader, ICustomerReader, IHealthReporter
{
}
```

**Chop if long or multiline — keep the short list together but put each item on its own line when the list is long**

```csharp
internal sealed class OrderReader : ReaderBase, IReader
{
}

internal sealed class HistoricalOrderReader : ReaderBase,
    IOrderReader,
    IHistoricalReader,
    ICustomerReader,
    IHealthReporter
{
}
```

**Chop always — put each base type or interface on its own line**

```csharp
internal sealed class OrderReader :
    ReaderBase,
    IReader
{
}

internal sealed class HistoricalOrderReader :
    ReaderBase,
    IOrderReader,
    IHistoricalReader,
    ICustomerReader,
    IHealthReporter
{
}
```

### 39. Keep existing arrangement of declaration blocks

- **EditorConfig key names:** `csharp_keep_existing_declaration_block_arrangement`, `resharper_csharp_keep_existing_declaration_block_arrangement`, `csharp_keep_existing_arrangement`, `resharper_csharp_keep_existing_arrangement`, `keep_existing_declaration_block_arrangement`, `resharper_keep_existing_declaration_block_arrangement`, `keep_existing_arrangement`, `resharper_keep_existing_arrangement`
- **What this controls:** Controls whether cleanup preserves existing line grouping in declaration bodies such as properties and methods.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_keep_existing_declaration_block_arrangement = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Not preserving the existing arrangement lets the selected wrapping rule normalize code consistently, but can move intentionally grouped items.

**Preview: what each distinct option value produces**

**true**

Before formatting:

```csharp
interface I{
  int Property {
get; set;
}
}
interface I{int Property{get;set;}}
```

After formatting:

```csharp
interface I
{
    int Property
    {
        get;
        set;
    }
}

interface I
{
    int Property { get; set; }
}
```

**false**

Before formatting:

```csharp
interface I{
  int Property {
get; set;
}
}
interface I{int Property{get;set;}}
```

After formatting:

```csharp
interface I
{
    int Property { get; set; }
}

interface I
{
    int Property { get; set; }
}
```

### 40. Place abstract/auto property/indexer/event declaration on single line

- **EditorConfig key names:** `csharp_place_abstract_accessorholder_on_single_line`, `resharper_csharp_place_abstract_accessorholder_on_single_line`, `csharp_place_simple_blocks_on_single_line`, `resharper_csharp_place_simple_blocks_on_single_line`, `csharp_place_simple_declaration_blocks_on_single_line`, `resharper_csharp_place_simple_declaration_blocks_on_single_line`, `place_abstract_accessorholder_on_single_line`, `resharper_place_abstract_accessorholder_on_single_line`, `place_simple_blocks_on_single_line`, `resharper_place_simple_blocks_on_single_line`, `place_simple_declaration_blocks_on_single_line`, `resharper_place_simple_declaration_blocks_on_single_line`
- **What this controls:** Controls whether a short abstract or auto property, indexer, or event uses one line or a multiline accessor block.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_place_abstract_accessorholder_on_single_line = true`; `resharper_csharp_place_simple_declaration_blocks_on_single_line = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template values `resharper_csharp_place_abstract_accessorholder_on_single_line = true`; `resharper_csharp_place_simple_declaration_blocks_on_single_line = false`.

**Reason:** Keeping **place abstract/auto property/indexer/event declaration on single line** on separate lines makes the declaration and its body easier to distinguish even when the expression is short.

**Preview: what each distinct option value produces**

**true**

```csharp
interface I
{
    int Property { get; set; }
}
```

**false**

```csharp
interface I
{
    int Property
    {
        get;
        set;
    }
}
```

### 41. Place simple property/indexer/event declaration on single line

- **EditorConfig key names:** `csharp_place_simple_accessorholder_on_single_line`, `resharper_csharp_place_simple_accessorholder_on_single_line`, `csharp_place_simple_blocks_on_single_line`, `resharper_csharp_place_simple_blocks_on_single_line`, `csharp_place_simple_declaration_blocks_on_single_line`, `resharper_csharp_place_simple_declaration_blocks_on_single_line`, `place_simple_accessorholder_on_single_line`, `resharper_place_simple_accessorholder_on_single_line`, `place_simple_blocks_on_single_line`, `resharper_place_simple_blocks_on_single_line`, `place_simple_declaration_blocks_on_single_line`, `resharper_place_simple_declaration_blocks_on_single_line`
- **What this controls:** Controls whether a short property, indexer, or event with a simple body is compacted onto one line.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_place_simple_declaration_blocks_on_single_line = false`; `resharper_place_simple_accessorholder_on_single_line = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_place_simple_declaration_blocks_on_single_line = false`.

**Reason:** Keeping **place simple property/indexer/event declaration on single line** on separate lines makes the declaration and its body easier to distinguish even when the expression is short.

**Preview: what each distinct option value produces**

**true**

```csharp
class C
{
    int Property { get { return x; } set { x = value; } }
}
```

**false**

```csharp
class C
{
    int Property
    {
        get { return x; }
        set { x = value; }
    }
}
```

### 42. Place it on single line even when it has attributes on accessors

- **EditorConfig key names:** `csharp_place_accessor_with_attrs_holder_on_single_line`, `resharper_csharp_place_accessor_with_attrs_holder_on_single_line`, `csharp_place_simple_blocks_on_single_line`, `resharper_csharp_place_simple_blocks_on_single_line`, `csharp_place_simple_declaration_blocks_on_single_line`, `resharper_csharp_place_simple_declaration_blocks_on_single_line`, `place_accessor_with_attrs_holder_on_single_line`, `resharper_place_accessor_with_attrs_holder_on_single_line`, `place_simple_blocks_on_single_line`, `resharper_place_simple_blocks_on_single_line`, `place_simple_declaration_blocks_on_single_line`, `resharper_place_simple_declaration_blocks_on_single_line`
- **What this controls:** Controls whether accessor attributes prevent an otherwise short property or event from using one line.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_place_simple_declaration_blocks_on_single_line = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_place_simple_declaration_blocks_on_single_line = false`.

**Reason:** Putting attributes on preceding lines keeps metadata visually separate from the declaration it annotates.

**Preview: what each distinct option value produces**

**true — simple attributed accessors may share one line**

```csharp
public string Name
{
    [Required] get; [Display] set;
}
```

**false — keep attributed accessors in a multiline property**

```csharp
public string Name
{
    [Required]
    get;

    [Display]
    set;
}
```

### 43. Place simple accessor on single line

- **EditorConfig key names:** `csharp_place_simple_accessor_on_single_line`, `resharper_csharp_place_simple_accessor_on_single_line`, `csharp_place_simple_blocks_on_single_line`, `resharper_csharp_place_simple_blocks_on_single_line`, `csharp_place_simple_declaration_blocks_on_single_line`, `resharper_csharp_place_simple_declaration_blocks_on_single_line`, `place_simple_accessor_on_single_line`, `resharper_place_simple_accessor_on_single_line`, `place_simple_blocks_on_single_line`, `resharper_place_simple_blocks_on_single_line`, `place_simple_declaration_blocks_on_single_line`, `resharper_place_simple_declaration_blocks_on_single_line`
- **What this controls:** Controls whether a short accessor body is written on the same line as its `get`, `set`, `init`, or event keyword.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_place_simple_declaration_blocks_on_single_line = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_place_simple_declaration_blocks_on_single_line = false`.

**Reason:** Keeping **place simple accessor on single line** on separate lines makes the declaration and its body easier to distinguish even when the expression is short.

**Preview: what each distinct option value produces**

**true**

```csharp
class C
{
    int Property
    {
        get { return x; }
        set
        {
            if (value == null) throw new Exception();
        }
    }
}
```

**false**

```csharp
class C
{
    int Property
    {
        get
        {
            return x;
        }
        set
        {
            if (value == null) throw new Exception();
        }
    }
}
```

### 44. Place simple method on single line

- **EditorConfig key names:** `csharp_place_simple_method_on_single_line`, `resharper_csharp_place_simple_method_on_single_line`, `csharp_place_simple_blocks_on_single_line`, `resharper_csharp_place_simple_blocks_on_single_line`, `csharp_place_simple_declaration_blocks_on_single_line`, `resharper_csharp_place_simple_declaration_blocks_on_single_line`, `place_simple_method_on_single_line`, `resharper_place_simple_method_on_single_line`, `place_simple_blocks_on_single_line`, `resharper_place_simple_blocks_on_single_line`, `place_simple_declaration_blocks_on_single_line`, `resharper_place_simple_declaration_blocks_on_single_line`
- **What this controls:** Controls whether a short method declaration and body are compacted onto one line.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_place_simple_declaration_blocks_on_single_line = false`; `resharper_place_simple_method_on_single_line = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_place_simple_declaration_blocks_on_single_line = false`.

**Reason:** Keeping **place simple method on single line** on separate lines makes the declaration and its body easier to distinguish even when the expression is short.

**Preview: what each distinct option value produces**

**true**

```csharp
class C
{
    void Foo() { DoSomethingSimple(); }
}
```

**false**

```csharp
class C
{
    void Foo()
    {
        DoSomethingSimple();
    }
}
```

### 45. Keep existing arrangement of enumeration

- **EditorConfig key names:** `csharp_keep_existing_enum_arrangement`, `resharper_csharp_keep_existing_enum_arrangement`, `csharp_keep_existing_arrangement`, `resharper_csharp_keep_existing_arrangement`, `keep_existing_enum_arrangement`, `resharper_keep_existing_enum_arrangement`, `keep_existing_arrangement`, `resharper_keep_existing_arrangement`
- **What this controls:** Controls whether cleanup preserves the existing line grouping of enum members.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_keep_existing_enum_arrangement = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Not preserving the existing arrangement lets the selected wrapping rule normalize code consistently, but can move intentionally grouped items.

**Preview: what each distinct option value produces**

**true**

Before formatting:

```csharp
public enum Enum1 { a, b, c }
public enum Enum2 {
a,
b,
c
}
public enum Enum3 {
a, b,
c, d
}
```

After formatting:

```csharp
public enum Enum1 { a, b, c }

public enum Enum2
{
    a,
    b,
    c
}

public enum Enum3
{
    a, b,
    c, d
}
```

**false**

Before formatting:

```csharp
public enum Enum1 { a, b, c }
public enum Enum2 {
a,
b,
c
}
public enum Enum3 {
a, b,
c, d
}
```

After formatting:

```csharp
public enum Enum1
{
    a,
    b,
    c
}

public enum Enum2
{
    a,
    b,
    c
}

public enum Enum3
{
    a,
    b,
    c,
    d
}
```

### 46. Max enumeration members on a single line

- **EditorConfig key names:** `csharp_max_enum_members_on_line`, `resharper_csharp_max_enum_members_on_line`, `max_enum_members_on_line`, `resharper_max_enum_members_on_line`
- **What this controls:** Sets the maximum number of enum members ReSharper tries to keep on one declaration line.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_max_enum_members_on_line = 10000`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** The high threshold prevents a count-based rule from forcing short code to wrap; the 150-column margin and the related wrap style still determine when a line must break.

**Preview: what each distinct option value produces**

**value: 1 — place no more than one enum member on each line**

```csharp
internal enum OrderReadMode
{
    Current,
    Historical,
    Sampled
}
```

**value: 2 — place no more than two enum members on each line**

```csharp
internal enum OrderReadMode
{
    Current, Historical,
    Sampled
}
```

**value: 3 — allow these three enum members on one line**

```csharp
internal enum OrderReadMode
{
    Current, Historical, Sampled
}
```

### 47. Place simple enumeration on single line

- **EditorConfig key names:** `csharp_place_simple_enum_on_single_line`, `resharper_csharp_place_simple_enum_on_single_line`, `csharp_place_simple_blocks_on_single_line`, `resharper_csharp_place_simple_blocks_on_single_line`, `csharp_place_simple_declaration_blocks_on_single_line`, `resharper_csharp_place_simple_declaration_blocks_on_single_line`, `place_simple_enum_on_single_line`, `resharper_place_simple_enum_on_single_line`, `place_simple_blocks_on_single_line`, `resharper_place_simple_blocks_on_single_line`, `place_simple_declaration_blocks_on_single_line`, `resharper_place_simple_declaration_blocks_on_single_line`
- **What this controls:** Controls whether a short enum declaration and its members are written on one line.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_place_simple_declaration_blocks_on_single_line = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_place_simple_declaration_blocks_on_single_line = false`.

**Reason:** Keeping **place simple enumeration on single line** on separate lines makes the declaration and its body easier to distinguish even when the expression is short.

**Preview: what each distinct option value produces**

**true**

```csharp
public enum Enum1 { a, b, c }
```

**false**

```csharp
public enum Enum1
{
    a, b, c
}
```

### 48. Wrap enumeration declaration

- **EditorConfig key names:** `csharp_wrap_enum_declaration`, `resharper_csharp_wrap_enum_declaration`, `wrap_enum_declaration`, `resharper_wrap_enum_declaration`
- **What this controls:** Controls where ReSharper breaks a long enum declaration and its member list.
- **Documented choices:** Simple wrap (EditorConfig value: `wrap_if_long`); Chop if long or multiline (EditorConfig value: `chop_if_long`); Chop always (EditorConfig value: `chop_always`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_enum_declaration = wrap_if_long`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Simple wrapping keeps short **wrap enumeration declaration** constructs together and adds only the breaks needed when they exceed the chosen width; it avoids forcing every construct into a tall list.

**Preview: what each distinct option value produces**

**Simple wrap**

```csharp
public enum Enum1
{
    a, b, c
}

public enum Enum2
{
    aaaaa, bbbbb, ccccc,
    ddddd, eeeee, fffff
}
```

**Chop if long or multiline**

```csharp
public enum Enum1
{
    a, b, c
}

public enum Enum2
{
    aaaaa,
    bbbbb,
    ccccc,
    ddddd,
    eeeee,
    fffff
}
```

**Chop always**

```csharp
public enum Enum1
{
    a,
    b,
    c
}

public enum Enum2
{
    aaaaa,
    bbbbb,
    ccccc,
    ddddd,
    eeeee,
    fffff
}
```

### 49. Place 'else' on a new line

- **EditorConfig key names:** `csharp_new_line_before_else`, `resharper_csharp_new_line_before_else`, `new_line_before_else`, `resharper_new_line_before_else`
- **What this controls:** Controls whether `else` begins a new line after the preceding `if` block's closing brace.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_new_line_before_else = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_new_line_before_else = true`.

**Reason:** Keeping the control-flow keyword on its own line makes a branch or handler boundary easy to spot while leaving it adjacent to the preceding brace; it does not require an empty line between them.

**Preview: what each distinct option value produces**

**true**

```csharp
if (condition)
{
    foo();
}
else
{
    foo();
}
```

**false**

```csharp
if (condition)
{
    foo();
} else
{
    foo();
}
```

### 50. Place 'while' on a new line

- **EditorConfig key names:** `csharp_new_line_before_while`, `resharper_csharp_new_line_before_while`, `new_line_before_while`, `resharper_new_line_before_while`
- **What this controls:** Controls whether `while` begins a new line after the closing brace of a `do` loop.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `PLACE_WHILE_ON_NEW_LINE = True`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Keeping the control-flow keyword on its own line makes a branch or handler boundary easy to spot while leaving it adjacent to the preceding brace; it does not require an empty line between them.

**Preview: what each distinct option value produces**

**true**

```csharp
do
{
    foo();
}
while (condition);
```

**false**

```csharp
do
{
    foo();
} while (condition);
```

### 51. Place 'catch' on a new line

- **EditorConfig key names:** `csharp_new_line_before_catch`, `resharper_csharp_new_line_before_catch`, `new_line_before_catch`, `resharper_new_line_before_catch`
- **What this controls:** Controls whether `catch` begins a new line after the preceding `try` block's closing brace.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_new_line_before_catch = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_new_line_before_catch = true`.

**Reason:** Keeping the control-flow keyword on its own line makes a branch or handler boundary easy to spot while leaving it adjacent to the preceding brace; it does not require an empty line between them.

**Preview: what each distinct option value produces**

**true**

```csharp
try
{
    foo();
}
catch (Exception e)
{
    foo();
}
finally
{
    foo();
}
```

**false**

```csharp
try
{
    foo();
} catch (Exception e)
{
    foo();
}
finally
{
    foo();
}
```

### 52. Place 'finally' on a new line

- **EditorConfig key names:** `csharp_new_line_before_finally`, `resharper_csharp_new_line_before_finally`, `new_line_before_finally`, `resharper_new_line_before_finally`
- **What this controls:** Controls whether `finally` begins a new line after the preceding `try` or `catch` block's closing brace.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_new_line_before_finally = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_new_line_before_finally = true`.

**Reason:** Keeping the control-flow keyword on its own line makes a branch or handler boundary easy to spot while leaving it adjacent to the preceding brace; it does not require an empty line between them.

**Preview: what each distinct option value produces**

**true**

```csharp
try
{
    foo();
}
catch (Exception e)
{
    foo();
}
finally
{
    foo();
}
```

**false**

```csharp
try
{
    foo();
}
catch (Exception e)
{
    foo();
} finally
{
    foo();
}
```

### 53. Wrap 'for' statement header

- **EditorConfig key names:** `csharp_wrap_for_stmt_header_style`, `resharper_csharp_wrap_for_stmt_header_style`, `wrap_for_stmt_header_style`, `resharper_wrap_for_stmt_header_style`
- **What this controls:** Controls where ReSharper breaks the initializer, condition, and iterator parts of a `for` loop header when they exceed the selected wrapping conditions.
- **Documented choices:** Simple wrap (EditorConfig value: `wrap_if_long`); Chop if long or multiline (EditorConfig value: `chop_if_long`); Chop always (EditorConfig value: `chop_always`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_for_stmt_header_style = wrap_if_long`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Simple wrapping keeps short **wrap 'for' statement header** constructs together and adds only the breaks needed when they exceed the chosen width; it avoids forcing every construct into a tall list.

**Preview: what each distinct option value produces**

**Simple wrap — leave short headers intact and only break a long header where needed**

```csharp
for (var index = 0; index < count; index++)
{
    Read(index);
}

for (var index = firstIndex; index < GetMaximumIndex(customerId, historicalStart, historicalEnd); index += customerStride)
{
    Read(index);
}
```

**Chop if long or multiline — keep the short header intact, but place each clause on its own line for the long header**

```csharp
for (var index = 0; index < count; index++)
{
    Read(index);
}

for (var index = firstIndex;
     index < GetMaximumIndex(customerId, historicalStart, historicalEnd);
     index += customerStride)
{
    Read(index);
}
```

**Chop always — put every loop-header clause on its own line**

```csharp
for (var index = 0;
     index < count;
     index++)
{
    Read(index);
}

for (var index = firstIndex;
     index < GetMaximumIndex(customerId, historicalStart, historicalEnd);
     index += customerStride)
{
    Read(index);
}
```

### 54. Wrap multiple declaration

- **EditorConfig key names:** `csharp_wrap_multiple_declaration_style`, `resharper_csharp_wrap_multiple_declaration_style`, `wrap_multiple_declaration_style`, `resharper_wrap_multiple_declaration_style`
- **What this controls:** Controls where ReSharper breaks a statement that declares multiple variables separated by commas.
- **Documented choices:** Simple wrap (EditorConfig value: `wrap_if_long`); Chop if long or multiline (EditorConfig value: `chop_if_long`); Chop always (EditorConfig value: `chop_always`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_multiple_declaration_style = wrap_if_long`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Simple wrapping keeps short **wrap multiple declaration** constructs together and adds only the breaks needed when they exceed the chosen width; it avoids forcing every construct into a tall list.

**Preview: what each distinct option value produces**

**Simple wrap — allow short declarations to stay together and wrap only when needed**

```csharp
int firstCustomerId = 100, secondCustomerId = 200, thirdCustomerId = 300;

int firstHistoricalCustomerId = GetFirstCustomerId(siteId, historicalStart), secondHistoricalCustomerId = GetSecondCustomerId(siteId, historicalEnd), thirdHistoricalCustomerId = GetThirdCustomerId(siteId, cacheDuration);
```

**Chop if long or multiline — keep short declarations together, but place each variable on its own line for a long declaration**

```csharp
int firstCustomerId = 100, secondCustomerId = 200, thirdCustomerId = 300;

int firstHistoricalCustomerId = GetFirstCustomerId(siteId, historicalStart),
    secondHistoricalCustomerId = GetSecondCustomerId(siteId, historicalEnd),
    thirdHistoricalCustomerId = GetThirdCustomerId(siteId, cacheDuration);
```

**Chop always — put every variable in a multi-variable declaration on its own line**

```csharp
int firstCustomerId = 100,
    secondCustomerId = 200,
    thirdCustomerId = 300;

int firstHistoricalCustomerId = GetFirstCustomerId(siteId, historicalStart),
    secondHistoricalCustomerId = GetSecondCustomerId(siteId, historicalEnd),
    thirdHistoricalCustomerId = GetThirdCustomerId(siteId, cacheDuration);
```

### 55. Keep existing arrangement of embedded statements

- **EditorConfig key names:** `csharp_keep_existing_embedded_arrangement`, `resharper_csharp_keep_existing_embedded_arrangement`, `csharp_keep_existing_arrangement`, `resharper_csharp_keep_existing_arrangement`, `keep_existing_embedded_arrangement`, `resharper_keep_existing_embedded_arrangement`, `keep_existing_arrangement`, `resharper_keep_existing_arrangement`
- **What this controls:** Controls whether cleanup preserves existing line breaks around statements nested under control-flow headers.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_keep_existing_embedded_arrangement = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Not preserving the existing arrangement lets the selected wrapping rule normalize code consistently, but can move intentionally grouped items.

**Preview: what each distinct option value produces**

**true**

Before formatting:

```csharp
{
  if (condition) DoSomething();
  if (condition1)
    DoSomething1();
}
```

After formatting:

```csharp
{
    if (condition) DoSomething();
    if (condition1)
        DoSomething1();
}
```

**false**

Before formatting:

```csharp
{
  if (condition) DoSomething();
  if (condition1)
    DoSomething1();
}
```

After formatting:

```csharp
{
    if (condition) DoSomething();
    if (condition1) DoSomething1();
}
```

### 56. Place simple embedded statement on the same line

- **EditorConfig key names:** `csharp_place_simple_embedded_statement_on_same_line`, `resharper_csharp_place_simple_embedded_statement_on_same_line`, `place_simple_embedded_statement_on_same_line`, `resharper_place_simple_embedded_statement_on_same_line`
- **What this controls:** Controls whether a short statement after `if`, `while`, or another control keyword stays on the header line.
- **Documented choices:** Never (EditorConfig values: `false`, `never`); If owner is singleline (EditorConfig value: `if_owner_is_single_line`); Always (EditorConfig values: `always`, `true`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `PLACE_SIMPLE_EMBEDDED_STATEMENT_ON_SAME_LINE = NEVER; SIMPLE_EMBEDDED_STATEMENT_STYLE = LINE_BREAK`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Keeping **place simple embedded statement on the same line** on separate lines makes the declaration and its body easier to distinguish even when the expression is short.

**Preview: what each distinct option value produces**

**Never (EditorConfig aliases: `false`, `never`)**

```csharp
{
    if (condition)
        DoSomething();
    if (condition && // comment
        condition1)
        DoSomething();
}
```

**If owner is singleline**

```csharp
{
    if (condition) DoSomething();
    if (condition && // comment
        condition1)
        DoSomething();
}
```

**Always (EditorConfig aliases: `always`, `true`)**

```csharp
{
    if (condition) DoSomething();
    if (condition && // comment
        condition1) DoSomething();
}
```

### 57. Place simple 'case' statement on the same line

- **EditorConfig key names:** `csharp_place_simple_case_statement_on_same_line`, `resharper_csharp_place_simple_case_statement_on_same_line`, `place_simple_case_statement_on_same_line`, `resharper_place_simple_case_statement_on_same_line`
- **What this controls:** Controls whether a short statement follows its `case` label on the same line or begins on the next line.
- **Documented choices:** Never (EditorConfig values: `false`, `never`); If owner is singleline (EditorConfig value: `if_owner_is_single_line`); Always (EditorConfig values: `always`, `true`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_place_simple_case_statement_on_same_line = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Allowing **place simple 'case' statement on the same line** on one line keeps a short construct compact; the preview also shows where comments or longer forms still need a continuation.

**Preview: what each distinct option value produces**

**Never (EditorConfig aliases: `false`, `never`)**

```csharp
switch (foo)
{
    case 1:
        return a;
    case 2:
    case 3:
        return a;
}
```

**If owner is singleline**

```csharp
switch (foo)
{
    case 1: return a;
    case 2:
    case 3:
        return a;
}
```

**Always (EditorConfig aliases: `always`, `true`)**

```csharp
switch (foo)
{
    case 1: return a;
    case 2:
    case 3: return a;
}
```

### 58. Keep existing arrangement of embedded blocks

- **EditorConfig key names:** `csharp_keep_existing_embedded_block_arrangement`, `resharper_csharp_keep_existing_embedded_block_arrangement`, `csharp_keep_existing_arrangement`, `resharper_csharp_keep_existing_arrangement`, `keep_existing_embedded_block_arrangement`, `resharper_keep_existing_embedded_block_arrangement`, `keep_existing_arrangement`, `resharper_keep_existing_arrangement`
- **What this controls:** Controls whether cleanup preserves existing line breaks around brace-delimited blocks nested under control-flow headers.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_keep_existing_embedded_block_arrangement = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Not preserving the existing arrangement lets the selected wrapping rule normalize code consistently, but can move intentionally grouped items.

**Preview: what each distinct option value produces**

**true**

Before formatting:

```csharp
{
  if (condition) { DoSomething(); }
  if (condition1)
  {
    DoSomething1();
  }
}
```

After formatting:

```csharp
{
    if (condition) { DoSomething(); }

    if (condition1)
    {
        DoSomething1();
    }
}
```

**false**

Before formatting:

```csharp
{
  if (condition) { DoSomething(); }
  if (condition1)
  {
    DoSomething1();
  }
}
```

After formatting:

```csharp
{
    if (condition)
    {
        DoSomething();
    }

    if (condition1)
    {
        DoSomething1();
    }
}
```

### 59. Place a block with a single simple statement on the same line

- **EditorConfig key names:** `csharp_place_simple_embedded_block_on_same_line`, `resharper_csharp_place_simple_embedded_block_on_same_line`, `csharp_place_simple_blocks_on_single_line`, `resharper_csharp_place_simple_blocks_on_single_line`, `place_simple_embedded_block_on_same_line`, `resharper_place_simple_embedded_block_on_same_line`, `place_simple_blocks_on_single_line`, `resharper_place_simple_blocks_on_single_line`
- **What this controls:** Controls whether a brace-delimited block containing one short statement is compacted onto one line.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_place_simple_embedded_block_on_same_line = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Allowing **place a block with a single simple statement on the same line** on one line keeps a short construct compact; the preview also shows where comments or longer forms still need a continuation.

**Preview: what each distinct option value produces**

**true**

```csharp
if (condition) { DoSomething(); }
```

**false**

```csharp
if (condition)
{
    DoSomething();
}
```

### 60. Place simple anonymous method on single line

- **EditorConfig key names:** `csharp_place_simple_anonymousmethod_on_single_line`, `resharper_csharp_place_simple_anonymousmethod_on_single_line`, `csharp_place_simple_blocks_on_single_line`, `resharper_csharp_place_simple_blocks_on_single_line`, `place_simple_anonymousmethod_on_single_line`, `resharper_place_simple_anonymousmethod_on_single_line`, `place_simple_blocks_on_single_line`, `resharper_place_simple_blocks_on_single_line`
- **What this controls:** Controls whether a short `delegate` anonymous method and its body are compacted onto one line.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_place_simple_anonymousmethod_on_single_line = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Allowing **place simple anonymous method on single line** on one line keeps a short construct compact; the preview also shows where comments or longer forms still need a continuation.

**Preview: what each distinct option value produces**

**true**

```csharp
EventHandler e = delegate { return; };
```

**false**

```csharp
EventHandler e = delegate
{
    return;
};
```

### 61. Keep existing arrangement of switch expressions

- **EditorConfig key names:** `csharp_keep_existing_switch_expression_arrangement`, `resharper_csharp_keep_existing_switch_expression_arrangement`, `csharp_keep_existing_arrangement`, `resharper_csharp_keep_existing_arrangement`, `keep_existing_switch_expression_arrangement`, `resharper_keep_existing_switch_expression_arrangement`, `keep_existing_arrangement`, `resharper_keep_existing_arrangement`
- **What this controls:** Controls whether cleanup preserves existing line grouping of switch-expression arms.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_keep_existing_switch_expression_arrangement = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Not preserving the existing arrangement lets the selected wrapping rule normalize code consistently, but can move intentionally grouped items.

**Preview: what each distinct option value produces**

**true**

Before formatting:

```csharp
{
  var result = x switch {
    T.A => 0, T.B => 1 
  };
  var result = x switch { T.A => 0, T.B => 1 };
}
```

After formatting:

```csharp
{
    var result = x switch
    {
        T.A => 0, T.B => 1
    };
    var result = x switch { T.A => 0, T.B => 1 };
}
```

**false**

Before formatting:

```csharp
{
  var result = x switch {
    T.A => 0, T.B => 1 
  };
  var result = x switch { T.A => 0, T.B => 1 };
}
```

After formatting:

```csharp
{
    var result = x switch
    {
        T.A => 0,
        T.B => 1
    };
    var result = x switch
    {
        T.A => 0,
        T.B => 1
    };
}
```

### 62. Place simple switch expression on single line

- **EditorConfig key names:** `csharp_place_simple_switch_expression_on_single_line`, `resharper_csharp_place_simple_switch_expression_on_single_line`, `place_simple_switch_expression_on_single_line`, `resharper_place_simple_switch_expression_on_single_line`
- **What this controls:** Controls whether a short switch expression and its arms stay on one line or expand across lines.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_place_simple_switch_expression_on_single_line = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Allowing **place simple switch expression on single line** on one line keeps a short construct compact; the preview also shows where comments or longer forms still need a continuation.

**Preview: what each distinct option value produces**

**true**

```csharp
var result = x switch { T.A => 0, T.B => 1 };
```

**false**

```csharp
var result = x switch
{
    T.A => 0, T.B => 1
};
```

### 63. Wrap switch expression

- **EditorConfig key names:** `csharp_wrap_switch_expression`, `resharper_csharp_wrap_switch_expression`, `wrap_switch_expression`, `resharper_wrap_switch_expression`
- **What this controls:** Controls where ReSharper breaks switch-expression arms when they exceed the selected wrapping conditions.
- **Documented choices:** Simple wrap (EditorConfig value: `wrap_if_long`); Chop if long or multiline (EditorConfig value: `chop_if_long`); Chop always (EditorConfig value: `chop_always`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_switch_expression = wrap_if_long`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Simple wrapping keeps short **wrap switch expression** constructs together and adds only the breaks needed when they exceed the chosen width; it avoids forcing every construct into a tall list.

**Preview: what each distinct option value produces**

**Simple wrap**

```csharp
(x switch
    {
        T.A => 0, T.B => 1, T.C => 2
    }) +
    (x switch
    {
        T.A => 0, T.B => 1 +
                         2,
        T.C => 2
    })
```

**Chop if long or multiline**

```csharp
(x switch
    {
        T.A => 0, T.B => 1, T.C => 2
    }) +
    (x switch
    {
        T.A => 0,
        T.B => 1 +
               2,
        T.C => 2
    })
```

**Chop always**

```csharp
(x switch
    {
        T.A => 0,
        T.B => 1,
        T.C => 2
    }) +
    (x switch
    {
        T.A => 0,
        T.B => 1 +
               2,
        T.C => 2
    })
```

### 64. Keep existing arrangement of property patterns

- **EditorConfig key names:** `csharp_keep_existing_property_patterns_arrangement`, `resharper_csharp_keep_existing_property_patterns_arrangement`, `csharp_keep_existing_arrangement`, `resharper_csharp_keep_existing_arrangement`, `keep_existing_property_patterns_arrangement`, `resharper_keep_existing_property_patterns_arrangement`, `keep_existing_arrangement`, `resharper_keep_existing_arrangement`
- **What this controls:** Controls whether cleanup preserves existing line grouping of property-pattern subpatterns.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_keep_existing_property_patterns_arrangement = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Not preserving the existing arrangement lets the selected wrapping rule normalize code consistently, but can move intentionally grouped items.

**Preview: what each distinct option value produces**

**true**

Before formatting:

```csharp
bool matches = sourceObject is MyType {
  F1: 1,
  F2: 2
} && 
sourceObject is MyType { F1: 1, F2: 2 };
```

After formatting:

```csharp
bool matches = sourceObject is MyType
               {
                   F1: 1,
                   F2: 2
               } &&
               sourceObject is MyType { F1: 1, F2: 2 };
```

**false**

Before formatting:

```csharp
bool matches = sourceObject is MyType {
  F1: 1,
  F2: 2
} && 
sourceObject is MyType { F1: 1, F2: 2 };
```

After formatting:

```csharp
bool matches = sourceObject is MyType { F1: 1, F2: 2 } &&
               sourceObject is MyType { F1: 1, F2: 2 };
```

### 65. Place simple property pattern on single line

- **EditorConfig key names:** `csharp_place_simple_property_pattern_on_single_line`, `resharper_csharp_place_simple_property_pattern_on_single_line`, `place_simple_property_pattern_on_single_line`, `resharper_place_simple_property_pattern_on_single_line`
- **What this controls:** Controls whether a short property pattern and its subpatterns stay on one line.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_place_simple_property_pattern_on_single_line = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Allowing **place simple property pattern on single line** on one line keeps a short construct compact; the preview also shows where comments or longer forms still need a continuation.

**Preview: what each distinct option value produces**

**true**

```csharp
bool matches = sourceObject is MyType { F1: 1, F2: 2 };
```

**false**

```csharp
bool matches = sourceObject is MyType
{
    F1: 1, F2: 2
};
```

### 66. Wrap property pattern

- **EditorConfig key names:** `csharp_wrap_property_pattern`, `resharper_csharp_wrap_property_pattern`, `wrap_property_pattern`, `resharper_wrap_property_pattern`
- **What this controls:** Controls where ReSharper breaks property-pattern subpatterns when they exceed the selected wrapping conditions.
- **Documented choices:** Simple wrap (EditorConfig value: `wrap_if_long`); Chop if long or multiline (EditorConfig value: `chop_if_long`); Chop always (EditorConfig value: `chop_always`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_property_pattern = wrap_if_long`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Simple wrapping keeps short **wrap property pattern** constructs together and adds only the breaks needed when they exceed the chosen width; it avoids forcing every construct into a tall list.

**Preview: what each distinct option value produces**

**Simple wrap**

```csharp
bool matches =
    sourceObject is MyType
    {
        F1: 1, F2: 2
    } &&
    sourceObject is MyType
    {
        F1: 1, F2: 2, F3: 3, F4: 4,
        F5: 5, F6: 6, F7: 7, F8: 8
    };
```

**Chop if long or multiline**

```csharp
bool matches =
    sourceObject is MyType
    {
        F1: 1, F2: 2
    } &&
    sourceObject is MyType
    {
        F1: 1,
        F2: 2,
        F3: 3,
        F4: 4,
        F5: 5,
        F6: 6,
        F7: 7,
        F8: 8
    };
```

**Chop always**

```csharp
bool matches = sourceObject is MyType
               {
                   F1: 1,
                   F2: 2
               } &&
               sourceObject is MyType
               {
                   F1: 1,
                   F2: 2,
                   F3: 3,
                   F4: 4,
                   F5: 5,
                   F6: 6,
                   F7: 7,
                   F8: 8
               };
```

### 67. Keep existing arrangement of list patterns and collection expressions

- **EditorConfig key names:** `csharp_keep_existing_list_patterns_arrangement`, `resharper_csharp_keep_existing_list_patterns_arrangement`, `csharp_keep_existing_arrangement`, `resharper_csharp_keep_existing_arrangement`, `keep_existing_list_patterns_arrangement`, `resharper_keep_existing_list_patterns_arrangement`, `keep_existing_arrangement`, `resharper_keep_existing_arrangement`
- **What this controls:** Controls whether cleanup preserves existing line grouping of list-pattern and collection-expression elements.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_keep_existing_list_patterns_arrangement = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Not preserving the existing arrangement lets the selected wrapping rule normalize code consistently, but can move intentionally grouped items.

**Preview: what each distinct option value produces**

**true**

```csharp
int[] collection =
[
    1,
    2,
    3,
    4,
    5,
    6
];
var otherCollection = [1, 2, 3, 4, 5, 6];

var matches = collection is
[
    1,
    > 0,
    not 42,
    4,
    5,
    6
];
var otherMatches = otherCollection is [1, 2, 3, 4, 5, 6];
```

**false**

```csharp
int[] collection = [1, 2, 3, 4, 5, 6];
var otherCollection = [1, 2, 3, 4, 5, 6];

var matches = collection is [1, > 0, not 42, 4, 5, 6];
var otherMatches = otherCollection is [1, 2, 3, 4, 5, 6];
```

### 68. Place simple list pattern and collection expression on a single line

- **EditorConfig key names:** `csharp_place_simple_list_pattern_on_single_line`, `resharper_csharp_place_simple_list_pattern_on_single_line`, `place_simple_list_pattern_on_single_line`, `resharper_place_simple_list_pattern_on_single_line`
- **What this controls:** Controls whether short list patterns and collection expressions stay on one line.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_place_simple_list_pattern_on_single_line = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Allowing **place simple list pattern and collection expression on a single line** on one line keeps a short construct compact; the preview also shows where comments or longer forms still need a continuation.

**Preview: what each distinct option value produces**

**true**

```csharp
int[] collection = [1, 2, 3, 4, 5, 6, 7, 8];
var matches = collection is [1, > 0, not 42, 4, 5, 6, 7, 8];
```

**false**

```csharp
int[] collection =
[
    1, 2, 3, 4, 5, 6, 7, 8
];
var matches = collection is
[
    1, > 0, not 42, 4, 5, 6, 7, 8
];
```

### 69. Wrap list pattern and collection expression

- **EditorConfig key names:** `csharp_wrap_list_pattern`, `resharper_csharp_wrap_list_pattern`, `wrap_list_pattern`, `resharper_wrap_list_pattern`
- **What this controls:** Controls where ReSharper breaks list-pattern and collection-expression elements when they exceed the selected wrapping conditions.
- **Documented choices:** Simple wrap (EditorConfig value: `wrap_if_long`); Chop if long or multiline (EditorConfig value: `chop_if_long`); Chop always (EditorConfig value: `chop_always`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_list_pattern = wrap_if_long`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Simple wrapping keeps short **wrap list pattern and collection expression** constructs together and adds only the breaks needed when they exceed the chosen width; it avoids forcing every construct into a tall list.

**Preview: what each distinct option value produces**

**Simple wrap — keep short collections compact and wrap longer items only as required**

```csharp
int[] firstCustomerIds = [100, 200];

int[] representativeCustomerIds = [100, 220, 295, 355, 415, 475, 535, 595, 655, 715];
```

**Chop if long or multiline — keep the short collection compact, but put each item on its own line in the longer collection**

```csharp
int[] firstCustomerIds = [100, 200];

int[] representativeCustomerIds =
[
    100,
    220,
    295,
    355,
    415,
    475,
    535,
    595,
    655,
    715
];
```

**Chop always — put even the short collection items on separate lines**

```csharp
int[] firstCustomerIds =
[
    100,
    200
];

int[] representativeCustomerIds =
[
    100,
    220,
    295,
    355,
    415,
    475,
    535,
    595,
    655,
    715
];
```

### 70. Keep existing arrangement of initializers

- **EditorConfig key names:** `csharp_keep_existing_initializer_arrangement`, `resharper_csharp_keep_existing_initializer_arrangement`, `csharp_keep_existing_arrangement`, `resharper_csharp_keep_existing_arrangement`, `keep_existing_initializer_arrangement`, `resharper_keep_existing_initializer_arrangement`, `keep_existing_arrangement`, `resharper_keep_existing_arrangement`
- **What this controls:** Controls whether cleanup preserves existing line grouping of initializer elements.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_keep_existing_initializer_arrangement = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_keep_existing_initializer_arrangement = true`.

**Reason:** Keeping the existing arrangement protects intentional grouping when cleanup runs.

**Preview: what each distinct option value produces**

**true**

Before formatting:

```csharp
{
  var result = new {
    A = 0 
  };
  var result = new { A = 0 };
}
```

After formatting:

```csharp
{
    var result = new
    {
        A = 0
    };
    var result = new { A = 0 };
}
```

**false**

Before formatting:

```csharp
{
  var result = new {
    A = 0 
  };
  var result = new { A = 0 };
}
```

After formatting:

```csharp
{
    var result = new { A = 0 };
    var result = new { A = 0 };
}
```

### 71. Place simple array, object and collection on single line

- **EditorConfig key names:** `csharp_place_simple_initializer_on_single_line`, `resharper_csharp_place_simple_initializer_on_single_line`, `place_simple_initializer_on_single_line`, `resharper_place_simple_initializer_on_single_line`
- **What this controls:** Controls whether short array, object, and collection initializers use one line or multiple lines.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_place_simple_initializer_on_single_line = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_place_simple_initializer_on_single_line = true`.

**Reason:** Allowing **place simple array, object and collection on single line** on one line keeps a short construct compact; the preview also shows where comments or longer forms still need a continuation.

**Preview: what each distinct option value produces**

**true**

```csharp
var result = new { A = 0 };
```

**false**

```csharp
var result = new
{
    A = 0
};
```

### 72. Max object and collection initializer elements on a single line

- **EditorConfig key names:** `csharp_max_initializer_elements_on_line`, `resharper_csharp_max_initializer_elements_on_line`, `max_initializer_elements_on_line`, `resharper_max_initializer_elements_on_line`
- **What this controls:** Sets the maximum number of object- or collection-initializer elements ReSharper tries to keep on one line.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** `resharper_csharp_max_initializer_elements_on_line = 1` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_max_initializer_elements_on_line = 1`.

**Reason:** The high threshold prevents a count-based rule from forcing short code to wrap; the 150-column margin and the related wrap style still determine when a line must break.

**Preview: what each distinct option value produces**

**value: 1 — place at most one property assignment on each line**

```csharp
var settings = new ReadSettings
{
    IncludeEmpty = false,
    IncludeArchived = false,
    MaximumRows = maximumRows
};
```

**value: 2 — place at most two property assignments on each line**

```csharp
var settings = new ReadSettings
{
    IncludeEmpty = false, IncludeArchived = false,
    MaximumRows = maximumRows
};
```

**value: 3 — allow these three property assignments on one line**

```csharp
var settings = new ReadSettings
{
    IncludeEmpty = false, IncludeArchived = false, MaximumRows = maximumRows
};
```

### 73. Wrap object and collection initializer

- **EditorConfig key names:** `csharp_wrap_object_and_collection_initializer_style`, `resharper_csharp_wrap_object_and_collection_initializer_style`, `wrap_object_and_collection_initializer_style`, `resharper_wrap_object_and_collection_initializer_style`
- **What this controls:** Controls where ReSharper breaks object and collection initializer elements when they exceed the selected wrapping conditions.
- **Documented choices:** Simple wrap (EditorConfig value: `wrap_if_long`); Chop if long or multiline (EditorConfig value: `chop_if_long`); Chop always (EditorConfig value: `chop_always`)
- **Current template value:** `resharper_csharp_wrap_object_and_collection_initializer_style = wrap_if_long` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_wrap_object_and_collection_initializer_style = wrap_if_long`.

**Reason:** Simple wrapping keeps short **wrap object and collection initializer** constructs together and adds only the breaks needed when they exceed the chosen width; it avoids forcing every construct into a tall list.

**Preview: what each distinct option value produces**

**Simple wrap — keep a short initializer together and wrap only when width requires it**

```csharp
var options = new ReadOptions { IncludeEmpty = false, IncludeArchived = false };

var historicalOptions = new ReadOptions { IncludeEmpty = false, IncludeArchived = false, RequireStableSnapshot = true, UseCache = false, MaximumRows = maximumRows };
```

**Chop if long or multiline — keep the short initializer together, but put every property on its own line when the initializer is long**

```csharp
var options = new ReadOptions { IncludeEmpty = false, IncludeArchived = false };

var historicalOptions = new ReadOptions
{
    IncludeEmpty = false,
    IncludeArchived = false,
    RequireStableSnapshot = true,
    UseCache = false,
    MaximumRows = maximumRows
};
```

**Chop always — put every property on its own line, including in the short initializer**

```csharp
var options = new ReadOptions
{
    IncludeEmpty = false,
    IncludeArchived = false
};

var historicalOptions = new ReadOptions
{
    IncludeEmpty = false,
    IncludeArchived = false,
    RequireStableSnapshot = true,
    UseCache = false,
    MaximumRows = maximumRows
};
```

### 74. Max array initializer and collection expression elements on a single line

- **EditorConfig key names:** `csharp_max_array_initializer_elements_on_line`, `resharper_csharp_max_array_initializer_elements_on_line`, `max_array_initializer_elements_on_line`, `resharper_max_array_initializer_elements_on_line`
- **What this controls:** Sets the maximum number of array-initializer or collection-expression elements ReSharper tries to keep on one line.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_max_array_initializer_elements_on_line = 10000`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** The high threshold prevents a count-based rule from forcing short code to wrap; the 150-column margin and the related wrap style still determine when a line must break.

**Preview: what each distinct option value produces**

**value: 1 — place at most one element on each line**

```csharp
int[] customerIds =
[
    100,
    220,
    295
];
```

**value: 2 — place at most two elements on each line**

```csharp
int[] customerIds =
[
    100, 220,
    295
];
```

**value: 3 — allow these three elements on one line**

```csharp
int[] customerIds =
[
    100, 220, 295
];
```

### 75. Wrap array initializer

- **EditorConfig key names:** `csharp_wrap_array_initializer_style`, `resharper_csharp_wrap_array_initializer_style`, `wrap_array_initializer_style`, `resharper_wrap_array_initializer_style`
- **What this controls:** Controls where ReSharper breaks array-initializer elements when they exceed the selected wrapping conditions.
- **Documented choices:** Simple wrap (EditorConfig value: `wrap_if_long`); Chop if long or multiline (EditorConfig value: `chop_if_long`); Chop always (EditorConfig value: `chop_always`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `WRAP_ARRAY_INITIALIZER_STYLE = CHOP_IF_LONG`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Chop-if-long keeps short **wrap array initializer** constructs compact and gives each item its own line when the construct is long or already multiline.

**Preview: what each distinct option value produces**

**Simple wrap — keep a short initializer compact and wrap only when needed**

```csharp
int[] firstCustomerIds = new[] { 100, 200 };

int[] representativeCustomerIds = new[] { 100, 220, 295, 355, 415, 475, 535, 595, 655, 715 };
```

**Chop if long or multiline — keep the short initializer compact, but place each element on its own line when the list is long**

```csharp
int[] firstCustomerIds = new[] { 100, 200 };

int[] representativeCustomerIds = new[]
{
    100,
    220,
    295,
    355,
    415,
    475,
    535,
    595,
    655,
    715
};
```

**Chop always — place even the short initializer elements on separate lines**

```csharp
int[] firstCustomerIds = new[]
{
    100,
    200
};

int[] representativeCustomerIds = new[]
{
    100,
    220,
    295,
    355,
    415,
    475,
    535,
    595,
    655,
    715
};
```

### 76. Wrap invocation arguments

- **EditorConfig key names:** `csharp_wrap_arguments_style`, `resharper_csharp_wrap_arguments_style`, `wrap_arguments_style`, `resharper_wrap_arguments_style`
- **What this controls:** Controls where ReSharper breaks method and constructor invocation arguments when they exceed the selected wrapping conditions.
- **Documented choices:** Simple wrap (EditorConfig value: `wrap_if_long`); Chop if long or multiline (EditorConfig value: `chop_if_long`); Chop always (EditorConfig value: `chop_always`)
- **Current template value:** `resharper_csharp_wrap_arguments_style = wrap_if_long` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_wrap_arguments_style = wrap_if_long`.

**Reason:** Simple wrapping keeps short **wrap invocation arguments** constructs together and adds only the breaks needed when they exceed the chosen width; it avoids forcing every construct into a tall list.

**Preview: what each distinct option value produces**

**Simple wrap**

```csharp
{
    CallMethod(arg1, arg2);
    CallMethod(arg1, arg2,
        arg3, arg4, arg5);
}
```

**Chop if long or multiline**

```csharp
{
    CallMethod(arg1, arg2);
    CallMethod(arg1,
        arg2,
        arg3,
        arg4,
        arg5);
}
```

**Chop always**

```csharp
{
    CallMethod(arg1,
        arg2);
    CallMethod(arg1,
        arg2,
        arg3,
        arg4,
        arg5);
}
```

### 77. Max invocation arguments on a single line

- **EditorConfig key names:** `csharp_max_invocation_arguments_on_line`, `resharper_csharp_max_invocation_arguments_on_line`, `max_invocation_arguments_on_line`, `resharper_max_invocation_arguments_on_line`
- **What this controls:** Sets the maximum number of call arguments ReSharper tries to keep on one invocation line.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_max_invocation_arguments_on_line = 10000`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** The high threshold prevents a count-based rule from forcing short code to wrap; the 150-column margin and the related wrap style still determine when a line must break.

**Preview: what each distinct option value produces**

**value: 1 — place no more than one argument on each line**

```csharp
ReadHistory(
    customerId,
    historicalStart,
    historicalEnd,
    cancellationToken);
```

**value: 2 — place no more than two arguments on each line**

```csharp
ReadHistory(customerId, historicalStart,
    historicalEnd, cancellationToken);
```

**value: 3 — allow these three arguments on one line**

```csharp
ReadHistory(customerId, historicalStart, historicalEnd,
    cancellationToken);
```

### 78. Keep existing arrangement of parenthesis in invocation

- **EditorConfig key names:** `csharp_keep_existing_invocation_parens_arrangement`, `resharper_csharp_keep_existing_invocation_parens_arrangement`, `csharp_keep_existing_arrangement`, `resharper_csharp_keep_existing_arrangement`, `keep_existing_invocation_parens_arrangement`, `resharper_keep_existing_invocation_parens_arrangement`, `keep_existing_arrangement`, `resharper_keep_existing_arrangement`
- **What this controls:** Controls whether cleanup preserves the current opening/closing-parenthesis line layout in an invocation.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_keep_existing_invocation_parens_arrangement = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_keep_existing_invocation_parens_arrangement = false`.

**Reason:** Not preserving the existing arrangement lets the selected wrapping rule normalize code consistently, but can move intentionally grouped items.

**Preview: what each distinct option value produces**

**true**

Before formatting:

```csharp
CallMethod
(
arg1, arg2,
arg3, arg4, arg5
);
```

After formatting:

```csharp
CallMethod
(
    arg1, arg2,
    arg3, arg4, arg5
);
```

**false**

Before formatting:

```csharp
CallMethod
(
arg1, arg2,
arg3, arg4, arg5
);
```

After formatting:

```csharp
CallMethod(arg1, arg2,
    arg3, arg4, arg5);
```

### 79. Prefer to wrap before '(' in invocation

- **EditorConfig key names:** `csharp_wrap_before_invocation_lpar`, `resharper_csharp_wrap_before_invocation_lpar`, `wrap_before_invocation_lpar`, `resharper_wrap_before_invocation_lpar`
- **What this controls:** When a declaration or expression wraps, controls whether the line break is placed before the opening parenthesis in a call.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_before_invocation_lpar = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping `(` beside the method call name makes the parameter list visibly belong to that declaration or call; moving it to a new line separates the delimiter from its owner.

**Preview: what each distinct option value produces**

**true**

```csharp
CallMethod
(arg1, arg2,
    arg3, arg4, arg5);
```

**false**

```csharp
CallMethod(arg1, arg2,
    arg3, arg4, arg5);
```

### 80. Prefer to wrap after '(' in invocation

- **EditorConfig key names:** `csharp_wrap_after_invocation_lpar`, `resharper_csharp_wrap_after_invocation_lpar`, `wrap_after_invocation_lpar`, `resharper_wrap_after_invocation_lpar`
- **What this controls:** When a declaration or expression wraps, controls whether the line break is placed after the opening parenthesis in a call.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_wrap_after_invocation_lpar = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_wrap_after_invocation_lpar = false`.

**Reason:** Keeping the first argument beside the call's opening parenthesis avoids a break immediately after `(`; choose the alternative only if you want the argument list to start on its own line.

**Preview: what each distinct option value produces**

**true**

```csharp
CallMethod(
    arg1, arg2,
    arg3, arg4, arg5);
```

**false**

```csharp
CallMethod(arg1, arg2,
    arg3, arg4, arg5);
```

### 81. Prefer to wrap before ')' in invocation

- **EditorConfig key names:** `csharp_wrap_before_invocation_rpar`, `resharper_csharp_wrap_before_invocation_rpar`, `wrap_before_invocation_rpar`, `resharper_wrap_before_invocation_rpar`
- **What this controls:** When a declaration or expression wraps, controls whether the line break is placed before the closing parenthesis in a call.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_before_invocation_rpar = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping `)` beside the final parameter or argument avoids a delimiter-only line; a separate closing line can make a very long list boundary more visible.

**Preview: what each distinct option value produces**

**true**

```csharp
CallMethod(arg1, arg2,
    arg3, arg4, arg5
);
```

**false**

```csharp
CallMethod(arg1, arg2,
    arg3, arg4, arg5);
```

### 82. Prefer to wrap after '.'

- **EditorConfig key names:** `csharp_wrap_after_dot_in_method_calls`, `resharper_csharp_wrap_after_dot_in_method_calls`, `wrap_after_dot_in_method_calls`, `resharper_wrap_after_dot_in_method_calls`
- **What this controls:** Controls where ReSharper places line breaks in prefer to wrap after '.'.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_wrap_after_dot_in_method_calls = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_wrap_after_dot_in_method_calls = false`.

**Reason:** Keeping a chained member name on the same line as its dot makes each continuation read as one member access. Moving the name to a new line separates punctuation from the member it introduces.

**Preview: what each distinct option value produces**

**true**

```csharp
obj.Method().
    Method().
    Method().
    Method().
    Method().
    Method().
    Method().
    Method().
    Method().
    Method();
```

**false**

```csharp
obj.Method()
    .Method()
    .Method()
    .Method()
    .Method()
    .Method()
    .Method()
    .Method()
    .Method()
    .Method();
```

### 83. Wrap chained method calls

- **EditorConfig key names:** `csharp_wrap_chained_method_calls`, `resharper_csharp_wrap_chained_method_calls`, `wrap_chained_method_calls`, `resharper_wrap_chained_method_calls`
- **What this controls:** Controls where ReSharper breaks fluent method-call chains when they exceed the selected wrapping conditions.
- **Documented choices:** Simple wrap (EditorConfig value: `wrap_if_long`); Chop if long or multiline (EditorConfig value: `chop_if_long`); Chop always (EditorConfig value: `chop_always`)
- **Current template value:** `resharper_csharp_wrap_chained_method_calls = wrap_if_long` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_wrap_chained_method_calls = wrap_if_long`.

**Reason:** Simple wrapping keeps short **wrap chained method calls** constructs together and adds only the breaks needed when they exceed the chosen width; it avoids forcing every construct into a tall list.

**Preview: what each distinct option value produces**

**Simple wrap**

```csharp
obj.Method().Method() +
    obj.Method().Method()
        .Method().Method()
        .Method().Method()
        .Method().Method()
        .Method().Method();
```

**Chop if long or multiline**

```csharp
obj.Method().Method() +
    obj.Method()
        .Method()
        .Method()
        .Method()
        .Method()
        .Method()
        .Method()
        .Method()
        .Method()
        .Method();
```

**Chop always**

```csharp
obj.Method()
        .Method() +
    obj.Method()
        .Method()
        .Method()
        .Method()
        .Method()
        .Method()
        .Method()
        .Method()
        .Method()
        .Method();
```

### 84. Prefer to wrap before first method call

- **EditorConfig key names:** `csharp_wrap_before_first_method_call`, `resharper_csharp_wrap_before_first_method_call`, `wrap_before_first_method_call`, `resharper_wrap_before_first_method_call`
- **What this controls:** Controls where ReSharper places line breaks in prefer to wrap before first method call.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_before_first_method_call = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Breaking before the first method call shows where a fluent call chain begins; keeping it on the expression line is more compact when the chain is short.

**Preview: what each distinct option value produces**

**true**

```csharp
obj
    .Method()
    .Method()
    .Method()
    .Method()
    .Method()
    .Method()
    .Method()
    .Method()
    .Method()
    .Method();
```

**false**

```csharp
obj.Method()
    .Method()
    .Method()
    .Method()
    .Method()
    .Method()
    .Method()
    .Method()
    .Method()
    .Method();
```

### 85. Prefer to wrap after properties and fields in chained method calls

- **EditorConfig key names:** `csharp_wrap_after_property_in_chained_method_calls`, `resharper_csharp_wrap_after_property_in_chained_method_calls`, `wrap_after_property_in_chained_method_calls`, `resharper_wrap_after_property_in_chained_method_calls`
- **What this controls:** Controls where ReSharper places line breaks in prefer to wrap after properties and fields in chained method calls.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_after_property_in_chained_method_calls = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping a property or field access with its following method call preserves each fluent-chain step as a unit when the chain wraps.

**Preview: what each distinct option value produces**

**true**

```csharp
obj.Property
    .Method()
    .Property
    .Method()
    .Property
    .Method()
    .Property
    .Method()
    .Property
    .Method();
```

**false**

```csharp
obj.Property.Method()
    .Property.Method()
    .Property.Method()
    .Property.Method()
    .Property.Method();
```

### 86. Prefer to wrap before operator in binary expression

- **EditorConfig key names:** `csharp_wrap_before_binary_opsign`, `resharper_csharp_wrap_before_binary_opsign`, `wrap_before_binary_opsign`, `resharper_wrap_before_binary_opsign`
- **What this controls:** Controls where ReSharper places line breaks in prefer to wrap before operator in binary expression.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_wrap_before_binary_opsign = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_wrap_before_binary_opsign = true`.

**Reason:** Starting a continuation with the operator makes the relationship visible at the left edge of the new line.

**Preview: what each distinct option value produces**

**true**

```csharp
myField1 = expression1
           + expression2
           + expression3
           + expression4
           + expression5
           + expression6
           + expression7;
```

**false**

```csharp
myField1 = expression1 +
           expression2 +
           expression3 +
           expression4 +
           expression5 +
           expression6 +
           expression7;
```

### 87. Wrap chained binary expressions

- **EditorConfig key names:** `csharp_wrap_chained_binary_expressions`, `resharper_csharp_wrap_chained_binary_expressions`, `wrap_chained_binary_expressions`, `resharper_wrap_chained_binary_expressions`
- **What this controls:** Controls where ReSharper breaks operands joined by repeated binary operators when they exceed the selected wrapping conditions.
- **Documented choices:** Simple wrap (EditorConfig value: `wrap_if_long`); Chop if long or multiline (EditorConfig value: `chop_if_long`)
- **Current template value:** `resharper_csharp_wrap_chained_binary_expressions = wrap_if_long` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_wrap_chained_binary_expressions = wrap_if_long`.

**Reason:** Simple wrapping keeps short **wrap chained binary expressions** constructs together and adds only the breaks needed when they exceed the chosen width; it avoids forcing every construct into a tall list.

**Preview: what each distinct option value produces**

**Simple wrap**

```csharp
b = a != b && c != d && e &&
    f.IsSumOf(g, h) &&
    i.Value == j && k == l &&
    m == n && o == p;
```

**Chop if long or multiline**

```csharp
b = a != b &&
    c != d &&
    e &&
    f.IsSumOf(g, h) &&
    i.Value == j &&
    k == l &&
    m == n &&
    o == p;
```

### 88. Prefer to wrap before operator in binary pattern

- **EditorConfig key names:** `csharp_wrap_before_binary_pattern_op`, `resharper_csharp_wrap_before_binary_pattern_op`, `wrap_before_binary_pattern_op`, `resharper_wrap_before_binary_pattern_op`
- **What this controls:** Controls where ReSharper places line breaks in prefer to wrap before operator in binary pattern.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_before_binary_pattern_op = wrap_if_long`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Simple wrapping keeps short **prefer to wrap before operator in binary pattern** constructs together and adds only the breaks needed when they exceed the chosen width; it avoids forcing every construct into a tall list.

**Preview: what each distinct option value produces**

**true**

```csharp
b = foo is VeryLongName1
    or VeryLongName2
    or VeryLongName3
    or VeryLongName4
    or VeryLongName5;
```

**false**

```csharp
b = foo is VeryLongName1 or
    VeryLongName2 or
    VeryLongName3 or
    VeryLongName4 or
    VeryLongName5;
```

### 89. Wrap complex binary patterns

- **EditorConfig key names:** `csharp_wrap_chained_binary_patterns`, `resharper_csharp_wrap_chained_binary_patterns`, `wrap_chained_binary_patterns`, `resharper_wrap_chained_binary_patterns`
- **What this controls:** Controls where ReSharper breaks binary-pattern alternatives and combinations when they exceed the selected wrapping conditions.
- **Documented choices:** Simple wrap (EditorConfig value: `wrap_if_long`); Chop if long or multiline (EditorConfig value: `chop_if_long`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_chained_binary_patterns = wrap_if_long`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Simple wrapping keeps short **wrap complex binary patterns** constructs together and adds only the breaks needed when they exceed the chosen width; it avoids forcing every construct into a tall list.

**Preview: what each distinct option value produces**

**Simple wrap**

```csharp
b = foo is C1 or C2 or C3 or C4
    or C5 or VeryLongName1
    or VeryLongName2
    or VeryLongName3;
```

**Chop if long or multiline**

```csharp
b = foo is C1
    or C2
    or C3
    or C4
    or C5
    or VeryLongName1
    or VeryLongName2
    or VeryLongName3;
```

### 90. Force chop compound condition in 'if' statement

- **EditorConfig key names:** `csharp_force_chop_compound_if_expression`, `resharper_csharp_force_chop_compound_if_expression`, `force_chop_compound_if_expression`, `resharper_force_chop_compound_if_expression`
- **What this controls:** Controls where ReSharper places line breaks in force chop compound condition in 'if' statement.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_force_chop_compound_if_expression = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Chopping a compound condition puts each boolean test on its own line, so reviewers can inspect each gate independently. Simple wrapping preserves compact conditions and breaks only as required by the width limit.

**Preview: what each distinct option value produces**

**true**

```csharp
if (var1 == null ||
    var2 == null)
    Foo();
```

**false**

```csharp
if (var1 == null || var2 == null)
    Foo();
```

### 91. Force chop compound condition in 'while' statement

- **EditorConfig key names:** `csharp_force_chop_compound_while_expression`, `resharper_csharp_force_chop_compound_while_expression`, `force_chop_compound_while_expression`, `resharper_force_chop_compound_while_expression`
- **What this controls:** Controls where ReSharper places line breaks in force chop compound condition in 'while' statement.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_force_chop_compound_while_expression = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Chopping a compound condition puts each boolean test on its own line, so reviewers can inspect each gate independently. Simple wrapping preserves compact conditions and breaks only as required by the width limit.

**Preview: what each distinct option value produces**

**true**

```csharp
while (var1 == null ||
       var2 == null)
    Foo();
```

**false**

```csharp
while (var1 == null || var2 == null)
    Foo();
```

### 92. Force chop compound condition in 'do' statement

- **EditorConfig key names:** `csharp_force_chop_compound_do_expression`, `resharper_csharp_force_chop_compound_do_expression`, `force_chop_compound_do_expression`, `resharper_force_chop_compound_do_expression`
- **What this controls:** Controls where ReSharper places line breaks in force chop compound condition in 'do' statement.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_force_chop_compound_do_expression = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Chopping a compound condition puts each boolean test on its own line, so reviewers can inspect each gate independently. Simple wrapping preserves compact conditions and breaks only as required by the width limit.

**Preview: what each distinct option value produces**

**true**

```csharp
do
{
    Foo();
} while (var1 == null ||
         var2 == null);
```

**false**

```csharp
do
{
    Foo();
} while (var1 == null || var2 == null);
```

### 93. Prefer to wrap before '?' and ':' in ternary expressions

- **EditorConfig key names:** `csharp_wrap_before_ternary_opsigns`, `resharper_csharp_wrap_before_ternary_opsigns`, `wrap_before_ternary_opsigns`, `resharper_wrap_before_ternary_opsigns`
- **What this controls:** Controls where ReSharper places line breaks in prefer to wrap before '?' and ':' in ternary expressions.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_before_ternary_opsigns = wrap_if_long`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Simple wrapping keeps short **prefer to wrap before '?' and ':' in ternary expressions** constructs together and adds only the breaks needed when they exceed the chosen width; it avoids forcing every construct into a tall list.

**Preview: what each distinct option value produces**

**true**

```csharp
return hereGoesSomeBoolExpression
    ? returnThisIfTrue
    : returnThatIfFalse;
```

**false**

```csharp
return hereGoesSomeBoolExpression ?
    returnThisIfTrue :
    returnThatIfFalse;
```

### 94. Wrap ternary expression

- **EditorConfig key names:** `csharp_wrap_ternary_expr_style`, `resharper_csharp_wrap_ternary_expr_style`, `wrap_ternary_expr_style`, `resharper_wrap_ternary_expr_style`
- **What this controls:** Controls where ReSharper breaks conditional (`?:`) expressions when they exceed the selected wrapping conditions.
- **Documented choices:** Simple wrap (EditorConfig value: `wrap_if_long`); Chop if long or multiline (EditorConfig value: `chop_if_long`); Chop always (EditorConfig value: `chop_always`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_ternary_expr_style = wrap_if_long`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Simple wrapping keeps short **wrap ternary expression** constructs together and adds only the breaks needed when they exceed the chosen width; it avoids forcing every construct into a tall list.

**Preview: what each distinct option value produces**

**Simple wrap — keep a short conditional expression on one line and break a long expression only as needed**

```csharp
var selectedWindow = hasHistory ? historicalWindow : currentWindow;

var selectedHistoricalWindow = hasHistoryForRequestedCustomer ? GetHistoricalWindow(customerId, historicalStart, historicalEnd) : GetFallbackWindow(customerId, fallbackStart, fallbackEnd);
```

**Chop if long or multiline — keep the short expression together, but give the condition and both alternatives their own lines when long**

```csharp
var selectedWindow = hasHistory ? historicalWindow : currentWindow;

var selectedHistoricalWindow = hasHistoryForRequestedCustomer
    ? GetHistoricalWindow(customerId, historicalStart, historicalEnd)
    : GetFallbackWindow(customerId, fallbackStart, fallbackEnd);
```

**Chop always — break the condition and alternatives even when the expression is short**

```csharp
var selectedWindow = hasHistory
    ? historicalWindow
    : currentWindow;

var selectedHistoricalWindow = hasHistoryForRequestedCustomer
    ? GetHistoricalWindow(customerId, historicalStart, historicalEnd)
    : GetFallbackWindow(customerId, fallbackStart, fallbackEnd);
```

### 95. Nested ternary expression style

- **EditorConfig key names:** `csharp_nested_ternary_style`, `resharper_csharp_nested_ternary_style`, `nested_ternary_style`, `resharper_nested_ternary_style`
- **What this controls:** Controls where ReSharper places line breaks in nested ternary expression style.
- **Documented choices:** Simple wrap/Do not change (EditorConfig value: `simple_wrap`); Chop in existing style (EditorConfig value: `autodetect`); Chop in compact style (EditorConfig value: `compact`); Chop in expanded style (EditorConfig value: `expanded`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_nested_ternary_style = autodetect`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Expanding nested conditional expressions into aligned branches makes the true/false path at each level visible; compact nesting uses fewer lines but is harder to follow.

**Preview: what each distinct option value produces**

**Simple wrap/Do not change**

Before formatting:

```csharp
{
a = i ? "am" : you ? "are" : "is";

b = error ? red :
 warning ? yellow :
 green;

c = tiger
 ? dangerous 
: cat
 ? cute 
: boring;

d = roses ? red 
: violets ? blue 
: so_are_you;
}
```

After formatting:

```csharp
{
    a = i ? "am" : you ? "are"
        : "is";

    b = error ? red :
        warning ? yellow :
        green;

    c = tiger
        ? dangerous
        : cat
            ? cute
            : boring;

    d = roses ? red
        : violets ? blue
        : so_are_you;
}
```

**Chop in existing style**

Before formatting:

```csharp
{
a = i ? "am" : you ? "are" : "is";

b = error ? red :
 warning ? yellow :
 green;

c = tiger
 ? dangerous 
: cat
 ? cute 
: boring;

d = roses ? red 
: violets ? blue 
: so_are_you;
}
```

After formatting:

```csharp
{
    a = i ? "am" :
        you ? "are" : "is";

    b = error ? red :
        warning ? yellow :
        green;

    c = tiger
        ? dangerous
        : cat
            ? cute
            : boring;

    d = roses ? red
        : violets ? blue
        : so_are_you;
}
```

**Chop in compact style**

Before formatting:

```csharp
{
a = i ? "am" : you ? "are" : "is";

b = error ? red :
 warning ? yellow :
 green;

c = tiger
 ? dangerous 
: cat
 ? cute 
: boring;

d = roses ? red 
: violets ? blue 
: so_are_you;
}
```

After formatting:

```csharp
{
    a = i ? "am" :
        you ? "are" : "is";

    b = error ? red :
        warning ? yellow :
        green;

    c = tiger ? dangerous :
        cat ? cute : boring;

    d = roses ? red :
        violets ? blue :
        so_are_you;
}
```

**Chop in expanded style**

Before formatting:

```csharp
{
a = i ? "am" : you ? "are" : "is";

b = error ? red :
 warning ? yellow :
 green;

c = tiger
 ? dangerous 
: cat
 ? cute 
: boring;

d = roses ? red 
: violets ? blue 
: so_are_you;
}
```

After formatting:

```csharp
{
    a = i
        ? "am"
        : you
            ? "are"
            : "is";

    b = error
        ? red
        : warning
            ? yellow
            : green;

    c = tiger
        ? dangerous
        : cat
            ? cute
            : boring;

    d = roses
        ? red
        : violets
            ? blue
            : so_are_you;
}
```

### 96. Wrap LINQ expressions

- **EditorConfig key names:** `csharp_wrap_linq_expressions`, `resharper_csharp_wrap_linq_expressions`, `wrap_linq_expressions`, `resharper_wrap_linq_expressions`
- **What this controls:** Controls where ReSharper breaks LINQ query clauses when they exceed the selected wrapping conditions.
- **Documented choices:** Simple wrap (EditorConfig value: `wrap_if_long`); Chop if long or multiline (EditorConfig value: `chop_if_long`); Chop always (EditorConfig value: `chop_always`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_linq_expressions = wrap_if_long`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Simple wrapping keeps short **wrap linq expressions** constructs together and adds only the breaks needed when they exceed the chosen width; it avoids forcing every construct into a tall list.

**Preview: what each distinct option value produces**

**Simple wrap — keep a short query compact and break a long query only as needed**

```csharp
var recentOrders = positions.Where(position => position.Timestamp >= cutoff).Select(position => position.CustomerId);

var historicalOrders = positions.Where(position => position.CustomerId == customerId && position.Timestamp >= historicalStart && position.Timestamp < historicalEnd).OrderBy(position => position.Timestamp).Select(position => new OrderRow(position.CustomerId, position.Timestamp, position.X, position.Y));
```

**Chop if long or multiline — keep the short query compact, but place each query clause on its own line when long**

```csharp
var recentOrders = positions.Where(position => position.Timestamp >= cutoff).Select(position => position.CustomerId);

var historicalOrders = positions
    .Where(position => position.CustomerId == customerId && position.Timestamp >= historicalStart && position.Timestamp < historicalEnd)
    .OrderBy(position => position.Timestamp)
    .Select(position => new OrderRow(position.CustomerId, position.Timestamp, position.X, position.Y));
```

**Chop always — put each query clause on its own line, including the short query**

```csharp
var recentOrders = positions
    .Where(position => position.Timestamp >= cutoff)
    .Select(position => position.CustomerId);

var historicalOrders = positions
    .Where(position => position.CustomerId == customerId && position.Timestamp >= historicalStart && position.Timestamp < historicalEnd)
    .OrderBy(position => position.Timestamp)
    .Select(position => new OrderRow(position.CustomerId, position.Timestamp, position.X, position.Y));
```

### 97. Prefer to wrap before multiline LINQ expressions

- **EditorConfig key names:** `csharp_wrap_before_linq_expression`, `resharper_csharp_wrap_before_linq_expression`, `wrap_before_linq_expression`, `resharper_wrap_before_linq_expression`
- **What this controls:** Controls where ReSharper places line breaks in prefer to wrap before multiline linq expressions.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_before_linq_expression = wrap_if_long`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Simple wrapping keeps short **prefer to wrap before multiline linq expressions** constructs together and adds only the breaks needed when they exceed the chosen width; it avoids forcing every construct into a tall list.

**Preview: what each distinct option value produces**

**true**

```csharp
var result =
    from x in list
    where cond(x)
    select x;
```

**false**

```csharp
var result = from x in list
    where cond(x)
    select x;
```

### 98. Place 'into' on a new line in LINQ expressions

- **EditorConfig key names:** `csharp_place_linq_into_on_new_line`, `resharper_csharp_place_linq_into_on_new_line`, `place_linq_into_on_new_line`, `resharper_place_linq_into_on_new_line`
- **What this controls:** Controls whether a LINQ query's `into` continuation begins a new line after its preceding clause.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_place_linq_into_on_new_line = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** A new line before LINQ `into` visibly marks the transition to the continuation query; keeping it with the previous clause saves one line but can hide that transition.

**Preview: what each distinct option value produces**

**true**

```csharp
var q1 = from i in l
    select i
    into j
    where j != 0
    select j;
```

**false**

```csharp
var q1 = from i in l
    select i into j
    where j != 0
    select j;
```

### 99. Wrap interpolated strings

- **EditorConfig key names:** `csharp_wrap_verbatim_interpolated_strings`, `resharper_csharp_wrap_verbatim_interpolated_strings`, `wrap_verbatim_interpolated_strings`, `resharper_wrap_verbatim_interpolated_strings`
- **What this controls:** Controls where ReSharper breaks interpolated-string text and expressions when they exceed the selected wrapping conditions.
- **Documented choices:** Simple wrap (EditorConfig value: `wrap_if_long`); Chop if long or multiline (EditorConfig value: `chop_if_long`); Do not wrap even if long (EditorConfig value: `no_wrap`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_wrap_verbatim_interpolated_strings = wrap_if_long`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Simple wrapping keeps short **wrap interpolated strings** constructs together and adds only the breaks needed when they exceed the chosen width; it avoids forcing every construct into a tall list.

**Preview: what each distinct option value produces**

**Simple wrap**

```csharp
var s1 = $"id={id} src={src
} dest={dest}";
var s2 = $@"id={id} src={src
} dest={dest}";
var s3 = $"""
          id={id} src={src
          } dest={dest}
          """;
```

**Chop if long or multiline**

```csharp
var s1 = $"id={
    id
} src={
    src
} dest={
    dest
}";
var s2 = $@"id={
    id
} src={
    src
} dest={
    dest
}";
var s3 = $"""
          id={
              id
          } src={
              src
          } dest={
              dest
          }
          """;
```

**Do not wrap even if long**

```csharp
var s1 =
    $"id={id} src={src} dest={dest}";
var s2 =
    $@"id={id} src={src} dest={dest}";
var s3 = $"""
          id={id} src={src} dest={dest}
          """;
```
