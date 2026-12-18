# ReSharper C# settings: Blank Lines

**Documented settings:** 38\
**Official reference:** [Blank Lines](https://www.jetbrains.com/help/resharper/EditorConfig_CSHARP_BlankLinesPageScheme.html)

Each entry gives the setting's EditorConfig key names, what it controls, its documented choices, the value the template pins (or that it isn't pinned), a recommendation with its reason, and a preview of each choice. Synonymous EditorConfig spellings are grouped under one choice, and numeric settings use representative values. The previews explain the setting; they weren't each produced by running ReSharper's cleanup.

### 1. Around region

- **EditorConfig key names:** `csharp_blank_lines_around_region`, `resharper_csharp_blank_lines_around_region`, `blank_lines_around_region`, `resharper_blank_lines_around_region`
- **What this controls:** Sets how many blank lines appear before and after a `#region` block.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_blank_lines_around_region = 1`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** One blank line around region creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
abstract class C
{
    protected abstract void Method1();
    #region Region Description

    protected abstract void Method2();

    #endregion
    protected abstract void Method3();
}
```

**value: 1**

```csharp
abstract class C
{
    protected abstract void Method1();

    #region Region Description

    protected abstract void Method2();

    #endregion

    protected abstract void Method3();
}
```

**value: 2**

```csharp
abstract class C
{
    protected abstract void Method1();


    #region Region Description

    protected abstract void Method2();

    #endregion


    protected abstract void Method3();
}
```

### 2. Inside region

- **EditorConfig key names:** `csharp_blank_lines_inside_region`, `resharper_csharp_blank_lines_inside_region`, `blank_lines_inside_region`, `resharper_blank_lines_inside_region`
- **What this controls:** Sets blank-line spacing within region.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_blank_lines_inside_region = 0`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Zero blank lines inside this structural container keeps its opening brace, declarations, and closing brace in one visual unit. Logical separation belongs between related members, not at both edges of every scope.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
abstract class C
{
    protected abstract void Method1();

    #region Region Description
    protected abstract void Method2();
    #endregion

    protected abstract void Method3();
}
```

**value: 1**

```csharp
abstract class C
{
    protected abstract void Method1();

    #region Region Description

    protected abstract void Method2();

    #endregion

    protected abstract void Method3();
}
```

**value: 2**

```csharp
abstract class C
{
    protected abstract void Method1();

    #region Region Description


    protected abstract void Method2();


    #endregion

    protected abstract void Method3();
}
```

### 3. Before single-line comment

- **EditorConfig key names:** `csharp_blank_lines_before_single_line_comment`, `resharper_csharp_blank_lines_before_single_line_comment`, `blank_lines_before_single_line_comment`, `resharper_blank_lines_before_single_line_comment`
- **What this controls:** Sets how many blank lines appear before single-line comment.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** `resharper_csharp_blank_lines_before_single_line_comment = 1` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_blank_lines_before_single_line_comment = 1`.

**Reason:** One blank line separates explanatory comments from the preceding executable statement or declaration, making comments easier to notice while retaining the normal grouping of related code.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
void Foo()
{
    var x = 5;
    // comment
    Call();
    ////CommentedCall();
}
```

**value: 1**

```csharp
void Foo()
{
    var x = 5;

    // comment
    Call();
    ////CommentedCall();
}
```

**value: 2**

```csharp
void Foo()
{
    var x = 5;


    // comment
    Call();
    ////CommentedCall();
}
```

### 4. Keep max blank lines in declarations

- **EditorConfig key names:** `csharp_keep_blank_lines_in_declarations`, `resharper_csharp_keep_blank_lines_in_declarations`, `keep_blank_lines_in_declarations`, `resharper_keep_blank_lines_in_declarations`
- **What this controls:** Sets the maximum run of consecutive blank lines ReSharper preserves in declarations or code.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** `resharper_csharp_keep_blank_lines_in_declarations = 1` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_keep_blank_lines_in_declarations = 1`.

**Reason:** A one-line ceiling allows a deliberate blank line to separate ideas while preventing accidental runs of empty lines from growing during repeated edits.

**Preview: what each distinct option value produces**

**value: 0 — no optional blank line is kept between these members**

```csharp
class OrderReader
{
    void ReadCurrent() { }
    void ReadHistory() { }
}
```

**value: 1 — one optional blank line separates these members**

```csharp
class OrderReader
{
    void ReadCurrent() { }

    void ReadHistory() { }
}
```

**value: 2 — two optional blank lines separate these members**

```csharp
class OrderReader
{
    void ReadCurrent() { }


