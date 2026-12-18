# ReSharper C# settings: Spaces

**Documented settings:** 105\
**Official reference:** [Spaces](https://www.jetbrains.com/help/resharper/EditorConfig_CSHARP_SpacesPageSchema.html)

Each entry gives the setting's EditorConfig key names, what it controls, its documented choices, the value the template pins (or that it isn't pinned), a recommendation with its reason, and a preview of each choice. Synonymous EditorConfig spellings are grouped under one choice, and numeric settings use representative values. The previews explain the setting; they weren't each produced by running ReSharper's cleanup.

### 1. Extra spaces inside

- **EditorConfig key names:** `csharp_extra_spaces`, `resharper_csharp_extra_spaces`, `extra_spaces`, `resharper_extra_spaces`
- **What this controls:** Sets whether extra consecutive spaces or tabs inside C# expressions are removed or preserved; this is separate from the single spaces required around operators and keywords.
- **Documented choices:** Remove all extra spaces (EditorConfig value: `remove_all`); Leave extra tabs (EditorConfig value: `leave_tabs`); Leave multiple extra spaces (EditorConfig value: `leave_multiple`); Leave all extra spaces and tabs (EditorConfig value: `leave_all`)
- **Current template value:** `resharper_csharp_extra_spaces = remove_all` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_extra_spaces = remove_all`.

**Reason:** Removing extra internal spaces prevents manual column alignment from drifting as names change and gives the formatter one predictable spacing shape.

**Preview: what each distinct option value produces**

**Remove all extra spaces**

Before formatting:

```csharp
{
  var x   = foo ( 5         ) ; 
  var xx  = foo ( 5 + 6     ) ; 
  var xxx = foo ( 5 + 6 + 7 ) ; 
  var tab	=	foo	(	5	)	;	
  var tabx	=	foo	(	5	+	6	)	;	
  var tabxx	=	foo	(	5	+	6	+	7	)	;	
}
```

After formatting:

```csharp
{
    var x = foo(5);
    var xx = foo(5 + 6);
    var xxx = foo(5 + 6 + 7);
    var tab = foo(5);
    var tabx = foo(5 + 6);
    var tabxx = foo(5 + 6 + 7);
}
```

**Leave extra tabs**

Before formatting:

```csharp
{
  var x   = foo ( 5         ) ; 
  var xx  = foo ( 5 + 6     ) ; 
  var xxx = foo ( 5 + 6 + 7 ) ; 
  var tab	=	foo	(	5	)	;	
  var tabx	=	foo	(	5	+	6	)	;	
  var tabxx	=	foo	(	5	+	6	+	7	)	;	
}
```

After formatting:

```csharp
{
    var x = foo(5);
    var xx = foo(5 + 6);
    var xxx = foo(5 + 6 + 7);
    var tab	=	foo	(	5	)	;
    var tabx	=	foo	(	5	+	6	)	;
    var tabxx	=	foo	(	5	+	6	+	7	)	;
}
```

**Leave multiple extra spaces**

Before formatting:

```csharp
{
  var x   = foo ( 5         ) ; 
  var xx  = foo ( 5 + 6     ) ; 
  var xxx = foo ( 5 + 6 + 7 ) ; 
  var tab	=	foo	(	5	)	;	
  var tabx	=	foo	(	5	+	6	)	;	
  var tabxx	=	foo	(	5	+	6	+	7	)	;	
}
```

After formatting:

```csharp
{
    var x   = foo(5         );
    var xx  = foo(5 + 6     );
    var xxx = foo(5 + 6 + 7);
    var tab = foo(5);
    var tabx = foo(5 + 6);
    var tabxx = foo(5 + 6 + 7);
}
```

**Leave all extra spaces and tabs**

Before formatting:

```csharp
{
  var x   = foo ( 5         ) ; 
  var xx  = foo ( 5 + 6     ) ; 
  var xxx = foo ( 5 + 6 + 7 ) ; 
  var tab	=	foo	(	5	)	;	
  var tabx	=	foo	(	5	+	6	)	;	
  var tabxx	=	foo	(	5	+	6	+	7	)	;	
}
```

After formatting:

```csharp
{
    var x   = foo ( 5         ) ;
    var xx  = foo ( 5 + 6     ) ;
    var xxx = foo ( 5 + 6 + 7 ) ;
    var tab	=	foo	(	5	)	;
    var tabx	=	foo	(	5	+	6	)	;
    var tabxx	=	foo	(	5	+	6	+	7	)	;
}
```

### 2. 'if' parentheses

- **EditorConfig key names:** `csharp_space_after_keywords_in_control_flow_statements`, `resharper_csharp_space_after_keywords_in_control_flow_statements`, `csharp_space_before_if_parentheses`, `resharper_csharp_space_before_if_parentheses`, `space_before_if_parentheses`, `resharper_space_before_if_parentheses`, `space_after_keywords_in_control_flow_statements`, `resharper_space_after_keywords_in_control_flow_statements`
- **What this controls:** Sets whether a space separates the `if` keyword from the opening parenthesis that follows it, for example `if (` versus `if(`.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_after_keywords_in_control_flow_statements = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_after_keywords_in_control_flow_statements = true`.

**Reason:** A space between `if`, `while`, or another control-flow keyword and its opening parenthesis makes the keyword and condition visually distinct.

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
if(condition)
{
    foo();
}
else
{
    foo();
}
```

### 3. 'while' parentheses

- **EditorConfig key names:** `csharp_space_after_keywords_in_control_flow_statements`, `resharper_csharp_space_after_keywords_in_control_flow_statements`, `csharp_space_before_while_parentheses`, `resharper_csharp_space_before_while_parentheses`, `space_before_while_parentheses`, `resharper_space_before_while_parentheses`, `space_after_keywords_in_control_flow_statements`, `resharper_space_after_keywords_in_control_flow_statements`
- **What this controls:** Sets whether a space separates the `while` keyword from the opening parenthesis that follows it, for example `while (` versus `while(`.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_after_keywords_in_control_flow_statements = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_after_keywords_in_control_flow_statements = true`.

**Reason:** A space between `if`, `while`, or another control-flow keyword and its opening parenthesis makes the keyword and condition visually distinct.

**Preview: what each distinct option value produces**

**true**

```csharp
while (condition)
{
    do
    {
        foo();
    } while (condition);
}
```

**false**

```csharp
while(condition)
{
    do
    {
        foo();
    } while(condition);
}
```

### 4. 'catch' parentheses

- **EditorConfig key names:** `csharp_space_after_keywords_in_control_flow_statements`, `resharper_csharp_space_after_keywords_in_control_flow_statements`, `csharp_space_before_catch_parentheses`, `resharper_csharp_space_before_catch_parentheses`, `space_before_catch_parentheses`, `resharper_space_before_catch_parentheses`, `space_after_keywords_in_control_flow_statements`, `resharper_space_after_keywords_in_control_flow_statements`
- **What this controls:** Sets whether a space separates the `catch` keyword from the opening parenthesis that follows it, for example `catch (` versus `catch(`.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_after_keywords_in_control_flow_statements = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_after_keywords_in_control_flow_statements = true`.

**Reason:** A space between `if`, `while`, or another control-flow keyword and its opening parenthesis makes the keyword and condition visually distinct.

**Preview: what each distinct option value produces**

**true**

```csharp
try
{
    foo();
}
catch (Exception e)
{
}
```

**false**

```csharp
try
{
    foo();
}
catch(Exception e)
{
}
```

### 5. 'switch' parentheses

- **EditorConfig key names:** `csharp_space_after_keywords_in_control_flow_statements`, `resharper_csharp_space_after_keywords_in_control_flow_statements`, `csharp_space_before_switch_parentheses`, `resharper_csharp_space_before_switch_parentheses`, `space_before_switch_parentheses`, `resharper_space_before_switch_parentheses`, `space_after_keywords_in_control_flow_statements`, `resharper_space_after_keywords_in_control_flow_statements`
- **What this controls:** Sets whether a space separates the `switch` keyword from the opening parenthesis that follows it, for example `switch (` versus `switch(`.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_after_keywords_in_control_flow_statements = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_after_keywords_in_control_flow_statements = true`.

**Reason:** A space between `if`, `while`, or another control-flow keyword and its opening parenthesis makes the keyword and condition visually distinct.

**Preview: what each distinct option value produces**

**true**

```csharp
switch (expr)
{
    case 0:
        break;
}
```

**false**

```csharp
switch(expr)
{
    case 0:
        break;
}
```

### 6. 'for' parentheses

- **EditorConfig key names:** `csharp_space_after_keywords_in_control_flow_statements`, `resharper_csharp_space_after_keywords_in_control_flow_statements`, `csharp_space_before_for_parentheses`, `resharper_csharp_space_before_for_parentheses`, `space_before_for_parentheses`, `resharper_space_before_for_parentheses`, `space_after_keywords_in_control_flow_statements`, `resharper_space_after_keywords_in_control_flow_statements`
- **What this controls:** Sets whether a space separates the `for` keyword from the opening parenthesis that follows it, for example `for (` versus `for(`.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_after_keywords_in_control_flow_statements = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_after_keywords_in_control_flow_statements = true`.

**Reason:** A space between `if`, `while`, or another control-flow keyword and its opening parenthesis makes the keyword and condition visually distinct.

**Preview: what each distinct option value produces**

**true**

```csharp
for (int i = 0; i < 10; i++)
{
    foo();
}
```

**false**

```csharp
for(int i = 0; i < 10; i++)
{
    foo();
}
```

### 7. 'foreach' parentheses

- **EditorConfig key names:** `csharp_space_after_keywords_in_control_flow_statements`, `resharper_csharp_space_after_keywords_in_control_flow_statements`, `csharp_space_before_foreach_parentheses`, `resharper_csharp_space_before_foreach_parentheses`, `space_before_foreach_parentheses`, `resharper_space_before_foreach_parentheses`, `space_after_keywords_in_control_flow_statements`, `resharper_space_after_keywords_in_control_flow_statements`
- **What this controls:** Sets whether a space separates the `foreach` keyword from the opening parenthesis that follows it, for example `foreach (` versus `foreach(`.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_after_keywords_in_control_flow_statements = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_after_keywords_in_control_flow_statements = true`.

**Reason:** A space between `if`, `while`, or another control-flow keyword and its opening parenthesis makes the keyword and condition visually distinct.

**Preview: what each distinct option value produces**

**true**

```csharp
foreach (object o in collection)
{
    foo();
}
```

**false**

```csharp
foreach(object o in collection)
{
    foo();
}
```

### 8. 'using' parentheses

- **EditorConfig key names:** `csharp_space_after_keywords_in_control_flow_statements`, `resharper_csharp_space_after_keywords_in_control_flow_statements`, `csharp_space_before_using_parentheses`, `resharper_csharp_space_before_using_parentheses`, `space_before_using_parentheses`, `resharper_space_before_using_parentheses`, `space_after_keywords_in_control_flow_statements`, `resharper_space_after_keywords_in_control_flow_statements`
- **What this controls:** Sets whether a space separates the `using` keyword from the opening parenthesis that follows it, for example `using (` versus `using(`.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_after_keywords_in_control_flow_statements = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_after_keywords_in_control_flow_statements = true`.

**Reason:** A space between `if`, `while`, or another control-flow keyword and its opening parenthesis makes the keyword and condition visually distinct.

**Preview: what each distinct option value produces**

**true**

```csharp
using (C c = new C())
{
    foo();
}
```

**false**

```csharp
using(C c = new C())
{
    foo();
}
```

### 9. 'lock' parentheses

- **EditorConfig key names:** `csharp_space_after_keywords_in_control_flow_statements`, `resharper_csharp_space_after_keywords_in_control_flow_statements`, `csharp_space_before_lock_parentheses`, `resharper_csharp_space_before_lock_parentheses`, `space_before_lock_parentheses`, `resharper_space_before_lock_parentheses`, `space_after_keywords_in_control_flow_statements`, `resharper_space_after_keywords_in_control_flow_statements`
- **What this controls:** Sets whether a space separates the `lock` keyword from the opening parenthesis that follows it, for example `lock (` versus `lock(`.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_after_keywords_in_control_flow_statements = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_after_keywords_in_control_flow_statements = true`.

**Reason:** A space between `if`, `while`, or another control-flow keyword and its opening parenthesis makes the keyword and condition visually distinct.

**Preview: what each distinct option value produces**

**true**

```csharp
lock (this)
{
    foo();
}
```

**false**

```csharp
lock(this)
{
    foo();
}
```

### 10. 'fixed' parentheses

- **EditorConfig key names:** `csharp_space_after_keywords_in_control_flow_statements`, `resharper_csharp_space_after_keywords_in_control_flow_statements`, `csharp_space_before_fixed_parentheses`, `resharper_csharp_space_before_fixed_parentheses`, `space_before_fixed_parentheses`, `resharper_space_before_fixed_parentheses`, `space_after_keywords_in_control_flow_statements`, `resharper_space_after_keywords_in_control_flow_statements`
- **What this controls:** Sets whether a space separates the `fixed` keyword from the opening parenthesis that follows it, for example `fixed (` versus `fixed(`.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_after_keywords_in_control_flow_statements = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_after_keywords_in_control_flow_statements = true`.

**Reason:** A space between `if`, `while`, or another control-flow keyword and its opening parenthesis makes the keyword and condition visually distinct.

**Preview: what each distinct option value produces**

**true**

```csharp
fixed (int* fib = new int[1])
{
    foo();
}
```

**false**

```csharp
fixed(int* fib = new int[1])
{
    foo();
}
```

### 11. Method call parentheses

- **EditorConfig key names:** `csharp_space_between_method_call_name_and_opening_parenthesis`, `resharper_csharp_space_between_method_call_name_and_opening_parenthesis`, `csharp_space_before_method_call_parentheses`, `resharper_csharp_space_before_method_call_parentheses`, `space_before_method_call_parentheses`, `resharper_space_before_method_call_parentheses`, `space_between_method_call_name_and_opening_parenthesis`, `resharper_space_between_method_call_name_and_opening_parenthesis`
- **What this controls:** Sets whether spaces appear just inside parentheses used by method call parentheses.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_between_method_call_name_and_opening_parenthesis = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_between_method_call_name_and_opening_parenthesis = false`.

**Reason:** Keeping the method call parentheses delimiter attached to the preceding token avoids whitespace before punctuation that conventionally closes or introduces a construct.

**Preview: what each distinct option value produces**

**true**

```csharp
void Method()
{
    foo1 ("string", true);
    foo2();
}
```

**false**

```csharp
void Method()
{
    foo1("string", true);
    foo2();
}
```

### 12. Method call empty parentheses

- **EditorConfig key names:** `csharp_space_between_method_call_name_and_opening_parenthesis`, `resharper_csharp_space_between_method_call_name_and_opening_parenthesis`, `csharp_space_before_empty_method_call_parentheses`, `resharper_csharp_space_before_empty_method_call_parentheses`, `space_before_empty_method_call_parentheses`, `resharper_space_before_empty_method_call_parentheses`, `space_between_method_call_name_and_opening_parenthesis`, `resharper_space_between_method_call_name_and_opening_parenthesis`
- **What this controls:** Sets whether a space appears between empty parentheses in method call empty parentheses.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_between_method_call_name_and_opening_parenthesis = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_between_method_call_name_and_opening_parenthesis = false`.

**Reason:** Keeping the method call empty parentheses delimiter attached to the preceding token avoids whitespace before punctuation that conventionally closes or introduces a construct.

**Preview: what each distinct option value produces**

**true**

```csharp
void Method()
{
    foo1("string", true);
    foo2 ();
}
```

**false**

```csharp
void Method()
{
    foo1("string", true);
    foo2();
}
```

### 13. Method declaration parentheses

- **EditorConfig key names:** `csharp_space_between_method_declaration_name_and_open_parenthesis`, `resharper_csharp_space_between_method_declaration_name_and_open_parenthesis`, `csharp_space_before_method_parentheses`, `resharper_csharp_space_before_method_parentheses`, `space_before_method_parentheses`, `resharper_space_before_method_parentheses`, `space_between_method_declaration_name_and_open_parenthesis`, `resharper_space_between_method_declaration_name_and_open_parenthesis`
- **What this controls:** Sets whether spaces appear just inside parentheses used by method declaration parentheses.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_between_method_declaration_name_and_open_parenthesis = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_between_method_declaration_name_and_open_parenthesis = false`.

**Reason:** Keeping the method declaration parentheses delimiter attached to the preceding token avoids whitespace before punctuation that conventionally closes or introduces a construct.

**Preview: what each distinct option value produces**

**true**

```csharp
class C
{
    public abstract void Method1 (string str);
    public abstract void Method2();
}
```

**false**

```csharp
class C
{
    public abstract void Method1(string str);
    public abstract void Method2();
}
```

### 14. Method declaration empty parentheses

- **EditorConfig key names:** `csharp_space_between_method_declaration_name_and_open_parenthesis`, `resharper_csharp_space_between_method_declaration_name_and_open_parenthesis`, `csharp_space_before_empty_method_parentheses`, `resharper_csharp_space_before_empty_method_parentheses`, `space_before_empty_method_parentheses`, `resharper_space_before_empty_method_parentheses`, `space_between_method_declaration_name_and_open_parenthesis`, `resharper_space_between_method_declaration_name_and_open_parenthesis`
- **What this controls:** Sets whether a space appears between empty parentheses in method declaration empty parentheses.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_between_method_declaration_name_and_open_parenthesis = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_between_method_declaration_name_and_open_parenthesis = false`.

**Reason:** Keeping the method declaration empty parentheses delimiter attached to the preceding token avoids whitespace before punctuation that conventionally closes or introduces a construct.

**Preview: what each distinct option value produces**

**true**

```csharp
class C
{
    public abstract void Method1(string str);
    public abstract void Method2 ();
}
```

**false**

```csharp
class C
{
    public abstract void Method1(string str);
    public abstract void Method2();
}
```

### 15. 'typeof' parentheses

- **EditorConfig key names:** `csharp_space_before_typeof_parentheses`, `resharper_csharp_space_before_typeof_parentheses`, `space_before_typeof_parentheses`, `resharper_space_before_typeof_parentheses`
- **What this controls:** Sets whether a space separates the `typeof` keyword from the opening parenthesis that follows it, for example `typeof (` versus `typeof(`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_before_typeof_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping the 'typeof' parentheses delimiter attached to the preceding token avoids whitespace before punctuation that conventionally closes or introduces a construct.

**Preview: what each distinct option value produces**

**true**

```csharp
Type t = typeof (bool);
```

**false**

```csharp
Type t = typeof(bool);
```

### 16. 'default' parentheses

- **EditorConfig key names:** `csharp_space_before_default_parentheses`, `resharper_csharp_space_before_default_parentheses`, `space_before_default_parentheses`, `resharper_space_before_default_parentheses`
- **What this controls:** Sets whether a space separates the `default` keyword from the opening parenthesis that follows it, for example `default (` versus `default(`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_before_default_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping the 'default' parentheses delimiter attached to the preceding token avoids whitespace before punctuation that conventionally closes or introduces a construct.

**Preview: what each distinct option value produces**

**true**

```csharp
return default (int);
```

**false**

```csharp
return default(int);
```

### 17. 'checked' and 'unchecked' parentheses

- **EditorConfig key names:** `csharp_space_before_checked_parentheses`, `resharper_csharp_space_before_checked_parentheses`, `space_before_checked_parentheses`, `resharper_space_before_checked_parentheses`
- **What this controls:** Sets whether a space separates the `checked`/`unchecked` keyword from the opening parenthesis that follows it, for example `checked (` versus `checked(`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_before_checked_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping the 'checked' and 'unchecked' parentheses delimiter attached to the preceding token avoids whitespace before punctuation that conventionally closes or introduces a construct.

**Preview: what each distinct option value produces**

**true**

```csharp
return checked (100000 * 10000) + unchecked (10000 * 10000);
```

**false**

```csharp
return checked(100000 * 10000) + unchecked(10000 * 10000);
```

### 18. 'sizeof' parentheses

- **EditorConfig key names:** `csharp_space_before_sizeof_parentheses`, `resharper_csharp_space_before_sizeof_parentheses`, `space_before_sizeof_parentheses`, `resharper_space_before_sizeof_parentheses`
- **What this controls:** Sets whether a space separates the `sizeof` keyword from the opening parenthesis that follows it, for example `sizeof (` versus `sizeof(`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_before_sizeof_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping the 'sizeof' parentheses delimiter attached to the preceding token avoids whitespace before punctuation that conventionally closes or introduces a construct.

**Preview: what each distinct option value produces**

**true**

```csharp
int size = sizeof (bool);
```

**false**

```csharp
int size = sizeof(bool);
```

### 19. 'nameof' parentheses

- **EditorConfig key names:** `csharp_space_before_nameof_parentheses`, `resharper_csharp_space_before_nameof_parentheses`, `space_before_nameof_parentheses`, `resharper_space_before_nameof_parentheses`
- **What this controls:** Sets whether a space separates the `nameof` keyword from the opening parenthesis that follows it, for example `nameof (` versus `nameof(`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_before_nameof_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping the 'nameof' parentheses delimiter attached to the preceding token avoids whitespace before punctuation that conventionally closes or introduces a construct.

**Preview: what each distinct option value produces**

**true**

```csharp
return nameof (myField);
```

**false**

```csharp
return nameof(myField);
```

### 20. 'new' parentheses

- **EditorConfig key names:** `csharp_space_before_new_parentheses`, `resharper_csharp_space_before_new_parentheses`, `space_before_new_parentheses`, `resharper_space_before_new_parentheses`
- **What this controls:** Sets whether a space separates the `new` keyword from the opening parenthesis that follows it, for example `new (` versus `new(`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_before_new_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping the 'new' parentheses delimiter attached to the preceding token avoids whitespace before punctuation that conventionally closes or introduces a construct.

**Preview: what each distinct option value produces**

**true**

```csharp
List<int> x = new ();
```

**false**

```csharp
List<int> x = new();
```

### 21. Between keyword and expression

- **EditorConfig key names:** `csharp_space_between_keyword_and_expression`, `resharper_csharp_space_between_keyword_and_expression`, `space_between_keyword_and_expression`, `resharper_space_between_keyword_and_expression`
- **What this controls:** Sets whether a space separates a control or return keyword from the expression that follows, as in `return value;`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_between_keyword_and_expression = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** The selected value controls whether the two parts named by between keyword and expression are visibly separated or remain attached as one C# construct.

**Preview: what each distinct option value produces**

**true**

```csharp
public SomeType A(object a)
{
    return (SomeType)a ?? throw (new Exception());
}
```

**false**

```csharp
public SomeType A(object a)
{
    return(SomeType)a ?? throw(new Exception());
}
```

### 22. Between keyword and type

- **EditorConfig key names:** `csharp_space_between_keyword_and_type`, `resharper_csharp_space_between_keyword_and_type`, `space_between_keyword_and_type`, `resharper_space_between_keyword_and_type`
- **What this controls:** Sets whether a space separates a type-related keyword from its type, as in `value is Order`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_between_keyword_and_type = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** The selected value controls whether the two parts named by between keyword and type are visibly separated or remain attached as one C# construct.

**Preview: what each distinct option value produces**

**true**

```csharp
public (int, int) A(ref (int, int) a)
{
    return a;
}
```

**false**

```csharp
public(int, int) A(ref(int, int) a)
{
    return a;
}
```

### 23. 'if' parentheses

- **EditorConfig key names:** `csharp_space_within_if_parentheses`, `resharper_csharp_space_within_if_parentheses`, `csharp_space_between_parentheses_of_control_flow_statements`, `resharper_csharp_space_between_parentheses_of_control_flow_statements`, `space_within_if_parentheses`, `resharper_space_within_if_parentheses`, `space_between_parentheses_of_control_flow_statements`, `resharper_space_between_parentheses_of_control_flow_statements`
- **What this controls:** Sets whether spaces appear just inside the parentheses that follow `if`, for example `( value )` versus `(value)`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_within_if_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
if ( condition )
{
    foo();
}
```

**false**

```csharp
if (condition)
{
    foo();
}
```

### 24. 'while' parentheses

- **EditorConfig key names:** `csharp_space_within_while_parentheses`, `resharper_csharp_space_within_while_parentheses`, `csharp_space_between_parentheses_of_control_flow_statements`, `resharper_csharp_space_between_parentheses_of_control_flow_statements`, `space_within_while_parentheses`, `resharper_space_within_while_parentheses`, `space_between_parentheses_of_control_flow_statements`, `resharper_space_between_parentheses_of_control_flow_statements`
- **What this controls:** Sets whether spaces appear just inside the parentheses that follow `while`, for example `( value )` versus `(value)`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_within_while_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
while ( condition )
{
    do
    {
        foo();
    } while ( condition );
}
```

**false**

```csharp
while (condition)
{
    do
    {
        foo();
    } while (condition);
}
```

### 25. 'catch' parentheses

- **EditorConfig key names:** `csharp_space_within_catch_parentheses`, `resharper_csharp_space_within_catch_parentheses`, `csharp_space_between_parentheses_of_control_flow_statements`, `resharper_csharp_space_between_parentheses_of_control_flow_statements`, `space_within_catch_parentheses`, `resharper_space_within_catch_parentheses`, `space_between_parentheses_of_control_flow_statements`, `resharper_space_between_parentheses_of_control_flow_statements`
- **What this controls:** Sets whether spaces appear just inside the parentheses that follow `catch`, for example `( value )` versus `(value)`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_within_catch_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
try
{
    foo();
}
catch ( Exception e )
{
}
finally
{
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
}
finally
{
}
```

### 26. 'switch' parentheses

- **EditorConfig key names:** `csharp_space_within_switch_parentheses`, `resharper_csharp_space_within_switch_parentheses`, `csharp_space_between_parentheses_of_control_flow_statements`, `resharper_csharp_space_between_parentheses_of_control_flow_statements`, `space_within_switch_parentheses`, `resharper_space_within_switch_parentheses`, `space_between_parentheses_of_control_flow_statements`, `resharper_space_between_parentheses_of_control_flow_statements`
- **What this controls:** Sets whether spaces appear just inside the parentheses that follow `switch`, for example `( value )` versus `(value)`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_within_switch_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
switch ( expression )
{
    default:
        break;
}
```

**false**

```csharp
switch (expression)
{
    default:
        break;
}
```

### 27. 'for' parentheses

- **EditorConfig key names:** `csharp_space_within_for_parentheses`, `resharper_csharp_space_within_for_parentheses`, `csharp_space_between_parentheses_of_control_flow_statements`, `resharper_csharp_space_between_parentheses_of_control_flow_statements`, `space_within_for_parentheses`, `resharper_space_within_for_parentheses`, `space_between_parentheses_of_control_flow_statements`, `resharper_space_between_parentheses_of_control_flow_statements`
- **What this controls:** Sets whether spaces appear just inside the parentheses that follow `for`, for example `( value )` versus `(value)`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_within_for_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
for ( int i = 0; i < 10; i++ )
{
    foo();
}
```

**false**

```csharp
for (int i = 0; i < 10; i++)
{
    foo();
}
```

### 28. 'foreach' parentheses

- **EditorConfig key names:** `csharp_space_within_foreach_parentheses`, `resharper_csharp_space_within_foreach_parentheses`, `csharp_space_between_parentheses_of_control_flow_statements`, `resharper_csharp_space_between_parentheses_of_control_flow_statements`, `space_within_foreach_parentheses`, `resharper_space_within_foreach_parentheses`, `space_between_parentheses_of_control_flow_statements`, `resharper_space_between_parentheses_of_control_flow_statements`
- **What this controls:** Sets whether spaces appear just inside the parentheses that follow `foreach`, for example `( value )` versus `(value)`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_within_foreach_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
foreach ( object o in collection )
{
    foo();
}
```

**false**

```csharp
foreach (object o in collection)
{
    foo();
}
```

### 29. 'using' parentheses

- **EditorConfig key names:** `csharp_space_within_using_parentheses`, `resharper_csharp_space_within_using_parentheses`, `csharp_space_between_parentheses_of_control_flow_statements`, `resharper_csharp_space_between_parentheses_of_control_flow_statements`, `space_within_using_parentheses`, `resharper_space_within_using_parentheses`, `space_between_parentheses_of_control_flow_statements`, `resharper_space_between_parentheses_of_control_flow_statements`
- **What this controls:** Sets whether spaces appear just inside the parentheses that follow `using`, for example `( value )` versus `(value)`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_within_using_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
using ( C c = new C() )
{
    foo();
}
```

**false**

```csharp
using (C c = new C())
{
    foo();
}
```

### 30. 'lock' parentheses

- **EditorConfig key names:** `csharp_space_within_lock_parentheses`, `resharper_csharp_space_within_lock_parentheses`, `csharp_space_between_parentheses_of_control_flow_statements`, `resharper_csharp_space_between_parentheses_of_control_flow_statements`, `space_within_lock_parentheses`, `resharper_space_within_lock_parentheses`, `space_between_parentheses_of_control_flow_statements`, `resharper_space_between_parentheses_of_control_flow_statements`
- **What this controls:** Sets whether spaces appear just inside the parentheses that follow `lock`, for example `( value )` versus `(value)`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_within_lock_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
lock ( this )
{
    foo();
}
```

**false**

```csharp
lock (this)
{
    foo();
}
```

### 31. 'fixed' parentheses

- **EditorConfig key names:** `csharp_space_within_fixed_parentheses`, `resharper_csharp_space_within_fixed_parentheses`, `csharp_space_between_parentheses_of_control_flow_statements`, `resharper_csharp_space_between_parentheses_of_control_flow_statements`, `space_within_fixed_parentheses`, `resharper_space_within_fixed_parentheses`, `space_between_parentheses_of_control_flow_statements`, `resharper_space_between_parentheses_of_control_flow_statements`
- **What this controls:** Sets whether spaces appear just inside the parentheses that follow `fixed`, for example `( value )` versus `(value)`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_within_fixed_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
fixed ( int* fib = new int[1] )
{
    foo();
}
```

**false**

```csharp
fixed (int* fib = new int[1])
{
    foo();
}
```

### 32. Parentheses

- **EditorConfig key names:** `csharp_space_within_parentheses`, `resharper_csharp_space_within_parentheses`, `space_within_parentheses`, `resharper_space_within_parentheses`
- **What this controls:** Sets whether spaces appear just inside parentheses used by parentheses.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_within_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
a = b * ( c + d );
```

**false**

```csharp
a = b * (c + d);
```

### 33. Type cast parentheses

- **EditorConfig key names:** `csharp_space_between_typecast_parentheses`, `resharper_csharp_space_between_typecast_parentheses`, `space_between_typecast_parentheses`, `resharper_space_between_typecast_parentheses`
- **What this controls:** Sets whether spaces appear just inside the parentheses that contain a cast type, as in `( int )value`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_between_typecast_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** The selected value controls whether the two parts named by type cast parentheses are visibly separated or remain attached as one C# construct.

**Preview: what each distinct option value produces**

**true**

```csharp
int a = ( int )b;
```

**false**

```csharp
int a = (int)b;
```

### 34. Method declaration parentheses

- **EditorConfig key names:** `csharp_space_between_method_declaration_parameter_list_parentheses`, `resharper_csharp_space_between_method_declaration_parameter_list_parentheses`, `space_between_method_declaration_parameter_list_parentheses`, `resharper_space_between_method_declaration_parameter_list_parentheses`
- **What this controls:** Sets whether spaces appear just inside parentheses used by method declaration parentheses.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_between_method_declaration_parameter_list_parentheses = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_between_method_declaration_parameter_list_parentheses = false`.

**Reason:** The selected value controls whether the two parts named by method declaration parentheses are visibly separated or remain attached as one C# construct.

**Preview: what each distinct option value produces**

**true**

```csharp
class C
{
    public abstract void Method1( string str );
    public abstract void Method2();
}
```

**false**

```csharp
class C
{
    public abstract void Method1(string str);
    public abstract void Method2();
}
```

### 35. Method declaration empty parentheses

- **EditorConfig key names:** `csharp_space_between_method_declaration_empty_parameter_list_parentheses`, `resharper_csharp_space_between_method_declaration_empty_parameter_list_parentheses`, `space_between_method_declaration_empty_parameter_list_parentheses`, `resharper_space_between_method_declaration_empty_parameter_list_parentheses`
- **What this controls:** Sets whether a space appears between empty parentheses in method declaration empty parentheses.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_between_method_declaration_empty_parameter_list_parentheses = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_between_method_declaration_empty_parameter_list_parentheses = false`.

**Reason:** The selected value controls whether the two parts named by method declaration empty parentheses are visibly separated or remain attached as one C# construct.

**Preview: what each distinct option value produces**

**true**

```csharp
class C
{
    public abstract void Method1(string str);
    public abstract void Method2( );
}
```

**false**

```csharp
class C
{
    public abstract void Method1(string str);
    public abstract void Method2();
}
```

### 36. Method call parentheses

- **EditorConfig key names:** `csharp_space_between_method_call_parameter_list_parentheses`, `resharper_csharp_space_between_method_call_parameter_list_parentheses`, `space_between_method_call_parameter_list_parentheses`, `resharper_space_between_method_call_parameter_list_parentheses`
- **What this controls:** Sets whether spaces appear just inside parentheses used by method call parentheses.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_between_method_call_parameter_list_parentheses = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_between_method_call_parameter_list_parentheses = false`.

**Reason:** The selected value controls whether the two parts named by method call parentheses are visibly separated or remain attached as one C# construct.

**Preview: what each distinct option value produces**

**true**

```csharp
void Method()
{
    foo1( "string", true );
    foo2();
}
```

**false**

```csharp
void Method()
{
    foo1("string", true);
    foo2();
}
```

### 37. Method call empty parentheses

- **EditorConfig key names:** `csharp_space_between_method_call_empty_parameter_list_parentheses`, `resharper_csharp_space_between_method_call_empty_parameter_list_parentheses`, `space_between_method_call_empty_parameter_list_parentheses`, `resharper_space_between_method_call_empty_parameter_list_parentheses`
- **What this controls:** Sets whether a space appears between empty parentheses in method call empty parentheses.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_between_method_call_empty_parameter_list_parentheses = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_between_method_call_empty_parameter_list_parentheses = false`.

**Reason:** The selected value controls whether the two parts named by method call empty parentheses are visibly separated or remain attached as one C# construct.

**Preview: what each distinct option value produces**

**true**

```csharp
void Method()
{
    foo1("string", true);
    foo2( );
}
```

**false**

```csharp
void Method()
{
    foo1("string", true);
    foo2();
}
```

### 38. 'typeof' parentheses

- **EditorConfig key names:** `csharp_space_within_typeof_parentheses`, `resharper_csharp_space_within_typeof_parentheses`, `space_within_typeof_parentheses`, `resharper_space_within_typeof_parentheses`
- **What this controls:** Sets whether spaces appear just inside the parentheses that follow `typeof`, for example `( value )` versus `(value)`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_within_typeof_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
Type t = typeof( bool );
```

**false**

```csharp
Type t = typeof(bool);
```

### 39. 'default' parentheses

- **EditorConfig key names:** `csharp_space_within_default_parentheses`, `resharper_csharp_space_within_default_parentheses`, `space_within_default_parentheses`, `resharper_space_within_default_parentheses`
- **What this controls:** Sets whether spaces appear just inside the parentheses that follow `default`, for example `( value )` versus `(value)`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_within_default_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
return default( int );
```

**false**

```csharp
return default(int);
```

### 40. 'checked' and 'unchecked' parentheses

- **EditorConfig key names:** `csharp_space_within_checked_parentheses`, `resharper_csharp_space_within_checked_parentheses`, `space_within_checked_parentheses`, `resharper_space_within_checked_parentheses`
- **What this controls:** Sets whether spaces appear just inside the parentheses that follow `checked`/`unchecked`, for example `( value )` versus `(value)`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_within_checked_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
return checked( 100000 * 10000 ) + unchecked( 10000 * 10000 );
```

**false**

```csharp
return checked(100000 * 10000) + unchecked(10000 * 10000);
```

### 41. 'sizeof' parentheses

- **EditorConfig key names:** `csharp_space_within_sizeof_parentheses`, `resharper_csharp_space_within_sizeof_parentheses`, `space_within_sizeof_parentheses`, `resharper_space_within_sizeof_parentheses`
- **What this controls:** Sets whether spaces appear just inside the parentheses that follow `sizeof`, for example `( value )` versus `(value)`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_within_sizeof_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
int size = sizeof( bool );
```

**false**

```csharp
int size = sizeof(bool);
```

### 42. 'nameof' parentheses

- **EditorConfig key names:** `csharp_space_within_nameof_parentheses`, `resharper_csharp_space_within_nameof_parentheses`, `space_within_nameof_parentheses`, `resharper_space_within_nameof_parentheses`
- **What this controls:** Sets whether spaces appear just inside the parentheses that follow `nameof`, for example `( value )` versus `(value)`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_within_nameof_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
return nameof( myField );
```

**false**

```csharp
return nameof(myField);
```

### 43. 'new' parentheses

- **EditorConfig key names:** `csharp_space_within_new_parentheses`, `resharper_csharp_space_within_new_parentheses`, `space_within_new_parentheses`, `resharper_space_within_new_parentheses`
- **What this controls:** Sets whether spaces appear just inside the parentheses that follow `new`, for example `( value )` versus `(value)`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_within_new_parentheses = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
List<int> x = new( 5 );
```

**false**

```csharp
List<int> x = new(5);
```

### 44. Before array access brackets

- **EditorConfig key names:** `csharp_space_before_open_square_brackets`, `resharper_csharp_space_before_open_square_brackets`, `csharp_space_before_array_access_brackets`, `resharper_csharp_space_before_array_access_brackets`, `space_before_array_access_brackets`, `resharper_space_before_array_access_brackets`, `space_before_open_square_brackets`, `resharper_space_before_open_square_brackets`
- **What this controls:** Sets whether a space appears before the opening bracket or inside the brackets used by before array access brackets.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_before_open_square_brackets = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_before_open_square_brackets = false`.

**Reason:** Keeping the before array access brackets delimiter attached to the preceding token avoids whitespace before punctuation that conventionally closes or introduces a construct.

**Preview: what each distinct option value produces**

**true**

```csharp
array [i] = array [i + 1];
```

**false**

```csharp
array[i] = array[i + 1];
```

### 45. Before array rank brackets

- **EditorConfig key names:** `csharp_space_before_open_square_brackets`, `resharper_csharp_space_before_open_square_brackets`, `csharp_space_before_array_rank_brackets`, `resharper_csharp_space_before_array_rank_brackets`, `space_before_array_rank_brackets`, `resharper_space_before_array_rank_brackets`, `space_before_open_square_brackets`, `resharper_space_before_open_square_brackets`
- **What this controls:** Sets whether a space appears before the opening bracket or inside the brackets used by before array rank brackets.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_before_open_square_brackets = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_before_open_square_brackets = false`.

**Reason:** Keeping the before array rank brackets delimiter attached to the preceding token avoids whitespace before punctuation that conventionally closes or introduces a construct.

**Preview: what each distinct option value produces**

**true**

```csharp
int [] [,] x = null;
```

**false**

```csharp
int[][,] x = null;
```

### 46. Within array access brackets

- **EditorConfig key names:** `csharp_space_between_square_brackets`, `resharper_csharp_space_between_square_brackets`, `csharp_space_within_array_access_brackets`, `resharper_csharp_space_within_array_access_brackets`, `space_within_array_access_brackets`, `resharper_space_within_array_access_brackets`, `space_between_square_brackets`, `resharper_space_between_square_brackets`
- **What this controls:** Sets whether a space appears before the opening bracket or inside the brackets used by within array access brackets.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_between_square_brackets = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_between_square_brackets = false`.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
array[ i ] = array[ i + 1 ];
```

**false**

```csharp
array[i] = array[i + 1];
```

### 47. Within list pattern and collection expression brackets

- **EditorConfig key names:** `csharp_space_between_square_brackets`, `resharper_csharp_space_between_square_brackets`, `csharp_space_within_list_pattern_brackets`, `resharper_csharp_space_within_list_pattern_brackets`, `space_within_list_pattern_brackets`, `resharper_space_within_list_pattern_brackets`, `space_between_square_brackets`, `resharper_space_between_square_brackets`
- **What this controls:** Sets whether a space appears before the opening bracket or inside the brackets used by within list pattern and collection expression brackets.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_between_square_brackets = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_between_square_brackets = false`.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
int[] collection = [ 1, 2, 3 ];
var matches = collection is [ 1, > 0, not 42 ];
```

**false**

```csharp
int[] collection = [1, 2, 3];
var matches = collection is [1, > 0, not 42];
```

### 48. Within array rank brackets

- **EditorConfig key names:** `csharp_space_between_square_brackets`, `resharper_csharp_space_between_square_brackets`, `csharp_space_within_array_rank_brackets`, `resharper_csharp_space_within_array_rank_brackets`, `space_within_array_rank_brackets`, `resharper_space_within_array_rank_brackets`, `space_between_square_brackets`, `resharper_space_between_square_brackets`
- **What this controls:** Sets whether a space appears before the opening bracket or inside the brackets used by within array rank brackets.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_between_square_brackets = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_between_square_brackets = false`.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
int[ , ] x = new int[ 1, 2 ];
```

**false**

```csharp
int[,] x = new int[1, 2];
```

### 49. Within array rank empty brackets

- **EditorConfig key names:** `csharp_space_between_empty_square_brackets`, `resharper_csharp_space_between_empty_square_brackets`, `csharp_space_within_array_rank_empty_brackets`, `resharper_csharp_space_within_array_rank_empty_brackets`, `space_within_array_rank_empty_brackets`, `resharper_space_within_array_rank_empty_brackets`, `space_between_empty_square_brackets`, `resharper_space_between_empty_square_brackets`
- **What this controls:** Sets whether a space appears before the opening bracket or inside the brackets used by within array rank empty brackets.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_between_empty_square_brackets = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_between_empty_square_brackets = false`.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
int[ ][,] x = null;
```

**false**

```csharp
int[][,] x = null;
```

### 50. Before opening angle bracket of type parameters list

- **EditorConfig key names:** `csharp_space_before_type_parameter_angle`, `resharper_csharp_space_before_type_parameter_angle`, `space_before_type_parameter_angle`, `resharper_space_before_type_parameter_angle`
- **What this controls:** Sets whether a space appears immediately before opening angle bracket of type parameters list.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_before_type_parameter_angle = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping the before opening angle bracket of type parameters list delimiter attached to the preceding token avoids whitespace before punctuation that conventionally closes or introduces a construct.

**Preview: what each distinct option value produces**

**true**

```csharp
class C <T1, T2>
{
}
```

**false**

```csharp
class C<T1, T2>
{
}
```

### 51. Before opening angle bracket of type arguments list

- **EditorConfig key names:** `csharp_space_before_type_argument_angle`, `resharper_csharp_space_before_type_argument_angle`, `space_before_type_argument_angle`, `resharper_space_before_type_argument_angle`
- **What this controls:** Sets whether a space appears immediately before opening angle bracket of type arguments list.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_before_type_argument_angle = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping the before opening angle bracket of type arguments list delimiter attached to the preceding token avoids whitespace before punctuation that conventionally closes or introduces a construct.

**Preview: what each distinct option value produces**

**true**

```csharp
foo <int>();
```

**false**

```csharp
foo<int>();
```

### 52. Type parameter angles

- **EditorConfig key names:** `csharp_space_within_type_parameter_angles`, `resharper_csharp_space_within_type_parameter_angles`, `space_within_type_parameter_angles`, `resharper_space_within_type_parameter_angles`
- **What this controls:** Sets whether spaces appear just inside the angle brackets of a generic type or method declaration, as in `List<Order>` versus `List< Order >`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_within_type_parameter_angles = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
class C< T1, T2 >
{
}
```

**false**

```csharp
class C<T1, T2>
{
}
```

### 53. Type argument angles

- **EditorConfig key names:** `csharp_space_within_type_argument_angles`, `resharper_csharp_space_within_type_argument_angles`, `space_within_type_argument_angles`, `resharper_space_within_type_argument_angles`
- **What this controls:** Sets whether spaces appear just inside the angle brackets where generic type arguments are supplied, as in `List<Order>` versus `List< Order >`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_within_type_argument_angles = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
foo< int >();
```

**false**

```csharp
foo<int>();
```

### 54. Before single line accessors block

- **EditorConfig key names:** `csharp_space_before_singleline_accessorholder`, `resharper_csharp_space_before_singleline_accessorholder`, `space_before_singleline_accessorholder`, `resharper_space_before_singleline_accessorholder`
- **What this controls:** Sets whether a space appears immediately before single line accessors block.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_before_singleline_accessorholder = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping the before single line accessors block delimiter attached to the preceding token avoids whitespace before punctuation that conventionally closes or introduces a construct.

**Preview: what each distinct option value produces**

**true**

```csharp
int Property { get; set; }
```

**false**

```csharp
int Property{ get; set; }
```

### 55. Within single line accessor

- **EditorConfig key names:** `csharp_space_in_singleline_accessorholder`, `resharper_csharp_space_in_singleline_accessorholder`, `space_in_singleline_accessorholder`, `resharper_space_in_singleline_accessorholder`
- **What this controls:** Sets whether spaces appear inside single line accessor.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_in_singleline_accessorholder = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** The preview shows the exact token boundary affected by within single line accessor; use the selected form only when it matches the surrounding C# punctuation convention.

**Preview: what each distinct option value produces**

**true**

```csharp
int Property
{
    get { return x; }
    set { x = value; }
}
```

**false**

```csharp
int Property
{
    get {return x;}
    set {x = value;}
}
```

### 56. Between accessors in single line property/event

- **EditorConfig key names:** `csharp_space_between_accessors_in_singleline_property`, `resharper_csharp_space_between_accessors_in_singleline_property`, `space_between_accessors_in_singleline_property`, `resharper_space_between_accessors_in_singleline_property`
- **What this controls:** Sets whether a space separates `get` and `set` (or event accessors) inside a one-line property or event declaration.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_between_accessors_in_singleline_property = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** The selected value controls whether the two parts named by between accessors in single line property/event are visibly separated or remain attached as one C# construct.

**Preview: what each distinct option value produces**

**true**

```csharp
int Property { get; set; }
```

**false**

```csharp
int Property { get;set; }
```

### 57. Space between empty braces

- **EditorConfig key names:** `csharp_space_within_empty_braces`, `resharper_csharp_space_within_empty_braces`, `space_within_empty_braces`, `resharper_space_within_empty_braces`
- **What this controls:** Sets whether an empty brace pair is written `{}` or `{ }`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `SPACE_WITHING_EMPTY_BRACES = True`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Spaces just inside the delimiters can visually separate a complex expression, but add punctuation-adjacent whitespace to every matching construct.

**Preview: what each distinct option value produces**

**true**

```csharp
class C { }
```

**false**

```csharp
class C {}
```

### 58. Within single line method

- **EditorConfig key names:** `csharp_space_in_singleline_method`, `resharper_csharp_space_in_singleline_method`, `space_in_singleline_method`, `resharper_space_in_singleline_method`
- **What this controls:** Sets whether spaces appear inside single line method.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_in_singleline_method = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** The preview shows the exact token boundary affected by within single line method; use the selected form only when it matches the surrounding C# punctuation convention.

**Preview: what each distinct option value produces**

**true**

```csharp
void Foo() { DoSomething(); }
```

**false**

```csharp
void Foo() {DoSomething();}
```

### 59. Within single line anonymous method

- **EditorConfig key names:** `csharp_space_in_singleline_anonymous_method`, `resharper_csharp_space_in_singleline_anonymous_method`, `space_in_singleline_anonymous_method`, `resharper_space_in_singleline_anonymous_method`
- **What this controls:** Sets whether spaces appear inside single line anonymous method.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_in_singleline_anonymous_method = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** The preview shows the exact token boundary affected by within single line anonymous method; use the selected form only when it matches the surrounding C# punctuation convention.

**Preview: what each distinct option value produces**

**true**

```csharp
EventHandler e = delegate { return; };
```

**false**

```csharp
EventHandler e = delegate {return;};
```

### 60. Within single-line expression braces

- **EditorConfig key names:** `csharp_space_within_single_line_array_initializer_braces`, `resharper_csharp_space_within_single_line_array_initializer_braces`, `space_within_single_line_array_initializer_braces`, `resharper_space_within_single_line_array_initializer_braces`
- **What this controls:** Sets whether spaces appear inside single-line expression braces.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `SPACE_WITHIN_SINGLE_LINE_ARRAY_INITIALIZER_BRACES = True`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Spaces just inside the delimiters can visually separate a complex expression, but add punctuation-adjacent whitespace to every matching construct.

**Preview: what each distinct option value produces**

**true**

```csharp
int[] x = new int[] { 0, 1, 2 };
```

**false**

```csharp
int[] x = new int[] {0, 1, 2};
```

### 61. Assignment operators (such as '=' and '+=')

- **EditorConfig key names:** `csharp_space_around_assignment_op`, `resharper_csharp_space_around_assignment_op`, `csharp_space_around_binary_operator`, `resharper_csharp_space_around_binary_operator`, `space_around_assignment_op`, `resharper_space_around_assignment_op`, `space_around_binary_operator`, `resharper_space_around_binary_operator`
- **What this controls:** Sets whether spaces appear on both sides of assignment operators such as `=` and `+=`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_around_assignment_op = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Spaces around assignment operators (such as '=' and '+=') make the operator or delimiter easier to distinguish from its operands.

**Preview: what each distinct option value produces**

**true**

```csharp
a += 1;
```

**false**

```csharp
a+=1;
```

### 62. Logical operators (&&,||)

- **EditorConfig key names:** `csharp_space_around_logical_op`, `resharper_csharp_space_around_logical_op`, `csharp_space_around_binary_operator`, `resharper_csharp_space_around_binary_operator`, `space_around_logical_op`, `resharper_space_around_logical_op`, `space_around_binary_operator`, `resharper_space_around_binary_operator`
- **What this controls:** Sets whether spaces appear on both sides of logical operators such as `&&` and `||`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_around_logical_op = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Spaces around logical operators (&&,||) make the operator or delimiter easier to distinguish from its operands.

**Preview: what each distinct option value produces**

**true**

```csharp
if (a && b || c)
{
}
```

**false**

```csharp
if (a&&b||c)
{
}
```

### 63. Equality operators (==,!=)

- **EditorConfig key names:** `csharp_space_around_equality_op`, `resharper_csharp_space_around_equality_op`, `csharp_space_around_binary_operator`, `resharper_csharp_space_around_binary_operator`, `space_around_equality_op`, `resharper_space_around_equality_op`, `space_around_binary_operator`, `resharper_space_around_binary_operator`
- **What this controls:** Sets whether spaces appear around or beside the equality operators (==,!=), according to the operator form shown in the preview.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_around_equality_op = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Spaces around equality operators (==,!=) make the operator or delimiter easier to distinguish from its operands.

**Preview: what each distinct option value produces**

**true**

```csharp
if (a == b)
{
}
```

**false**

```csharp
if (a==b)
{
}
```

### 64. Relational operators (<,>,<=,>=)

- **EditorConfig key names:** `csharp_space_around_relational_op`, `resharper_csharp_space_around_relational_op`, `csharp_space_around_binary_operator`, `resharper_csharp_space_around_binary_operator`, `space_around_relational_op`, `resharper_space_around_relational_op`, `space_around_binary_operator`, `resharper_space_around_binary_operator`
- **What this controls:** Sets whether spaces appear around or beside the relational operators (<,>,<=,>=), according to the operator form shown in the preview.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_around_relational_op = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Spaces around relational operators (<,>,<=,>=) make the operator or delimiter easier to distinguish from its operands.

**Preview: what each distinct option value produces**

**true**

```csharp
bool condition = a < b;
```

**false**

```csharp
bool condition = a<b;
```

### 65. Bitwise operators (&,|,^)

- **EditorConfig key names:** `csharp_space_around_bitwise_op`, `resharper_csharp_space_around_bitwise_op`, `csharp_space_around_binary_operator`, `resharper_csharp_space_around_binary_operator`, `space_around_bitwise_op`, `resharper_space_around_bitwise_op`, `space_around_binary_operator`, `resharper_space_around_binary_operator`
- **What this controls:** Sets whether spaces appear around or beside the bitwise operators (&,|,^), according to the operator form shown in the preview.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_around_bitwise_op = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Spaces around bitwise operators (&,|,^) make the operator or delimiter easier to distinguish from its operands.

**Preview: what each distinct option value produces**

**true**

```csharp
int a = b ^ c;
```

**false**

```csharp
int a = b^c;
```

### 66. Additive operators (+,-)

- **EditorConfig key names:** `csharp_space_around_additive_op`, `resharper_csharp_space_around_additive_op`, `csharp_space_around_binary_operator`, `resharper_csharp_space_around_binary_operator`, `space_around_additive_op`, `resharper_space_around_additive_op`, `space_around_binary_operator`, `resharper_space_around_binary_operator`
- **What this controls:** Sets whether spaces appear around or beside the additive operators (+,-), according to the operator form shown in the preview.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_around_additive_op = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Spaces around additive operators (+,-) make the operator or delimiter easier to distinguish from its operands.

**Preview: what each distinct option value produces**

**true**

```csharp
a = a + b - c;
```

**false**

```csharp
a = a+b-c;
```

### 67. Multiplicative operators (*,/,%)

- **EditorConfig key names:** `csharp_space_around_multiplicative_op`, `resharper_csharp_space_around_multiplicative_op`, `csharp_space_around_binary_operator`, `resharper_csharp_space_around_binary_operator`, `space_around_multiplicative_op`, `resharper_space_around_multiplicative_op`, `space_around_binary_operator`, `resharper_space_around_binary_operator`
- **What this controls:** Sets whether spaces appear around or beside the multiplicative operators (*,/,%), according to the operator form shown in the preview.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `SPACE_AROUND_MULTIPLICATIVE_OP = True`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Spaces around multiplicative operators (*,/,%) make the operator or delimiter easier to distinguish from its operands.

**Preview: what each distinct option value produces**

**true**

```csharp
a = a * b / c;
```

**false**

```csharp
a = a*b/c;
```

### 68. Shift operators (<<,>>,>>>)

- **EditorConfig key names:** `csharp_space_around_shift_op`, `resharper_csharp_space_around_shift_op`, `csharp_space_around_binary_operator`, `resharper_csharp_space_around_binary_operator`, `space_around_shift_op`, `resharper_space_around_shift_op`, `space_around_binary_operator`, `resharper_space_around_binary_operator`
- **What this controls:** Sets whether spaces appear around or beside the shift operators (<<,>>,>>>), according to the operator form shown in the preview.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_around_shift_op = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Spaces around shift operators (<<,>>,>>>) make the operator or delimiter easier to distinguish from its operands.

**Preview: what each distinct option value produces**

**true**

```csharp
x = x << 1;
```

**false**

```csharp
x = x<<1;
```

### 69. Null coalescing operator (??)

- **EditorConfig key names:** `csharp_space_around_nullcoalescing_op`, `resharper_csharp_space_around_nullcoalescing_op`, `csharp_space_around_binary_operator`, `resharper_csharp_space_around_binary_operator`, `space_around_nullcoalescing_op`, `resharper_space_around_nullcoalescing_op`, `space_around_binary_operator`, `resharper_space_around_binary_operator`
- **What this controls:** Sets whether spaces appear around or beside the null coalescing operator (??), according to the operator form shown in the preview.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_around_nullcoalescing_op = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Spaces around null coalescing operator (??) make the operator or delimiter easier to distinguish from its operands.

**Preview: what each distinct option value produces**

**true**

```csharp
x = a ?? b;
```

**false**

```csharp
x = a??b;
```

### 70. Unsafe arrow operator (->)

- **EditorConfig key names:** `csharp_space_around_arrow_op`, `resharper_csharp_space_around_arrow_op`, `csharp_space_around_member_access_operator`, `resharper_csharp_space_around_member_access_operator`, `space_around_arrow_op`, `resharper_space_around_arrow_op`, `space_around_member_access_operator`, `resharper_space_around_member_access_operator`
- **What this controls:** Sets whether spaces appear around or beside the unsafe arrow operator (->), according to the operator form shown in the preview.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_around_arrow_op = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** C# member access is conventionally written without spaces around `.`. The `false` choice keeps a member chain compact and recognizable; the spaced form is legal but unusual.

**Preview: what each distinct option value produces**

**true**

```csharp
int b = ptr -> x;
```

**false**

```csharp
int b = ptr->x;
```

### 71. Logical not operator (!)

- **EditorConfig key names:** `csharp_space_after_logical_not_op`, `resharper_csharp_space_after_logical_not_op`, `csharp_space_after_unary_operator`, `resharper_csharp_space_after_unary_operator`, `space_after_logical_not_op`, `resharper_space_after_logical_not_op`, `space_after_unary_operator`, `resharper_space_after_unary_operator`
- **What this controls:** Sets whether spaces appear around or beside the logical not operator (!), according to the operator form shown in the preview.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_after_logical_not_op = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** A space after logical not operator (!) separates it from the next token, which is the usual C# form when the following token begins a new expression or statement.

**Preview: what each distinct option value produces**

**true**

```csharp
if (! x) return;
```

**false**

```csharp
if (!x) return;
```

### 72. Unary minus operator (-)

- **EditorConfig key names:** `csharp_space_after_unary_minus_op`, `resharper_csharp_space_after_unary_minus_op`, `csharp_space_after_unary_operator`, `resharper_csharp_space_after_unary_operator`, `space_after_unary_minus_op`, `resharper_space_after_unary_minus_op`, `space_after_unary_operator`, `resharper_space_after_unary_operator`
- **What this controls:** Sets whether spaces appear around or beside the unary minus operator (-), according to the operator form shown in the preview.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_after_unary_minus_op = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** A space after unary minus operator (-) separates it from the next token, which is the usual C# form when the following token begins a new expression or statement.

**Preview: what each distinct option value produces**

**true**

```csharp
int x = - 5;
```

**false**

```csharp
int x = -5;
```

### 73. Unary plus operator (+)

- **EditorConfig key names:** `csharp_space_after_unary_plus_op`, `resharper_csharp_space_after_unary_plus_op`, `csharp_space_after_unary_operator`, `resharper_csharp_space_after_unary_operator`, `space_after_unary_plus_op`, `resharper_space_after_unary_plus_op`, `space_after_unary_operator`, `resharper_space_after_unary_operator`
- **What this controls:** Sets whether spaces appear around or beside the unary plus operator (+), according to the operator form shown in the preview.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_after_unary_plus_op = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** A space after unary plus operator (+) separates it from the next token, which is the usual C# form when the following token begins a new expression or statement.

**Preview: what each distinct option value produces**

**true**

```csharp
int x = + 5;
```

**false**

```csharp
int x = +5;
```

### 74. Unsafe addressof operator (&)

- **EditorConfig key names:** `csharp_space_after_ampersand_op`, `resharper_csharp_space_after_ampersand_op`, `csharp_space_after_unary_operator`, `resharper_csharp_space_after_unary_operator`, `space_after_ampersand_op`, `resharper_space_after_ampersand_op`, `space_after_unary_operator`, `resharper_space_after_unary_operator`
- **What this controls:** Sets whether spaces appear around or beside the unsafe addressof operator (&), according to the operator form shown in the preview.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_after_ampersand_op = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** A space after unsafe addressof operator (&) separates it from the next token, which is the usual C# form when the following token begins a new expression or statement.

**Preview: what each distinct option value produces**

**true**

```csharp
int* b = & x;
```

**false**

```csharp
int* b = &x;
```

### 75. Unsafe asterisk operator (*)

- **EditorConfig key names:** `csharp_space_after_asterik_op`, `resharper_csharp_space_after_asterik_op`, `csharp_space_after_unary_operator`, `resharper_csharp_space_after_unary_operator`, `space_after_asterik_op`, `resharper_space_after_asterik_op`, `space_after_unary_operator`, `resharper_space_after_unary_operator`
- **What this controls:** Sets whether spaces appear around or beside the unsafe asterisk operator (*), according to the operator form shown in the preview.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_after_asterik_op = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** A space after unsafe asterisk operator (*) separates it from the next token, which is the usual C# form when the following token begins a new expression or statement.

**Preview: what each distinct option value produces**

**true**

```csharp
int p = * ptr;
```

**false**

```csharp
int p = *ptr;
```

### 76. Before/after ++ and --

- **EditorConfig key names:** `csharp_space_near_postfix_and_prefix_op`, `resharper_csharp_space_near_postfix_and_prefix_op`, `space_near_postfix_and_prefix_op`, `resharper_space_near_postfix_and_prefix_op`
- **What this controls:** Sets whether a space appears immediately before after ++ and --.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_near_postfix_and_prefix_op = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** The preview shows the exact token boundary affected by before/after ++ and --; use the selected form only when it matches the surrounding C# punctuation convention.

**Preview: what each distinct option value produces**

**true**

```csharp
void Method(int p)
{
    p ++;
    -- p;
}
```

**false**

```csharp
void Method(int p)
{
    p++;
    --p;
}
```

### 77. Before '?'

- **EditorConfig key names:** `csharp_space_before_ternary_quest`, `resharper_csharp_space_before_ternary_quest`, `csharp_space_around_ternary_operator`, `resharper_csharp_space_around_ternary_operator`, `space_before_ternary_quest`, `resharper_space_before_ternary_quest`, `space_around_ternary_operator`, `resharper_space_around_ternary_operator`
- **What this controls:** Sets whether a space appears immediately before '?'.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_before_ternary_quest = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** The selected space before before '?' makes the transition to that delimiter explicit; retain it only where the preview shows a clearer boundary.

**Preview: what each distinct option value produces**

**true**

```csharp
bool b = condition ? expr1 : expr2;
```

**false**

```csharp
bool b = condition? expr1 : expr2;
```

### 78. After '?'

- **EditorConfig key names:** `csharp_space_after_ternary_quest`, `resharper_csharp_space_after_ternary_quest`, `csharp_space_around_ternary_operator`, `resharper_csharp_space_around_ternary_operator`, `space_after_ternary_quest`, `resharper_space_after_ternary_quest`, `space_around_ternary_operator`, `resharper_space_around_ternary_operator`
- **What this controls:** Sets whether a space appears immediately after '?'.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_after_ternary_quest = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** A space after after '?' separates it from the next token, which is the usual C# form when the following token begins a new expression or statement.

**Preview: what each distinct option value produces**

**true**

```csharp
bool b = condition ? expr1 : expr2;
```

**false**

```csharp
bool b = condition ?expr1 : expr2;
```

### 79. Before ':'

- **EditorConfig key names:** `csharp_space_before_ternary_colon`, `resharper_csharp_space_before_ternary_colon`, `csharp_space_around_ternary_operator`, `resharper_csharp_space_around_ternary_operator`, `space_before_ternary_colon`, `resharper_space_before_ternary_colon`, `space_around_ternary_operator`, `resharper_space_around_ternary_operator`
- **What this controls:** Sets whether a space appears immediately before ':'.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_before_ternary_colon = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** The selected space before before ':' makes the transition to that delimiter explicit; retain it only where the preview shows a clearer boundary.

**Preview: what each distinct option value produces**

**true**

```csharp
bool b = condition ? expr1 : expr2;
```

**false**

```csharp
bool b = condition ? expr1: expr2;
```

### 80. After ':'

- **EditorConfig key names:** `csharp_space_after_ternary_colon`, `resharper_csharp_space_after_ternary_colon`, `csharp_space_around_ternary_operator`, `resharper_csharp_space_around_ternary_operator`, `space_after_ternary_colon`, `resharper_space_after_ternary_colon`, `space_around_ternary_operator`, `resharper_space_around_ternary_operator`
- **What this controls:** Sets whether a space appears immediately after ':'.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_after_ternary_colon = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** A space after after ':' separates it from the next token, which is the usual C# form when the following token begins a new expression or statement.

**Preview: what each distinct option value produces**

**true**

```csharp
bool b = condition ? expr1 : expr2;
```

**false**

```csharp
bool b = condition ? expr1 :expr2;
```

### 81. Before comma

- **EditorConfig key names:** `csharp_space_before_comma`, `resharper_csharp_space_before_comma`, `space_before_comma`, `resharper_space_before_comma`
- **What this controls:** Sets whether a space appears immediately before comma.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_before_comma = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_before_comma = false`.

**Reason:** Keeping the before comma delimiter attached to the preceding token avoids whitespace before punctuation that conventionally closes or introduces a construct.

**Preview: what each distinct option value produces**

**true**

```csharp
foo(a , b , c);
```

**false**

```csharp
foo(a, b, c);
```

### 82. After comma

- **EditorConfig key names:** `csharp_space_after_comma`, `resharper_csharp_space_after_comma`, `space_after_comma`, `resharper_space_after_comma`
- **What this controls:** Sets whether a space appears immediately after comma.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_after_comma = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_after_comma = true`.

**Reason:** A space after after comma separates it from the next token, which is the usual C# form when the following token begins a new expression or statement.

**Preview: what each distinct option value produces**

**true**

```csharp
foo(a, b, c);
```

**false**

```csharp
foo(a,b,c);
```

### 83. Before 'for' semicolon

- **EditorConfig key names:** `csharp_space_before_semicolon_in_for_statement`, `resharper_csharp_space_before_semicolon_in_for_statement`, `space_before_semicolon_in_for_statement`, `resharper_space_before_semicolon_in_for_statement`
- **What this controls:** Sets whether a space appears immediately before 'for' semicolon.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_before_semicolon_in_for_statement = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_before_semicolon_in_for_statement = false`.

**Reason:** Keeping the before 'for' semicolon delimiter attached to the preceding token avoids whitespace before punctuation that conventionally closes or introduces a construct.

**Preview: what each distinct option value produces**

**true**

```csharp
for (int i = 1 ; i < 10 ; i++)
{
}
```

**false**

```csharp
for (int i = 1; i < 10; i++)
{
}
```

### 84. After 'for' semicolon

- **EditorConfig key names:** `csharp_space_after_semicolon_in_for_statement`, `resharper_csharp_space_after_semicolon_in_for_statement`, `space_after_semicolon_in_for_statement`, `resharper_space_after_semicolon_in_for_statement`
- **What this controls:** Sets whether a space appears immediately after 'for' semicolon.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_after_semicolon_in_for_statement = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_after_semicolon_in_for_statement = true`.

**Reason:** A space after after 'for' semicolon separates it from the next token, which is the usual C# form when the following token begins a new expression or statement.

**Preview: what each distinct option value produces**

**true**

```csharp
for (int i = 1; i < 10; i++)
{
}
```

**false**

```csharp
for (int i = 1;i < 10;i++)
{
}
```

### 85. Before semicolon

- **EditorConfig key names:** `csharp_space_before_semicolon`, `resharper_csharp_space_before_semicolon`, `space_before_semicolon`, `resharper_space_before_semicolon`
- **What this controls:** Sets whether a space appears immediately before semicolon.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_before_semicolon = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping the before semicolon delimiter attached to the preceding token avoids whitespace before punctuation that conventionally closes or introduces a construct.

**Preview: what each distinct option value produces**

**true**

```csharp
a = b ;
```

**false**

```csharp
a = b;
```

### 86. Before base types list colon

- **EditorConfig key names:** `csharp_space_before_colon_in_inheritance_clause`, `resharper_csharp_space_before_colon_in_inheritance_clause`, `space_before_colon_in_inheritance_clause`, `resharper_space_before_colon_in_inheritance_clause`
- **What this controls:** Sets whether a space appears immediately before base types list colon.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_before_colon_in_inheritance_clause = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_before_colon_in_inheritance_clause = true`.

**Reason:** The selected space before before base types list colon makes the transition to that delimiter explicit; retain it only where the preview shows a clearer boundary.

**Preview: what each distinct option value produces**

**true**

```csharp
class Derived : BaseClass, Interface
{
}
```

**false**

```csharp
class Derived: BaseClass, Interface
{
}
```

### 87. After base types list colon

- **EditorConfig key names:** `csharp_space_after_colon_in_inheritance_clause`, `resharper_csharp_space_after_colon_in_inheritance_clause`, `space_after_colon_in_inheritance_clause`, `resharper_space_after_colon_in_inheritance_clause`
- **What this controls:** Sets whether a space appears immediately after base types list colon.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_after_colon_in_inheritance_clause = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_after_colon_in_inheritance_clause = true`.

**Reason:** A space after after base types list colon separates it from the next token, which is the usual C# form when the following token begins a new expression or statement.

**Preview: what each distinct option value produces**

**true**

```csharp
class Derived : BaseClass, Interface
{
}
```

**false**

```csharp
class Derived :BaseClass, Interface
{
}
```

### 88. Before type parameter constraint colon

- **EditorConfig key names:** `csharp_space_before_type_parameter_constraint_colon`, `resharper_csharp_space_before_type_parameter_constraint_colon`, `space_before_type_parameter_constraint_colon`, `resharper_space_before_type_parameter_constraint_colon`
- **What this controls:** Sets whether a space appears immediately before type parameter constraint colon.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_before_type_parameter_constraint_colon = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** The selected space before before type parameter constraint colon makes the transition to that delimiter explicit; retain it only where the preview shows a clearer boundary.

**Preview: what each distinct option value produces**

**true**

```csharp
class C<T1> where T1 : I
{
}
```

**false**

```csharp
class C<T1> where T1: I
{
}
```

### 89. After type parameter constraint colon

- **EditorConfig key names:** `csharp_space_after_type_parameter_constraint_colon`, `resharper_csharp_space_after_type_parameter_constraint_colon`, `space_after_type_parameter_constraint_colon`, `resharper_space_after_type_parameter_constraint_colon`
- **What this controls:** Sets whether a space appears immediately after type parameter constraint colon.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_after_type_parameter_constraint_colon = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** A space after after type parameter constraint colon separates it from the next token, which is the usual C# form when the following token begins a new expression or statement.

**Preview: what each distinct option value produces**

**true**

```csharp
class C<T1> where T1 : I
{
}
```

**false**

```csharp
class C<T1> where T1 :I
{
}
```

### 90. Before colon in 'case' statement

- **EditorConfig key names:** `csharp_space_before_colon_in_case`, `resharper_csharp_space_before_colon_in_case`, `space_before_colon_in_case`, `resharper_space_before_colon_in_case`
- **What this controls:** Sets whether a space appears immediately before colon in 'case' statement.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_before_colon_in_case = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping the before colon in 'case' statement delimiter attached to the preceding token avoids whitespace before punctuation that conventionally closes or introduces a construct.

**Preview: what each distinct option value produces**

**true**

```csharp
switch (expr)
{
    case 0 :
        break;
}
```

**false**

```csharp
switch (expr)
{
    case 0:
        break;
}
```

### 91. After colon in 'case' statement

- **EditorConfig key names:** `csharp_space_after_colon_in_case`, `resharper_csharp_space_after_colon_in_case`, `space_after_colon_in_case`, `resharper_space_after_colon_in_case`
- **What this controls:** Sets whether a space appears immediately after colon in 'case' statement.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_after_colon_in_case = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** A space after after colon in 'case' statement separates it from the next token, which is the usual C# form when the following token begins a new expression or statement.

**Preview: what each distinct option value produces**

**true**

```csharp
switch (expr)
{
    case 0: return A;
    case 1: return B;
}
```

**false**

```csharp
switch (expr)
{
    case 0:return A;
    case 1:return B;
}
```

### 92. Before other colons

- **EditorConfig key names:** `csharp_space_before_attribute_colon`, `resharper_csharp_space_before_attribute_colon`, `csharp_space_before_colon`, `resharper_csharp_space_before_colon`, `space_before_attribute_colon`, `resharper_space_before_attribute_colon`, `space_before_colon`, `resharper_space_before_colon`
- **What this controls:** Sets whether a space appears immediately before other colons.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_before_attribute_colon = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping the before other colons delimiter attached to the preceding token avoids whitespace before punctuation that conventionally closes or introduces a construct.

**Preview: what each distinct option value produces**

**true**

```csharp
[return : Description("returns A")]
public A b()
{
    Method(arg1 : 1, arg2 : 3);
    var y = (tuple1 : 1, tuple2 : 2);
    return null;
}
```

**false**

```csharp
[return: Description("returns A")]
public A b()
{
    Method(arg1: 1, arg2: 3);
    var y = (tuple1: 1, tuple2: 2);
    return null;
}
```

### 93. After other colons

- **EditorConfig key names:** `csharp_space_after_attribute_colon`, `resharper_csharp_space_after_attribute_colon`, `csharp_space_after_colon`, `resharper_csharp_space_after_colon`, `space_after_attribute_colon`, `resharper_space_after_attribute_colon`, `space_after_colon`, `resharper_space_after_colon`
- **What this controls:** Sets whether a space appears immediately after other colons.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_after_attribute_colon = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** A space after after other colons separates it from the next token, which is the usual C# form when the following token begins a new expression or statement.

**Preview: what each distinct option value produces**

**true**

```csharp
[return: Description("returns A")]
public A b()
{
    Method(arg1: 1, arg2: 3);
    var y = (tuple1: 1, tuple2: 2);
    return null;
}
```

**false**

```csharp
[return:Description("returns A")]
public A b()
{
    Method(arg1:1, arg2:3);
    var y = (tuple1:1, tuple2:2);
    return null;
}
```

### 94. Between attribute sections

- **EditorConfig key names:** `csharp_space_between_attribute_sections`, `resharper_csharp_space_between_attribute_sections`, `space_between_attribute_sections`, `resharper_space_between_attribute_sections`
- **What this controls:** Sets whether a space separates adjacent attribute sections such as `[First] [Second]`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_between_attribute_sections = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** The selected value controls whether the two parts named by between attribute sections are visibly separated or remain attached as one C# construct.

**Preview: what each distinct option value produces**

**true**

```csharp
void Method([NotNull] [ItemNotNull] IList<string> items);
```

**false**

```csharp
void Method([NotNull][ItemNotNull] IList<string> items);
```

### 95. Within attribute brackets

- **EditorConfig key names:** `csharp_space_between_square_brackets`, `resharper_csharp_space_between_square_brackets`, `csharp_space_within_attribute_brackets`, `resharper_csharp_space_within_attribute_brackets`, `space_within_attribute_brackets`, `resharper_space_within_attribute_brackets`, `space_between_square_brackets`, `resharper_space_between_square_brackets`
- **What this controls:** Sets whether a space appears before the opening bracket or inside the brackets used by within attribute brackets.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_between_square_brackets = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_between_square_brackets = false`.

**Reason:** No spaces just inside parentheses keep the opening and closing delimiters attached to the expression they enclose. The spaced form can make a simple condition look detached from its delimiters.

**Preview: what each distinct option value produces**

**true**

```csharp
[ Attr1, Attr2(true) ]
class C
{
}
```

**false**

```csharp
[Attr1, Attr2(true)]
class C
{
}
```

### 96. After attributes

- **EditorConfig key names:** `csharp_space_after_attributes`, `resharper_csharp_space_after_attributes`, `space_after_attributes`, `resharper_space_after_attributes`
- **What this controls:** Sets whether a space appears immediately after attributes.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_after_attributes = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Removing the space after after attributes creates a tighter token sequence; use that only where C# convention keeps the following token attached.

**Preview: what each distinct option value produces**

**true**

```csharp
void Method([NotNull] [ItemNotNull] IList<string> items);
```

**false**

```csharp
void Method([NotNull] [ItemNotNull]IList<string> items);
```

### 97. After type cast parentheses

- **EditorConfig key names:** `csharp_space_after_cast`, `resharper_csharp_space_after_cast`, `space_after_cast`, `resharper_space_after_cast`
- **What this controls:** Sets whether a space appears between the closing cast parenthesis and the expression being cast, as in `(int) value`.
- **Documented choices:** `true` or `false`
- **Current template value:** `csharp_space_after_cast = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `csharp_space_after_cast = false`.

**Reason:** Removing the space after after type cast parentheses creates a tighter token sequence; use that only where C# convention keeps the following token attached.

**Preview: what each distinct option value produces**

**true**

```csharp
int a = (int) b;
```

**false**

```csharp
int a = (int)b;
```

### 98. Around dot

- **EditorConfig key names:** `csharp_space_around_dot`, `resharper_csharp_space_around_dot`, `csharp_space_around_member_access_operator`, `resharper_csharp_space_around_member_access_operator`, `space_around_dot`, `resharper_space_around_dot`, `space_around_member_access_operator`, `resharper_space_around_member_access_operator`
- **What this controls:** Sets whether whitespace appears before and after the member-access dot, as in `position.CustomerId`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_around_dot = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** C# member access is conventionally written without spaces around `.`. The `false` choice keeps a member chain compact and recognizable; the spaced form is legal but unusual.

**Preview: what each distinct option value produces**

**true**

```csharp
a . b . foo();
```

**false**

```csharp
a.b.foo();
```

### 99. Around lambda arrow

- **EditorConfig key names:** `csharp_space_around_lambda_arrow`, `resharper_csharp_space_around_lambda_arrow`, `space_around_lambda_arrow`, `resharper_space_around_lambda_arrow`
- **What this controls:** Sets whether a space appears on both sides of the lambda arrow, as in `customerId => customerId > 0`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_around_lambda_arrow = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** One space on each side of `=>` separates the lambda parameters from the expression or block that follows.

**Preview: what each distinct option value produces**

**true**

```csharp
Action a = x => x + 1;
```

**false**

```csharp
Action a = x=>x + 1;
```

### 100. Before unsafe pointer declaration

- **EditorConfig key names:** `csharp_space_before_pointer_asterik_declaration`, `resharper_csharp_space_before_pointer_asterik_declaration`, `space_before_pointer_asterik_declaration`, `resharper_space_before_pointer_asterik_declaration`
- **What this controls:** Sets whether a space appears immediately before unsafe pointer declaration.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_before_pointer_asterik_declaration = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping the before unsafe pointer declaration delimiter attached to the preceding token avoids whitespace before punctuation that conventionally closes or introduces a construct.

**Preview: what each distinct option value produces**

**true**

```csharp
int * x;
```

**false**

```csharp
int* x;
```

### 101. Before nullable mark

- **EditorConfig key names:** `csharp_space_before_nullable_mark`, `resharper_csharp_space_before_nullable_mark`, `space_before_nullable_mark`, `resharper_space_before_nullable_mark`
- **What this controls:** Sets whether a space appears immediately before nullable mark.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_before_nullable_mark = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Keeping the before nullable mark delimiter attached to the preceding token avoids whitespace before punctuation that conventionally closes or introduces a construct.

**Preview: what each distinct option value produces**

**true**

```csharp
int ? i = null;
```

**false**

```csharp
int? i = null;
```

### 102. Around '=' in namespace alias directive

- **EditorConfig key names:** `csharp_space_around_alias_eq`, `resharper_csharp_space_around_alias_eq`, `space_around_alias_eq`, `resharper_space_around_alias_eq`
- **What this controls:** Sets whether spaces surround the equals sign in a namespace alias, as in `using Contracts = Example.Contracts;`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_around_alias_eq = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Spaces around around '=' in namespace alias directive make the operator or delimiter easier to distinguish from its operands.

**Preview: what each distinct option value produces**

**true**

```csharp
using X = A.B;
```

**false**

```csharp
using X=A.B;
```

### 103. Before end of line comment

- **EditorConfig key names:** `csharp_space_before_trailing_comment`, `resharper_csharp_space_before_trailing_comment`, `space_before_trailing_comment`, `resharper_space_before_trailing_comment`
- **What this controls:** Sets whether one space separates source code from a trailing `//` comment.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_before_trailing_comment = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** One space before `//` separates an inline explanation from the statement it comments on. Keeping that gap makes the comment easier to distinguish while scanning.

**Preview: what each distinct option value produces**

**true**

```csharp
var x = 4; // x = 4
```

**false**

```csharp
var x = 4;// x = 4
```

### 104. After operator keyword

- **EditorConfig key names:** `csharp_space_after_operator_keyword`, `resharper_csharp_space_after_operator_keyword`, `space_after_operator_keyword`, `resharper_space_after_operator_keyword`
- **What this controls:** Sets whether a space follows the `operator` keyword before its symbol, as in `operator +`.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_after_operator_keyword = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** A space after after operator keyword separates it from the next token, which is the usual C# form when the following token begins a new expression or statement.

**Preview: what each distinct option value produces**

**true**

```csharp
public static bool operator ==(C x, C y)
{
}
```

**false**

```csharp
public static bool operator==(C x, C y)
{
}
```

### 105. After '..' in slice pattern

- **EditorConfig key names:** `csharp_space_within_slice_pattern`, `resharper_csharp_space_within_slice_pattern`, `space_within_slice_pattern`, `resharper_space_within_slice_pattern`
- **What this controls:** Sets whether a space follows the range operator `..` in a list slice pattern.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_space_within_slice_pattern = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Spaces just inside the delimiters can visually separate a complex expression, but add punctuation-adjacent whitespace to every matching construct.

**Preview: what each distinct option value produces**

**true**

```csharp
bool matches = sourceObject is [1, 2, .. var tail];
```

**false**

```csharp
bool matches = sourceObject is [1, 2, ..var tail];
```
