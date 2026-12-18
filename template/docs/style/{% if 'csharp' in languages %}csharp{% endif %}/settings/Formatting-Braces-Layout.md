# ReSharper C# settings: Braces Layout

**Documented settings:** 12\
**Official reference:** [Braces Layout](https://www.jetbrains.com/help/resharper/EditorConfig_CSHARP_BracesPageSchema.html)

Each entry gives the setting's EditorConfig key names, what it controls, its documented choices, the value the template pins (or that it isn't pinned), a recommendation with its reason, and a preview of each choice. Synonymous EditorConfig spellings are grouped under one choice, and numeric settings use representative values. The previews explain the setting; they weren't each produced by running ReSharper's cleanup.

### 1. Type and namespace declaration

- **EditorConfig key names:** `csharp_type_declaration_braces`, `resharper_csharp_type_declaration_braces`, `csharp_brace_style`, `resharper_csharp_brace_style`, `type_declaration_braces`, `resharper_type_declaration_braces`, `brace_style`, `resharper_brace_style`
- **What this controls:** Selects whether the opening brace for a type or namespace appears on the declaration line or on the next line.
- **Documented choices:** At the end of line (K&R style) (EditorConfig value: `end_of_line`); At the end of line (no space) (EditorConfig value: `end_of_line_no_space`); At next line (BSD style) (EditorConfig value: `next_line`); At next line indented (Whitesmiths style) (EditorConfig value: `next_line_shifted`); At next line indented 2 (GNU style) (EditorConfig value: `next_line_shifted_2`); Compact (Pico style) (EditorConfig value: `pico`)
- **Current template value:** `resharper_csharp_brace_style = next_line` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_brace_style = next_line`.

**Reason:** Putting the opening brace for type and namespace declaration on its own line keeps the block boundary easy to find and matches the Allman layout used by C# files.

**Preview: what each distinct option value produces**

**At the end of line (K&R style)**

```csharp
namespace N {
    interface I {
        void foo();
    }

    class C {
    }
}
```

**At the end of line (no space)**

```csharp
namespace N{
    interface I{
        void foo();
    }

    class C{
    }
}
```

**At next line (BSD style)**

```csharp
namespace N
{
    interface I
    {
        void foo();
    }

    class C
    {
    }
}
```

**At next line indented (Whitesmiths style)**

```csharp
namespace N
    {
    interface I
        {
        void foo();
        }

    class C
        {
        }
    }
```

**At next line indented 2 (GNU style)**

```csharp
namespace N
    {
        interface I
            {
                void foo();
            }

        class C
            {
            }
    }
```

**Compact (Pico style)**

```csharp
namespace N
{ interface I
  { void foo(); }

  class C
  { } }
```

### 2. Indent inside namespace declaration

- **EditorConfig key names:** `csharp_indent_inside_namespace`, `resharper_csharp_indent_inside_namespace`, `indent_inside_namespace`, `resharper_indent_inside_namespace`
- **What this controls:** Controls whether declarations inside a namespace body are indented relative to the namespace declaration.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_indent_inside_namespace = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Indenting declarations inside a namespace body makes the scope boundary visible; without that extra level, the type declaration can be mistaken for a peer of the namespace line.

**Preview: what each distinct option value produces**

**true**

```csharp
namespace N
{
    interface I
    {
        void foo();
    }

    class C
    {
    }
}
```

**false**

```csharp
namespace N
{
interface I
{
    void foo();
}

class C
{
}
}
```

### 3. Method declaration

- **EditorConfig key names:** `csharp_invocable_declaration_braces`, `resharper_csharp_invocable_declaration_braces`, `csharp_brace_style`, `resharper_csharp_brace_style`, `invocable_declaration_braces`, `resharper_invocable_declaration_braces`, `brace_style`, `resharper_brace_style`
- **What this controls:** Selects whether a method body’s opening brace appears beside the signature or on the next line.
- **Documented choices:** At the end of line (K&R style) (EditorConfig value: `end_of_line`); At the end of line (no space) (EditorConfig value: `end_of_line_no_space`); At next line (BSD style) (EditorConfig value: `next_line`); At next line indented (Whitesmiths style) (EditorConfig value: `next_line_shifted`); At next line indented 2 (GNU style) (EditorConfig value: `next_line_shifted_2`); Compact (Pico style) (EditorConfig value: `pico`)
- **Current template value:** `resharper_csharp_brace_style = next_line` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_brace_style = next_line`.