    void ReadHistory() { }
}
```

### 5. Remove blank lines after '{' and before '}' in declarations

- **EditorConfig key names:** `csharp_remove_blank_lines_near_braces_in_declarations`, `resharper_csharp_remove_blank_lines_near_braces_in_declarations`, `remove_blank_lines_near_braces_in_declarations`, `resharper_remove_blank_lines_near_braces_in_declarations`
- **What this controls:** Removes empty lines immediately inside the opening and closing braces of the named declaration or statement.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_remove_blank_lines_near_braces_in_declarations = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_remove_blank_lines_near_braces_in_declarations = true`.

**Reason:** Removing empty lines immediately inside a brace pair keeps the block boundary connected to its first and last statement; blank lines remain available between steps that form separate ideas.

**Preview: what each distinct option value produces**

**true**

Before formatting:

```csharp
class C {

  void Method1() {}
  void Method2() {}

}
```

After formatting:

```csharp
class C
{
    void Method1()
    {
    }

    void Method1()
    {
    }
}
```

**false**

Before formatting:

```csharp
class C {

  void Method1() {}
  void Method2() {}

}
```

After formatting:

```csharp
class C
{

    void Method1()
    {
    }

    void Method1()
    {
    }

}
```

### 6. After file header comment

- **EditorConfig key names:** `csharp_blank_lines_after_start_comment`, `resharper_csharp_blank_lines_after_start_comment`, `blank_lines_after_start_comment`, `resharper_blank_lines_after_start_comment`
- **What this controls:** Sets how many blank lines appear after file header comment.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `BLANK_LINES_AFTER_START_COMMENT = 0`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Zero blank lines keeps neighboring file header comment declarations visually grouped; a gap at every boundary would make one related run look like separate sections.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
// Header text
class A
{
}
```

**value: 1**

```csharp
// Header text

class A
{
}
```

**value: 2**

```csharp
// Header text


class A
{
}
```

### 7. Between different 'using' groups

- **EditorConfig key names:** `csharp_blank_lines_between_using_groups`, `resharper_csharp_blank_lines_between_using_groups`, `blank_lines_between_using_groups`, `resharper_blank_lines_between_using_groups`
- **What this controls:** Sets how many blank lines separate different 'using' groups.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `BLANK_LINES_BETWEEN_USING_GROUPS = 1`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** One blank line between different 'using' groups creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
using System;
using System.Collections;
using myNamespace;
```

**value: 1**

```csharp
using System;
using System.Collections;

using myNamespace;
```

**value: 2**

```csharp
using System;
using System.Collections;


using myNamespace;
```

### 8. After 'using' list

- **EditorConfig key names:** `csharp_blank_lines_after_using_list`, `resharper_csharp_blank_lines_after_using_list`, `blank_lines_after_using_list`, `resharper_blank_lines_after_using_list`
- **What this controls:** Sets how many blank lines appear after 'using' list.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** `resharper_csharp_blank_lines_after_using_list = 1` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_blank_lines_after_using_list = 1`.

**Reason:** One blank line after using' list creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**0 blank lines — begin the first declaration immediately after the imports**

```csharp
using System;
class OrderReader { }
```

**1 blank line — separate imports from declarations with one empty line**

```csharp
using System;

class OrderReader { }
```

**2 blank lines — leave two empty lines after the imports**

```csharp
using System;


class OrderReader { }
```

### 9. Around namespace

- **EditorConfig key names:** `csharp_blank_lines_around_namespace`, `resharper_csharp_blank_lines_around_namespace`, `blank_lines_around_namespace`, `resharper_blank_lines_around_namespace`
- **What this controls:** Sets how many blank lines appear before and after namespace.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_blank_lines_around_namespace = 1`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** One blank line around namespace creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
namespace N1
{
}
namespace N2
{
}
```

**value: 1**

```csharp
namespace N1
{
}

namespace N2
{
}
```

**value: 2**

```csharp
namespace N1
{
}


namespace N2
{
}
```

### 10. Inside namespace

- **EditorConfig key names:** `csharp_blank_lines_inside_namespace`, `resharper_csharp_blank_lines_inside_namespace`, `blank_lines_inside_namespace`, `resharper_blank_lines_inside_namespace`
- **What this controls:** Sets blank-line spacing within namespace.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_blank_lines_inside_namespace = 0`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Zero blank lines inside this structural container keeps its opening brace, declarations, and closing brace in one visual unit. Logical separation belongs between related members, not at both edges of every scope.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
namespace N1
{
    class C1
    {
    }

    class C2
    {
    }
}
```

**value: 1**

```csharp
namespace N1
{

    class C1
    {
    }

    class C2
    {
    }

}
```

**value: 2**

```csharp
namespace N1
{


    class C1
    {
    }

