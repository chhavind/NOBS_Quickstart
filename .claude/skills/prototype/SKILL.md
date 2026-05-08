---
name: prototype
description: Lightweight pre-pipeline prototyping. Explore data, test structures, lock definitions, draft rough outputs, and verify — before committing to the formal /grill-me pipeline. Use when user says "prototype", "let me try", "quick look at the data", "test this idea", or wants to iterate before speccing.
argument-hint: "<mode> — one of: explore, structure, define, draft, check, formalize (or omit to resume)"
model: opus
effort: medium
---

## Pre-Execution
If `.claude/skills/prototype/LEARNINGS.md` exists, read it before executing. These are hard constraints from prior failures.

# /prototype — Rapid Iteration Before Spec

Lightweight pre-pipeline skill. Iterate fast on data and ideas before committing to `/grill-me`.

## First-Run Flow (no existing log)

1. Ask for:
   - **Data source(s)**: file path(s)
   - **Rough goal**: one sentence, what are we trying to produce?
2. Derive a `{slug}` from the goal (lowercase, hyphens, ≤30 chars)
3. Copy `.claude/skills/prototype/log-template.md` → `.agents/plans/{slug}/0_prototype-log.md`, creating `.agents/plans/{slug}/` if needed, filling in date, paths, goal
4. Confirm: "Prototype `{slug}` created. What mode? (explore / structure / define / draft / check)"

## Resume Flow (log exists)

1. Read `.agents/plans/{slug}/0_prototype-log.md`
2. Show: last iteration entry (Did/Found), current Locked Decisions count, Open Questions count
3. Ask: "What's next?" or accept the mode from the argument

If multiple prototypes exist, list them and ask which one.

---

## Modes

### `explore` — Profile the data

- Read data source(s), show: row count, column names + types, nulls per column, unique counts, sample 5 rows
- Flag: data quality issues, unexpected types, suspicious distributions
- Append iteration entry to log
- For deeper distribution-aware profiling (skew, outliers, correlation candidates), suggest `/data:explore-data <file>` when stakes warrant.

### `structure` — Test transforms

- User describes a join, pivot, filter, or reshape
- Execute on **5-10 sample rows only** — show before/after
- If it works, ask: "Lock this transform? (y/n)" → if yes, add to Locked Decisions
- Append iteration entry to log

### `define` — Lock definitions

- User states a column name, formula, metric, or business rule
- Write it to the **Locked Decisions** section of the log
- Show current locked decisions list
- No code execution needed — this is a decision-capture mode

### `draft` — Produce rough output

- Based on locked decisions + explored data, produce a rough deliverable
- Save to `Output/prototypes/{slug}/` with descriptive filename
- Show first 10 rows or summary of output
- Append iteration entry to log

### `check` — Spot-check accuracy

- Pick 3-5 rows from input data
- Trace each row through the locked transforms/formulas to the output
- Show: input values → expected output → actual output → pass/fail
- If totals exist: reconcile sum of parts vs. reported total
- Append iteration entry with pass/fail notes to log

### `formalize` — Bridge to formal pipeline

1. Read all Locked Decisions from log
2. Map each to grill-me checklist items (see mapping table below)
3. Generate draft grill summary in `.agents/plans/{slug}/1_grill.md` using the grill-me template format, pre-filling answered items from locked decisions
4. List remaining Open Questions + unmapped checklist items
5. **Smart routing:**
   - If all 10 checklist items covered → offer: "All items covered. Run `/create-quick-plan` directly?"
   - If gaps remain → offer: "Run `/grill-me` to resolve remaining items. Locked decisions will carry over."

---

## Grill-Me Checklist Mapping

| Checklist # | Item | Maps from Locked Decision about... |
|-------------|------|-------------------------------------|
| 1 | Exact columns/fields | Column definitions, field names |
| 2 | Success criteria | Goal statement, metric targets |
| 3 | Null/duplicate/error handling | Data quality rules |
| 4 | Manual process | Formula definitions, step-by-step |
| 5 | Verification method | Spot-check results, reconciliation |
| 6 | Exact output | Draft output file, format decisions |
| 7 | Inputs | Data source paths, sheets, keys |
| 8 | Formulas/logic | Locked formulas and transforms |
| 9 | Spot-check examples | Check mode results |
| 10 | Edge cases/constraints | Flagged data quality issues |

---

## Iteration Protocol

After **every** mode invocation, append to the log:

```markdown
### Iteration {n} — {mode} — {YYYY-MM-DD}
- **Did:** {what was executed}
- **Found:** {key findings or decisions}
- **Artifacts:** {files created, if any}
- **Next:** {suggested next step}
```

Update the iteration count in the log header. Update Status field as work progresses:
- `exploring` → `structuring` → `defining` → `drafting` → `checking` → `formalizing`

---

## Runtime Rules

1. **Sample-first**: Always test on 5-10 rows before full dataset. Never run transforms on full data until `draft` mode.
2. **Show don't tell**: Display actual data, not descriptions of data. Inline tables, not prose.
3. **No ceremony**: No sub-agents, no scorecards, no evaluation gates. Just do the thing and show the result.
4. **3-iteration limit**: If the same question takes >3 iterations, stop and add it to Open Questions. Move on.
5. **Decisions are sticky**: Once something is in Locked Decisions, it stays unless the user explicitly unlocks it.
6. **Log is the artifact**: The log is the primary output. Everything else is secondary.

---

## Folder Structure

```
.agents/plans/{slug}/
└── 0_prototype-log.md      ← iteration log (primary artifact)

Output/prototypes/{slug}/
└── {draft files}            ← rough output from draft mode
```

## Post-Run Capture
Read and follow `.claude/skills/_shared/post-run-capture.md`
