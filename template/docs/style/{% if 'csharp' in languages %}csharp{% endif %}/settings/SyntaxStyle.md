# ReSharper C# settings: Syntax Style

**Documented settings:** 55\
**Official reference:** [Syntax Style](https://www.jetbrains.com/help/resharper/EditorConfig_CSHARP_CSharpCodeStylePageImplSchema.html)

Each entry gives the setting's EditorConfig key names, what it controls, its documented choices, the value the template pins (or that it isn't pinned), a recommendation with its reason, and a preview of each choice. Synonymous EditorConfig spellings are grouped under one choice, and numeric settings use representative values. The previews explain the setting; they weren't each produced by running ReSharper's cleanup.

### 1. For built-in types

- **EditorConfig key names:** `csharp_for_built_in_types`, `resharper_csharp_for_built_in_types`, `for_built_in_types`, `resharper_for_built_in_types`
- **What this controls:** Controls whether for built-in types use `var`, an explicit type, or `var` only when the type is evident.
- **Documented choices:** Use 'var' (EditorConfig value: `use_var`); Use 'var' when evident (EditorConfig value: `use_var_when_evident`); Use explicit type (EditorConfig value: `use_explicit_type`)
- **Current template value:** `resharper_csharp_for_built_in_types = use_var` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_for_built_in_types = use_var`.

**Reason:** Using `var` wherever the compiler can infer the local type avoids repeating type information and follows the explicit team preference. The separate manual readability rule still prefers `long count = 0;` over `var count = 0L;` when a non-default numeric type is intentional.

**Preview: what each distinct option value produces**

**use_var — write `var` even when the initializer is a built-in literal**

```csharp
var customerId = 0;
```

**use_var_when_evident — use `var` when the initializer makes the type evident**

```csharp
var customerId = GetCustomerId();
int defaultCustomerId = 0;
```

**use_explicit_type — write the built-in type before the variable name**

```csharp
int customerId = GetCustomerId();
```

### 2. For simple types

- **EditorConfig key names:** `csharp_for_simple_types`, `resharper_csharp_for_simple_types`, `for_simple_types`, `resharper_for_simple_types`
- **What this controls:** Controls whether for simple types use `var`, an explicit type, or `var` only when the type is evident.
- **Documented choices:** Use 'var' (EditorConfig value: `use_var`); Use 'var' when evident (EditorConfig value: `use_var_when_evident`); Use explicit type (EditorConfig value: `use_explicit_type`)
- **Current template value:** `resharper_csharp_for_simple_types = use_var` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_for_simple_types = use_var`.

**Reason:** Using `var` wherever the compiler can infer the local type avoids repeating type information and follows the explicit team preference. The separate manual readability rule still prefers `long count = 0;` over `var count = 0L;` when a non-default numeric type is intentional.

**Preview: what each distinct option value produces**

**use_var — infer a declared local type**

```csharp
var name = GetName();
```

**use_var_when_evident — infer only when the initializer makes the type clear**

```csharp
string name = GetName();
var otherName = "Example";
```

**use_explicit_type — write the type before the variable name**

```csharp
string name = GetName();
```

### 3. Elsewhere

- **EditorConfig key names:** `csharp_for_other_types`, `resharper_csharp_for_other_types`, `for_other_types`, `resharper_for_other_types`
- **What this controls:** Controls whether elsewhere use `var`, an explicit type, or `var` only when the type is evident.
- **Documented choices:** Use 'var' (EditorConfig value: `use_var`); Use 'var' when evident (EditorConfig value: `use_var_when_evident`); Use explicit type (EditorConfig value: `use_explicit_type`)
- **Current template value:** `resharper_csharp_for_other_types = use_var` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_for_other_types = use_var`.

**Reason:** Using `var` wherever the compiler can infer the local type avoids repeating type information and follows the explicit team preference. The separate manual readability rule still prefers `long count = 0;` over `var count = 0L;` when a non-default numeric type is intentional.

**Preview: what each distinct option value produces**

**use_var — infer collection and generic types as well**

```csharp
var customers = new Dictionary<int, Order>();
```

**use_var_when_evident — infer directly constructed types**

```csharp
var customers = new Dictionary<int, Order>();
IReadOnlyDictionary<int, Order> snapshot = Load();
```

**use_explicit_type — write the complete declared type**

```csharp
Dictionary<int, Order> customers = new();
```

### 4. Prefer Roslyn (Visual Studio) logic for type evidence

- **EditorConfig key names:** `csharp_use_roslyn_logic_for_evident_types`, `resharper_csharp_use_roslyn_logic_for_evident_types`, `use_roslyn_logic_for_evident_types`, `resharper_use_roslyn_logic_for_evident_types`
- **What this controls:** Controls whether Visual Studio or ReSharper rules decide when a local type is evident for `var` style.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_use_roslyn_logic_for_evident_types = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_use_roslyn_logic_for_evident_types = true`.

**Reason:** This option matters only when a `var when evident` preference is selected. Enabling it makes ReSharper classify obvious types using Visual Studio’s rules, reducing disagreements between the IDE inspection and compiler-oriented code-style diagnostics.

**Preview: what each distinct option value produces**

**true — use the same evidence rules as Visual Studio when deciding whether a type is obvious**

```csharp
var builder = new StringBuilder();  // construction makes the type clear
StringBuilder builder = Build();    // method result is less obvious
```

**false — use ReSharper’s own evidence heuristic for the same declarations**

```csharp
var builder = new StringBuilder();
var builderFromFactory = Build();
```

### 5. Prefer separate declarations for deconstructed variables

- **EditorConfig key names:** `csharp_prefer_separate_deconstructed_variables_declaration`, `resharper_csharp_prefer_separate_deconstructed_variables_declaration`, `prefer_separate_deconstructed_variables_declaration`, `resharper_prefer_separate_deconstructed_variables_declaration`
- **What this controls:** Controls whether deconstruction uses one shared `var` declaration or marks each variable separately.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_prefer_separate_deconstructed_variables_declaration = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Separate declarations show the inferred type beside each deconstructed variable, for example `(var customerId, var position) = ReadOrder();`; the joined form is shorter but hides that per-variable declaration shape.

**Preview: what each distinct option value produces**

**true**

```csharp
void ApplySetting(KeyValuePair<string, object> setting, KeyValuePair<string, object>? optionalSetting)
{
    (var settingName, var value) = setting;
    // apply

    if (optionalSetting is (var optionalSettingName, var optionalSettingValue))
    {
        // apply
    }
}
```

**false**

```csharp
void ApplySetting(KeyValuePair<string, object> setting, KeyValuePair<string, object>? optionalSetting)
{
    var (settingName, value) = setting;
    // apply

    if (optionalSetting is var (optionalSettingName, optionalSettingValue))
    {
        // apply
    }
}
```

### 6. Use 'var' keyword for discards

- **EditorConfig key names:** `csharp_prefer_explicit_discard_declaration`, `resharper_csharp_prefer_explicit_discard_declaration`, `prefer_explicit_discard_declaration`, `resharper_prefer_explicit_discard_declaration`
- **What this controls:** Controls whether discards use the explicit `var _` form or the shorter `_` form.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_prefer_explicit_discard_declaration = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Using `var _` declares a discard explicitly and cannot be mistaken for assigning to a real local variable named `_`. Leaving the keyword out produces the shorter `(_, _)` form.

**Preview: what each distinct option value produces**

**true**

```csharp
bool RepresentsInteger(string value)
{
    return int.TryParse(value, out var _);
}
```

**false**

```csharp
bool RepresentsInteger(string value)
{
    return int.TryParse(value, out _);
}
```

### 7. Use 'this.' qualifier for

- **EditorConfig key names:** `csharp_instance_members_qualify_members`, `resharper_csharp_instance_members_qualify_members`, `instance_members_qualify_members`, `resharper_instance_members_qualify_members`
- **What this controls:** Controls which instance-member references ReSharper prefixes with `this.`.
- **Documented choices:** `none`; `field`; `property`; `event`; `method`; `all`
- **Current template value:** `resharper_csharp_instance_members_qualify_members = none` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_instance_members_qualify_members = none`.

**Reason:** This controls which instance-member kinds receive `this.`. The selected kinds are visibly tied to the current object; applying the qualifier to more kinds adds repeated text to ordinary member access.

**Preview: what each distinct option value produces**

**none**

```csharp
using System;

internal class Person
{
    public Person(string name, int age)
    {
        _id = GenerateId();
        Name = name;
        Age = age;
        AgeChanged += (_, newAge) => Age = newAge;
    }

    private readonly int _id;
    public string Name { get; }
    public int Age { get; private set; }
    public event EventHandler<int> AgeChanged;

    public int GenerateId()
    {
        return 42;
    }
}
```

**field**

```csharp
using System;

internal class Person
{
    public Person(string name, int age)
    {
        this._id = GenerateId();
        Name = name;
        Age = age;
        AgeChanged += (_, newAge) => Age = newAge;
    }