    class C2
    {
    }


}
```

### 11. After file-scoped namespace directive

- **EditorConfig key names:** `csharp_blank_lines_after_file_scoped_namespace_directive`, `resharper_csharp_blank_lines_after_file_scoped_namespace_directive`, `blank_lines_after_file_scoped_namespace_directive`, `resharper_blank_lines_after_file_scoped_namespace_directive`
- **What this controls:** Sets how many blank lines appear after file-scoped namespace directive.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** `resharper_csharp_blank_lines_after_file_scoped_namespace_directive = 1` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_blank_lines_after_file_scoped_namespace_directive = 1`.

**Reason:** One blank line after file-scoped namespace directive creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
namespace N1;
class C1
{
}

class C2
{
}
```

**value: 1**

```csharp
namespace N1;

class C1
{
}

class C2
{
}
```

**value: 2**

```csharp
namespace N1;


class C1
{
}

class C2
{
}
```

### 12. Around type

- **EditorConfig key names:** `csharp_blank_lines_around_type`, `resharper_csharp_blank_lines_around_type`, `blank_lines_around_type`, `resharper_blank_lines_around_type`
- **What this controls:** Sets how many blank lines appear before and after type.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_blank_lines_around_type = 1`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** One blank line around type creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
class C1
{
    int a;
}
class C2
{
    int a;
}
class C3
{
    int a;
}
```

**value: 1**

```csharp
class C1
{
    int a;
}

class C2
{
    int a;
}

class C3
{
    int a;
}
```

**value: 2**

```csharp
class C1
{
    int a;
}


class C2
{
    int a;
}


class C3
{
    int a;
}
```

### 13. Around single-line type

- **EditorConfig key names:** `csharp_blank_lines_around_single_line_type`, `resharper_csharp_blank_lines_around_single_line_type`, `blank_lines_around_single_line_type`, `resharper_blank_lines_around_single_line_type`
- **What this controls:** Sets how many blank lines appear before and after single-line type.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_blank_lines_around_single_line_type = 1`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** One blank line around single-line type creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
delegate int MyDelegate(int a);
delegate int MyDelegate2(int a);
delegate int MyDelegate3(int a);
```

**value: 1**

```csharp
delegate int MyDelegate(int a);

delegate int MyDelegate2(int a);

delegate int MyDelegate3(int a);
```

**value: 2**

```csharp
delegate int MyDelegate(int a);


delegate int MyDelegate2(int a);


delegate int MyDelegate3(int a);
```

### 14. Inside type

- **EditorConfig key names:** `csharp_blank_lines_inside_type`, `resharper_csharp_blank_lines_inside_type`, `blank_lines_inside_type`, `resharper_blank_lines_inside_type`
- **What this controls:** Sets blank-line spacing within type.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** `resharper_csharp_blank_lines_inside_type = 0` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_blank_lines_inside_type = 0`.

**Reason:** Zero blank lines inside this structural container keeps its opening brace, declarations, and closing brace in one visual unit. Logical separation belongs between related members, not at both edges of every scope.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
class C
{
    int x;
    int y;
}
```

**value: 1**

```csharp
class C
{

    int x;
    int y;

}
```

**value: 2**

```csharp
class C
{


    int x;
    int y;


}
```

### 15. Around field

- **EditorConfig key names:** `csharp_blank_lines_around_field`, `resharper_csharp_blank_lines_around_field`, `blank_lines_around_field`, `resharper_blank_lines_around_field`
- **What this controls:** Sets how many blank lines appear before and after field.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** `resharper_csharp_blank_lines_around_field = 0` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_blank_lines_around_field = 0`.

**Reason:** Zero blank lines keeps neighboring field declarations visually grouped; a gap at every boundary would make one related run look like separate sections.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
class C
{
    /// <summary>x description</summary>
    int x;
    /// <summary>y description</summary>
    int y;
}
```

**value: 1**

```csharp
class C
{
    /// <summary>x description</summary>
    int x;

    /// <summary>y description</summary>
    int y;
}
```

**value: 2**

```csharp
class C
{
    /// <summary>x description</summary>
    int x;


    /// <summary>y description</summary>
    int y;
}
```

### 16. Around single line field

- **EditorConfig key names:** `csharp_blank_lines_around_single_line_field`, `resharper_csharp_blank_lines_around_single_line_field`, `blank_lines_around_single_line_field`, `resharper_blank_lines_around_single_line_field`
- **What this controls:** Sets how many blank lines appear before and after single line field.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_blank_lines_around_single_line_field = 1`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** One blank line around single line field creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
class C
{
    int x;
    int y;
}
```

**value: 1**

```csharp
class C
{
    int x;

    int y;
}
```

**value: 2**

```csharp
class C
{
    int x;


