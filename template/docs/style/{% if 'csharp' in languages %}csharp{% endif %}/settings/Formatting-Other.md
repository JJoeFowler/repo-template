# ReSharper C# settings: Other

**Documented settings:** 1\
**Official reference:** [Other](https://www.jetbrains.com/help/resharper/EditorConfig_CSHARP_OthersPageSchema.html)

Each entry gives the setting's EditorConfig key names, what it controls, its documented choices, the value the template pins (or that it isn't pinned), a recommendation with its reason, and a preview of each choice. Synonymous EditorConfig spellings are grouped under one choice, and numeric settings use representative values. The previews explain the setting; they weren't each produced by running ReSharper's cleanup.

### 1. Revert to old formatting engine

- **EditorConfig key names:** `csharp_old_engine`, `resharper_csharp_old_engine`, `old_engine`, `resharper_old_engine`
- **What this controls:** Selects whether ReSharper formats C# with its legacy formatter or the current formatting engine; it chooses the implementation, not a separate syntax style.
- **Documented choices:** `true` or `false`
- **Current template value:** Not pinned. The effective value comes from ReSharper's defaults or a personal settings layer; check it in ReSharper's File Formatting Info rather than assuming one.

**Recommendation:** Proposed value: `resharper_csharp_old_engine = false`. This is a candidate for review, not a template setting yet; add it to the template's `.editorconfig` only after the preview and a cleanup trial agree.

**Reason:** The formatter engine choice affects which ReSharper implementation performs formatting; it is not a syntax change. Keep this value stable so cleanup results do not depend on an individual installation’s default engine.

**Preview: what each distinct option value produces**

**true — choose the legacy formatter engine; the toggle selects an engine and does not itself prescribe a different layout**

```text
Selected formatting engine: legacy

The visible brace, spacing, and wrapping result still depends on the other settings.
```

**false — choose the current formatter engine; the toggle selects an engine and does not itself prescribe a different layout**

```text
Selected formatting engine: current

The visible brace, spacing, and wrapping result still depends on the other settings.
```