**Reason:** Putting the opening brace for method declaration on its own line keeps the block boundary easy to find and matches the Allman layout used by C# files.

**Preview: what each distinct option value produces**

**At the end of line (K&R style)**

```csharp
class C
{
    void Method() {
        foo();
        foo1();
    }
}
```

**At the end of line (no space)**

```csharp
class C
{
    void Method(){
        foo();
        foo1();
    }
}
```

**At next line (BSD style)**

```csharp
class C
{
    void Method()
    {
        foo();
        foo1();
    }
}
```

**At next line indented (Whitesmiths style)**

```csharp
class C
{
    void Method()
        {
        foo();
        foo1();
        }
}
```

**At next line indented 2 (GNU style)**

```csharp
class C
{
    void Method()
        {
            foo();
            foo1();
        }
}
```

**Compact (Pico style)**

```csharp
class C
{
    void Method()
    { foo();
      foo1(); }
}
```

### 4. Lambda and delegate (anonymous method declaration)

- **EditorConfig key names:** `csharp_anonymous_method_declaration_braces`, `resharper_csharp_anonymous_method_declaration_braces`, `csharp_brace_style`, `resharper_csharp_brace_style`, `anonymous_method_declaration_braces`, `resharper_anonymous_method_declaration_braces`, `brace_style`, `resharper_brace_style`
- **What this controls:** Selects where the opening brace appears for a lambda block or `delegate` anonymous-method body.
- **Documented choices:** At the end of line (K&R style) (EditorConfig value: `end_of_line`); At the end of line (no space) (EditorConfig value: `end_of_line_no_space`); At next line (BSD style) (EditorConfig value: `next_line`); At next line indented (Whitesmiths style) (EditorConfig value: `next_line_shifted`); At next line indented 2 (GNU style) (EditorConfig value: `next_line_shifted_2`); Compact (Pico style) (EditorConfig value: `pico`)
- **Current template value:** `resharper_csharp_brace_style = next_line` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_brace_style = next_line`.

**Reason:** Putting the opening brace for lambda and delegate (anonymous method declaration) on its own line keeps the block boundary easy to find and matches the Allman layout used by C# files.

**Preview: what each distinct option value produces**

**At the end of line (K&R style)**

```csharp
D d = delegate() {
    int x = 0;
    return x;
}
```

**At the end of line (no space)**

```csharp
D d = delegate(){
    int x = 0;
    return x;
}
```

**At next line (BSD style)**

```csharp
D d = delegate()
{
    int x = 0;
    return x;
}
```

**At next line indented (Whitesmiths style)**

```csharp
D d = delegate()
    {
    int x = 0;
    return x;
    }
```

**At next line indented 2 (GNU style)**

```csharp
D d = delegate()
    {
        int x = 0;
        return x;
    }
```

**Compact (Pico style)**

```csharp
D d = delegate()
{ int x = 0;
  return x; }