    int y;
}
```

### 17. Around property/event

- **EditorConfig key names:** `csharp_blank_lines_around_property`, `resharper_csharp_blank_lines_around_property`, `blank_lines_around_property`, `resharper_blank_lines_around_property`
- **What this controls:** Sets how many blank lines appear before and after property/event.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** `resharper_csharp_blank_lines_around_property = 1` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_blank_lines_around_property = 1`.

**Reason:** One blank line around property/event creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
class C
{
    /// <summary>x description</summary>
    public int X
    {
        get { return 1; }
    }
    /// <summary>y description</summary>
    public int Y
    {
        get { return 2; }
    }
}
```

**value: 1**

```csharp
class C
{
    /// <summary>x description</summary>
    public int X
    {
        get { return 1; }
    }

    /// <summary>y description</summary>
    public int Y
    {
        get { return 2; }
    }
}
```

**value: 2**

```csharp
class C
{
    /// <summary>x description</summary>
    public int X
    {
        get { return 1; }
    }


    /// <summary>y description</summary>
    public int Y
    {
        get { return 2; }
    }
}
```

### 18. Around single line property/event

- **EditorConfig key names:** `csharp_blank_lines_around_single_line_property`, `resharper_csharp_blank_lines_around_single_line_property`, `blank_lines_around_single_line_property`, `resharper_blank_lines_around_single_line_property`
- **What this controls:** Sets how many blank lines appear before and after single line property/event.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `BLANK_LINES_AROUND_SINGLE_LINE_PROPERTY = 1`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** One blank line around single line property/event creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
class C
{
    public int X { get { return 1; } }
    public int Y { get { return 2; } }
}
```

**value: 1**

```csharp
class C
{
    public int X { get { return 1; } }

    public int Y { get { return 2; } }
}
```

**value: 2**

```csharp
class C
{
    public int X { get { return 1; } }


    public int Y { get { return 2; } }
}
```

### 19. Around auto/abstract property/event

- **EditorConfig key names:** `csharp_blank_lines_around_auto_property`, `resharper_csharp_blank_lines_around_auto_property`, `blank_lines_around_auto_property`, `resharper_blank_lines_around_auto_property`
- **What this controls:** Sets how many blank lines appear before and after auto/abstract property/event.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_blank_lines_around_auto_property = 1`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** One blank line around auto/abstract property/event creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
class C
{
    /// <summary>x description</summary>
    public int X { get; set; }
    /// <summary>x description</summary>
    public int Y { get; set; }
}
```

**value: 1**

```csharp
class C
{
    /// <summary>x description</summary>
    public int X { get; set; }

    /// <summary>x description</summary>
    public int Y { get; set; }
}
```

**value: 2**

```csharp
class C
{
    /// <summary>x description</summary>
    public int X { get; set; }


    /// <summary>x description</summary>
    public int Y { get; set; }
}
```

### 20. Around single line auto/abstract property/event

- **EditorConfig key names:** `csharp_blank_lines_around_single_line_auto_property`, `resharper_csharp_blank_lines_around_single_line_auto_property`, `blank_lines_around_single_line_auto_property`, `resharper_blank_lines_around_single_line_auto_property`
- **What this controls:** Sets how many blank lines appear before and after single line auto/abstract property/event.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `BLANK_LINES_AROUND_SINGLE_LINE_AUTO_PROPERTY = 1`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** One blank line around single line auto/abstract property/event creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
class C
{
    public int X { get; set; }
    public int Y { get; set; }
}
```

**value: 1**

```csharp
class C
{
    public int X { get; set; }

    public int Y { get; set; }
}
```

**value: 2**

```csharp
class C
{
    public int X { get; set; }


    public int Y { get; set; }
}
```

### 21. Around property/event accessor

- **EditorConfig key names:** `csharp_blank_lines_around_accessor`, `resharper_csharp_blank_lines_around_accessor`, `blank_lines_around_accessor`, `resharper_blank_lines_around_accessor`
- **What this controls:** Sets how many blank lines appear before and after property/event accessor.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_blank_lines_around_accessor = 1`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** One blank line around property/event accessor creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
class C
{
    public int X
    {
        get
        {
            DoSomething();
            return 1;
        }
        set
        {
            DoSomething();
            myField = value;
        }
    }
}
```

**value: 1**

```csharp
class C
{
    public int X
    {
        get
        {
            DoSomething();
            return 1;
        }

        set
        {
            DoSomething();
            myField = value;
        }
    }
}
```

**value: 2**

```csharp
class C
{
    public int X
    {
        get
        {
            DoSomething();
            return 1;
        }


        set
        {
            DoSomething();
            myField = value;
        }
    }
}
```

### 22. Around single line property/event accessor

- **EditorConfig key names:** `csharp_blank_lines_around_single_line_accessor`, `resharper_csharp_blank_lines_around_single_line_accessor`, `blank_lines_around_single_line_accessor`, `resharper_blank_lines_around_single_line_accessor`
- **What this controls:** Sets how many blank lines appear before and after single line property/event accessor.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_blank_lines_around_single_line_accessor = 1`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** One blank line around single line property/event accessor creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
class C
{
    public int X
    {
        get { return 1; }
        set { myField = value; }
    }
}
```

**value: 1**

```csharp
class C
{
    public int X
    {
        get { return 1; }

        set { myField = value; }
    }
}
```

**value: 2**

```csharp
class C
{
    public int X
    {
        get { return 1; }


        set { myField = value; }
    }
}
```

### 23. Around method

- **EditorConfig key names:** `csharp_blank_lines_around_invocable`, `resharper_csharp_blank_lines_around_invocable`, `blank_lines_around_invocable`, `resharper_blank_lines_around_invocable`
- **What this controls:** Sets how many blank lines appear before and after method.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** `resharper_csharp_blank_lines_around_invocable = 1` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_blank_lines_around_invocable = 1`.

