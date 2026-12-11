# BD Flow — Basic Design Creation and Update Workflow

> This file contains the complete BD workflow. Read by `SKILL.md` when routing into BD mode.
> **Paths:** `{spec_dir}` = `{specs_dir}/{spec}` — see `shared/conventions.md` § Spec directory structure.

## Purpose of BD

BD answers: **How does the dev propose to solve the requirements?** — presented as a solution narrative: requirements → problems → high-level solution → processing flows → technical design → risks.

**Quick check — is the BD good enough?**
- The customer reads Parts I and II and understands how the system solves the problem.
- The BrSE reads the flows and understands how the system operates, where data flows, and how errors are handled.
- A new dev who has read the BD can start Detailed Design without major architecture questions remaining.
- If architecture questions remain → the BD is incomplete. If the BD already specifies class/method/variable → the BD is too detailed.

## BD Mindset

```
SRS             = What the customer wants
BD              = Solution architect understands requirements → identifies problems → proposes solution → proves it with flows/design
Detailed Design = How the dev will code it specifically
```

BD is a **solution narrative**, not a collection of independent technical blocks:

```
Requirements
  ↓
Tasks to perform
  ↓
Challenges / problems to solve
  ↓
High-level solution
  ↓
Processing flows
  ↓
Technical details of each flow
```

Within each flow:

```
Happy Case
  ↓
Related data
  ↓
API / Batch / Service
  ↓
Transaction / Exception / Concurrency / Retry / Fallback
  ↓
Error Case
```

**Do not present technical details before the reader understands what problem the system is solving.**

**Viewpoint and readers:**
- Written from the viewpoint of: a solution architect; the system at component, processing-flow and data level.
- Primary readers: BrSE, customer, leader. Secondary: dev, QA.
- Used to: BrSE explains the solution to the customer; the customer approves the solution; the leader estimates and assigns work to the teams.
- Already know: have read the SRS; know technology at an overview level; do not know the current code.
- Write to be easy to translate: short sentences, explicit subject, one term per concept, no idioms or internal shorthand.

## BD vs Detailed Design Boundary

| Question | Document |
|----------|----------|
| What does the customer want? | SRS |
| What high-level solution does the dev propose? | **Basic Design (BD)** |
| How does the dev implement it specifically? | Detailed Design |
| Is the code correct? | Test / Review |

### What BD may describe

| Content | BD |
|----------|----|
| System architecture | ✓ |
| Component responsibility | ✓ |
| Business flow | ✓ |
| Sequence / flow diagram | ✓ |
| Logical entity | ✓ |
| Entity relationship | ✓ |
| API endpoint | ✓ |
| Key API fields | ✓ |
| Transaction boundary | ✓ |
| Retry / fallback strategy | ✓ |
| Concurrency strategy | ✓ |
| Security solution | ✓ |
| Performance solution | ✓ |
| Exact class | ✗ |
| Exact method | ✗ |
| Variable name | ✗ |
| SQL | ✗ |
| Physical DB index | ✗ |
| Partition detail | ✗ |
| Full OpenAPI schema | ✗ |
| Full JSON schema | ✗ |
| Lock implementation code | ✗ |
| Detailed algorithm | ✗ |

## Scope

- **Input:** The existing SRS file at `{spec_dir}/SRS.md` + the BD request from the user.
- **Output:** The file `{spec_dir}/BD.md`, in the same directory as the SRS.
- **Unit:** 1 BD maps 1:1 to 1 SRS.

---

## Automatic mode detection — DO NOT ASK the user

When BD mode is activated:

1. Determine `{spec}` from the user's request.
2. Check `{spec_dir}/SRS.md` — it must exist. If not → stop BD, return to `SKILL.md` § 0. Routing (SRS → BD flow).
3. Check `{spec_dir}/BD.md`:
   - If it **does not exist** → **Create** mode → § Workflow — 4 steps (STEP 0 → STEP 3)
   - If it **already exists** → **Edit** mode → switch to Edit BD mode (see the end of this file)

---

## Workflow — 4 steps

```
STEP 0 ──→ STEP 1 ──→ STEP 2 ──→ STEP 3
  │           │           │           │
GATE 0     GATE 1     GATE 2     GATE 3
(SRS       (BD plan)  (all BD    (checklist
 loaded)               sections)  pass +
                                  user approved)
```

---

### STEP 0: Read SRS & Determine BD scope