```

### 5. Property declaration

- **EditorConfig key names:** `csharp_accessor_owner_declaration_braces`, `resharper_csharp_accessor_owner_declaration_braces`, `csharp_brace_style`, `resharper_csharp_brace_style`, `accessor_owner_declaration_braces`, `resharper_accessor_owner_declaration_braces`, `brace_style`, `resharper_brace_style`
- **What this controls:** Selects whether a property body’s opening brace appears beside the declaration or on the next line.
- **Documented choices:** At the end of line (K&R style) (EditorConfig value: `end_of_line`); At the end of line (no space) (EditorConfig value: `end_of_line_no_space`); At next line (BSD style) (EditorConfig value: `next_line`); At next line indented (Whitesmiths style) (EditorConfig value: `next_line_shifted`); At next line indented 2 (GNU style) (EditorConfig value: `next_line_shifted_2`); Compact (Pico style) (EditorConfig value: `pico`)
- **Current template value:** `resharper_csharp_brace_style = next_line` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_brace_style = next_line`.

**Reason:** Putting the opening brace for property declaration on its own line keeps the block boundary easy to find and matches the Allman layout used by C# files.

**Preview: what each distinct option value produces**

**At the end of line (K&R style)**

```csharp
class C
{
    int Property {
        get { return null; }
        set { }
    }
}
```

**At the end of line (no space)**

```csharp
class C
{
    int Property{
        get { return null; }
        set { }
    }
}
```

**At next line (BSD style)**

```csharp
class C
{
    int Property
    {
        get { return null; }
        set { }
    }
}
```

**At next line indented (Whitesmiths style)**

```csharp
class C
{
    int Property
        {
        get { return null; }
        set { }
        }
}
```

**At next line indented 2 (GNU style)**

```csharp
class C
{
    int Property
        {
            get { return null; }
            set { }
        }
}
```

**Compact (Pico style)**

```csharp
class C
{
    int Property
    { get { return null; }
      set { } }
}
```

### 6. Accessor declaration

- **EditorConfig key names:** `csharp_accessor_declaration_braces`, `resharper_csharp_accessor_declaration_braces`, `csharp_brace_style`, `resharper_csharp_brace_style`, `accessor_declaration_braces`, `resharper_accessor_declaration_braces`, `brace_style`, `resharper_brace_style`
- **What this controls:** Selects where the opening brace appears for a `get`, `set`, `init`, or event-accessor body.
- **Documented choices:** At the end of line (K&R style) (EditorConfig value: `end_of_line`); At the end of line (no space) (EditorConfig value: `end_of_line_no_space`); At next line (BSD style) (EditorConfig value: `next_line`); At next line indented (Whitesmiths style) (EditorConfig value: `next_line_shifted`); At next line indented 2 (GNU style) (EditorConfig value: `next_line_shifted_2`); Compact (Pico style) (EditorConfig value: `pico`)
- **Current template value:** `resharper_csharp_brace_style = next_line` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_brace_style = next_line`.

**Reason:** Putting the opening brace for accessor declaration on its own line keeps the block boundary easy to find and matches the Allman layout used by C# files.

**Preview: what each distinct option value produces**

**At the end of line (K&R style)**

```csharp
class C
{
    int Property
    {
        get { return null; }
        set {
            Notify(value);
            Set(value);
        }
    }
}
```

**At the end of line (no space)**

```csharp
class C
{
    int Property
    {
        get{ return null; }
        set{
            Notify(value);
            Set(value);
        }
    }
}
```

**At next line (BSD style)**

```csharp
class C
{
    int Property
    {
        get { return null; }
        set
        {
            Notify(value);
            Set(value);
        }
    }
}
```

**At next line indented (Whitesmiths style)**

```csharp
class C
{
    int Property
    {
        get { return null; }
        set
            {
            Notify(value);
            Set(value);
            }
    }
}
```

**At next line indented 2 (GNU style)**

```csharp
class C
{
    int Property
    {
        get { return null; }
        set
            {
                Notify(value);
                Set(value);
            }
    }
}
```

**Compact (Pico style)**

```csharp
class C
{
    int Property
    {
        get { return null; }
        set
        { Notify(value);
          Set(value); }
    }
}
```

### 7. Block under the 'case' label

- **EditorConfig key names:** `csharp_case_block_braces`, `resharper_csharp_case_block_braces`, `csharp_brace_style`, `resharper_csharp_brace_style`, `case_block_braces`, `resharper_case_block_braces`, `brace_style`, `resharper_brace_style`
- **What this controls:** Selects where a block's opening brace appears and how that block is indented beneath a `case` label.
- **Documented choices:** At the end of line (K&R style) (EditorConfig value: `end_of_line`); At the end of line (no space) (EditorConfig value: `end_of_line_no_space`); At next line (BSD style) (EditorConfig value: `next_line`); At next line indented (Whitesmiths style) (EditorConfig value: `next_line_shifted`); At next line indented 2 (GNU style) (EditorConfig value: `next_line_shifted_2`); Compact (Pico style) (EditorConfig value: `pico`)
- **Current template value:** `resharper_csharp_brace_style = next_line` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_brace_style = next_line`.