**Reason:** One blank line around method creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
class C
{
    void Method1()
    {
        foo();
        foo2();
    }
    void Method2()
    {
        foo();
        foo2();
    }
}
```

**value: 1**

```csharp
class C
{
    void Method1()
    {
        foo();
        foo2();
    }

    void Method2()
    {
        foo();
        foo2();
    }
}
```

**value: 2**

```csharp
class C
{
    void Method1()
    {
        foo();
        foo2();
    }


    void Method2()
    {
        foo();
        foo2();
    }
}
```

### 24. Around single line method

- **EditorConfig key names:** `csharp_blank_lines_around_single_line_invocable`, `resharper_csharp_blank_lines_around_single_line_invocable`, `blank_lines_around_single_line_invocable`, `resharper_blank_lines_around_single_line_invocable`
- **What this controls:** Sets how many blank lines appear before and after single line method.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `BLANK_LINES_AROUND_SINGLE_LINE_INVOCABLE = 1`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** One blank line around single line method creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
abstract class C
{
    abstract void Method1();
    abstract void Method2();
}
```

**value: 1**

```csharp
abstract class C
{
    abstract void Method1();

    abstract void Method2();
}
```

**value: 2**

```csharp
abstract class C
{
    abstract void Method1();


    abstract void Method2();
}
```

### 25. Keep max blank lines in code

- **EditorConfig key names:** `csharp_keep_blank_lines_in_code`, `resharper_csharp_keep_blank_lines_in_code`, `keep_blank_lines_in_code`, `resharper_keep_blank_lines_in_code`
- **What this controls:** Sets the maximum run of consecutive blank lines ReSharper preserves in declarations or code.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** `resharper_csharp_keep_blank_lines_in_code = 1` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_keep_blank_lines_in_code = 1`.

**Reason:** A one-line ceiling allows a deliberate blank line to separate ideas while preventing accidental runs of empty lines from growing during repeated edits.

**Preview: what each distinct option value produces**

**value: 0**

Before formatting:

```csharp
void Method() {
  foo();



  foo();
}
```

After formatting:

```csharp
void Method()
{
    foo();
    foo();
}
```

**value: 1**

Before formatting:

```csharp
void Method() {
  foo();



  foo();
}
```

After formatting:

```csharp
void Method()
{
    foo();

    foo();
}
```

**value: 2**

Before formatting:

```csharp
void Method() {
  foo();



  foo();
}
```

After formatting:

```csharp
void Method()
{
    foo();


    foo();
}
```

### 26. Remove blank lines after '{' and before '}' in code

- **EditorConfig key names:** `csharp_remove_blank_lines_near_braces_in_code`, `resharper_csharp_remove_blank_lines_near_braces_in_code`, `remove_blank_lines_near_braces_in_code`, `resharper_remove_blank_lines_near_braces_in_code`
- **What this controls:** Removes empty lines immediately inside the opening and closing braces of the named declaration or statement.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_remove_blank_lines_near_braces_in_code = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_remove_blank_lines_near_braces_in_code = true`.

**Reason:** Removing empty lines immediately inside a brace pair keeps the block boundary connected to its first and last statement; blank lines remain available between steps that form separate ideas.

**Preview: what each distinct option value produces**

**true**

Before formatting:

```csharp
void Method() {

  foo();
  foo();

}
```

After formatting:

```csharp
void Method()
{
    foo();
    foo();
}
```

**false**

Before formatting:

```csharp
void Method() {

  foo();
  foo();

}
```

After formatting:

```csharp
void Method()
{

    foo();
    foo();

}
```

### 27. Around local function