> **MANDATORY.** A BD cannot be created without an SRS.

1. **Read the SRS** at `{spec_dir}/SRS.md`. Load its entire content. Then read `{perspective_dir}/BD.md` (if present) and apply it to STEP 1–3 per `shared/conventions.md` § Perspective.
2. **Extract from the SRS:**
   - FR list → determine the tasks to perform and the flows to design
   - BR list → determine business constraints that affect the solution
   - NFR/SEC/PERF → determine non-functional requirements that need a solution
   - Data entities → determine the DB Design scope
3. **Determine triggers for conditional sections:**
   - Does the feature have a technical/business challenge? → Write I.2 (Challenges / Problems)
   - Complex module with many layers? → Write III.1 (Layer Architecture)
   - Significant DB changes/usage? → Write III.2 (DB Design)
   - New or changed APIs? → Write III.3 (API Design)
   - Any batch/job? → Write III.4 (Batch / Job Design)
   - External service dependency? → Write III.5 (Other Services)
   - SEC-NN in NFR? → Write V.2 (Security Notes / Solutions)
   - NFR has performance metrics? → Write V.3 (Performance Notes / Solutions)
   - NFR has availability/scalability metrics? → Write V.4 (Scalability & Availability)
   - Legacy system needs migration? → Write Migration Strategy in III.2
   - Flow has transaction/partial failure risk? → Write 4.x.6 (Transaction Design) in that flow
   - Flow has concurrency risk? → Write Concurrency Strategy in 4.x.6 of that flow

**GATE 0:** SRS has been read. Triggers for conditional sections have been determined.

---

### STEP 1: Brainstorm & Plan the BD

> **MANDATORY.** Do not skip.

1. **Determine the tasks to perform:**
   - List by business function, not by implementation
   - Use business terminology from the SRS
   - Do not write API calls or DB inserts here

2. **Identify problems / challenges:**
   - What is difficult or carries technical risk?
   - What needs a special solution (concurrency, distributed transaction, async...)?
   - Simple CRUD feature with no challenge → skip I.2

3. **Propose the high-level solution:**
   - How does the system solve it overall?
   - Which components/services are involved?
   - Where does data flow?
   - How is each problem in I.2 solved?

4. **Map FR → Flow:**
   - Each main FR → 1 flow in II.4
   - Determine the Happy Case and the important Error/Exception cases
   - Determine which flows have transaction/concurrency risk

5. **Draft the entity model:**
   - Entities from the SRS + technical entities (session, log, job...)
   - Which entities have a complex state machine?

6. **Identify Open Issues:**
   - Undecided architecture points
   - Undetermined specific values (timeout, retry count...)
   - Points needing confirmation from the customer or other teams

**GATE 1:** Tasks determined. Problems identified. High-level solution drafted. Flow list. Open issues.

---

### STEP 2: Generate BD

> **MANDATORY.** Output MUST match the template structure. Template = CONTRACT.

Read the template `./templates/BD.md` → generate the content.

Frontmatter — per the conventions in `./references/output-conventions.md`:
- `srs-ref`: path to the corresponding SRS file (e.g., `{spec_dir}/SRS.md`)
- `name`: `bd-{spec}` (kebab-case)

**Generation order must go from general → detailed:**

```
I. Overview
  ↓
II. Solution
  ↓
III. Design
  ↓
V. Risks
```

#### I. Overview [MANDATORY]

**I.1 Tasks to Perform [MANDATORY]:**
- List by business function, using terminology from the SRS
- Each item is 1 task with business meaning, under 200 characters
- Do not include implementation details here (no API calls, DB inserts, service calls)

**I.2 Challenges / Problems [CONDITIONAL: has a technical/business challenge]:**
- Only create when the feature has problems that require the dev to provide a technical solution
- Skip if the feature is just simple CRUD with no significant challenge
- Describe the PROBLEM — what is difficult, why a solution is needed
- Do not include solutions here; solutions are presented in Part II

#### II. Solution [MANDATORY]

**II.1 High-Level Solution [MANDATORY]:**

This is the most important part for the customer and the BrSE — it answers "given the requirements and problems above, how will the dev solve it overall?"

