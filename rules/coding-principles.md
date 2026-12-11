---
trigger: always_on
---

# Coding Principles

Source code structure and Coding convention are mandatory constraints; the other principles apply within those constraints.

| Principle | Rule |
|---|---|
| **Source code structure** | Place files, folders and modules according to the project's existing structure. Do not create a new structure unless asked. |
| **KISS** | Choose the simplest approach that works correctly. |
| **DRY** | The same business logic repeated in 2 or more places goes into one place, in the correct layer per the project structure. Code that only looks alike is not merged, and no flags or parameters are added to merge it. |
| **Single Responsibility** | Each class only does the work of its own layer per the project's layered architecture; each function does one thing. A class with more than one reason to change should be split. |
| **YAGNI** | Only write code for current requirements. Do not pre-write parameters, configuration, or functions "for later use"; delete code that is no longer called. |
| **Coding convention** | Follow the project's conventions (naming, formatting, lint, existing patterns). Where none are defined, follow the style of the surrounding code. |