- **EditorConfig key names:** `csharp_blank_lines_around_local_method`, `resharper_csharp_blank_lines_around_local_method`, `blank_lines_around_local_method`, `resharper_blank_lines_around_local_method`
- **What this controls:** Sets how many blank lines appear before and after local function.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** `resharper_csharp_blank_lines_around_local_method = 1` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_blank_lines_around_local_method = 1`.

**Reason:** One blank line around local function creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
void Method()
{
    void LocalFunction1()
    {
        foo();
        foo2();
    }
    void LocalFunction2()
    {
        foo();
        foo2();
    }
}
```

**value: 1**

```csharp
void Method()
{
    void LocalFunction1()
    {
        foo();
        foo2();
    }

    void LocalFunction2()
    {
        foo();
        foo2();
    }
}
```

**value: 2**

```csharp
void Method()
{
    void LocalFunction1()
    {
        foo();
        foo2();
    }


    void LocalFunction2()
    {
        foo();
        foo2();
    }
}
```

### 28. Around single line local function

- **EditorConfig key names:** `csharp_blank_lines_around_single_line_local_method`, `resharper_csharp_blank_lines_around_single_line_local_method`, `blank_lines_around_single_line_local_method`, `resharper_blank_lines_around_single_line_local_method`
- **What this controls:** Sets how many blank lines appear before and after single line local function.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** `resharper_blank_lines_around_single_line_local_method = 1` in the template's `[*.cs]` section

**Recommendation:** Proposed value: `resharper_csharp_blank_lines_around_single_line_local_method = 1`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** One blank line around single line local function creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
void Method()
{
    void LocalFunction1() { }
    void LocalFunction2() { }
}
```

**value: 1**

```csharp
void Method()
{
    void LocalFunction1() { }

    void LocalFunction2() { }
}
```

**value: 2**

```csharp
void Method()
{
    void LocalFunction1() { }


    void LocalFunction2() { }
}
```

### 29. Before statements with control transfer

- **EditorConfig key names:** `csharp_blank_lines_before_control_transfer_statements`, `resharper_csharp_blank_lines_before_control_transfer_statements`, `blank_lines_before_control_transfer_statements`, `resharper_blank_lines_before_control_transfer_statements`
- **What this controls:** Sets how many blank lines appear before statements with control transfer.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_blank_lines_before_control_transfer_statements = 1`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** One blank line before statements with control transfer creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
void Foo(string arg)
{
    Logger.Log("Foo");
    if (arg == null) throw new ArgumentNullException();
    var smth = arg.GetSomething();
    if (smth == null) return null;
    var smthElse = smth.GetSomethingElse();
}
```

**value: 1**

```csharp
void Foo(string arg)
{
    Logger.Log("Foo");

    if (arg == null) throw new ArgumentNullException();
    var smth = arg.GetSomething();

    if (smth == null) return null;
    var smthElse = smth.GetSomethingElse();
}
```

**value: 2**

```csharp
void Foo(string arg)
{
    Logger.Log("Foo");


    if (arg == null) throw new ArgumentNullException();
    var smth = arg.GetSomething();


    if (smth == null) return null;
    var smthElse = smth.GetSomethingElse();
}
```

### 30. After statements with control transfer

- **EditorConfig key names:** `csharp_blank_lines_after_control_transfer_statements`, `resharper_csharp_blank_lines_after_control_transfer_statements`, `blank_lines_after_control_transfer_statements`, `resharper_blank_lines_after_control_transfer_statements`
- **What this controls:** Sets how many blank lines appear after statements with control transfer.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** `resharper_blank_lines_after_control_transfer_statements = 1` in the template's `[*.cs]` section

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `BLANK_LINES_AFTER_CONTROL_TRANSFER_STATEMENTS = 1`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** One blank line after statements with control transfer creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
void Foo(string arg)
{
    if (arg == null) throw new ArgumentNullException();
    var smth = arg.GetSomething();
    if (smth == null) return null;
    var smthElse = smth.GetSomethingElse();
}
```

**value: 1**

```csharp
void Foo(string arg)
{
    if (arg == null) throw new ArgumentNullException();

    var smth = arg.GetSomething();
    if (smth == null) return null;

    var smthElse = smth.GetSomethingElse();
}
```

**value: 2**

```csharp
void Foo(string arg)
{
    if (arg == null) throw new ArgumentNullException();


    var smth = arg.GetSomething();
    if (smth == null) return null;


    var smthElse = smth.GetSomethingElse();
}
```

### 31. Before statements with child blocks

