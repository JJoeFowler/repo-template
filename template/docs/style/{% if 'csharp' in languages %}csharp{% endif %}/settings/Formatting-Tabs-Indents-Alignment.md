# ReSharper C# settings: Tabs, Indents, Alignment

**Documented settings:** 70\
**Official reference:** [Tabs, Indents, Alignment](https://www.jetbrains.com/help/resharper/EditorConfig_CSHARP_CSharpIndentStylePageSchema.html)

Each entry gives the setting's EditorConfig key names, what it controls, its documented choices, the value the template pins (or that it isn't pinned), a recommendation with its reason, and a preview of each choice. Synonymous EditorConfig spellings are grouped under one choice, and numeric settings use representative values. The previews explain the setting; they weren't each produced by running ReSharper's cleanup.

### 1. Indent style

- **EditorConfig key names:** `indent_style`, `csharp_indent_style`, `resharper_csharp_indent_style`
- **What this controls:** Chooses tabs or spaces as the characters ReSharper uses for indentation.
- **Documented choices:** Tab (EditorConfig value: `tab`); Spaces (EditorConfig value: `space`)
- **Current template value:** `indent_style = space` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `indent_style = space`.

**Reason:** Spaces render at the same nesting depth in Visual Studio, command-line diffs, and other editors; tabs can shift visually when display widths differ.

**Preview: what each distinct option value produces**

**Tab**

```csharp
if (condition)
{
	if (condition1)
	{
		foo1();
		foo2();
	}
	else
	{
		foo3();
		foo4();
	}
}
```

**Spaces**

```csharp
if (condition)
{
    if (condition1)
    {
        foo1();
        foo2();
    }
    else
    {
        foo3();
        foo4();
    }
}
```

### 2. Indent size

- **EditorConfig key names:** `indent_size`, `csharp_indent_size`, `resharper_csharp_indent_size`
- **What this controls:** Sets the number of spaces used for one normal code-block indentation level.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** `indent_size = 4` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `indent_size = 4`.

**Reason:** Four spaces per block is the repository C# indentation standard and is independent of each developer’s display settings.

**Preview: what each distinct option value produces**

**2 spaces — one block indent is two spaces**

```csharp
if (hasHistory)
··ReadHistory();

Here · marks one space.
```

**4 spaces — one block indent is four spaces**

```csharp
if (hasHistory)
····ReadHistory();

Here · marks one space.
```

### 3. Tab width

- **EditorConfig key names:** `tab_width`, `csharp_tab_width`, `resharper_csharp_tab_width`
- **What this controls:** Sets how many display columns a tab character occupies when ReSharper aligns source.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** `tab_width = 4` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `tab_width = 4`.

**Reason:** The chosen display width makes remaining literal tabs predictable in older or generated files; C# source is configured to use spaces.

**Preview: what each distinct option value produces**

**2 columns — each literal tab marker advances two display columns**

```text
class Reader
{
⇥void Read()
⇥{
⇥⇥Load();
⇥}
}

Here ⇥ marks a real tab character; the editor displays it as two columns.
```

**4 columns — the same tabs advance four display columns**

```text
class Reader
{
⇥void Read()
⇥{
⇥⇥Load();
⇥}
}

Here ⇥ marks a real tab character; the editor displays it as four columns.
```

### 4. Continuous line indent multiplier

- **EditorConfig key names:** `csharp_continuous_indent_multiplier`, `resharper_csharp_continuous_indent_multiplier`, `continuous_indent_multiplier`, `resharper_continuous_indent_multiplier`
- **What this controls:** Sets how many normal indentation units ReSharper adds to a continued line.
- **Documented choices:** Any supported integer. The preview labels identify the representative values used for this particular option; they demonstrate the effect but do not enumerate the full numeric range.
- **Current template value:** `resharper_csharp_continuous_indent_multiplier = 1` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_continuous_indent_multiplier = 1`.

**Reason:** A deeper continuation indent shows that wrapped arguments belong to the call or expression above, rather than appearing to be peer statements.

**Preview: what each distinct option value produces**

**value: 0**

```csharp
int x = foo1() +
foo2();
```

**value: 1**

```csharp
int x = foo1() +
    foo2();
```

**value: 2**

```csharp
int x = foo1() +
        foo2();
```

### 5. Indent nested 'using' statements

- **EditorConfig key names:** `csharp_indent_nested_usings_stmt`, `resharper_csharp_indent_nested_usings_stmt`, `indent_nested_usings_stmt`, `resharper_indent_nested_usings_stmt`
- **What this controls:** Controls whether a nested `using' statements` statement receives an extra indentation level beneath its enclosing statement.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_indent_nested_usings_stmt = true` in the template's `[*.cs]` section

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `INDENT_NESTED_USINGS_STMT = True`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Indenting the nested construct under its owner makes the control-flow or declaration relationship visible without relying only on braces.

**Preview: what each distinct option value produces**

**true**

```csharp
using (A a = new A())
    using (B b = new B())
        using (C c = new C())
        {
            foo();
        }
```

**false**

```csharp
using (A a = new A())
using (B b = new B())
using (C c = new C())
{
    foo();
}
```

### 6. Indent nested 'fixed' statements

- **EditorConfig key names:** `csharp_indent_nested_fixed_stmt`, `resharper_csharp_indent_nested_fixed_stmt`, `indent_nested_fixed_stmt`, `resharper_indent_nested_fixed_stmt`
- **What this controls:** Controls whether a nested `fixed' statements` statement receives an extra indentation level beneath its enclosing statement.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_indent_nested_fixed_stmt = true` in the template's `[*.cs]` section

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `INDENT_NESTED_FIXED_STMT = True`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Indenting the nested construct under its owner makes the control-flow or declaration relationship visible without relying only on braces.

**Preview: what each distinct option value produces**

**true**

```csharp
fixed (int* a = &x)
    fixed (int* b = &y)
        fixed (int* c = &z)
        {
            foo();
        }
```

**false**

```csharp
fixed (int* a = &x)
fixed (int* b = &y)
fixed (int* c = &z)
{
    foo();
}
```

### 7. Indent nested 'lock' statements

- **EditorConfig key names:** `csharp_indent_nested_lock_stmt`, `resharper_csharp_indent_nested_lock_stmt`, `indent_nested_lock_stmt`, `resharper_indent_nested_lock_stmt`
- **What this controls:** Controls whether a nested `lock' statements` statement receives an extra indentation level beneath its enclosing statement.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_indent_nested_lock_stmt = true` in the template's `[*.cs]` section

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `INDENT_NESTED_LOCK_STMT = True`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Indenting the nested construct under its owner makes the control-flow or declaration relationship visible without relying only on braces.

**Preview: what each distinct option value produces**

**true**

```csharp
lock (a)
    lock (b)
        lock (c)
        {
            foo();
        }
```

**false**

```csharp
lock (a)
lock (b)
lock (c)
{
    foo();
}
```

### 8. Indent nested 'for' statements

- **EditorConfig key names:** `csharp_indent_nested_for_stmt`, `resharper_csharp_indent_nested_for_stmt`, `indent_nested_for_stmt`, `resharper_indent_nested_for_stmt`
- **What this controls:** Controls whether a nested `for' statements` statement receives an extra indentation level beneath its enclosing statement.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_indent_nested_for_stmt = true` in the template's `[*.cs]` section

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `INDENT_NESTED_FOR_STMT = True`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Indenting the nested construct under its owner makes the control-flow or declaration relationship visible without relying only on braces.

**Preview: what each distinct option value produces**

**true**

```csharp
for (int a = 0; a < x; a++)
    for (int b = 0; b < y; b++)
        for (int c = 0; c < y; c++)
        {
            foo();
        }