- **II.1.1 Solution Overview:** Mermaid diagram showing the architecture and how the components work together. The diagram must show: who initiates processing, the key components involved, where data flows, which external systems are called, which DB/message/batch are involved if any. Do not include class/method/variable in the diagram.
- **II.1.2 Solution Description:** Brief description of how the system operates. Focus on how it solves the problem, do not repeat requirements from the SRS.
- **II.1.3 Flow Overview:** Summary table of the flows described in detail in II.4. Each flow can be traced back to its corresponding FR when needed.

**II.2 Deployment Platform [MANDATORY]:**

Describe what is needed for the solution to run. Do not just list technologies — answer "what is needed for this solution to work?"

- Application/server to deploy
- Database to use
- Cache/message queue/storage if any
- External services to connect to
- Related environments
- Important technical configuration with real values (do not use `${CONFIG}`)
- If a value is not yet decided → put it in Open Issues instead of a placeholder

**II.3 Data Object List [MANDATORY]:**

Table listing the participating entities, their role and changes in the feature. Each entity references DB Design or API Design if present. No need to repeat the whole structure — a reference is enough.

**II.4 Processing Flow Details [MANDATORY]:**

Each flow is an independent unit. All information related to a flow (data, transaction, error) lives inside that flow, not split into a separate chapter.

**4.x.1 Purpose:**
- Describe what business problem the flow solves
- Reference FR/BR if needed (e.g., `SRS: FR-01, BR-02`)

**4.x.2 Happy Case [MANDATORY]:**
- Mermaid `sequenceDiagram` (when interaction needs to be shown) or `flowchart` (when decisions need to be shown)
- After the diagram, briefly explain the key steps
- Do not narrate every line of the diagram

**4.x.3 Related Data [MANDATORY]:**
- Only describe data that changes in the flow
- Table: Object / Before processing / After processing
- Use real business values (not `${STATUS}` — write `CONFIRMED`)
- State Machine: only when the entity truly has many states or noteworthy state transition logic

**4.x.4 Related APIs [CONDITIONAL: flow has API calls]:**
- Only APIs actually used in this flow
- Table: API / Method / Purpose
- Key fields if clarification is needed (not the full schema)

**4.x.5 Related Batch / Job [CONDITIONAL: flow has a batch/job]:**
- What the job does, when it runs, input, output, key retry/error handling

**4.x.6 Transaction Design [CONDITIONAL: flow has a transaction or partial failure risk]:**

- **Transaction Boundary:** Transaction scope in plain language — state clearly which operations are in the same transaction and the consequences on failure.
- **Exception Flow:** Which steps can fail, what state the data is in on failure, how the system handles it.
- **Retry / Fallback [only when present]:** With specific values if decided; if not → put in Open Issues.
- **Concurrency Strategy [only when there is race condition risk]:** Describe the problem (what two requests update at the same time) and how business correctness is ensured. Do not just name the technique — explain why that technique solves the problem.

**4.x.7 Error Case [MANDATORY]:**
- Only list important errors that affect the flow
- Table: Scenario / Cause / Handling
- If error handling is complex → describe further or link to a separate flow

**GATE 2:** The BD has generated all sections per the triggers in STEP 0. Quality checks are done in STEP 3.

---

### STEP 3: Verify & Review

> **MANDATORY.**

Run the checklist below — the single source of BD quality criteria, also used for Edit mode:

**Structure:**
1. Are all required sections present (I, II, III if there is content, V if there are risks)?
2. Do conditional sections appear exactly when triggered in STEP 0, and are they skipped when not (no empty headings)?
3. Is the order general → detailed?
4. Does the Happy Case appear before the Error Case in each flow?

**Understandability:**
5. Can the customer understand the solution from Parts I and II without reading Part III?
6. Can the BrSE understand the system flow without knowing the implementation?
7. Are technical terms concentrated in Part III, not overused in the overview Parts I and II?

**Solution:**
8. Does the BD describe a solution, not copy requirements from the SRS?
9. Does each problem in I.2 have a corresponding solution in Part II?
10. Does each important flow have a diagram?
11. Do the flows show the main systems/components?

**Data:**
12. Are the participating entities listed in II.3?
13. Is the data that changes in each flow described?
14. Is State Machine used only when truly needed?
15. Does it avoid going down to physical DB design?

**Error / Transaction:**
16. Are Transaction/Exception/Concurrency inside the flow (4.x.6), not split into an independent chapter?
17. Are the Happy Case and Error Case clearly distinguished in each flow?
18. Is the transaction boundary defined when the flow has write operations?
19. Is partial failure handled when it can occur?
20. Does retry / fallback have specific values if decided?