- **EditorConfig key names:** `csharp_blank_lines_before_block_statements`, `resharper_csharp_blank_lines_before_block_statements`, `blank_lines_before_block_statements`, `resharper_blank_lines_before_block_statements`
- **What this controls:** Sets how many blank lines appear before statements with child blocks.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** `resharper_csharp_blank_lines_before_block_statements = 0` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_blank_lines_before_block_statements = 0`.

**Reason:** Zero blank lines keeps neighboring statements with child blocks declarations visually grouped; a gap at every boundary would make one related run look like separate sections.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
string Foo(string arg)
{
    Logger.Log("Foo");
    if (arg == "A")
    {
        DoSomething();
        DoSomethingElse();
    }

    DoMoreThings();
}
```

**value: 1**

```csharp
string Foo(string arg)
{
    Logger.Log("Foo");

    if (arg == "A")
    {
        DoSomething();
        DoSomethingElse();
    }

    DoMoreThings();
}
```

**value: 2**

```csharp
string Foo(string arg)
{
    Logger.Log("Foo");


    if (arg == "A")
    {
        DoSomething();
        DoSomethingElse();
    }

    DoMoreThings();
}
```

### 32. After statements with child blocks

- **EditorConfig key names:** `csharp_blank_lines_after_block_statements`, `resharper_csharp_blank_lines_after_block_statements`, `blank_lines_after_block_statements`, `resharper_blank_lines_after_block_statements`
- **What this controls:** Sets how many blank lines appear after statements with child blocks.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** `resharper_csharp_blank_lines_after_block_statements = 1` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_blank_lines_after_block_statements = 1`.

**Reason:** One blank line after statements with child blocks creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
string Foo(string arg)
{
    Logger.Log("Foo");
    if (arg == "A")
    {
        DoSomething();
        DoSomethingElse();
    }
    DoMoreThings();
}
```

**value: 1**

```csharp
string Foo(string arg)
{
    Logger.Log("Foo");
    if (arg == "A")
    {
        DoSomething();
        DoSomethingElse();
    }

    DoMoreThings();
}
```

**value: 2**

```csharp
string Foo(string arg)
{
    Logger.Log("Foo");
    if (arg == "A")
    {
        DoSomething();
        DoSomethingElse();
    }


    DoMoreThings();
}
```

### 33. Before multiline statements

- **EditorConfig key names:** `csharp_blank_lines_before_multiline_statements`, `resharper_csharp_blank_lines_before_multiline_statements`, `blank_lines_before_multiline_statements`, `resharper_blank_lines_before_multiline_statements`
- **What this controls:** Sets how many blank lines appear before multiline statements.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_blank_lines_before_multiline_statements = 1`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** One blank line before multiline statements creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
string Foo(string arg)
{
    DoSomething();
    foreach (var x in y)
    {
        x.DoSomething();
        x.DoSomethingElse();
    }

    DoSomething();
    foreach (var x in y)
        x.DoSomething();
    DoSomething();
    DoSomething(
        1,
        2);
    DoSomething();
}
```

**value: 1**

```csharp
string Foo(string arg)
{
    DoSomething();

    foreach (var x in y)
    {
        x.DoSomething();
        x.DoSomethingElse();
    }

    DoSomething();

    foreach (var x in y)
        x.DoSomething();
    DoSomething();

    DoSomething(
        1,
        2);
    DoSomething();
}
```

**value: 2**

```csharp
string Foo(string arg)
{
    DoSomething();


    foreach (var x in y)
    {
        x.DoSomething();
        x.DoSomethingElse();
    }

    DoSomething();


    foreach (var x in y)
        x.DoSomething();
    DoSomething();


    DoSomething(
        1,
        2);
    DoSomething();
}
```

### 34. After multiline statements

- **EditorConfig key names:** `csharp_blank_lines_after_multiline_statements`, `resharper_csharp_blank_lines_after_multiline_statements`, `blank_lines_after_multiline_statements`, `resharper_blank_lines_after_multiline_statements`
- **What this controls:** Sets how many blank lines appear after multiline statements.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** `resharper_blank_lines_after_multiline_statements = 1` in the template's `[*.cs]` section

