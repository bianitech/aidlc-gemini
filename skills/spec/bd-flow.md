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
   - If it **does not exist** → **Create** mode → § Workflow — 3 steps (STEP 0 → STEP 2)
   - If it **already exists** → **Edit** mode → switch to Edit BD mode (see the end of this file)

---

## Workflow — 3 steps

```
STEP 0 ──→ STEP 1 ──→ STEP 2
  │           │           │
GATE 0     GATE 1     GATE 2
(SRS       (all BD    (checklist
 loaded)    sections)  pass +
                       user approved)
```

Do not ask the user about the overall architecture — propose the solution yourself; undecided points go into Open Issues.

---

### STEP 0: Read SRS & Determine BD scope

> **MANDATORY.** A BD cannot be created without an SRS.

1. **Read the SRS** at `{spec_dir}/SRS.md`. Load its entire content. Then read `{perspective_dir}/BD.md` (if present) and apply it to STEP 1–2 per `shared/conventions.md` § Perspective.
2. **Extract from the SRS:**
   - FR list → determine the tasks to perform and the flows to design
   - BR list → determine business constraints that affect the solution
   - NFR/SEC/PERF → determine non-functional requirements that need a solution
   - Data entities → determine the DB Design scope
3. **Determine conditional sections:** read `./templates/BD.md` and check it against the items marked `**[CONDITIONAL]**` — keep only sections with an actual trigger from the SRS, drop headings with no content entirely.

**GATE 0:** SRS has been read. Triggers for conditional sections have been determined.

---

### STEP 1: Generate BD

> **MANDATORY.** Output MUST match the structure and the per-section filling guidance in `./templates/BD.md` (Template = CONTRACT).

- Frontmatter per `shared/output-conventions.md` §1 (`name: bd-{spec}`, `srs-ref: {spec_dir}/SRS.md`).
- Generate from general → detailed: **I. Overview → II. Solution → III. Design → V. Risks**.
- Detailed filling rules for each section (I–V, including 4.x.1–4.x.7) live directly in `./templates/BD.md`.

**GATE 1:** The BD has generated all sections per the triggers in STEP 0. Quality checks are done in STEP 2.

---

### STEP 2: Verify & Review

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

**GATE 2:** User approved.

---

## Edit Mode — Modify an existing BD

When the skill detects that `{spec_dir}/BD.md` already exists, or the user asks to modify/update the BD. How to write content comes from `./templates/BD.md`; the check criteria come from the STEP 2 checklist.

### Edit process

1. **Read context** — `{spec_dir}/BD.md`, `{spec_dir}/SRS.md`, `./templates/BD.md`, `{perspective_dir}/BD.md` (if present — apply per `shared/conventions.md` § Perspective).
2. **Determine changes** — from the user's request, or from the parts of the SRS that have changed since the BD was written (compare the FR/BR/SEC/NFR the BD references against the current SRS). Classify each point: modify existing · add new · delete.
3. **Analyze impact** — from each change, build a list of affected sections:
   - SRS adds/modifies an FR → add/modify the flow in II.4 and the II.1.3 table
   - A flow gains an edge case → 4.x.6 / 4.x.7 in that flow
   - Architecture changes → II.1 and possibly III
   - SRS adds/modifies SEC-NN → V.2; NFR metric → V.3 or V.4
   - A change creates a new trigger (DB, API, batch, external service…) → rerun the trigger-determination part of STEP 0 for the changed part
4. **Modify** — edit `BD.md` directly (do not create a new file unless the user asks; before the first write, follow `shared/conventions.md` § Actions requiring confirmation), only the sections from steps 2–3, written per the guidance in `./templates/BD.md`.
   - IDs: keep BD-IF-NN, BD-RISK-NN, BD-OI-NN unchanged; new items continue the numbering; deleting an item → delete every reference to that ID.
   - Newly arising undecided values → add an Open Issue; an Open Issue that has been decided → update the related content.
5. **Check** — run the STEP 2 checklist for the modified sections and the affected sections; #30–#33 (cross-ref and traceability with the SRS) are run for the whole file. If any item fails → go back to step 4.
6. **Bump version** — update `version` in the frontmatter per `shared/output-conventions.md` §2.
7. **Present to the user** — list the modified sections, the affected sections updated accordingly, and new / closed Open Issues.

**GATE Edit:** User approved.