**Reason:** Putting the opening brace for block under the 'case' label on its own line keeps the block boundary easy to find and matches the Allman layout used by C# files.

**Preview: what each distinct option value produces**

**At the end of line (K&R style)**

```csharp
switch (expression)
{
    case 0: {
        foo();
        break;
    }
}
```

**At the end of line (no space)**

```csharp
switch (expression)
{
    case 0:{
        foo();
        break;
    }
}
```

**At next line (BSD style)**

```csharp
switch (expression)
{
    case 0:
    {
        foo();
        break;
    }
}
```

**At next line indented (Whitesmiths style)**

```csharp
switch (expression)
{
    case 0:
        {
        foo();
        break;
        }
}
```

**At next line indented 2 (GNU style)**

```csharp
switch (expression)
{
    case 0:
        {
            foo();
            break;
        }
}
```

**Compact (Pico style)**

```csharp
switch (expression)
{
    case 0:
    { foo();
      break; }
}
```

### 8. Expressions (initializers, switch expressions, patterns, collection expressions)

- **EditorConfig key names:** `csharp_initializer_braces`, `resharper_csharp_initializer_braces`, `csharp_brace_style`, `resharper_csharp_brace_style`, `initializer_braces`, `resharper_initializer_braces`, `brace_style`, `resharper_brace_style`
- **What this controls:** Controls brace placement and continuation layout for initializer expressions and other brace-delimited expression forms.
- **Documented choices:** At the end of line (K&R style) (EditorConfig value: `end_of_line`); At the end of line (no space) (EditorConfig value: `end_of_line_no_space`); At next line (BSD style) (EditorConfig value: `next_line`); At next line indented (Whitesmiths style) (EditorConfig value: `next_line_shifted`); At next line indented 2 (GNU style) (EditorConfig value: `next_line_shifted_2`); Compact (Pico style) (EditorConfig value: `pico`)
- **Current template value:** `resharper_csharp_brace_style = next_line` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_brace_style = next_line`.

**Reason:** Putting the opening brace for expressions (initializers, switch expressions, patterns, collection expressions) on its own line keeps the block boundary easy to find and matches the Allman layout used by C# files.

**Preview: what each distinct option value produces**

**At the end of line (K&R style)**

```csharp
int[] array = new int[] {
    1, 2, 3
}
```

**At the end of line (no space)**

```csharp
int[] array = new int[]{
    1, 2, 3
}
```

**At next line (BSD style)**

```csharp
int[] array = new int[]
{
    1, 2, 3
}
```

**At next line indented (Whitesmiths style)**

```csharp
int[] array = new int[]
    {
    1, 2, 3
    }
```

**At next line indented 2 (GNU style)**

```csharp
int[] array = new int[]
    {
        1, 2, 3
    }