**Recommendation:** Proposed value: `resharper_csharp_blank_lines_after_multiline_statements = 1`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** One blank line after multiline statements creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
string Foo(string arg)
{
    DoSomething();
    foreach (var x in y)
    {
        x.DoSomething();
        x.DoSomethingElse();
    }

    DoSomething();
    foreach (var x in y)
        x.DoSomething();
    DoSomething();
    DoSomething(
        1,
        2);
    DoSomething();
}
```

**value: 1**

```csharp
string Foo(string arg)
{
    DoSomething();
    foreach (var x in y)
    {
        x.DoSomething();
        x.DoSomethingElse();
    }

    DoSomething();
    foreach (var x in y)
        x.DoSomething();

    DoSomething();
    DoSomething(
        1,
        2);

    DoSomething();
}
```

**value: 2**

```csharp
string Foo(string arg)
{
    DoSomething();
    foreach (var x in y)
    {
        x.DoSomething();
        x.DoSomethingElse();
    }


    DoSomething();
    foreach (var x in y)
        x.DoSomething();


    DoSomething();
    DoSomething(
        1,
        2);


    DoSomething();
}
```

### 35. Around 'case' section with a block in switch statement

- **EditorConfig key names:** `csharp_blank_lines_around_block_case_section`, `resharper_csharp_blank_lines_around_block_case_section`, `blank_lines_around_block_case_section`, `resharper_blank_lines_around_block_case_section`
- **What this controls:** Sets how many blank lines appear before and after 'case' section with a block in switch statement.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_blank_lines_around_block_case_section = 1`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** One blank line around case' section with a block in switch statement creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
switch (a)
{
    case 1:
    {
        DoThis();
        DoThat();
        break;
    }
    case 2:
    {
        DoIt();
        DoItAgainWithLove();
        break;
    }
    default:
    {
        DoNothing();
        DoSomething();
        break;
    }
}
```

**value: 1**

```csharp
switch (a)
{
    case 1:
    {
        DoThis();
        DoThat();
        break;
    }

    case 2:
    {
        DoIt();
        DoItAgainWithLove();
        break;
    }

    default:
    {
        DoNothing();
        DoSomething();
        break;
    }
}
```

**value: 2**

```csharp
switch (a)
{
    case 1:
    {
        DoThis();
        DoThat();
        break;
    }


    case 2:
    {
        DoIt();
        DoItAgainWithLove();
        break;
    }


    default:
    {
        DoNothing();
        DoSomething();
        break;
    }
}
```

### 36. Around multiline 'case' section in switch statement

- **EditorConfig key names:** `csharp_blank_lines_around_multiline_case_section`, `resharper_csharp_blank_lines_around_multiline_case_section`, `blank_lines_around_multiline_case_section`, `resharper_blank_lines_around_multiline_case_section`
- **What this controls:** Sets how many blank lines appear before and after multiline 'case' section in switch statement.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_blank_lines_around_multiline_case_section = 1`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** One blank line around multiline 'case' section in switch statement creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
switch (a)
{
    case 1:
        DoThis();
        break;
    case 2:
        DoThat();
        break;
    default:
        DoNothing();
        break;
}
```

**value: 1**

```csharp
switch (a)
{
    case 1:
        DoThis();
        break;

    case 2:
        DoThat();
        break;

    default:
        DoNothing();
        break;
}
```

**value: 2**

```csharp
switch (a)
{
    case 1:
        DoThis();
        break;


    case 2:
        DoThat();
        break;


    default:
        DoNothing();
        break;
}
```

### 37. Before 'case' in switch statement

- **EditorConfig key names:** `csharp_blank_lines_before_case`, `resharper_csharp_blank_lines_before_case`, `blank_lines_before_case`, `resharper_blank_lines_before_case`
- **What this controls:** Sets how many blank lines appear before 'case' in switch statement.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** `resharper_blank_lines_before_case = 1` in the template's `[*.cs]` section

**Recommendation:** Proposed value: `resharper_csharp_blank_lines_before_case = 1`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** One blank line before case' in switch statement creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
switch (a)
{
    case 1: return x;
    case 2: return y;
    default: return 0;
}
```

**value: 1**

```csharp
switch (a)
{
    case 1: return x;

    case 2: return y;

    default: return 0;
}
```

**value: 2**

```csharp
switch (a)
{
    case 1: return x;


    case 2: return y;


    default: return 0;
}
```

### 38. After 'case' in switch statement

- **EditorConfig key names:** `csharp_blank_lines_after_case`, `resharper_csharp_blank_lines_after_case`, `blank_lines_after_case`, `resharper_blank_lines_after_case`
- **What this controls:** Sets how many blank lines appear after 'case' in switch statement.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_blank_lines_after_case = 1`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** One blank line after case' in switch statement creates a visible pause while keeping nearby declarations easy to scan as one type or method.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
switch (a)
{
    case 1:
        DoThis();
        DoThat();
        break;
    case 2:
        DoIt();
        DoItAgainWithLove();
        break;
    default:
        DoNothing();
        DoSomething();
        break;
}
```

**value: 1**

```csharp
switch (a)
{
    case 1:

        DoThis();
        DoThat();
        break;
    case 2:

        DoIt();
        DoItAgainWithLove();
        break;
    default:

        DoNothing();
        DoSomething();
        break;
}
```

**value: 2**

```csharp
switch (a)
{
    case 1:


        DoThis();
        DoThat();
        break;
    case 2:


        DoIt();
        DoItAgainWithLove();
        break;
    default:


        DoNothing();
        DoSomething();
        break;
}
```