```

**false**

```csharp
for (int a = 0; a < x; a++)
for (int b = 0; b < y; b++)
for (int c = 0; c < y; c++)
{
    foo();
}
```

### 9. Indent nested 'foreach' statements

- **EditorConfig key names:** `csharp_indent_nested_foreach_stmt`, `resharper_csharp_indent_nested_foreach_stmt`, `indent_nested_foreach_stmt`, `resharper_indent_nested_foreach_stmt`
- **What this controls:** Controls whether a nested `foreach' statements` statement receives an extra indentation level beneath its enclosing statement.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_indent_nested_foreach_stmt = true` in the template's `[*.cs]` section

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `INDENT_NESTED_FOREACH_STMT = True`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Indenting the nested construct under its owner makes the control-flow or declaration relationship visible without relying only on braces.

**Preview: what each distinct option value produces**

**true**

```csharp
foreach (var a in x)
    foreach (var b in y)
        foreach (var c in z)
        {
            foo();
        }
```

**false**

```csharp
foreach (var a in x)
foreach (var b in y)
foreach (var c in z)
{
    foo();
}
```

### 10. Indent nested 'while' statements

- **EditorConfig key names:** `csharp_indent_nested_while_stmt`, `resharper_csharp_indent_nested_while_stmt`, `indent_nested_while_stmt`, `resharper_indent_nested_while_stmt`
- **What this controls:** Controls whether a nested `while' statements` statement receives an extra indentation level beneath its enclosing statement.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_indent_nested_while_stmt = true` in the template's `[*.cs]` section

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `INDENT_NESTED_WHILE_STMT = True`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Indenting the nested construct under its owner makes the control-flow or declaration relationship visible without relying only on braces.

**Preview: what each distinct option value produces**

**true**

```csharp
while (a)
    while (b)
        while (c)
        {
            foo();
        }
```

**false**

```csharp
while (a)
while (b)
while (c)
{
    foo();
}
```

### 11. Use continuous line indent inside parenthesis

- **EditorConfig key names:** `csharp_use_continuous_indent_inside_parens`, `resharper_csharp_use_continuous_indent_inside_parens`, `use_continuous_indent_inside_parens`, `resharper_use_continuous_indent_inside_parens`
- **What this controls:** Controls whether wrapped content inside parentheses uses a fixed continuation indent instead of aligning under the first item.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_use_continuous_indent_inside_parens = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_use_continuous_indent_inside_parens = true`.

**Reason:** A deeper continuation indent shows that wrapped arguments belong to the call or expression above, rather than appearing to be peer statements.

**Preview: what each distinct option value produces**

**true — wrapped arguments continue farther beneath the call**

```csharp
var result = ReadOrder(
                    accountId,
                    historicalStart,
                    historicalEnd);
```

**false — wrapped arguments use the ordinary continuation indent**

```csharp
var result = ReadOrder(
    accountId,
    historicalStart,
    historicalEnd);
```

### 12. Indent method declarations' parenthesis