```

**Compact (Pico style)**

```csharp
int[] array = new int[]
{ 1, 2, 3 }
```

### 9. Use continuous line indent inside expression braces

- **EditorConfig key names:** `csharp_use_continuous_indent_inside_initializer_braces`, `resharper_csharp_use_continuous_indent_inside_initializer_braces`, `use_continuous_indent_inside_initializer_braces`, `resharper_use_continuous_indent_inside_initializer_braces`
- **What this controls:** Controls whether multiline initializer contents receive a continuation indent beneath the opening expression.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_use_continuous_indent_inside_initializer_braces = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Continuing initializer contents beneath the expression shows that the entries belong to that expression instead of appearing at the same level as surrounding statements.

**Preview: what each distinct option value produces**

**true — continuation follows the initializer expression**

```csharp
var readings = new[]
                {
                    firstReading,
                    secondReading
                };
```

**false — initializer contents use the ordinary block indent**

```csharp
var readings = new[]
{
    firstReading,
    secondReading
};
```

### 10. Other

- **EditorConfig key names:** `csharp_other_braces`, `resharper_csharp_other_braces`, `csharp_brace_style`, `resharper_csharp_brace_style`, `other_braces`, `resharper_other_braces`, `brace_style`, `resharper_brace_style`
- **What this controls:** Selects whether opening braces for other block constructs appear on the declaration line or on the next line.
- **Documented choices:** At the end of line (K&R style) (EditorConfig value: `end_of_line`); At the end of line (no space) (EditorConfig value: `end_of_line_no_space`); At next line (BSD style) (EditorConfig value: `next_line`); At next line indented (Whitesmiths style) (EditorConfig value: `next_line_shifted`); At next line indented 2 (GNU style) (EditorConfig value: `next_line_shifted_2`); Compact (Pico style) (EditorConfig value: `pico`)
- **Current template value:** `resharper_csharp_brace_style = next_line` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_brace_style = next_line`.

**Reason:** Using the same brace placement for remaining block constructs avoids a second, undocumented layout just for less common statements.

**Preview: what each distinct option value produces**

**At the end of line (K&R style)**

```csharp
if (condition) {
    foo();
}
else {
    foo();
}
```

**At the end of line (no space)**

```csharp
if (condition){
    foo();
}
else{
    foo();
}
```

**At next line (BSD style)**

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

**At next line indented (Whitesmiths style)**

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

**At next line indented 2 (GNU style)**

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

**Compact (Pico style)**

```csharp
if (condition)
{ foo(); }
else
{ foo(); }
```

### 11. Allow comment after '{'

- **EditorConfig key names:** `csharp_allow_comment_after_lbrace`, `resharper_csharp_allow_comment_after_lbrace`, `allow_comment_after_lbrace`, `resharper_allow_comment_after_lbrace`
- **What this controls:** Controls whether a comment may follow an opening `{` on the same line or must start on a later line.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_allow_comment_after_lbrace = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** A trailing comment remains beside the source line it explains rather than moving across a brace boundary.

**Preview: what each distinct option value produces**

**true**

```csharp
if (condition)
{ // comment
    statement;
}
```

**false**

```csharp
if (condition)
{
    // comment
    statement;
}
```

### 12. Empty braces formatting

- **EditorConfig key names:** `csharp_empty_block_style`, `resharper_csharp_empty_block_style`, `empty_block_style`, `resharper_empty_block_style`
- **What this controls:** Controls whether an empty brace pair is written as `{}` on one line or split across two lines.
- **Documented choices:** On different lines (EditorConfig value: `multiline`); Place braces together (EditorConfig value: `together`); Together on the same line (EditorConfig value: `together_same_line`)
- **Current template value:** `resharper_csharp_empty_block_style = multiline` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_empty_block_style = multiline`.

**Reason:** A consistent empty-block shape makes it easy to distinguish an intentionally empty body from a body that contains statements; the preview shows whether the braces stay together or occupy separate lines.

**Preview: what each distinct option value produces**

**On different lines**

```csharp
class C
{
    void EmptyMethod()
    {
    }
}
```

**Place braces together**

```csharp
class C
{
    void EmptyMethod()
    { }
}
```

**Together on the same line**

```csharp
class C
{
    void EmptyMethod() { }
}
```