**Clarity:**
21. No `${CONFIG}` used for known values?
22. No `[TODO]`, `[TBD]` in the final output?
23. Are undecided issues put in Open Issues?
24. Is business terminology consistent with the SRS?
25. No repetition of the same information across multiple sections?

**Diagram:**
26. Do all diagrams use Mermaid?
27. Is the Mermaid syntax valid?
28. Do diagrams show only necessary information?
29. No class/method/variable in BD diagrams?
30. SRS cross-ref: are references to FR-NN, BR-NNN, SEC-NN using the correct IDs?

**Traceability:**
31. SRS coverage: does each main FR have a flow in II.4, each SEC-NN a solution in V.2, each NFR with a metric a solution in V.3/V.4?
32. Is the BD-ID format consistent (BD-IF-NN, BD-RISK-NN, BD-OI-NN)?
33. Does `srs-ref` in the frontmatter point to the correct SRS file?

If there are issues → fix → run again. If PASS → present the output to the user.

**GATE 3:** User approved.

---

## Red Flags — STOP IMMEDIATELY if violated

**A — Process:**
- Writing the BD without reading the corresponding SRS
- Asking the user about the overall architecture instead of proposing a solution
- Skipping STEP 1 (determining tasks, problems, high-level solution)

**B — Structure:**
- Presenting Technical Design (Part III) before the Solution Overview (Part II)
- Transaction, Concurrency, Error Case of a flow split into an independent chapter instead of living inside that flow (II.4.x)
- Creating section headings without substantive content (do not leave sections with N/A content)

**C — Content:**
- The BD restates requirements from the SRS instead of proposing a solution
- Jumping straight from requirements to technology without explaining the problem in Part I.2
- Putting solutions in Part I.2 (Challenges / Problems) — solutions belong only in Part II
- Using `${CONFIG}`, `[TODO]`, `[TBD]` for known values
- Using placeholders instead of real values (e.g., `TTL = ${CACHE_TTL}` instead of `cache 5 minutes`)
- Undecided values not put in Open Issues
- Business terminology inconsistent with the SRS
- Repeating the same information across multiple sections

**D — Level:**
- DB Design going down to the physical level (physical schema, index, partition) — that is Detailed Design
- API Design listing the full JSON schema / OpenAPI spec — that is Detailed Design
- Putting class, method, variable names into BD diagrams or descriptions
- BD-RISK, BD-OI without IDs

---

## Edit Mode — Modify an existing BD

When the skill detects that `{spec_dir}/BD.md` already exists, or the user asks to modify/update the BD. How to write content comes from STEP 2; the check criteria come from the STEP 3 checklist.

### Edit process

1. **Read context** — `{spec_dir}/BD.md`, `{spec_dir}/SRS.md`, `{perspective_dir}/BD.md` (if present — apply per `shared/conventions.md` § Perspective).
2. **Determine changes** — from the user's request, or from the parts of the SRS that have changed since the BD was written (compare the FR/BR/SEC/NFR the BD references against the current SRS). Classify each point: modify existing · add new · delete.
3. **Analyze impact** — from each change, build a list of affected sections:
   - SRS adds/modifies an FR → add/modify the flow in II.4 and the II.1.3 table
   - A flow gains an edge case → 4.x.6 / 4.x.7 in that flow
   - Architecture changes → II.1 and possibly III
   - SRS adds/modifies SEC-NN → V.2; NFR metric → V.3 or V.4
   - A change creates a new trigger (DB, API, batch, external service…) → rerun the trigger-determination part of STEP 0 for the changed part
4. **Modify** — edit `BD.md` directly (do not create a new file unless the user asks), only the sections from steps 2–3, written per the STEP 2 guidance for the corresponding section.
   - IDs: keep BD-IF-NN, BD-RISK-NN, BD-OI-NN unchanged; new items continue the numbering; deleting an item → delete every reference to that ID.
   - Newly arising undecided values → add an Open Issue; an Open Issue that has been decided → update the related content.
5. **Check** — run the STEP 3 checklist for the modified sections and the affected sections; #30–#33 (cross-ref and traceability with the SRS) are run for the whole file. If any item fails → go back to step 4.
6. **Bump version** — update `version` in the frontmatter per `./references/output-conventions.md`.
7. **Present to the user** — list the modified sections, the affected sections updated accordingly, and new / closed Open Issues.

**GATE Edit:** User approved.
