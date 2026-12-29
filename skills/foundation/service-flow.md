# Service README, TDD, playbook

## Division

| | `tdd/` | `playbook/` |
|---|---|---|
| Content | Technical decisions fixed before coding | Rules drawn from real code |
| Changes | Rarely | Often |
| When the service has no code yet | Write from the SAD and the user's decisions | Do not write yet |

A given rule lives in one place only: if it is already in `tdd/`, `playbook/` does not repeat it. `services/{service}/README.md` is the entry point of the service and contains no rules.

**Required input:** the service name, the code path (if any), and the stack, taken from the code, the SAD or the user. If the service has code: read the package file, the lint/format/build configuration, the directory structure and several different modules before drawing conclusions about conventions. If the code is in another repo and cannot be read, ask the user for the path.

## Write the rule, do not list the current state

These files are read on every code edit. The test: when a new feature is added following the conventions, the document stays correct without being edited.

```text
Right: `src/features/[feature]/` contains `components/`, `api.ts`, `types.ts`. Features do not import each other; shared parts move up to `src/shared/`.
Wrong: `src/features/order/` has `OrderList`, `orderApi.ts`; `src/features/payment/` has `PaymentForm`.
```

- Code deviates from the rule: ask the user. If the deviation is intentional, record it in `playbook/exceptions.md` with the reason; if it is technical debt, record it in Open Questions. Do not turn a single deviation into a rule.
- Code is not consistent yet: state the approaches that exist and how many times each occurs, propose one, and wait for the user to choose.
- A pattern seen so far in only one or two places is not enough to become a rule: record it as a proposal with an OQ code. If the reason is not found in the code, comments or documents, ask the user; do not infer it on your own.
- Record only what is specific to the service. For rules already enforced by the linter or formatter, point to the configuration file; leave out generic best practices, because they only dilute the context.
- Take code examples from real code, shortened into a pattern.

## Acceptance criteria

- Every command in `commands.md` has been tried, or is clearly marked as not tried yet with the reason. Do not run commands with side effects (migrate, deploy, deleting data); only compare them with the configuration files.
- Versions in `tech-stack.md` match the package file.
- `code-structure.md` can answer: when adding a new feature or a new type of component, where does it go and what may it depend on.
- Every forbidden pattern has a replacement and a reason.
- `dod.md` contains only conditions that can be verified by a command or by looking at a specific file.
- `nfr.md` cites the corresponding `SRD-NFR` and records only the part this service is responsible for.