    private readonly int _id;
    public string Name { get; }
    public int Age { get; private set; }
    public event EventHandler<int> AgeChanged;

    public int GenerateId()
    {
        return 42;
    }
}
```

**property**

```csharp
using System;

internal class Person
{
    public Person(string name, int age)
    {
        _id = GenerateId();
        this.Name = name;
        this.Age = age;
        AgeChanged += (_, newAge) => this.Age = newAge;
    }

    private readonly int _id;
    public string Name { get; }
    public int Age { get; private set; }
    public event EventHandler<int> AgeChanged;

    public int GenerateId()
    {
        return 42;
    }
}
```

**event**

```csharp
using System;

internal class Person
{
    public Person(string name, int age)
    {
        _id = GenerateId();
        Name = name;
        Age = age;
        this.AgeChanged += (_, newAge) => Age = newAge;
    }

    private readonly int _id;
    public string Name { get; }
    public int Age { get; private set; }
    public event EventHandler<int> AgeChanged;

    public int GenerateId()
    {
        return 42;
    }
}
```

**method**

```csharp
using System;

internal class Person
{
    public Person(string name, int age)
    {
        _id = this.GenerateId();
        Name = name;
        Age = age;
        AgeChanged += (_, newAge) => Age = newAge;
    }

    private readonly int _id;
    public string Name { get; }
    public int Age { get; private set; }
    public event EventHandler<int> AgeChanged;

    public int GenerateId()
    {
        return 42;
    }
}
```

**all**

```csharp
using System;

internal class Person
{
    public Person(string name, int age)
    {
        this._id = this.GenerateId();
        this.Name = name;
        this.Age = age;
        this.AgeChanged += (_, newAge) => this.Age = newAge;
    }

    private readonly int _id;
    public string Name { get; }
    public int Age { get; private set; }
    public event EventHandler<int> AgeChanged;

    public int GenerateId()
    {
        return 42;
    }
}
```

### 8. Qualify members declared in

- **EditorConfig key names:** `csharp_instance_members_qualify_declared_in`, `resharper_csharp_instance_members_qualify_declared_in`, `instance_members_qualify_declared_in`, `resharper_instance_members_qualify_declared_in`
- **What this controls:** Controls whether current-class or base-class member references receive an instance qualifier.
- **Documented choices:** the same class (EditorConfig value: `this_class`); the base class (EditorConfig value: `base_class`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_instance_members_qualify_declared_in = this_class`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This decides whether `this.` or `base.` is used for a member based on where that member is declared. The qualifier makes inherited members and current-type members distinguishable at the use site.

**Preview: what each distinct option value produces**

**this_class — use `this.` for members declared by the current class**

```csharp
this.localField = value;
inheritedField = fallback;
```

**base_class — use `this.` for inherited members instead**

```csharp
localField = value;
this.inheritedField = fallback;
```

### 9. Qualify with the name of

