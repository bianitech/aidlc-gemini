# Common spec

The place for conventions used by two or more features, so that an edit is made in one place instead of in every SRS. Anything used by only one feature stays in the SRS of that feature.

- **Written as:** a BA. **Readers:** people writing an SRS or BD; designer, dev, QA. They know the business, and do not know yet what other features are using.
- **Input:** SRD, existing SRSs, the current UI, the code if the system is running.

| File in `system/common-spec/` | Content | Example: belongs / does not belong |
|---|---|---|
| `screenflow.md` | List of screens `SCR` and the navigation flow | Which screen opens from where / actions inside one screen |
| `messages.md` | Messages `MSG` for the user | "Please enter [field name]" / messages specific to request approval |
| `error-codes.md` | Error codes returned by APIs | `UNAUTHORIZED` / `LEAVE_ALREADY_APPROVED` |
| `code-master.md` | Shared lists of values | Request status used on several screens / the values of one dropdown |
| `validation-rules.md` | Validation rules and formats `VAL` | Date and email formats / a limit specific to one field |
| `i18n.md` | Supported languages, translation rules | |

Create only files that have content. A shared business rule is a `GBR` in the SRD; do not put it here.

**When you are writing an SRS and meet a convention that another feature has already defined:** move it to the common spec and assign a new ID. If the other SRS is still `draft`, edit it to point to the new ID; if it has been approved, ask the user first.

**Acceptance criteria:**

- Every item is used, or will be used, by two or more features.
- No item has the same meaning as another item or as an `ERR` in an SRS.
- Every screen has an entry point; every screen that has been specified has a link to its SRS.
