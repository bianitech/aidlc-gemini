# aidlc:spec

A skill for creating technical specification documents (SRS and BD) for a specific screen or feature.

## Features

- **Dual-document:** Creates both the SRS (requirements) and the BD (basic design) for the same feature.
- **Single-feature focus:** Each run creates an SRS or BD for 1 screen/feature, not the whole system.
- **Domain-agnostic:** Applies to any domain (finance, healthcare, retail, education, logistics...).
- **Gate-driven workflow:** Steps with a quality gate at each step.
- **Template-based:** Output follows a standardized template.

## Structure

```
spec/
├── SKILL.md                          # Orchestrator: routing SRS vs BD, shared conventions
├── srs-flow.md                        # SRS workflow (STEP 0–3), quality gates, rules
├── bd-flow.md                         # BD workflow (STEP 0–3), quality gates, rules
├── README.md                         # Skill description (this file)
├── templates/
│   ├── SRS.md                        # SRS output template
│   └── BD.md                         # BD output template
└── references/
    ├── br-fr-guidelines.md           # Definitions, writing rules, checklist for BR/FR
    ├── srs-examples.md               # Good/Bad examples for BR, FR, UI, NFR
    ├── domains/                      # Domain knowledge files
    │   ├── INDEX.md
    │   ├── general.md
    │   ├── finance.md
    │   ├── healthcare.md
    │   ├── retail.md
    │   ├── education.md
    │   ├── logistics.md
    │   ├── agriculture.md
    │   ├── automotive.md
    │   ├── government.md
    │   └── productivity.md
    └── srs-extended-flows/           # Detailed flow files for the SRS
        ├── elicit-flow.md            # Elicitation techniques + context ledger
        ├── data-model-flow.md        # Detailed data modeling
        ├── nfr-flow.md               # Writing detailed NFRs with metrics
        └── wireframe-marking-flow.md # Process for marking UI Component IDs on wireframes
```

## Output

```
{specs_dir}/{spec}/      (default specs_dir = docs/specs)
├── SRS.md        ← SRS
├── SRS.docx      ← DOCX export
├── BD.md         ← BD (same directory as the SRS)
├── BD.docx       ← DOCX export
└── wireframes/
```

## Workflow summary

```
0. Routing (SRS / BD / SRS → BD / export DOCX only) → 1. Run the flow up to the approval GATE → 2. SRS → BD (if needed)
→ 3. Export DOCX (if requested, after approval) → 4. Report + suggest next steps
```

Each flow picks Create or Edit Mode by itself based on the existing files.

### SRS mode (`srs-flow.md`)

1. **STEP 0:** Receive input, determine context (screen name, domain, scope, context ledger) — per `srs-extended-flows/elicit-flow.md` Phase 1
2. **STEP 1:** Brainstorm, clarify, consolidate requirements into groups — per `srs-extended-flows/elicit-flow.md` Phase 2
3. **STEP 2:** Build the SRS outline and the traceability Customer Request → function in Scope → FR
4. **STEP 3:** Generate the SRS from the template (mark wireframes in Section 3 if wireframe files exist)
5. **STEP 4:** Verify against the quality checklist & present to the user for approval

### BD mode (`bd-flow.md`)

1. **STEP 0:** Read the SRS, determine the trigger for each conditional section
2. **STEP 1:** Brainstorm & plan the BD (architecture, flow mapping, entity model)
3. **STEP 2:** Generate the BD from the template
4. **STEP 3:** Verify against the checklist & present to the user for approval

## Wireframe support

The skill supports automatic UI Component ID marking for the following formats (in priority order):

| Priority | Format | Method |
|---------|-----------|-------------|
| 1 | HTML (`.html`) | Automatic — AI injects `data-component-id` + `mark_html.py` |
| 2 | Excalidraw (`.excalidraw`) | Automatic — AI injects `customData.componentId` + `mark_excalidraw.py` |
| 3 | Image (`.png`, `.jpg`, `.gif`, `.svg`, `.webp`) | Manual |
| 4 | PDF (`.pdf`) | Manual |
| 5 | Other | Manual |

Process details: `references/srs-extended-flows/wireframe-marking-flow.md`

## Activation

**SRS mode:** When the user asks to write an SRS, a feature specification, a spec, a screen description, functional requirements, or provides a wireframe/mockup.

**BD mode:** When the user asks to write a BD, a basic design, or a high-level technical design for a feature that already has an SRS. No SRS yet, or both SRS and BD requested → write the SRS first; only after the user approves it, do the BD.