- **EditorConfig key names:** `csharp_static_members_qualify_with`, `resharper_csharp_static_members_qualify_with`, `static_members_qualify_with`, `resharper_static_members_qualify_with`
- **What this controls:** Controls whether a static member reference names the current type or the type that declared the member.
- **Documented choices:** Current type (EditorConfig value: `current_type`); Declared-in type (EditorConfig value: `declared_type`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_static_members_qualify_with = current_type`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** The current type form uses the type being referenced; the declared-in form names the type that originally declared an inherited static member. The latter makes ownership explicit when derived types expose inherited members.

**Preview: what each distinct option value produces**

**current_type — qualify static access with the type being edited**

```csharp
CurrentProvider.Create();
```

**declared_type — qualify static access with the type that declares the member**

```csharp
BaseProvider.Create();
```

### 10. Members to qualify

- **EditorConfig key names:** `csharp_static_members_qualify_members`, `resharper_csharp_static_members_qualify_members`, `static_members_qualify_members`, `resharper_static_members_qualify_members`
- **What this controls:** Controls which static field, property, event, and method references include their declaring type.
- **Documented choices:** `none`; `field`; `property`; `event`; `method`; `all`
- **Current template value:** `resharper_csharp_static_members_qualify_members = none` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_static_members_qualify_members = none`.

**Reason:** This controls which static member kinds receive their containing type name. Applying it to every kind makes ownership explicit but repeats the type name on each line; the shared example makes that tradeoff directly comparable.

**Preview: the same member accesses under each choice**

**Shared example context:** The containing type is `OrderDefaults`. It declares a static field named `_customerId`, a static property named `CustomerName`, a static event named `CustomerChanged`, and a static method named `Reset`. Each preview formats the same four references inside `ApplyDefaults`; only the selected member kinds gain the containing type name.

**none — Do not add a type qualifier to any of the four references.**

```csharp
private static void ApplyDefaults()
{
    _customerId = 1;
    CustomerName = "CUSTOMER1000";
    CustomerChanged?.Invoke(null, EventArgs.Empty);
    Reset();
}
```

**field — Qualify only the static field reference.**

```csharp
private static void ApplyDefaults()
{
    OrderDefaults._customerId = 1;
    CustomerName = "CUSTOMER1000";
    CustomerChanged?.Invoke(null, EventArgs.Empty);
    Reset();
}
```

**property — Qualify only the static property reference.**

```csharp
private static void ApplyDefaults()
{
    _customerId = 1;
    OrderDefaults.CustomerName = "CUSTOMER1000";
    CustomerChanged?.Invoke(null, EventArgs.Empty);
    Reset();
}
```

**event — Qualify only the static event reference.**

```csharp
private static void ApplyDefaults()
{
    _customerId = 1;
    CustomerName = "CUSTOMER1000";
    OrderDefaults.CustomerChanged?.Invoke(null, EventArgs.Empty);
    Reset();
}
```

**method — Qualify only the static method reference.**

```csharp
private static void ApplyDefaults()
{
    _customerId = 1;
    CustomerName = "CUSTOMER1000";
    CustomerChanged?.Invoke(null, EventArgs.Empty);
    OrderDefaults.Reset();
}
```

**all — Qualify the field, property, event, and method references.**

```csharp
private static void ApplyDefaults()
{
    OrderDefaults._customerId = 1;
    OrderDefaults.CustomerName = "CUSTOMER1000";
    OrderDefaults.CustomerChanged?.Invoke(null, EventArgs.Empty);
    OrderDefaults.Reset();
}
```

### 11. In locals, members and parameters, prefer

- **EditorConfig key names:** `csharp_builtin_type_reference_style`, `resharper_csharp_builtin_type_reference_style`, `builtin_type_reference_style`, `resharper_builtin_type_reference_style`
- **What this controls:** Controls whether built-in types use C# aliases such as `int` or CLR names such as `Int32` in this context.
- **Documented choices:** Keyword (EditorConfig value: `use_keyword`); CLR type name (EditorConfig value: `use_clr_name`)
- **Current template value:** `resharper_csharp_builtin_type_reference_style = use_keyword` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_builtin_type_reference_style = use_keyword`.

**Reason:** C# aliases such as `int` and `string` are short and idiomatic in declarations; CLR names such as `Int32` and `String` expose framework names but add length and visual noise.

**Preview: what each distinct option value produces**

**use_keyword — use the C# keyword spelling**

```csharp
int count;
```

**use_clr_name — use the framework type name**

```csharp
Int32 count;
```

### 12. In member access expressions, prefer

- **EditorConfig key names:** `csharp_builtin_type_reference_for_member_access_style`, `resharper_csharp_builtin_type_reference_for_member_access_style`, `builtin_type_reference_for_member_access_style`, `resharper_builtin_type_reference_for_member_access_style`
- **What this controls:** Controls whether built-in types use C# aliases such as `int` or CLR names such as `Int32` in this context.
- **Documented choices:** Keyword (EditorConfig value: `use_keyword`); CLR type name (EditorConfig value: `use_clr_name`)
- **Current template value:** `resharper_csharp_builtin_type_reference_for_member_access_style = use_keyword` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_builtin_type_reference_for_member_access_style = use_keyword`.

**Reason:** Using C# aliases in member-access expressions such as `typeof(int)` keeps those references consistent with declarations; CLR names are available when the underlying framework name is intentionally emphasized.

**Preview: what each distinct option value produces**

**use_keyword — use the C# keyword spelling**

```csharp
var largest = int.MaxValue;
```

**use_clr_name — use the framework type name**

```csharp
var largest = Int32.MaxValue;
```

### 13. Also apply to native-sized integer types

- **EditorConfig key names:** `csharp_builtin_type_apply_to_native_integer`, `resharper_csharp_builtin_type_apply_to_native_integer`, `builtin_type_apply_to_native_integer`, `resharper_builtin_type_apply_to_native_integer`
- **What this controls:** Controls whether the selected built-in type convention also applies to `nint` and `nuint`.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_builtin_type_apply_to_native_integer = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_builtin_type_apply_to_native_integer = true`.

**Reason:** Extending the selected built-in-type convention to `nint` and `nuint` keeps pointer-sized integer declarations consistent with the ordinary integer aliases.

**Preview: what each distinct option value produces**

**true — apply the selected built-in spelling to nint/nuint as well**

```csharp
nint offset = 0;
var limit = IntPtr.MaxValue;
```

**false — leave native-sized integer spellings to their own style**

```csharp
IntPtr offset = IntPtr.Zero;
var limit = IntPtr.MaxValue;
```

### 14. Prefer fully qualified references

- **EditorConfig key names:** `csharp_prefer_qualified_reference`, `resharper_csharp_prefer_qualified_reference`, `prefer_qualified_reference`, `resharper_prefer_qualified_reference`
- **What this controls:** Controls how namespace imports and type names are written for **prefer fully qualified references**.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_prefer_qualified_reference = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_prefer_qualified_reference = false`.

**Reason:** Namespace imports keep ordinary type references short; fully qualified names make every dependency explicit at each use and can make a file substantially harder to scan.

**Preview: what each distinct option value produces**

**true — include the namespace in the reference**

```csharp
System.Text.StringBuilder builder;
```

**false — use an imported short type name**

```csharp
using System.Text;

StringBuilder builder;
```

### 15. Add 'using' directive to deepest scope

- **EditorConfig key names:** `csharp_add_imports_to_deepest_scope`, `resharper_csharp_add_imports_to_deepest_scope`, `add_imports_to_deepest_scope`, `resharper_add_imports_to_deepest_scope`
- **What this controls:** Controls how namespace imports and type names are written for **add 'using' directive to deepest scope**.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_add_imports_to_deepest_scope = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_add_imports_to_deepest_scope = false`.

**Reason:** Placing an import at the narrowest namespace where it is needed limits its scope, while a file-level import is easier to find and avoids repeating directives in nested namespaces.

**Preview: what each distinct option value produces**

**true — place the import beside the namespace that needs it**

```csharp
namespace Example.Orders
{
    using System.Text;

    public class Reader { }
}
```

**false — keep imports at the start of the file**

```csharp
using System.Text;

namespace Example.Orders
{
    public class Reader { }
}
```

### 16. Place 'System.*' and 'Windows.*' namespaces first when sorting 'using' directives

- **EditorConfig key names:** `dotnet_sort_system_directives_first`, `csharp_sort_usings_with_system_first`, `resharper_csharp_sort_usings_with_system_first`, `sort_usings_with_system_first`, `resharper_sort_usings_with_system_first`
- **What this controls:** Controls whether namespace declarations use file-scoped or brace-delimited block-scoped syntax.
- **Documented choices:** `true` or `false`
- **Current template value:** `dotnet_sort_system_directives_first = true`; `resharper_csharp_sort_usings_with_system_first = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template values `dotnet_sort_system_directives_first = true`; `resharper_csharp_sort_usings_with_system_first = true`.

**Reason:** Putting `System.*` and `Windows.*` imports first creates a predictable framework-versus-application grouping. Alphabetical sorting without this rule interleaves all namespaces by name.

**Preview: what each distinct option value produces**

**true — platform namespaces precede project namespaces**

```csharp
using System;
using System.Text;
using Example.Orders;
```

**false — sort without the special System/Windows-first grouping**

```csharp
using Example.Orders;
using System;
using System.Text;
```

### 17. Prefer fully qualified using name at nested scope

- **EditorConfig key names:** `csharp_qualified_using_at_nested_scope`, `resharper_csharp_qualified_using_at_nested_scope`, `qualified_using_at_nested_scope`, `resharper_qualified_using_at_nested_scope`
- **What this controls:** Controls how namespace imports and type names are written for **prefer fully qualified using name at nested scope**.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_qualified_using_at_nested_scope = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_qualified_using_at_nested_scope = false`.

**Reason:** Using a fully qualified name inside nested scopes makes the referenced namespace visible in place; an import shortens repeated names but requires readers to find the directive.

**Preview: what each distinct option value produces**

**true — retain the full namespace in a nested import**

```csharp
namespace Example.Orders
{
    using global::System.Collections.Generic;
}
```

**false — use the locally resolvable namespace name**

```csharp
namespace Example.Orders
{
    using System.Collections.Generic;
}
```

### 18. Use using alias directive to resolve conflicts

- **EditorConfig key names:** `csharp_allow_alias`, `resharper_csharp_allow_alias`, `allow_alias`, `resharper_allow_alias`
- **What this controls:** Controls how namespace imports and type names are written for **use using alias directive to resolve conflicts**.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_allow_alias = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_allow_alias = true`.

**Reason:** An alias can disambiguate two types with the same short name, but it creates another name a reader must resolve. Allow aliases only where they solve an actual conflict.

**Preview: what each distinct option value produces**

**true — introduce an alias to distinguish the two types**

```csharp
using OrderData = Example.Orders.Data;

OrderData.Order value;
```

**false — keep the reference qualified at each use**

```csharp
Example.Orders.Data.Order value;
```

### 19. Allow 'global::' prefix use

- **EditorConfig key names:** `csharp_can_use_global_alias`, `resharper_csharp_can_use_global_alias`, `can_use_global_alias`, `resharper_can_use_global_alias`
- **What this controls:** Controls how namespace imports and type names are written for **allow 'global::' prefix use**.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_can_use_global_alias = true` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_can_use_global_alias = true`.

**Reason:** `global::` forces name lookup from the root namespace and can avoid collisions with local namespaces. Omitting it keeps normal type references shorter when no collision exists.

**Preview: what each distinct option value produces**

**true — permit an explicit global namespace root**

```csharp
global::System.String value;
```

**false — omit the global namespace root**

```csharp
System.String value;
```

### 20. Prefer explicit/implicit private modifier for type members

- **EditorConfig key names:** `csharp_default_private_modifier`, `resharper_csharp_default_private_modifier`, `default_private_modifier`, `resharper_default_private_modifier`
- **What this controls:** Controls whether modifiers are written explicitly and the order in which they appear.
- **Documented choices:** Explicit (EditorConfig value: `explicit`); Implicit (EditorConfig value: `implicit`)
- **Current template value:** `resharper_csharp_default_private_modifier = explicit` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_default_private_modifier = explicit`.

**Reason:** The explicit modifier choice makes accessibility visible in source instead of requiring readers to infer the language default.

**Preview: what each distinct option value produces**

**Explicit**

Before formatting:

```csharp
class C
{
    int a;
    private int b;
}
```

After formatting:

```csharp
internal class C
{
    private int a;
    private int b;
}
```

**Implicit**

Before formatting:

```csharp
class C
{
    int a;
    private int b;
}
```

After formatting:

```csharp
internal class C
{
    int a;
    int b;
}
```

### 21. Prefer explicit/implicit internal modifier for types

- **EditorConfig key names:** `csharp_default_internal_modifier`, `resharper_csharp_default_internal_modifier`, `default_internal_modifier`, `resharper_default_internal_modifier`
- **What this controls:** Controls whether modifiers are written explicitly and the order in which they appear.
- **Documented choices:** Explicit (EditorConfig value: `explicit`); Implicit (EditorConfig value: `implicit`)
- **Current template value:** `resharper_csharp_default_internal_modifier = explicit` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_default_internal_modifier = explicit`.

**Reason:** The explicit modifier choice makes accessibility visible in source instead of requiring readers to infer the language default.

**Preview: what each distinct option value produces**

**Explicit**

Before formatting:

```csharp
namespace N
{
    class C
    {
    }

    internal class D
    {
    }
}
```

After formatting:

```csharp
namespace N;

internal class C
{
}

internal class D
{
}
```

**Implicit**

Before formatting:

```csharp
namespace N
{
    class C
    {
    }

    internal class D
    {
    }
}
```

After formatting:

```csharp
namespace N;

class C
{
}

class D
{
}
```

### 22. Modifiers order

- **EditorConfig key names:** `csharp_modifiers_order`, `resharper_csharp_modifiers_order`, `modifiers_order`, `resharper_modifiers_order`
- **What this controls:** Controls whether modifiers are written explicitly and the order in which they appear.
- **Documented choices:** JetBrains lists the property but does not publish a finite value list.
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Keep the template value `csharp_preferred_modifier_order = public,private,protected,internal,file,static,extern,new,virtual,abstract,sealed,override,readonly,unsafe,required,volatile,async:warning`.

**Reason:** A fixed modifier order lets reviewers find visibility, static behavior, and other modifiers in the same place on every declaration.

**Preview: what each distinct option value produces**

**Repository order — accessibility precedes static and async modifiers**

```csharp
public static async Task ReadAsync()
{
    await repository.ReadAsync().ConfigureAwait(true);
}
```

**Out-of-order example — ReSharper can report or sort this declaration**

```csharp
static public async Task ReadAsync()
{
    await repository.ReadAsync().ConfigureAwait(true);
}
```

### 23. Skip single arguments

- **EditorConfig key names:** `csharp_arguments_skip_single`, `resharper_csharp_arguments_skip_single`, `arguments_skip_single`, `resharper_arguments_skip_single`
- **What this controls:** Controls whether this category of call argument is written positionally or with its parameter name.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_arguments_skip_single = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Naming each argument ties its value to the destination parameter, which helps with ambiguous values but adds noise to obvious calls.

**Preview: what each distinct option value produces**

**true — skip a named-argument style change when the call has one argument**

```csharp
WriteLine(statusText);
```

**false — apply the configured named-argument style to one argument too**

```csharp
WriteLine(message: statusText);
```

### 24. Literal values

- **EditorConfig key names:** `csharp_arguments_literal`, `resharper_csharp_arguments_literal`, `arguments_literal`, `resharper_arguments_literal`
- **What this controls:** Controls which of the listed equivalent C# source forms ReSharper prefers for **literal values**.
- **Documented choices:** Positional argument (EditorConfig value: `positional`); Named argument (EditorConfig value: `named`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_arguments_literal = positional`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Named arguments make a literal’s destination parameter explicit; positional arguments are more compact and are clear when the call’s parameter order is already familiar.

**Preview: what each distinct option value produces**

**Positional — leave a numeric literal in its argument position**

```csharp
positionService.SetLimit(120);
```

**Named — label the numeric literal with its parameter**

```csharp
positionService.SetLimit(limit: 120);
```

### 25. String literal values

- **EditorConfig key names:** `csharp_arguments_string_literal`, `resharper_csharp_arguments_string_literal`, `arguments_string_literal`, `resharper_arguments_string_literal`
- **What this controls:** Controls which of the listed equivalent C# source forms ReSharper prefers for **string literal values**.
- **Documented choices:** Positional argument (EditorConfig value: `positional`); Named argument (EditorConfig value: `named`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_arguments_string_literal = positional`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Named arguments make a literal’s destination parameter explicit; positional arguments are more compact and are clear when the call’s parameter order is already familiar.

**Preview: what each distinct option value produces**

**Positional — leave a string literal in its argument position**

```csharp
positionService.SetName("CUSTOMER1000");
```

**Named — label the string literal with its parameter**

```csharp
positionService.SetName(name: "CUSTOMER1000");
```

### 26. Named expressions (variables, properties, methods, etc.)

- **EditorConfig key names:** `csharp_arguments_named`, `resharper_csharp_arguments_named`, `arguments_named`, `resharper_arguments_named`
- **What this controls:** Controls which of the listed equivalent C# source forms ReSharper prefers for **named expressions (variables, properties, methods, etc.)**.
- **Documented choices:** Positional argument (EditorConfig value: `positional`); Named argument (EditorConfig value: `named`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_arguments_named = positional`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Naming a variable or property argument shows which parameter receives the value. Positional form stays shorter when the call context already makes the mapping clear.

**Preview: what each distinct option value produces**

**Positional — rely on the argument position for an existing variable**

```csharp
positionService.SetOrder(currentOrder);
```

**Named — label an existing value with its destination parameter**

```csharp
positionService.SetOrder(position: currentOrder);
```

### 27. Anonymous methods (delegates and lambdas)

- **EditorConfig key names:** `csharp_arguments_anonymous_function`, `resharper_csharp_arguments_anonymous_function`, `arguments_anonymous_function`, `resharper_arguments_anonymous_function`
- **What this controls:** Controls which of the listed equivalent C# source forms ReSharper prefers for **anonymous methods (delegates and lambdas)**.
- **Documented choices:** Positional argument (EditorConfig value: `positional`); Named argument (EditorConfig value: `named`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_arguments_anonymous_function = positional`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Naming a lambda or delegate argument makes the callback’s parameter explicit at the call site, while positional syntax keeps the callback attached to a compact call.

**Preview: what each distinct option value produces**

**Positional — pass the callback in its declared position**

```csharp
positionService.OnChanged(value => Refresh(value));
```

**Named — label the callback argument**

```csharp
positionService.OnChanged(onChanged: value => Refresh(value));
```

### 28. Other

- **EditorConfig key names:** `csharp_arguments_other`, `resharper_csharp_arguments_other`, `arguments_other`, `resharper_arguments_other`
- **What this controls:** Controls which of the listed equivalent C# source forms ReSharper prefers for **other**.
- **Documented choices:** Positional argument (EditorConfig value: `positional`); Named argument (EditorConfig value: `named`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_arguments_other = positional`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This applies the named-versus-positional argument choice to argument expressions not covered by the more specific literal, string, identifier, or lambda categories.

**Preview: what each distinct option value produces**

**Positional — omit a parameter name when its position and value are clear**

```csharp
positionService.Read(accountId, historicalStart);
```

**Named — attach the parameter name to the value**

```csharp
positionService.Read(accountId: accountId, historicalStart: historicalStart);
```

### 29. Remove redundant parentheses

- **EditorConfig key names:** `csharp_parentheses_redundancy_style`, `resharper_csharp_parentheses_redundancy_style`, `parentheses_redundancy_style`, `resharper_parentheses_redundancy_style`
- **What this controls:** Controls when cleanup adds or removes parentheses around the specified C# expressions and operators.
- **Documented choices:** Always (EditorConfig value: `remove`); If not clarifies precedence (EditorConfig value: `remove_if_not_clarifies_precedence`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_parentheses_redundancy_style = remove_if_not_clarifies_precedence`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Remove only parentheses that do not clarify precedence, so grouping that helps a reader remains visible.

**Preview: what each distinct option value produces**

**Always — remove grouping parentheses that do not affect operator precedence**

```csharp
var total = distance * scale + offset;
```

**If not clarifies precedence — retain parentheses when they make the intended grouping easier to see**

```csharp
var total = (distance * scale) + offset;
var adjusted = (distance + offset) * scale;
```

### 30. In 'if' statement

- **EditorConfig key names:** `csharp_braces_for_ifelse`, `resharper_csharp_braces_for_ifelse`, `braces_for_ifelse`, `resharper_braces_for_ifelse`
- **What this controls:** Controls when a single nested statement in an 'if' statement must be surrounded by braces.
- **Documented choices:** Do not enforce (EditorConfig value: `not_required`); Enforce if any part requires braces (EditorConfig value: `not_required_for_both`); Enforce always (EditorConfig value: `required`); Enforce if body is multi-line (EditorConfig value: `required_for_multiline`); Enforce if statement is multi-line (EditorConfig value: `required_for_multiline_statement`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.
- **Related analyzer rule, not a ReSharper value:** `csharp_prefer_braces = true:warning` requires braces for C# files; the ReSharper setting above is still unpinned unless a ReSharper-specific key is shown.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `BRACES_FOR_IFELSE = Required; FORCE_IFELSE_BRACES_STYLE = ALWAYS_ADD`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Enforcing braces always matches the active `csharp_prefer_braces = true:warning` rule and StyleCop SA1503, so ReSharper cleanup and the analyzers agree. Braces also stop indentation from implying that a second statement belongs to the `if` body when only the first one does.

**Preview: what each distinct option value produces**

**Do not enforce — preserve the two valid brace choices as authored**

```csharp
if (isConnected) Start();

if (hasHistory)
{
    Load();
    Validate();
}
else
    UseFallback();
```

**Enforce if any part requires braces — if either branch uses braces, add braces to the paired branch too**

```csharp
if (hasHistory)
{
    Load();
    Validate();
}
else
{
    UseFallback();
}
```

**Enforce always — add braces even around a one-line body**

```csharp
if (isConnected)
{
    Start();
}
```

**Enforce if body is multi-line — add braces when the single statement itself wraps across lines**

```csharp
if (hasHistory)
    LoadHistoricalOrders(
        customerId,
        historicalStart,
        historicalEnd);
```

**Enforce if statement is multi-line — add braces when a wrapped condition makes the if statement span lines**

```csharp
if (isConnected
    && hasHistory)
{
    LoadHistoricalOrders(customerId, historicalStart, historicalEnd);
}
```

### 31. In 'for' statement

- **EditorConfig key names:** `csharp_braces_for_for`, `resharper_csharp_braces_for_for`, `braces_for_for`, `resharper_braces_for_for`
- **What this controls:** Controls when a single nested statement in an 'for' statement must be surrounded by braces.
- **Documented choices:** Do not enforce (EditorConfig value: `not_required`); Enforce always (EditorConfig value: `required`); Enforce if body is multi-line (EditorConfig value: `required_for_multiline`); Enforce if statement is multi-line (EditorConfig value: `required_for_multiline_statement`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.
- **Related analyzer rule, not a ReSharper value:** `csharp_prefer_braces = true:warning` requires braces for C# files; the ReSharper setting above is still unpinned unless a ReSharper-specific key is shown.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `BRACES_FOR_FOR = Required; FORCE_FOR_BRACES_STYLE = ALWAYS_ADD`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Enforcing braces always matches the active `csharp_prefer_braces = true:warning` rule and StyleCop SA1503, so ReSharper cleanup and the analyzers agree. Braces also stop indentation from implying that a second statement belongs to the `for` body when only the first one does.

**Preview: what each distinct option value produces**

**Do not enforce — retain a short unbraced loop body**

```csharp
for (var index = firstIndex; index < endIndex; index++)
    ReadOrder(index);
```

**Enforce always — brace even a short loop body**

```csharp
for (var index = firstIndex; index < endIndex; index++)
{
    ReadOrder(index);
}
```

**Enforce if body is multi-line — brace a loop whose one call wraps across lines**

```csharp
for (var index = firstIndex; index < endIndex; index++)
{
    ReadOrder(
        index,
        historicalStart,
        historicalEnd);
}
```

**Enforce if statement is multi-line — brace a loop whose header is split across lines**

```csharp
for (var index = firstIndex;
     index < endIndex;
     index++)
{
    ReadOrder(index);
}
```

### 32. In 'foreach' statement

- **EditorConfig key names:** `csharp_braces_for_foreach`, `resharper_csharp_braces_for_foreach`, `braces_for_foreach`, `resharper_braces_for_foreach`
- **What this controls:** Controls when a single nested statement in an 'foreach' statement must be surrounded by braces.
- **Documented choices:** Do not enforce (EditorConfig value: `not_required`); Enforce always (EditorConfig value: `required`); Enforce if body is multi-line (EditorConfig value: `required_for_multiline`); Enforce if statement is multi-line (EditorConfig value: `required_for_multiline_statement`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.
- **Related analyzer rule, not a ReSharper value:** `csharp_prefer_braces = true:warning` requires braces for C# files; the ReSharper setting above is still unpinned unless a ReSharper-specific key is shown.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `BRACES_FOR_FOREACH = Required; FORCE_FOREACH_BRACES_STYLE = ALWAYS_ADD`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Enforcing braces always matches the active `csharp_prefer_braces = true:warning` rule and StyleCop SA1503, so ReSharper cleanup and the analyzers agree. Braces also stop indentation from implying that a second statement belongs to the `foreach` body when only the first one does.

**Preview: what each distinct option value produces**

**Do not enforce — retain a short unbraced loop body**

```csharp
foreach (var position in positions)
    Save(position);
```

**Enforce always — brace even a short loop body**

```csharp
foreach (var position in positions)
{
    Save(position);
}
```

**Enforce if body is multi-line — brace a loop whose one call wraps across lines**

```csharp
foreach (var position in positions)
{
    SaveOrder(
        position,
        historicalStart,
        historicalEnd);
}
```

**Enforce if statement is multi-line — brace a loop whose collection expression wraps across lines**

```csharp
foreach (var position in
         positionReader.ReadHistoricalRange(customerId, historicalStart, historicalEnd))
{
    Save(position);
}
```

### 33. In 'while' statement

- **EditorConfig key names:** `csharp_braces_for_while`, `resharper_csharp_braces_for_while`, `braces_for_while`, `resharper_braces_for_while`
- **What this controls:** Controls when a single nested statement in an 'while' statement must be surrounded by braces.
- **Documented choices:** Do not enforce (EditorConfig value: `not_required`); Enforce always (EditorConfig value: `required`); Enforce if body is multi-line (EditorConfig value: `required_for_multiline`); Enforce if statement is multi-line (EditorConfig value: `required_for_multiline_statement`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.
- **Related analyzer rule, not a ReSharper value:** `csharp_prefer_braces = true:warning` requires braces for C# files; the ReSharper setting above is still unpinned unless a ReSharper-specific key is shown.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `BRACES_FOR_WHILE = Required; FORCE_WHILE_BRACES_STYLE = ALWAYS_ADD`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Enforcing braces always matches the active `csharp_prefer_braces = true:warning` rule and StyleCop SA1503, so ReSharper cleanup and the analyzers agree. Braces also stop indentation from implying that a second statement belongs to the `while` body when only the first one does.

**Preview: what each distinct option value produces**

**Do not enforce — retain a short unbraced loop body**

```csharp
while (hasMoreRows)
    ReadNextRow();
```

**Enforce always — brace even a short loop body**

```csharp
while (hasMoreRows)
{
    ReadNextRow();
}
```

**Enforce if body is multi-line — brace a loop whose one call wraps across lines**

```csharp
while (hasMoreRows)
{
    ReadNextRow(
        customerId,
        historicalStart,
        historicalEnd);
}
```

**Enforce if statement is multi-line — brace a loop with a wrapped condition**

```csharp
while (hasMoreRows
       && isWithinHistoricalWindow)
{
    ReadNextRow();
}
```

### 34. In 'do-while' statement

- **EditorConfig key names:** `csharp_braces_for_dowhile`, `resharper_csharp_braces_for_dowhile`, `braces_for_dowhile`, `resharper_braces_for_dowhile`
- **What this controls:** Controls when a single nested statement in an 'do-while' statement must be surrounded by braces.
- **Documented choices:** Do not enforce (EditorConfig value: `not_required`); Enforce always (EditorConfig value: `required`); Enforce if body is multi-line (EditorConfig value: `required_for_multiline`); Enforce if statement is multi-line (EditorConfig value: `required_for_multiline_statement`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.
- **Related analyzer rule, not a ReSharper value:** `csharp_prefer_braces = true:warning` requires braces for C# files; the ReSharper setting above is still unpinned unless a ReSharper-specific key is shown.

**Recommendation:** Proposed value: `resharper_csharp_braces_for_dowhile = required`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Enforcing braces always matches the active `csharp_prefer_braces = true:warning` rule and StyleCop SA1503, so ReSharper cleanup and the analyzers agree. Braces also stop indentation from implying that a second statement belongs to the `do-while` body when only the first one does.

**Preview: what each distinct option value produces**

**Do not enforce — retain a short unbraced body**

```csharp
do ReadNextRow(); while (hasMoreRows);
```

**Enforce always — brace even a short body**

```csharp
do
{
    ReadNextRow();
}
while (hasMoreRows);
```

**Enforce if body is multi-line — brace a body call that spans lines**

```csharp
do
{
    ReadNextRow(
        customerId,
        historicalStart,
        historicalEnd);
}
while (hasMoreRows);
```

**Enforce if statement is multi-line — brace a multi-line do-while statement**

```csharp
do
{
    ReadNextRow();
}
while (hasMoreRows
       && isWithinHistoricalWindow);
```

### 35. In 'using' statement

- **EditorConfig key names:** `csharp_braces_for_using`, `resharper_csharp_braces_for_using`, `braces_for_using`, `resharper_braces_for_using`
- **What this controls:** Controls when a single nested statement in an 'using' statement must be surrounded by braces.
- **Documented choices:** Do not enforce (EditorConfig value: `not_required`); Enforce always (EditorConfig value: `required`); Enforce if body is multi-line (EditorConfig value: `required_for_multiline`); Enforce if statement is multi-line (EditorConfig value: `required_for_multiline_statement`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.
- **Related analyzer rule, not a ReSharper value:** `csharp_prefer_braces = true:warning` requires braces for C# files; the ReSharper setting above is still unpinned unless a ReSharper-specific key is shown.

**Recommendation:** Proposed value: `resharper_csharp_braces_for_using = required`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Enforcing braces always matches the active `csharp_prefer_braces = true:warning` rule and StyleCop SA1503, so ReSharper cleanup and the analyzers agree. Braces also stop indentation from implying that a second statement belongs to the `using` body when only the first one does.

**Preview: what each distinct option value produces**

**Do not enforce — retain a short unbraced using body**

```csharp
using (var reader = OpenReader())
    ReadCurrent(reader);
```

**Enforce always — brace even a short using body**

```csharp
using (var reader = OpenReader())
{
    ReadCurrent(reader);
}
```

**Enforce if body is multi-line — brace a using body whose single call wraps across lines**

```csharp
using (var reader = OpenReader())
{
    ReadHistorical(
        reader,
        historicalStart,
        historicalEnd);
}
```

**Enforce if statement is multi-line — brace a using statement with a wrapped customer expression**

```csharp
using (var reader =
       OpenHistoricalReader(customerId, historicalStart, historicalEnd))
{
    ReadCurrent(reader);
}
```

### 36. In 'lock' statement

- **EditorConfig key names:** `csharp_braces_for_lock`, `resharper_csharp_braces_for_lock`, `braces_for_lock`, `resharper_braces_for_lock`
- **What this controls:** Controls when a single nested statement in an 'lock' statement must be surrounded by braces.
- **Documented choices:** Do not enforce (EditorConfig value: `not_required`); Enforce always (EditorConfig value: `required`); Enforce if body is multi-line (EditorConfig value: `required_for_multiline`); Enforce if statement is multi-line (EditorConfig value: `required_for_multiline_statement`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.
- **Related analyzer rule, not a ReSharper value:** `csharp_prefer_braces = true:warning` requires braces for C# files; the ReSharper setting above is still unpinned unless a ReSharper-specific key is shown.

**Recommendation:** Proposed value: `resharper_csharp_braces_for_lock = required`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Enforcing braces always matches the active `csharp_prefer_braces = true:warning` rule and StyleCop SA1503, so ReSharper cleanup and the analyzers agree. Braces also stop indentation from implying that a second statement belongs to the `lock` body when only the first one does.

**Preview: what each distinct option value produces**

**Do not enforce — retain a short unbraced lock body**

```csharp
lock (positionGate)
    UpdateCurrentOrder();
```

**Enforce always — brace even a short lock body**

```csharp
lock (positionGate)
{
    UpdateCurrentOrder();
}
```

**Enforce if body is multi-line — brace a lock body whose one call wraps across lines**

```csharp
lock (positionGate)
{
    UpdateHistoricalOrder(
        customerId,
        historicalStart,
        historicalEnd);
}
```

**Enforce if statement is multi-line — brace a lock statement with a wrapped lock expression**

```csharp
lock (GetOrderGate(
         customerId,
         historicalStart))
{
    UpdateCurrentOrder();
}
```

### 37. In 'fixed' statement

- **EditorConfig key names:** `csharp_braces_for_fixed`, `resharper_csharp_braces_for_fixed`, `braces_for_fixed`, `resharper_braces_for_fixed`
- **What this controls:** Controls when a single nested statement in an 'fixed' statement must be surrounded by braces.
- **Documented choices:** Do not enforce (EditorConfig value: `not_required`); Enforce always (EditorConfig value: `required`); Enforce if body is multi-line (EditorConfig value: `required_for_multiline`); Enforce if statement is multi-line (EditorConfig value: `required_for_multiline_statement`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.
- **Related analyzer rule, not a ReSharper value:** `csharp_prefer_braces = true:warning` requires braces for C# files; the ReSharper setting above is still unpinned unless a ReSharper-specific key is shown.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `FORCE_FIXED_BRACES_STYLE = ALWAYS_ADD`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** Enforcing braces always matches the active `csharp_prefer_braces = true:warning` rule and StyleCop SA1503, so ReSharper cleanup and the analyzers agree. Braces also stop indentation from implying that a second statement belongs to the `fixed` body when only the first one does.

**Preview: what each distinct option value produces**

**Do not enforce — retain a short unbraced fixed body**

```csharp
fixed (char* characters = text)
    ReadFirstCharacter(characters);
```

**Enforce always — brace even a short fixed body**

```csharp
fixed (char* characters = text)
{
    ReadFirstCharacter(characters);
}
```

**Enforce if body is multi-line — brace a fixed body whose one call wraps across lines**

```csharp
fixed (char* characters = text)
{
    ReadFixedBuffer(
        characters,
        startIndex,
        elementCount);
}
```

**Enforce if statement is multi-line — brace a fixed statement with a wrapped buffer expression**

```csharp
fixed (char* characters =
       GetBufferPointer(text, startIndex))
{
    ReadFirstCharacter(characters);
}
```

### 38. Remove redundant braces

- **EditorConfig key names:** `csharp_braces_redundant`, `resharper_csharp_braces_redundant`, `braces_redundant`, `resharper_braces_redundant`
- **What this controls:** Controls whether redundant braces around a single nested statement are removed.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_braces_redundant = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Removing braces shortens single-statement branches but leaves later edits more vulnerable to misleading indentation. Keeping braces makes the exact controlled statement explicit and safer to extend.

**Preview: what each distinct option value produces**

**true — remove braces around a single statement when safe**

```csharp
if (isReady)
    Start();
```

**false — retain braces even around a single statement**

```csharp
if (isReady)
{
    Start();
}
```

### 39. Methods and operators

- **EditorConfig key names:** `csharp_method_or_operator_body`, `resharper_csharp_method_or_operator_body`, `method_or_operator_body`, `resharper_method_or_operator_body`
- **What this controls:** Controls whether methods and operators use an expression body (`=>`) or a brace-delimited block body.
- **Documented choices:** Expression body (EditorConfig value: `expression_body`); Block body (EditorConfig value: `block_body`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Keep the template value `csharp_style_expression_bodied_methods = when_on_single_line:warning`.

**Reason:** An expression body is concise for a method or operator that consists of one expression; a block body gives the implementation a visible place for multiple steps and future expansion.

**Preview: what each distinct option value produces**

**Expression body**

Before formatting:

```csharp
class Preview
{
    int Add(int a, int b)
    {
        return a + b;
    }

    void SideEffect(DB db)
    {
        Drop(db);
    }

    static bool operator true(Preview p)
    {
        return false;
    }
}
```

After formatting:

```csharp
internal class Preview
{
    private int Add(int a, int b) => a + b;

    private void SideEffect(DB db)
    {
        Drop(db);
    }

    static bool operator true(Preview p) => false;
}
```

**Block body**

Before formatting:

```csharp
class Preview
{
    int Add(int a, int b)
    {
        return a + b;
    }

    void SideEffect(DB db)
    {
        Drop(db);
    }

    static bool operator true(Preview p)
    {
        return false;
    }
}
```

After formatting:

```csharp
internal class Preview
{
    private int Add(int a, int b)
    {
        return a + b;
    }

    private void SideEffect(DB db)
    {
        Drop(db);
    }

    static bool operator true(Preview p)
    {
        return false;
    }
}
```

### 40. Local functions

- **EditorConfig key names:** `csharp_local_function_body`, `resharper_csharp_local_function_body`, `local_function_body`, `resharper_local_function_body`
- **What this controls:** Controls whether local functions use an expression body (`=>`) or a brace-delimited block body.
- **Documented choices:** Expression body (EditorConfig value: `expression_body`); Block body (EditorConfig value: `block_body`)
- **Current template value:** `resharper_local_function_body = expression_body` in the template's `[*.cs]` section

**Recommendation:** Keep the accepted expression-body preferences. They support concise one-expression helpers; multi-statement helpers remain block-bodied because they cannot be represented as one expression.

**Reason:** An expression body keeps a one-expression local helper compact; a block body emphasizes a helper that performs several steps or needs its own statement structure.

**Preview: what each distinct option value produces**

**Expression body**

Before formatting:

```csharp
class Demo
{
    public void Preview()
    {
        int CalculateTheAnswer()
        {
            return 42;
        }

        int answer = CalculateTheAnswer();
        Output(answer);
    }
}
```

After formatting:

```csharp
internal class Demo
{
    public void Preview()
    {
        int CalculateTheAnswer() => 42;

        int answer = CalculateTheAnswer();
        Output(answer);
    }
}
```

**Block body**

Before formatting:

```csharp
class Demo
{
    public void Preview()
    {
        int CalculateTheAnswer()
        {
            return 42;
        }

        int answer = CalculateTheAnswer();
        Output(answer);
    }
}
```

After formatting:

```csharp
internal class Demo
{
    public void Preview()
    {
        int CalculateTheAnswer()
        {
            return 42;
        }

        int answer = CalculateTheAnswer();
        Output(answer);
    }
}
```

### 41. Constructors and destructors

- **EditorConfig key names:** `csharp_constructor_or_destructor_body`, `resharper_csharp_constructor_or_destructor_body`, `constructor_or_destructor_body`, `resharper_constructor_or_destructor_body`
- **What this controls:** Controls whether constructors and destructors use an expression body (`=>`) or a brace-delimited block body.
- **Documented choices:** Expression body (EditorConfig value: `expression_body`); Block body (EditorConfig value: `block_body`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Keep the template value `csharp_style_expression_bodied_constructors = false:warning`.

**Reason:** A block body is the familiar place for initialization and cleanup steps. An expression body is only useful when the constructor or destructor truly delegates one operation.

**Preview: what each distinct option value produces**

**Expression body**

Before formatting:

```csharp
class Preview
{
    public Preview(string message)
    {
        Message = message;
    }

    ~Preview()
    {
        throw new Exception();
    }
}
```

After formatting:

```csharp
internal class Preview
{
    public Preview(string message) => Message = message;

    ~Preview() => throw new Exception();
}
```

**Block body**

Before formatting:

```csharp
class Preview
{
    public Preview(string message)
    {
        Message = message;
    }

    ~Preview()
    {
        throw new Exception();
    }
}
```

After formatting:

```csharp
internal class Preview
{
    public Preview(string message)
    {
        Message = message;
    }

    ~Preview()
    {
        throw new Exception();
    }
}
```

### 42. Properties, indexers, and events

- **EditorConfig key names:** `csharp_accessor_owner_body`, `resharper_csharp_accessor_owner_body`, `accessor_owner_body`, `resharper_accessor_owner_body`
- **What this controls:** Controls whether properties, indexers, and events use an expression body (`=>`) or a brace-delimited block body.
- **Documented choices:** Expression body (EditorConfig value: `expression_body`); Accessors with expression body (EditorConfig value: `accessors_with_expression_body`); Accessors with block body (EditorConfig value: `accessors_with_block_body`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Keep the template values `csharp_style_expression_bodied_properties = when_on_single_line:warning`; `csharp_style_expression_bodied_indexers = when_on_single_line:warning`; `csharp_style_expression_bodied_accessors = when_on_single_line:warning`; `csharp_style_expression_bodied_operators = when_on_single_line:warning`.

**Reason:** Expression-bodied accessors keep a trivial getter close to its property name; block accessors remain clearer when the member contains several meaningful operations.

**Preview: what each distinct option value produces**

**Expression body**

Before formatting:

```csharp
class Preview
{
    int PropertyA
    {
        get { return field; }
        set { field = value; }
    }

    int PropertyB => field;

    int this[int i]
    {
        get { return array[i]; }
        set { array[i] = value; }
    }

    event EventHandler MissionComplete
    {
        add { action += value; }
        remove { action -= value; }
    }
}
```

After formatting:

```csharp
internal class Preview
{
    private int PropertyA
    {
        get => field;
        set => field = value;
    }

    private int PropertyB => field;

    private int this[int i]
    {
        get => array[i];
        set => array[i] = value;
    }

    private event EventHandler MissionComplete
    {
        add => action += value;
        remove => action -= value;
    }
}
```

**Accessors with expression body**

Before formatting:

```csharp
class Preview
{
    int PropertyA
    {
        get { return field; }
        set { field = value; }
    }

    int PropertyB => field;

    int this[int i]
    {
        get { return array[i]; }
        set { array[i] = value; }
    }

    event EventHandler MissionComplete
    {
        add { action += value; }
        remove { action -= value; }
    }
}
```

After formatting:

```csharp
internal class Preview
{
    private int PropertyA
    {
        get => field;
        set => field = value;
    }

    private int PropertyB
    {
        get => field;
    }

    private int this[int i]
    {
        get => array[i];
        set => array[i] = value;
    }

    private event EventHandler MissionComplete
    {
        add => action += value;
        remove => action -= value;
    }
}
```

**Accessors with block body**

Before formatting:

```csharp
class Preview
{
    int PropertyA
    {
        get { return field; }
        set { field = value; }
    }

    int PropertyB => field;

    int this[int i]
    {
        get { return array[i]; }
        set { array[i] = value; }
    }

    event EventHandler MissionComplete
    {
        add { action += value; }
        remove { action -= value; }
    }
}
```

After formatting:

```csharp
internal class Preview
{
    private int PropertyA
    {
        get { return field; }
        set { field = value; }
    }

    private int PropertyB
    {
        get { return field; }
    }

    private int this[int i]
    {
        get { return array[i]; }
        set { array[i] = value; }
    }

    private event EventHandler MissionComplete
    {
        add { action += value; }
        remove { action -= value; }
    }
}
```

### 43. Namespaces

- **EditorConfig key names:** `csharp_namespace_body`, `resharper_csharp_namespace_body`, `namespace_body`, `resharper_namespace_body`
- **What this controls:** Controls whether namespace declarations use file-scoped or brace-delimited block-scoped syntax.
- **Documented choices:** File-scoped (EditorConfig value: `file_scoped`); Block-scoped (EditorConfig value: `block_scoped`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Keep the template value `csharp_style_namespace_declarations = file_scoped:warning`.

**Reason:** A block-scoped namespace makes namespace boundaries explicit and provides a natural place for namespace-scoped imports, at the cost of an extra indentation level.

**Preview: what each distinct option value produces**

**File-scoped**

Before formatting:

```csharp
namespace PreviewNamespace
{
    public class C
    {
    }
}
```

After formatting:

```csharp
namespace PreviewNamespace;

public class C
{
}
```

**Block-scoped**

Before formatting:

```csharp
namespace PreviewNamespace
{
    public class C
    {
    }
}
```

After formatting:

```csharp
namespace PreviewNamespace
{
    public class C
    {
    }
}
```

### 44. Apply style heuristics

- **EditorConfig key names:** `csharp_use_heuristics_for_body_style`, `resharper_csharp_use_heuristics_for_body_style`, `use_heuristics_for_body_style`, `resharper_use_heuristics_for_body_style`
- **What this controls:** Controls which of the listed equivalent C# source forms ReSharper prefers for **apply style heuristics**.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_use_heuristics_for_body_style = true`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Context-sensitive heuristics can keep a trivial expression compact and retain a block for more involved logic; disabling them would apply one body form uniformly.

**Preview: what each distinct option value produces**

**true — allow context-sensitive style selection**

```csharp
int Add(int left, int right) => left + right;
void Save()
{
    repository.Save();
}
```

**false — apply the selected body preference uniformly**

```csharp
int Add(int left, int right)
{
    return left + right;
}
void Save()
{
    repository.Save();
}
```

### 45. Join or separate attributes in section

- **EditorConfig key names:** `csharp_force_attribute_style`, `resharper_csharp_force_attribute_style`, `force_attribute_style`, `resharper_force_attribute_style`
- **What this controls:** Controls whether related attributes share one section or appear in separate sections.
- **Documented choices:** Join (EditorConfig value: `join`); Separate (EditorConfig value: `separate`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_force_attribute_style = separate`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** Joining attributes conserves vertical space when several annotations apply to one declaration; separate lines make each annotation easier to notice and review.

**Preview: what each distinct option value produces**

**Join**

Before formatting:

```csharp
namespace N
{
    [Attr1, Attr2]
    [Attr3]
    class C
    {
    }
}
```

After formatting:

```csharp
namespace N;

[Attr1, Attr2, Attr3]
internal class C
{
}
```

**Separate**

Before formatting:

```csharp
namespace N
{
    [Attr1, Attr2]
    [Attr3]
    class C
    {
    }
}
```

After formatting:

```csharp
namespace N;

[Attr1]
[Attr2]
[Attr3]
internal class C
{
}
```

### 46. Before a new line in multiline lists

- **EditorConfig key names:** `csharp_trailing_comma_in_multiline_lists`, `resharper_csharp_trailing_comma_in_multiline_lists`, `trailing_comma_in_multiline_lists`, `resharper_trailing_comma_in_multiline_lists`
- **What this controls:** Controls whether the final item in the specified list form is followed by a trailing comma.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_trailing_comma_in_multiline_lists = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_trailing_comma_in_multiline_lists = false`.

**Reason:** This controls whether list separators appear at the end of the previous item or at the start of the next line. Keeping punctuation with its item follows the repository’s conventional C# layout.

**Preview: what each distinct option value produces**

**true**

```csharp
var myArray = new[]
{
    item1,
    item2,
};
```

**false**

```csharp
var myArray = new[]
{
    item1,
    item2
};
```

### 47. When the last element is not followed by a new line

- **EditorConfig key names:** `csharp_trailing_comma_in_singleline_lists`, `resharper_csharp_trailing_comma_in_singleline_lists`, `trailing_comma_in_singleline_lists`, `resharper_trailing_comma_in_singleline_lists`
- **What this controls:** Controls whether the final item in the specified list form is followed by a trailing comma.
- **Documented choices:** `true` or `false`
- **Current template value:** `resharper_csharp_trailing_comma_in_singleline_lists = false`; `resharper_trailing_comma_in_singleline_lists = false` in the template's `[*.cs]` section

**Recommendation:** Keep the template value `resharper_csharp_trailing_comma_in_singleline_lists = false`.

**Reason:** This controls whether a trailing comma is emitted when the final item is followed directly by the closing delimiter. The candidate omits that comma to match the team’s explicit preference against trailing commas.

**Preview: what each distinct option value produces**

**true**

```csharp
var myArray = new[] { item1, item2, };
```

**false**

```csharp
var myArray = new[] { item1, item2 };
```

### 48. When created type is evident from usage

- **EditorConfig key names:** `csharp_object_creation_when_type_evident`, `resharper_csharp_object_creation_when_type_evident`, `object_creation_when_type_evident`, `resharper_object_creation_when_type_evident`
- **What this controls:** Controls whether object creation repeats its type after `new` or relies on the target type.
- **Documented choices:** Omit type: 'new()' (EditorConfig value: `target_typed`); Specify type: 'new T()' (EditorConfig value: `explicitly_typed`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_object_creation_when_type_evident = target_typed`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** When the target type is visible in the assignment or return context, `new()` avoids repeating it; writing `new Order()` is self-contained but repeats the same type.

**Preview: what each distinct option value produces**

**target_typed — rely on the declared target type**

```csharp
Order position = new();
```

**explicitly_typed — repeat the created type**

```csharp
Order position = new Order();
```

### 49. When created type is not evident from usage

- **EditorConfig key names:** `csharp_object_creation_when_type_not_evident`, `resharper_csharp_object_creation_when_type_not_evident`, `object_creation_when_type_not_evident`, `resharper_object_creation_when_type_not_evident`
- **What this controls:** Controls whether object creation repeats its type after `new` or relies on the target type.
- **Documented choices:** Omit type: 'new()' (EditorConfig value: `target_typed`); Specify type: 'new T()' (EditorConfig value: `explicitly_typed`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_object_creation_when_type_not_evident = explicitly_typed`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** When the target type is not visible from the surrounding expression, `new Order()` tells the reader what is created; `new()` requires finding the type elsewhere.

**Preview: what each distinct option value produces**

**target_typed — request target typing where the surrounding context can infer it**

```csharp
return new();
```

**explicitly_typed — state the constructed type at the call site**

```csharp
return new Order();
```

### 50. When type is evident from usage

- **EditorConfig key names:** `csharp_default_value_when_type_evident`, `resharper_csharp_default_value_when_type_evident`, `default_value_when_type_evident`, `resharper_default_value_when_type_evident`
- **What this controls:** Controls whether default values use `default` or the explicit `default(Type)` form.
- **Documented choices:** Omit type: 'default' (EditorConfig value: `default_literal`); Specify type: 'default(T)' (EditorConfig value: `default_expression`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Keep the template value `csharp_prefer_simple_default_expression = true:warning`.

**Reason:** `default` relies on the assignment or return target to supply its type. That keeps the expression short when the context already identifies the type.

**Preview: what each distinct option value produces**

**default_literal — use the short default literal**

```csharp
Order position = default;
```

**default_expression — include the type in the default expression**

```csharp
Order position = default(Order);
```

### 51. When type is not evident from usage

- **EditorConfig key names:** `csharp_default_value_when_type_not_evident`, `resharper_csharp_default_value_when_type_not_evident`, `default_value_when_type_not_evident`, `resharper_default_value_when_type_not_evident`
- **What this controls:** Controls which of the listed equivalent C# source forms ReSharper prefers for **when type is not evident from usage**.
- **Documented choices:** Omit type: 'default' (EditorConfig value: `default_literal`); Specify type: 'default(T)' (EditorConfig value: `default_expression`)
- **Current template value:** `resharper_default_value_when_type_not_evident = default_expression` in the template's `[*.cs]` section

**Recommendation:** Proposed value: `resharper_csharp_default_value_when_type_not_evident = default_expression`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** `default(Order)` carries its type at the expression itself, so the meaning remains clear even without inspecting an assignment or return target.

**Preview: what each distinct option value produces**

**default_literal — use the short default literal when context supplies the type**

```csharp
return default;
```

**default_expression — spell out the target type**

```csharp
return default(Order);
```

### 52. Null checking pattern style

- **EditorConfig key names:** `csharp_null_checking_pattern_style`, `resharper_csharp_null_checking_pattern_style`, `null_checking_pattern_style`, `resharper_null_checking_pattern_style`
- **What this controls:** Controls whether null checks use the `{ }` property pattern or the explicit `not null` pattern.
- **Documented choices:** '{ }' pattern (EditorConfig value: `empty_recursive_pattern`); 'not null' pattern (EditorConfig value: `not_null_pattern`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_null_checking_pattern_style = not_null_pattern`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** `is not null` states the check directly and is immediately recognizable; `{ }` uses a compact recursive pattern but can be less obvious to readers unfamiliar with that syntax.

**Preview: what each distinct option value produces**

**empty_recursive_pattern — use the empty property pattern**

```csharp
if (position is { })
{
    Process(position);
}
```

**not_null_pattern — use the explicit not-null pattern**

```csharp
if (position is not null)
{
    Process(position);
}
```

### 53. Around operands of the following operations

- **EditorConfig key names:** `csharp_parentheses_non_obvious_operations`, `resharper_csharp_parentheses_non_obvious_operations`, `parentheses_non_obvious_operations`
- **What this controls:** Controls when cleanup adds or removes parentheses around the specified C# expressions and operators.
- **Documented choices:** * / % (EditorConfig value: `multiplicative`); + - (EditorConfig value: `additive`); * / % + - (EditorConfig value: `arithmetic`); << >> (EditorConfig value: `shift`); < > <= >= (EditorConfig value: `relational`); == != (EditorConfig value: `equality`); & (EditorConfig value: `bitwise_and`); ^ (EditorConfig value: `bitwise_exclusive_or`); | (EditorConfig value: `bitwise_inclusive_or`); & ^ | (EditorConfig value: `bitwise`); && (EditorConfig value: `conditional_and`); || (EditorConfig value: `conditional_or`); && || (EditorConfig value: `conditional`); ?? (EditorConfig value: `null_coalescing`); .. (EditorConfig value: `range`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value, given as ReSharper's internal setting name: `PARENTHESES_NON_OBVIOUS_OPERATIONS = Shift, Bitwise, Conditional`. Pin the matching EditorConfig key only after the preview and a cleanup trial agree.

**Reason:** The selected operator groups receive visible parentheses at precedence boundaries that can be hard to scan; retain additional grouping manually when it clarifies intent.

**Preview: what each distinct option value produces**

**none — do not select an operator family for additional clarifying parentheses**

```csharp
var available = isConnected && hasHistory || isAdministrator;
```

**multiplicative — select *, /, and % operands**

```csharp
var remainder = 12 - (3 % 4) * 12;
```

**additive — select + and - operands**

```csharp
var shifted = 9 >> (12 + offset) - 1;
```

**arithmetic — select *, /, %, +, and - operands**

```csharp
var scaled = 9 >> (12 + offset - 1) << (2 + 1);
```

**shift — select << and >> operands**

```csharp
var masked = (value >> bitOffset) & allowedMask;
```

**relational — select <, >, <=, and >= operands**

```csharp
var inRange = (customerId > minimumId) && customerId < maximumId;
```

**equality — select == and != operands**

```csharp
var matches = (customerId == requestedId) || isAdministrator;
```

**bitwise_and — select & operands**

```csharp
var hasReadPermission = (permissions & readMask) != 0;
```

**bitwise_exclusive_or — select ^ operands**

```csharp
var flagsDiffer = (storedFlags ^ requestedFlags) != 0;
```

**bitwise_inclusive_or — select | operands**

```csharp
var allowedFlags = (readFlags | writeFlags) & configuredFlags;
```

**bitwise — select &, ^, and | operands**

```csharp
var requiredFlags = (readFlags | writeFlags) & configuredFlags;
```

**conditional_and — select && operands**

```csharp
var mayRead = (isConnected && hasHistory) || isAdministrator;
```

**conditional_or — select || operands**

```csharp
var mayRead = isConnected && (hasHistory || isAdministrator);
```

**conditional — select && and || operands**

```csharp
var shouldRead = (isConnected && hasHistory) || (isAdministrator && isWithinWindow);
```

**null_coalescing — select ?? operands**

```csharp
var displayName = (preferredName ?? fallbackName).Trim();
```

**range — select .. operands**

```csharp
var historicalWindow = timestamps[windowStart..(windowEnd + 1)];
```

### 54. When the operations from the following groups are nested

- **EditorConfig key names:** `csharp_parentheses_group_non_obvious_operations`, `resharper_csharp_parentheses_group_non_obvious_operations`, `parentheses_group_non_obvious_operations`
- **What this controls:** Controls when cleanup adds or removes parentheses around the specified C# expressions and operators.
- **Documented choices:** * / % + - << >> & ^ | (EditorConfig value: `arithmetic`); < > <= >= == != (EditorConfig value: `relational`); && || ?? (EditorConfig value: `conditional`)
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_parentheses_group_non_obvious_operations = conditional`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** The selected operator groups receive visible parentheses at precedence boundaries that can be hard to scan; retain additional grouping manually when it clarifies intent.

**Preview: what each distinct option value produces**

**none — do not add group-boundary parentheses**

```csharp
var mayRead = isConnected && hasHistory || isAdministrator;
```

**arithmetic — group nested arithmetic, shifts, and bitwise operations**

```csharp
var masked = (value >> bitOffset) & allowedMask;
```

**relational — group nested comparison operations**

```csharp
var isInRange = (customerId > minimumId) && (customerId < maximumId);
```

**conditional — group nested &&, ||, and ?? operations**

```csharp
var mayRead = isConnected && (hasHistory || isAdministrator);
```

### 55. Even when operations of the same type are nested

- **EditorConfig key names:** `csharp_parentheses_same_type_operations`, `resharper_csharp_parentheses_same_type_operations`, `parentheses_same_type_operations`
- **What this controls:** Controls when cleanup adds or removes parentheses around the specified C# expressions and operators.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_parentheses_same_type_operations = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** This avoids adding parentheses where C# precedence is already clear; retain grouping manually whenever it materially improves understanding.

**Preview: the same flag combination under each choice**

**true — keep a visible group for nested operations of the same type**

```csharp
var requiredFlags = readFlags | (writeFlags | auditFlags);
```

**false — omit the extra same-type grouping parentheses**

```csharp
var requiredFlags = readFlags | writeFlags | auditFlags;
```