- **EditorConfig key names:** `csharp_indent_method_decl_pars`, `resharper_csharp_indent_method_decl_pars`, `indent_method_decl_pars`, `resharper_indent_method_decl_pars`
- **What this controls:** Controls where wrapped method parameters are indented relative to the method's opening parenthesis.
- **Documented choices:** Inside parenthesis (BSD/K&R style) (EditorConfig value: `inside`); Parenthesis and inside equally (Whitesmiths style) (EditorConfig value: `outside`); Parenthesis 1x, inside 2x (GNU style) (EditorConfig value: `outside_and_inside`); No indent (EditorConfig value: `none`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_indent_method_decl_pars = inside`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **indent method declarations' parenthesis**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**Inside parenthesis (BSD/K&R style)**

```csharp
void Method(
    int parameter1,
    int parameter2
);
```

**Parenthesis and inside equally (Whitesmiths style)**

```csharp
void Method(
    int parameter1,
    int parameter2
    );
```

**Parenthesis 1x, inside 2x (GNU style)**

```csharp
void Method(
        int parameter1,
        int parameter2
    );
```

**No indent**

```csharp
void Method(
int parameter1,
int parameter2
);
```

### 13. Indent primary constructor declarations' parenthesis

- **EditorConfig key names:** `csharp_indent_primary_constructor_decl_pars`, `resharper_csharp_indent_primary_constructor_decl_pars`, `indent_primary_constructor_decl_pars`, `resharper_indent_primary_constructor_decl_pars`
- **What this controls:** Controls where wrapped primary-constructor parameters are indented relative to the opening parenthesis.
- **Documented choices:** Inside parenthesis (BSD/K&R style) (EditorConfig value: `inside`); Parenthesis and inside equally (Whitesmiths style) (EditorConfig value: `outside`); Parenthesis 1x, inside 2x (GNU style) (EditorConfig value: `outside_and_inside`); No indent (EditorConfig value: `none`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_indent_primary_constructor_decl_pars = inside`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **indent primary constructor declarations' parenthesis**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**Inside parenthesis (BSD/K&R style)**

```csharp
record Person(
    string Name,
    int Age
);
```

**Parenthesis and inside equally (Whitesmiths style)**

```csharp
record Person(
    string Name,
    int Age
    );
```

**Parenthesis 1x, inside 2x (GNU style)**

```csharp
record Person(
        string Name,
        int Age
    );
```

**No indent**

```csharp
record Person(
string Name,
int Age
);
```

### 14. Indent method calls' parenthesis

- **EditorConfig key names:** `csharp_indent_invocation_pars`, `resharper_csharp_indent_invocation_pars`, `indent_invocation_pars`, `resharper_indent_invocation_pars`
- **What this controls:** Controls where wrapped call arguments are indented relative to the call's opening parenthesis.
- **Documented choices:** Inside parenthesis (BSD/K&R style) (EditorConfig value: `inside`); Parenthesis and inside equally (Whitesmiths style) (EditorConfig value: `outside`); Parenthesis 1x, inside 2x (GNU style) (EditorConfig value: `outside_and_inside`); No indent (EditorConfig value: `none`)
- **Current template value:** `resharper_csharp_indent_invocation_pars = inside` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_indent_invocation_pars = inside`.

**Reason:** This setting controls the indentation or alignment of **indent method calls' parenthesis**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**Inside parenthesis (BSD/K&R style)**

```csharp
var x = Method(
    parameter1,
    parameter2
);
```

**Parenthesis and inside equally (Whitesmiths style)**

```csharp
var x = Method(
    parameter1,
    parameter2
    );
```

**Parenthesis 1x, inside 2x (GNU style)**

```csharp
var x = Method(
        parameter1,
        parameter2
    );
```

**No indent**

```csharp
var x = Method(
parameter1,
parameter2
);
```

### 15. Indent statement (if, while, for, etc) parenthesis

- **EditorConfig key names:** `csharp_indent_statement_pars`, `resharper_csharp_indent_statement_pars`, `indent_statement_pars`, `resharper_indent_statement_pars`
- **What this controls:** Controls the indentation of continued conditions inside `if`, `while`, and `for` parentheses.
- **Documented choices:** Inside parenthesis (BSD/K&R style) (EditorConfig value: `inside`); Parenthesis and inside equally (Whitesmiths style) (EditorConfig value: `outside`); Parenthesis 1x, inside 2x (GNU style) (EditorConfig value: `outside_and_inside`); No indent (EditorConfig value: `none`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_indent_statement_pars = inside`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Indenting the nested construct under its owner makes the control-flow or declaration relationship visible without relying only on braces.

**Preview: what each distinct option value produces**

**Inside parenthesis (BSD/K&R style)**

```csharp
if (
    condition1 &&
    condition2
)
    return;
```

**Parenthesis and inside equally (Whitesmiths style)**

```csharp
if (
    condition1 &&
    condition2
    )
    return;
```

**Parenthesis 1x, inside 2x (GNU style)**

```csharp
if (
        condition1 &&
        condition2
    )
    return;
```

**No indent**

```csharp
if (
condition1 &&
condition2
)
    return;
```

### 16. Indent type parameter's angles

- **EditorConfig key names:** `csharp_indent_typeparam_angles`, `resharper_csharp_indent_typeparam_angles`, `indent_typeparam_angles`, `resharper_indent_typeparam_angles`
- **What this controls:** Controls the indentation of wrapped generic type-parameter names after `<`.
- **Documented choices:** Inside parenthesis (BSD/K&R style) (EditorConfig value: `inside`); Parenthesis and inside equally (Whitesmiths style) (EditorConfig value: `outside`); Parenthesis 1x, inside 2x (GNU style) (EditorConfig value: `outside_and_inside`); No indent (EditorConfig value: `none`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_indent_typeparam_angles = inside`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **indent type parameter's angles**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**Inside parenthesis (BSD/K&R style)**

```csharp
void Method<
    T1,
    T2
>();
```

**Parenthesis and inside equally (Whitesmiths style)**

```csharp
void Method<
    T1,
    T2
    >();
```

**Parenthesis 1x, inside 2x (GNU style)**

```csharp
void Method<
        T1,
        T2
    >();
```

**No indent**

```csharp
void Method<
T1,
T2
>();
```

### 17. Indent type argument's angles

- **EditorConfig key names:** `csharp_indent_typearg_angles`, `resharper_csharp_indent_typearg_angles`, `indent_typearg_angles`, `resharper_indent_typearg_angles`
- **What this controls:** Controls the indentation of wrapped generic type arguments after `<` in a use of a generic type or method.
- **Documented choices:** Inside parenthesis (BSD/K&R style) (EditorConfig value: `inside`); Parenthesis and inside equally (Whitesmiths style) (EditorConfig value: `outside`); Parenthesis 1x, inside 2x (GNU style) (EditorConfig value: `outside_and_inside`); No indent (EditorConfig value: `none`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_indent_typearg_angles = inside`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **indent type argument's angles**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**Inside parenthesis (BSD/K&R style)**

```csharp
var x = Method<
    Class1,
    Class2
>();
```

**Parenthesis and inside equally (Whitesmiths style)**

```csharp
var x = Method<
    Class1,
    Class2
    >();
```

**Parenthesis 1x, inside 2x (GNU style)**

```csharp
var x = Method<
        Class1,
        Class2
    >();
```

**No indent**

```csharp
var x = Method<
Class1,
Class2
>();
```

### 18. Indent other parenthesis and brackets

- **EditorConfig key names:** `csharp_indent_pars`, `resharper_csharp_indent_pars`, `indent_pars`, `resharper_indent_pars`
- **What this controls:** Controls the indentation of wrapped expressions in parentheses or brackets not covered by a more specific option.
- **Documented choices:** Inside parenthesis (BSD/K&R style) (EditorConfig value: `inside`); Parenthesis and inside equally (Whitesmiths style) (EditorConfig value: `outside`); Parenthesis 1x, inside 2x (GNU style) (EditorConfig value: `outside_and_inside`); No indent (EditorConfig value: `none`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_indent_pars = inside`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **indent other parenthesis and brackets**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**Inside parenthesis (BSD/K&R style)**

```csharp
var x = 1 * checked(
    5 +
    6
);
```

**Parenthesis and inside equally (Whitesmiths style)**

```csharp
var x = 1 * checked(
    5 +
    6
    );
```

**Parenthesis 1x, inside 2x (GNU style)**

```csharp
var x = 1 * checked(
        5 +
        6
    );
```

**No indent**

```csharp
var x = 1 * checked(
5 +
6
);
```

### 19. Indent #if, #else, #elif, #endif

- **EditorConfig key names:** `csharp_indent_preprocessor_if`, `resharper_csharp_indent_preprocessor_if`, `indent_preprocessor_if`, `resharper_indent_preprocessor_if`
- **What this controls:** Controls whether conditional-compilation directives are indented with source code or remain at the left margin.
- **Documented choices:** No indent (EditorConfig value: `no_indent`); Indent as usual (EditorConfig value: `usual_indent`); Outdent (EditorConfig value: `outdent`); Do not change (EditorConfig value: `do_not_change`)
- **Current template value:** `resharper_csharp_indent_preprocessor_if = usual_indent` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_indent_preprocessor_if = usual_indent`.

**Reason:** This setting controls the indentation or alignment of **indent #if, #else, #elif, #endif**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**No indent**

```csharp
namespace N
{
    class C
    {
#if !HideSomething
        int myField;
#endif
    }
}
```

**Indent as usual**

```csharp
namespace N
{
    class C
    {
        #if !HideSomething
        int myField;
        #endif
    }
}
```

**Outdent**

```csharp
namespace N
{
    class C
    {
    #if !HideSomething
        int myField;
    #endif
    }
}
```

**Do not change**

```csharp
namespace N
{
    class C
    {
 #if !HideSomething
        int myField;
 #endif
    }
}
```

### 20. Indent #region, #endregion

- **EditorConfig key names:** `csharp_indent_preprocessor_region`, `resharper_csharp_indent_preprocessor_region`, `indent_preprocessor_region`, `resharper_indent_preprocessor_region`
- **What this controls:** Controls whether region directives are indented with source code or remain at the left margin.
- **Documented choices:** No indent (EditorConfig value: `no_indent`); Indent as usual (EditorConfig value: `usual_indent`); Outdent (EditorConfig value: `outdent`); Do not change (EditorConfig value: `do_not_change`)
- **Current template value:** `resharper_csharp_indent_preprocessor_region = usual_indent` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_indent_preprocessor_region = usual_indent`.

**Reason:** This setting controls the indentation or alignment of **indent #region, #endregion**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**No indent**

```csharp
namespace N
{
    class C
    {
#region Fields
        int myField;
#endregion
    }
}
```

**Indent as usual**

```csharp
namespace N
{
    class C
    {
        #region Fields
        int myField;
        #endregion
    }
}
```

**Outdent**

```csharp
namespace N
{
    class C
    {
    #region Fields
        int myField;
    #endregion
    }
}
```

**Do not change**

```csharp
namespace N
{
    class C
    {
 #region Fields
        int myField;
 #endregion
    }
}
```

### 21. Indent other preprocessor directives

- **EditorConfig key names:** `csharp_indent_preprocessor_other`, `resharper_csharp_indent_preprocessor_other`, `indent_preprocessor_other`, `resharper_indent_preprocessor_other`
- **What this controls:** Controls whether other preprocessor directives are indented with source code or remain at the left margin.
- **Documented choices:** No indent (EditorConfig value: `no_indent`); Indent as usual (EditorConfig value: `usual_indent`); Outdent (EditorConfig value: `outdent`); Do not change (EditorConfig value: `do_not_change`)
- **Current template value:** `resharper_csharp_indent_preprocessor_other = usual_indent` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_indent_preprocessor_other = usual_indent`.

**Reason:** This setting controls the indentation or alignment of **indent other preprocessor directives**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**No indent**

```csharp
namespace N
{
    class C
    {
#pragma warning disable CS3021
        int myField;
#warning Fixme
    }
}
```

**Indent as usual**

```csharp
namespace N
{
    class C
    {
        #pragma warning disable CS3021
        int myField;
        #warning Fixme
    }
}
```

**Outdent**

```csharp
namespace N
{
    class C
    {
    #pragma warning disable CS3021
        int myField;
    #warning Fixme
    }
}
```

**Do not change**

```csharp
namespace N
{
    class C
    {
 #pragma warning disable CS3021
        int myField;
 #warning Fixme
    }
}
```

### 22. Indent 'case' from 'switch'

- **EditorConfig key names:** `csharp_indent_switch_labels`, `resharper_csharp_indent_switch_labels`, `indent_switch_labels`, `resharper_indent_switch_labels`
- **What this controls:** Controls how far `case` and `default` labels are indented relative to their `switch` statement.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_indent_switch_labels = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_indent_switch_labels = true`.

**Reason:** Indenting the nested construct under its owner makes the control-flow or declaration relationship visible without relying only on braces.

**Preview: what each distinct option value produces**

**true**

```csharp
switch (expression)
{
    case 0:
        break;
}
```

**false**

```csharp
switch (expression)
{
case 0:
    break;
}
```

### 23. Outdent statement labels

- **EditorConfig key names:** `csharp_outdent_statement_labels`, `resharper_csharp_outdent_statement_labels`, `outdent_statement_labels`, `resharper_outdent_statement_labels`
- **What this controls:** Controls whether `case`, `default`, and other statement labels move left of their associated statement indentation.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_outdent_statement_labels = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Using the surrounding block’s normal indentation avoids an extra visual level when the syntax already shows the relationship.

**Preview: what each distinct option value produces**

**true**

```csharp
{
    int a = 5;
MyLabel:
    a--;
    if (a > 0) goto MyLabel;
}
```

**false**

```csharp
{
    int a = 5;
    MyLabel:
    a--;
    if (a > 0) goto MyLabel;
}
```

### 24. Indent type constraints

- **EditorConfig key names:** `csharp_indent_type_constraints`, `resharper_csharp_indent_type_constraints`, `indent_type_constraints`, `resharper_indent_type_constraints`
- **What this controls:** Controls how wrapped `where` constraints are indented under a type or method declaration.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_indent_type_constraints = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **indent type constraints**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
class C1<T1>
    where T1 : I1
{
}
```

**false**

```csharp
class C1<T1>
where T1 : I1
{
}
```

### 25. Don't indent comments started at first column

- **EditorConfig key names:** `csharp_stick_comment`, `resharper_csharp_stick_comment`, `stick_comment`, `resharper_stick_comment`
- **What this controls:** Controls whether a comment that begins in column one stays there during formatting.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `STICK_COMMENT = False`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Column-one comment markers keep commented-out code visibly separate from executable nesting, making it clear that the lines are inactive.

**Preview: what each distinct option value produces**

**true**

Before formatting:

```csharp
namespace N {
// Some comment
  class C {
  }
}
```

After formatting:

```csharp
namespace N
{
// Some comment
    class C
    {
    }
}
```

**false**

Before formatting:

```csharp
namespace N {
// Some comment
  class C {
  }
}
```

After formatting:

```csharp
namespace N
{
    // Some comment
    class C
    {
    }
}
```

### 26. Place comments at first column when commenting out code

- **EditorConfig key names:** `csharp_place_comments_at_first_column`, `resharper_csharp_place_comments_at_first_column`, `place_comments_at_first_column`, `resharper_place_comments_at_first_column`
- **What this controls:** Controls whether commented-out source lines start at column one instead of keeping their original code indentation.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_place_comments_at_first_column = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Column-one comment markers keep commented-out code visibly separate from executable nesting, making it clear that the lines are inactive.

**Preview: what each distinct option value produces**

**true — move the comment marker to column one**

```csharp
// if (isReady)
// {
//     Start();
// }
```

**false — keep the commented block at the original indentation**

```csharp
    // if (isReady)
    // {
    //     Start();
    // }
```

### 27. Use previous element's indent on partial format

- **EditorConfig key names:** `csharp_use_indent_from_previous_element`, `resharper_csharp_use_indent_from_previous_element`, `use_indent_from_previous_element`, `resharper_use_indent_from_previous_element`
- **What this controls:** Controls whether a partial-format operation takes its indentation from the preceding element in the same list or block.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_use_indent_from_previous_element = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Using the preceding element’s indent lets partial formatting respect a local chain; disabling it favors the same indentation whether a file or selection is formatted.

**Preview: what each distinct option value produces**

**true — continuation uses the indentation of the preceding selected element**

```csharp
var result = Load()
               .Filter()
               .OrderByTime();
```

**false — continuation uses the normal configured indent**

```csharp
var result = Load()
    .Filter()
    .OrderByTime();
```

### 28. Indent braces inside statement conditions

- **EditorConfig key names:** `csharp_indent_braces_inside_statement_conditions`, `resharper_csharp_indent_braces_inside_statement_conditions`, `indent_braces_inside_statement_conditions`, `resharper_indent_braces_inside_statement_conditions`
- **What this controls:** Controls how braces are indented when a control-flow condition itself spans multiple lines.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_indent_braces_inside_statement_conditions = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Using the surrounding block’s normal indentation avoids an extra visual level when the syntax already shows the relationship.

**Preview: what each distinct option value produces**

**true**

```csharp
while (x is IMyInterface
       {
           Prop1: 1,
           Prop2: 2
       })
{
    DoSomething();
}
```

**false**

```csharp
while (x is IMyInterface
{
    Prop1: 1,
    Prop2: 2
})
{
    DoSomething();
}
```

### 29. How to align when tabs are used for indents

- **EditorConfig key names:** `csharp_alignment_tab_fill_style`, `resharper_csharp_alignment_tab_fill_style`, `alignment_tab_fill_style`, `resharper_alignment_tab_fill_style`
- **What this controls:** Selects how ReSharper calculates visual alignment when indentation contains tabs, whose displayed width can vary by editor.
- **Documented choices:** Use spaces (looks aligned on any tab size) (EditorConfig value: `use_spaces`); Only use tabs (inaccurate) (EditorConfig value: `use_tabs_only`); Mix tabs and spaces for optimal fill (EditorConfig value: `optimal_fill`)
- **Current template value:** `resharper_csharp_alignment_tab_fill_style = use_spaces` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_alignment_tab_fill_style = use_spaces`.

**Reason:** Alignment can make a short group easier to compare side by side; keep it only where the preview improves scanning without creating fragile whitespace columns.

**Preview: what each distinct option value produces**

**Use spaces (looks aligned on any tab size)**

```csharp
SomeMyMethod(param1,
             param2);
```

**Only use tabs (inaccurate)**

```csharp
SomeMyMethod(param1,
			param2);
```

**Mix tabs and spaces for optimal fill**

```csharp
SomeMyMethod(param1,
			 param2);
```

### 30. Align even if the resulting indentation is too large

- **EditorConfig key names:** `csharp_allow_far_alignment`, `resharper_csharp_allow_far_alignment`, `allow_far_alignment`, `resharper_allow_far_alignment`
- **What this controls:** Controls whether ReSharper keeps a requested column alignment when that alignment creates a very deep continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_allow_far_alignment = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Disabling extreme alignment avoids pushing continuation lines far to the right when a long expression already consumes most of the 150-column width.

**Preview: what each distinct option value produces**

**true — retain alignment even when the continuation begins beyond two-thirds of the 150-column wrap limit**

```csharp
var result = await positionProcessingService
                       .ReadHistoricalOrdersAsync(accountId, historicalStart, historicalEnd, cancellationToken);
```

**false — use the normal continuation indent when alignment would push the line too far right**

```csharp
var result = await positionProcessingService
    .ReadHistoricalOrdersAsync(accountId, historicalStart, historicalEnd, cancellationToken);
```

### 31. Method parameters

- **EditorConfig key names:** `csharp_align_multiline_parameter`, `resharper_csharp_align_multiline_parameter`, `align_multiline_parameter`, `resharper_align_multiline_parameter`
- **What this controls:** Controls whether wrapped wrapped method parameters align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_align_multiline_parameter = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_align_multiline_parameter = false`.

**Reason:** This setting controls the indentation or alignment of **method parameters**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
void fooCall(int firstParameter,
             int secondParameter)
{
}
```

**false**

```csharp
void fooCall(int firstParameter,
    int secondParameter)
{
}
```

### 32. List of base classes and interfaces

- **EditorConfig key names:** `csharp_align_multiline_extends_list`, `resharper_csharp_align_multiline_extends_list`, `align_multiline_extends_list`, `resharper_align_multiline_extends_list`
- **What this controls:** Controls whether wrapped base classes and implemented interfaces align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_align_multiline_extends_list = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **list of base classes and interfaces**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
class C : BaseClass,
          SomeInterface
{
}
```

**false**

```csharp
class C : BaseClass,
    SomeInterface
{
}
```

### 33. LINQ query

- **EditorConfig key names:** `csharp_align_linq_query`, `resharper_csharp_align_linq_query`, `align_linq_query`, `resharper_align_linq_query`
- **What this controls:** Controls whether wrapped LINQ query clauses align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_align_linq_query = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_align_linq_query = false`.

**Reason:** This setting controls the indentation or alignment of **linq query**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
var q = from x in xs
        where x != null
        select x;
```

**false**

```csharp
var q = from x in xs
    where x != null
    select x;
```

### 34. Binary expressions

- **EditorConfig key names:** `csharp_align_multiline_binary_expressions_chain`, `resharper_csharp_align_multiline_binary_expressions_chain`, `align_multiline_binary_expressions_chain`, `resharper_align_multiline_binary_expressions_chain`
- **What this controls:** Controls whether wrapped binary-expression operands align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_align_multiline_binary_expressions_chain = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_align_multiline_binary_expressions_chain = false`.

**Reason:** This setting controls the indentation or alignment of **binary expressions**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
var a = someOperand + operand2
                    + operand3
                    + operand4;
```

**false**

```csharp
var a = someOperand + operand2
    + operand3
    + operand4;
```

### 35. Outdent binary operators

- **EditorConfig key names:** `csharp_outdent_binary_ops`, `resharper_csharp_outdent_binary_ops`, `outdent_binary_ops`, `resharper_outdent_binary_ops`
- **What this controls:** Controls whether a line-leading binary operator is moved left of the continued operand indentation.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_outdent_binary_ops = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_outdent_binary_ops = false`.

**Reason:** This setting controls the indentation or alignment of **outdent binary operators**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
{
    var a =
        someOperand
      + operand2
      + operand3
      + operand4;
    var b = someOperand
          + operand2
          + operand3
          + operand4;
}
```

**false**

```csharp
{
    var a =
        someOperand
        + operand2
        + operand3
        + operand4;
    var b = someOperand
            + operand2
            + operand3
            + operand4;
}
```

### 36. Chained method calls

- **EditorConfig key names:** `csharp_align_multiline_calls_chain`, `resharper_csharp_align_multiline_calls_chain`, `align_multiline_calls_chain`, `resharper_align_multiline_calls_chain`
- **What this controls:** Controls whether wrapped calls in a fluent method chain align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_align_multiline_calls_chain = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_align_multiline_calls_chain = false`.

**Reason:** This setting controls the indentation or alignment of **chained method calls**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
MyVar.SomeMethod()
     .OtherMethod()
     .ThirdMethod();
```

**false**

```csharp
MyVar.SomeMethod()
    .OtherMethod()
    .ThirdMethod();
```

### 37. Outdent dots in chained method calls

- **EditorConfig key names:** `csharp_outdent_dots`, `resharper_csharp_outdent_dots`, `outdent_dots`, `resharper_outdent_dots`
- **What this controls:** Controls whether a line-leading `.` in a fluent call chain is moved left of the continued member indentation.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_outdent_dots = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **outdent dots in chained method calls**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
{
    var a =
        MyVar
           .SomeMethod()
          ?.OtherMethod()
           .ThirdMethod();
    var b = MyVar
       .SomeMethod()
      ?.OtherMethod()
       .ThirdMethod();
}
```

**false**

```csharp
{
    var a =
        MyVar
            .SomeMethod()
            ?.OtherMethod()
            .ThirdMethod();
    var b = MyVar
        .SomeMethod()
        ?.OtherMethod()
        .ThirdMethod();
}
```

### 38. Array, object and collection initializer

- **EditorConfig key names:** `csharp_align_multiline_array_and_object_initializer`, `resharper_csharp_align_multiline_array_and_object_initializer`, `align_multiline_array_and_object_initializer`, `resharper_align_multiline_array_and_object_initializer`
- **What this controls:** Controls whether wrapped initializer elements align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_align_multiline_array_and_object_initializer = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_align_multiline_array_and_object_initializer = false`.

**Reason:** This setting controls the indentation or alignment of **array, object and collection initializer**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
StudentName student = new StudentName
                      {
                          FirstName = "John",
                          LastName = "Smith",
                          ID = 116
                      }
```

**false**

```csharp
StudentName student = new StudentName
{
    FirstName = "John",
    LastName = "Smith",
    ID = 116
}
```

### 39. Switch expressions

- **EditorConfig key names:** `csharp_align_multiline_switch_expression`, `resharper_csharp_align_multiline_switch_expression`, `align_multiline_switch_expression`, `resharper_align_multiline_switch_expression`
- **What this controls:** Controls whether wrapped switch-expression arms align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_align_multiline_switch_expression = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **switch expressions**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
var z = op switch {
            op.Add => x + y,
            op.Subtract => x - y,
            op.Multiply => x * y,
            op.Divide => x / y
        }
```

**false**

```csharp
var z = op switch {
    op.Add => x + y,
    op.Subtract => x - y,
    op.Multiply => x * y,
    op.Divide => x / y
}
```

### 40. Property patterns

- **EditorConfig key names:** `csharp_align_multiline_property_pattern`, `resharper_csharp_align_multiline_property_pattern`, `align_multiline_property_pattern`, `resharper_align_multiline_property_pattern`
- **What this controls:** Controls whether wrapped property-pattern subpatterns align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_align_multiline_property_pattern = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **property patterns**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
bool matches = sourceObject is MyType {
                                   Field1: 1,
                                   Field2: 2,
                               };
```

**false**

```csharp
bool matches = sourceObject is MyType {
    Field1: 1,
    Field2: 2,
};
```

### 41. List patterns and collection expressions

- **EditorConfig key names:** `csharp_align_multiline_list_pattern`, `resharper_csharp_align_multiline_list_pattern`, `align_multiline_list_pattern`, `resharper_align_multiline_list_pattern`
- **What this controls:** Controls whether wrapped list-pattern and collection-expression elements align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_align_multiline_list_pattern = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **list patterns and collection expressions**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
int[] collection = [
                       1,
                       2,
                       3
                   ];

var matches = collection is [
                                1,
                                > 0,
                                not 42
                            ];
```

**false**

```csharp
int[] collection = [
    1,
    2,
    3
];

var matches = collection is [
    1,
    > 0,
    not 42
];
```

### 42. Binary patterns

- **EditorConfig key names:** `csharp_align_multiline_binary_patterns`, `resharper_csharp_align_multiline_binary_patterns`, `align_multiline_binary_patterns`, `resharper_align_multiline_binary_patterns`
- **What this controls:** Controls whether wrapped binary-pattern alternatives align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_align_multiline_binary_patterns = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_align_multiline_binary_patterns = false`.

**Reason:** This setting controls the indentation or alignment of **binary patterns**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
var a = e is someOperand or operand2
                         or operand3
                         or operand4;
```

**false**

```csharp
var a = e is someOperand or operand2
    or operand3
    or operand4;
```

### 43. Outdent binary patterns

- **EditorConfig key names:** `csharp_outdent_binary_pattern_ops`, `resharper_csharp_outdent_binary_pattern_ops`, `outdent_binary_pattern_ops`, `resharper_outdent_binary_pattern_ops`
- **What this controls:** Controls whether a line-leading pattern operator is moved left of the continued pattern indentation.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_outdent_binary_pattern_ops = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **outdent binary patterns**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
{
    var a = e is
        someOperand
     or operand2
     or operand3
     or operand4;
    var b = e is someOperand
     or operand2
     or operand3
     or operand4;
}
```

**false**

```csharp
{
    var a = e is
        someOperand
        or operand2
        or operand3
        or operand4;
    var b = e is someOperand
        or operand2
        or operand3
        or operand4;
}
```

### 44. Anonymous method body

- **EditorConfig key names:** `csharp_indent_anonymous_method_block`, `resharper_csharp_indent_anonymous_method_block`, `indent_anonymous_method_block`, `resharper_indent_anonymous_method_block`
- **What this controls:** Controls whether wrapped the body of an anonymous method align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_indent_anonymous_method_block = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **anonymous method body**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
FooCall(delegate
        {
            DoSomething();
            return 0;
        });
```

**false**

```csharp
FooCall(delegate
{
    DoSomething();
    return 0;
});
```

### 45. Call arguments by '('

- **EditorConfig key names:** `csharp_align_first_arg_by_paren`, `resharper_csharp_align_first_arg_by_paren`, `align_first_arg_by_paren`, `resharper_align_first_arg_by_paren`
- **What this controls:** Controls whether wrapped call arguments relative to the opening parenthesis align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_align_first_arg_by_paren = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_align_first_arg_by_paren = false`.

**Reason:** This setting controls the indentation or alignment of **call arguments by '('**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
fooCall(
        firstParameter,
        secondParameter);
```

**false**

```csharp
fooCall(
    firstParameter,
    secondParameter);
```

### 46. Call arguments

- **EditorConfig key names:** `csharp_align_multiline_argument`, `resharper_csharp_align_multiline_argument`, `align_multiline_argument`, `resharper_align_multiline_argument`
- **What this controls:** Controls whether wrapped wrapped call arguments align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_align_multiline_argument = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_align_multiline_argument = false`.

**Reason:** This setting controls the indentation or alignment of **call arguments**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
fooCall(firstParameter,
        secondParameter);
```

**false**

```csharp
fooCall(firstParameter,
    secondParameter);
```

### 47. Tuple components

- **EditorConfig key names:** `csharp_align_tuple_components`, `resharper_csharp_align_tuple_components`, `align_tuple_components`, `resharper_align_tuple_components`
- **What this controls:** Controls whether wrapped tuple elements align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_align_tuple_components = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_align_tuple_components = false`.

**Reason:** This setting controls the indentation or alignment of **tuple components**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
var tuple = (firstParameter,
             secondParameter);
```

**false**

```csharp
var tuple = (firstParameter,
    secondParameter);
```

### 48. Other expressions

- **EditorConfig key names:** `csharp_align_multiline_expression`, `resharper_csharp_align_multiline_expression`, `align_multiline_expression`, `resharper_align_multiline_expression`
- **What this controls:** Controls whether wrapped other wrapped expressions align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_align_multiline_expression = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_align_multiline_expression = false`.

**Reason:** This setting controls the indentation or alignment of **other expressions**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
destination = source1
                  ? source2
                  : source3
```

**false**

```csharp
destination = source1
    ? source2
    : source3
```

### 49. Statement conditions inside parenthesis

- **EditorConfig key names:** `csharp_align_multiline_statement_conditions`, `resharper_csharp_align_multiline_statement_conditions`, `align_multiline_statement_conditions`, `resharper_align_multiline_statement_conditions`
- **What this controls:** Controls whether wrapped multiline conditions inside statement parentheses align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_align_multiline_statement_conditions = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_align_multiline_statement_conditions = false`.

**Reason:** Using the surrounding block’s normal indentation avoids an extra visual level when the syntax already shows the relationship.

**Preview: what each distinct option value produces**

**true**

```csharp
while (x is IMyInterface or
       IMyInterface2 or
       IMyInterface3
       {
           Prop1: 1,
           Prop2: 2
       })
{
    DoSomething();
}
```

**false**

```csharp
while (x is IMyInterface or
    IMyInterface2 or
    IMyInterface3
    {
        Prop1: 1,
        Prop2: 2
    })
{
    DoSomething();
}
```

### 50. 'for' statement header

- **EditorConfig key names:** `csharp_align_multiline_for_stmt`, `resharper_csharp_align_multiline_for_stmt`, `align_multiline_for_stmt`, `resharper_align_multiline_for_stmt`
- **What this controls:** Controls whether wrapped the initializer, condition, and iterator in a `for` header align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `ALIGN_MULTILINE_FOR_STMT = False`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Using the surrounding block’s normal indentation avoids an extra visual level when the syntax already shows the relationship.

**Preview: what each distinct option value produces**

**true — wrapped header clauses align to the first clause**

```csharp
for (var index = 0;
     index < itemCount;
     index++)
{
    Process(index);
}
```

**false — wrapped clauses use the standard continuation indent**

```csharp
for (var index = 0;
    index < itemCount;
    index++)
{
    Process(index);
}
```

### 51. Multiple declarations

- **EditorConfig key names:** `csharp_align_multiple_declaration`, `resharper_csharp_align_multiple_declaration`, `align_multiple_declaration`, `resharper_align_multiple_declaration`
- **What this controls:** Controls whether wrapped variables in a multiple-declarator statement align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `ALIGN_MULTIPLE_DECLARATION = False`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **multiple declarations**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
class C
{
    private int i = 0,
                j = 10;
}
```

**false**

```csharp
class C
{
    private int i = 0,
        j = 10;
}
```

### 52. Type parameters list

- **EditorConfig key names:** `csharp_align_multline_type_parameter_list`, `resharper_csharp_align_multline_type_parameter_list`, `align_multline_type_parameter_list`, `resharper_align_multline_type_parameter_list`
- **What this controls:** Controls whether wrapped generic type parameters align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `ALIGN_MULTLINE_TYPE_PARAMETER_LIST = False`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **type parameters list**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
class Class<T1,
            T2,
            T3>
{
}
```

**false**

```csharp
class Class<T1,
    T2,
    T3>
{
}
```

### 53. Type parameter constraints

- **EditorConfig key names:** `csharp_align_multline_type_parameter_constrains`, `resharper_csharp_align_multline_type_parameter_constrains`, `align_multline_type_parameter_constrains`, `resharper_align_multline_type_parameter_constrains`
- **What this controls:** Controls whether wrapped `where` constraints align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `ALIGN_MULTLINE_TYPE_PARAMETER_CONSTRAINS = False`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **type parameter constraints**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
class C<T1, T2> where T1 : I1
                where T2 : I1
{
}
```

**false**

```csharp
class C<T1, T2> where T1 : I1
    where T2 : I1
{
}
```

### 54. Outdent commas

- **EditorConfig key names:** `csharp_outdent_commas`, `resharper_csharp_outdent_commas`, `outdent_commas`, `resharper_outdent_commas`
- **What this controls:** Controls whether a line-leading comma is moved left of the continued list-item indentation.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_outdent_commas = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **outdent commas**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
class Class<
    T1
  , T3> :
    Base
  , SomeInterface
{
    void fooCall(
        int firstParameter
      , int secondParameter)
    {
        fooCall(
            firstParameter
          , secondParameter);
    }
}
```

**false**

```csharp
class Class<
    T1
    , T3> :
    Base
    , SomeInterface
{
    void fooCall(
        int firstParameter
        , int secondParameter)
    {
        fooCall(
            firstParameter
            , secondParameter);
    }
}
```

### 55. Align multiline comments with asterisks

- **EditorConfig key names:** `csharp_align_multiline_comments`, `resharper_csharp_align_multiline_comments`, `align_multiline_comments`, `resharper_align_multiline_comments`
- **What this controls:** Controls whether the leading `*` characters in a multiline comment line up vertically.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_align_multiline_comments = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_align_multiline_comments = true`.

**Reason:** Alignment can make a short group easier to compare side by side; keep it only where the preview improves scanning without creating fragile whitespace columns.

**Preview: what each distinct option value produces**

**true**

```csharp
DoSomething(); /* This is
                * badly aligned
                * comment
                */
```

**false**

```csharp
DoSomething(); /* This is
   * badly aligned
   * comment
 */
```

### 56. How to indent raw string literals

- **EditorConfig key names:** `csharp_indent_raw_literal_string`, `resharper_csharp_indent_raw_literal_string`, `indent_raw_literal_string`, `resharper_indent_raw_literal_string`
- **What this controls:** Selects whether multiline raw-string contents align with the opening delimiter, the closing delimiter, or their surrounding code.
- **Documented choices:** Align (EditorConfig value: `align`); Indent to previous line (EditorConfig value: `indent`); Do not change (EditorConfig value: `do_not_change`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_indent_raw_literal_string = indent`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **how to indent raw string literals**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**Align**

```csharp
string x = """
           Some literal text
             with indents
           or without
           """;
```

**Indent to previous line**

```csharp
string x = """
    Some literal text
      with indents
    or without
    """;
```

**Do not change**

```csharp
string x = """
      Some literal text
        with indents
      or without
      """;
```

### 57. Fix column alignment in adjacent lines

- **EditorConfig key names:** `csharp_int_align_fix_in_adjacent`, `resharper_csharp_int_align_fix_in_adjacent`, `int_align_fix_in_adjacent`, `resharper_int_align_fix_in_adjacent`
- **What this controls:** Controls whether ReSharper normalizes column spacing across adjacent lines that contain corresponding assignments or initializers.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_int_align_fix_in_adjacent = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Avoiding column alignment prevents unrelated lines from changing together when an identifier grows and keeps indentation tied to syntax rather than character counts.

**Preview: what each distinct option value produces**

**true — align assignment operators in adjacent declarations**

```csharp
var id        = customer.Id;
var timestamp = customer.Timestamp;
```

**false — do not adjust adjacent declarations solely to line up columns**

```csharp
var id = customer.Id;
var timestamp = customer.Timestamp;
```

### 58. Fields and constants

- **EditorConfig key names:** `csharp_int_align_fields`, `resharper_csharp_int_align_fields`, `csharp_int_align`, `resharper_csharp_int_align`, `int_align_fields`, `resharper_int_align_fields`, `int_align`, `resharper_int_align`
- **What this controls:** Controls whether wrapped field and constant declarations align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_int_align_fields = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **fields and constants**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
class C
{
    [Attr]        private string    x     = "x";
    [Attr(2)]     public  SomeClass xxxxx = "xxxxx";
    [Attr, Attr3] private string    xxx;
}
```

**false**

```csharp
class C
{
    [Attr] private string x = "x";
    [Attr(2)] public SomeClass xxxxx = "xxxxx";
    [Attr, Attr3] private string xxx;
}
```

### 59. Properties and events

- **EditorConfig key names:** `csharp_int_align_properties`, `resharper_csharp_int_align_properties`, `csharp_int_align`, `resharper_csharp_int_align`, `int_align_properties`, `resharper_int_align_properties`, `int_align`, `resharper_int_align`
- **What this controls:** Controls whether wrapped property and event declarations align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_int_align_properties = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **properties and events**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
class C
{
    [Attr]        private string    x      { get; set; } = "x";
    [Attr(2)]     public  SomeClass xxxxx  { get; set; } = SomeClass.Default;
    [Attr, Attr3] private string    xxx    { get; }
    [Attr]        private string    x2     => "x";
    [Attr(2)]     public  SomeClass xxxxx2 => "xxxxx";
    [Attr, Attr3] private string    xxx2   => "xxx";
}
```

**false**

```csharp
class C
{
    [Attr] private string x { get; set; } = "x";
    [Attr(2)] public SomeClass xxxxx { get; set; } = SomeClass.Default;
    [Attr, Attr3] private string xxx { get; }
    [Attr] private string x2 => "x";
    [Attr(2)] public SomeClass xxxxx2 => "xxxxx";
    [Attr, Attr3] private string xxx2 => "xxx";
}
```

### 60. Simple methods, operators, delegates

- **EditorConfig key names:** `csharp_int_align_methods`, `resharper_csharp_int_align_methods`, `csharp_int_align`, `resharper_csharp_int_align`, `int_align_methods`, `resharper_int_align_methods`, `int_align`, `resharper_int_align`
- **What this controls:** Controls whether wrapped method, operator, and delegate declarations align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_int_align_methods = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **simple methods, operators, delegates**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
class C
{
    [Attr]        private string    x(int p)         { return "x" + p; };
    [Attr(2)]     public  SomeClass xxxxx(string b)  { return b.ToSomeClass(); }
    [Attr, Attr3] private string    xxx()            { return null; }
    [Attr]        private string    x2(int p)        => "x" + p;
    [Attr(2)]     public  SomeClass xxxxx2(string b) => b.ToSomeClass();
    [Attr, Attr3] private string    xxx()            => null;
}
```

**false**

```csharp
class C
{
    [Attr] private string x(int p) { return "x" + p; };
    [Attr(2)] public SomeClass xxxxx(string b) { return b.ToSomeClass(); }
    [Attr, Attr3] private string xxx() { return null; }
    [Attr] private string x2(int p) => "x" + p;
    [Attr(2)] public SomeClass xxxxx2(string b) => b.ToSomeClass();
    [Attr, Attr3] private string xxx() => null;
}
```

### 61. Multiline method signature

- **EditorConfig key names:** `csharp_int_align_parameters`, `resharper_csharp_int_align_parameters`, `csharp_int_align`, `resharper_csharp_int_align`, `int_align_parameters`, `resharper_int_align_parameters`, `int_align`, `resharper_int_align`
- **What this controls:** Controls whether wrapped parameters in a multiline method signature align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_int_align_parameters = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **multiline method signature**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
void MyMethod(
    [Attr, Attr3] string    xxx,
    [Attr]        string    x     = "x",
    [Attr(2)]     SomeClass xxxxx = "xxxxx")
{
}
```

**false**

```csharp
void MyMethod(
    [Attr, Attr3] string xxx,
    [Attr] string x = "x",
    [Attr(2)] SomeClass xxxxx = "xxxxx")
{
}
```

### 62. Variables and local constants

- **EditorConfig key names:** `csharp_int_align_variables`, `resharper_csharp_int_align_variables`, `csharp_int_align`, `resharper_csharp_int_align`, `int_align_variables`, `resharper_int_align_variables`, `int_align`, `resharper_int_align`
- **What this controls:** Controls whether wrapped local variable and constant declarations align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_int_align_variables = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **variables and local constants**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
{
    var x     = 1;
    var xxxxx = 2;
    var xxx   = 2;
}
```

**false**

```csharp
{
    var x = 1;
    var xxxxx = 2;
    var xxx = 2;
}
```

### 63. Other assignments and initializers

- **EditorConfig key names:** `csharp_int_align_assignments`, `resharper_csharp_int_align_assignments`, `csharp_int_align`, `resharper_csharp_int_align`, `int_align_assignments`, `resharper_int_align_assignments`, `int_align`, `resharper_int_align`
- **What this controls:** Controls whether wrapped other assignments and initializer expressions align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_int_align_assignments = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **other assignments and initializers**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
{
    x     = 1;
    xxxxx = 2;
    xxx   = 2;
}
```

**false**

```csharp
{
    x = 1;
    xxxxx = 2;
    xxx = 2;
}
```

### 64. Property patterns

- **EditorConfig key names:** `csharp_int_align_property_patterns`, `resharper_csharp_int_align_property_patterns`, `csharp_int_align`, `resharper_csharp_int_align`, `int_align_property_patterns`, `resharper_int_align_property_patterns`, `int_align`, `resharper_int_align`
- **What this controls:** Controls whether wrapped property-pattern subpatterns align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_int_align_property_patterns = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **property patterns**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
bool matches = sourceObject is MyType
{
    FShort       : 1,
    FieldLongLong: 2,
};
```

**false**

```csharp
bool matches = sourceObject is MyType
{
    FShort: 1,
    FieldLongLong: 2,
};
```

### 65. Nested ternary operators

- **EditorConfig key names:** `csharp_int_align_nested_ternary`, `resharper_csharp_int_align_nested_ternary`, `csharp_int_align`, `resharper_csharp_int_align`, `int_align_nested_ternary`, `resharper_int_align_nested_ternary`, `int_align`, `resharper_int_align`
- **What this controls:** Controls whether wrapped nested conditional (`?:`) expressions align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_int_align_nested_ternary = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Using the surrounding block’s normal indentation avoids an extra visual level when the syntax already shows the relationship.

**Preview: what each distinct option value produces**

**true**

```csharp
var x =
    y == "a"    ? 1 :
    y == "aaaa" ? 4 :
    y == "aa"   ? 2 :
                  0;
```

**false**

```csharp
var x =
    y == "a" ? 1 :
    y == "aaaa" ? 4 :
    y == "aa" ? 2 :
    0;
```

### 66. Invocations of the same method

- **EditorConfig key names:** `csharp_int_align_invocations`, `resharper_csharp_int_align_invocations`, `csharp_int_align`, `resharper_csharp_int_align`, `int_align_invocations`, `resharper_int_align_invocations`, `int_align`, `resharper_int_align`
- **What this controls:** Controls whether wrapped consecutive calls to the same method align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_int_align_invocations = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **invocations of the same method**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
[Attr("x",               1234567)]
[Attr("xxxxx",           1)]
[Attr(MyEnum.MyConstant, 124)]
void MyMethod()
{
    CallMe("x",               1234567);
    CallMe("xxxxx",           1);
    CallMe(MyEnum.MyConstant, 124);
}
```

**false**

```csharp
[Attr("x", 1234567)]
[Attr("xxxxx", 1)]
[Attr(MyEnum.MyConstant, 124)]
void MyMethod()
{
    CallMe("x", 1234567);
    CallMe("xxxxx", 1);
    CallMe(MyEnum.MyConstant, 124);
}
```

### 67. Binary expressions

- **EditorConfig key names:** `csharp_int_align_binary_expressions`, `resharper_csharp_int_align_binary_expressions`, `csharp_int_align`, `resharper_csharp_int_align`, `int_align_binary_expressions`, `resharper_int_align_binary_expressions`, `int_align`, `resharper_int_align`
- **What this controls:** Controls whether wrapped binary-expression operands align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_int_align_binary_expressions = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **binary expressions**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
if (
    zzz                             ||
    someCondition && otherCondition ||
    aa            && bb             ||
    x       == "a"                  ||
    xxxxxxx != "aaaa"               ||
    xx      > "aa")
{
    DoSomething();
}
```

**false**

```csharp
if (
    zzz ||
    someCondition && otherCondition ||
    aa && bb ||
    x == "a" ||
    xxxxxxx != "aaaa" ||
    xx > "aa")
{
    DoSomething();
}
```

### 68. End comments

- **EditorConfig key names:** `csharp_int_align_comments`, `resharper_csharp_int_align_comments`, `csharp_int_align`, `resharper_csharp_int_align`, `int_align_comments`, `resharper_int_align_comments`, `int_align`, `resharper_int_align`
- **What this controls:** Controls whether wrapped trailing end-of-line comments align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_int_align_comments = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **end comments**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
{
    DoSomething();       // I'm
    var y = 6;           // forced
    while (y > 0) y--;   // to
    DoSomethingElse();   /* document */
    var z = 10;          /* my code */
    while (z < 100) z++; /* profusely */
}
```

**false**

```csharp
{
    DoSomething(); // I'm
    var y = 6; // forced
    while (y > 0) y--; // to
    DoSomethingElse(); /* document */
    var z = 10; /* my code */
    while (z < 100) z++; /* profusely */
}
```

### 69. Simple switch sections

- **EditorConfig key names:** `csharp_int_align_switch_sections`, `resharper_csharp_int_align_switch_sections`, `csharp_int_align`, `resharper_csharp_int_align`, `int_align_switch_sections`, `resharper_int_align_switch_sections`, `int_align`, `resharper_int_align`
- **What this controls:** Controls whether wrapped statements in switch sections align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_int_align_switch_sections = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **simple switch sections**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
switch (op)
{
    case op.Add:      return x + y;
    case op.Subtract: return x - y;
    case op.Multiply: return x * y;
    case op.Divide:   return x / y;
}
```

**false**

```csharp
switch (op)
{
    case op.Add: return x + y;
    case op.Subtract: return x - y;
    case op.Multiply: return x * y;
    case op.Divide: return x / y;
}
```

### 70. Switch expressions

- **EditorConfig key names:** `csharp_int_align_switch_expressions`, `resharper_csharp_int_align_switch_expressions`, `csharp_int_align`, `resharper_csharp_int_align`, `int_align_switch_expressions`, `resharper_int_align_switch_expressions`, `int_align`, `resharper_int_align`
- **What this controls:** Controls whether wrapped switch-expression arms align with their first item or use the standard continuation indent.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_int_align_switch_expressions = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This setting controls the indentation or alignment of **switch expressions**. The selected preview keeps indentation tied to syntax and avoids whitespace that shifts when names grow.

**Preview: what each distinct option value produces**

**true**

```csharp
var z = op switch
{
    op.Add      => x + y,
    op.Subtract => x - y,
    op.Multiply => x * y,
    op.Divide   => x / y
}
```

**false**

```csharp
var z = op switch
{
    op.Add => x + y,
    op.Subtract => x - y,
    op.Multiply => x * y,
    op.Divide => x / y
}
```
