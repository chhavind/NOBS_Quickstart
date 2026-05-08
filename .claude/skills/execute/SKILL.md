---
name: execute
description: Execute an approved implementation plan file step-by-step, building code and outputs. Use ONLY when user explicitly says "execute", "run the plan", "build this", or passes a plan file path. Do NOT trigger for planning, prototyping, grilling, evaluating, or creating plans — those have dedicated skills.
argument-hint: [path-to-plan]
model: opus
effort: high
next_step: /review-codebase
---

## Pre-Execution
If `.claude/skills/execute/LEARNINGS.md` exists, read it before executing. These are hard constraints from prior failures.

# Execute: Implement from Plan

## Plan to Execute

Read plan file: `$ARGUMENTS`

## Resume Check

Before starting, check for an existing progress file at `.agents/plans/{slug}/{slug}.progress.json`:
- If found and `status` is `"in_progress"`: show the user current phase/task and ask "Resume from phase {N}, task {T}? Or start fresh?"
  - **Resume**: skip completed phases, jump to `current_phase` / `current_task`
  - **Fresh**: delete progress file, start from phase 1
- If found and `status` is `"complete"` or `"blocked"`: inform user of prior result, ask if they want to re-run
- If not found: proceed normally

## Execution Mode Detection

Scan plan for phase headers using flexible matching:

- **Phased execution**: plan contains any header matching the pattern `## (MVP|Enhancement)\s*--?\s*Phase\s*\d` (case-insensitive) → use phased execution flow below
- **Flat execution**: no phase headers found → use flat execution flow (legacy behavior)

After detection, print: "Detected mode: PHASED (N phases)" or "Detected mode: FLAT"

---

## Pre-execution checks
- If plan summary and plan detail contradict: trust the detailed section and verification examples, never the summary.

## Required Reads

### Always load

| # | File | Purpose |
|---|------|---------|
| 1 | `{Brain}/brain-index.md` | Identify relevant domain files |
| 2 | `scripts/contract.py` | Calculation formulas, validation rules |
| 3 | Plan file (`$ARGUMENTS`) | Tasks, phases, acceptance criteria |

### Conditional loading

| Output type | Files to load | What to use them for |
|-------------|--------------|---------------------|
| Metrics / calculations | `{Brain}/1_BusinessBrain/TTD/FPA_metricsoverview.md` + `{Brain}/1_BusinessBrain/APAC_Brief_v4_Metrics.xlsx` | Metric definitions, calculation methods |
| Commentary / narrative | `{Brain}/1_BusinessBrain/TTD/commentary_principles.md` | Tone, structure, business language |
| HTML / dashboard | `{Brain}/2_Tech_Brain/Design_Principles/design-rules.md` + `economist-chart-design-system.md` + `ttd-brand-guidelines.md` + `{Template}/.claude/skills/dashboard1skill/SKILL.md` | Layout, chart rules, brand identity |
| Excel | `{Template}/.agents/plans/_reference/2_excel_qa_checklist.md` | Formatting, validation, QA checks |

### Re-read rule

On any revision or retry, re-read ALL loaded files. Do not guess from memory.

### Multiple types

If plan spans multiple output types (e.g., dashboard with metrics), load ALL matching rows from the conditional table.

## Runtime Guards

- **3-iteration limit:** After 3 iterations on any single task without user verification, STOP. Ask: "1) Revert to last working? 2) Simplify approach? 3) Show output for verification?"
- **60-minute timeout:** After 60 minutes without working output, STOP. Ask: "1) Simplify goal? 2) Different approach? 3) Take a break?"
- **No silent assumptions:** If unclear on columns, logic, or edge cases, say `CONFUSED: [issue]` and present options. Never guess silently.
- **Sample-first:** For data tasks, build and verify on a sample (5-10 rows) before running on full dataset.

## Validation by Output Type

Detect output type from the plan's Output section and route accordingly:

| Output type | Validation path |
|---|---|
| `.xlsx` / `.xlsm` | Auto-invoke xlsx skill -> BUILD -> RECALC -> VALIDATE -> QA checklist |
| `.py` script | Run -> assert exit code 0 -> check output file(s) exist |
| `.svg` / `.png` chart | Run -> check files exist -> prompt user for visual spot-check |
| `.md` / `.docx` / doc | Check file exists -> word count sanity -> user review |

### Excel output path (xlsx/xlsm)
Auto-invoke xlsx skill. Then follow in order — do not skip steps:
1. BUILD   -> run the script
2. RECALC  -> `python -m lib.recalc <output>`
3. VALIDATE -> `python -m lib.validation <output> -c scripts.contract`
4. GATE    -> do NOT mark task complete until validation shows PASS

Or use the pipeline directly:
```python
from lib.pipeline import build_and_validate
from scripts.contract import CONTRACT
build_and_validate(CONTRACT, source, output, build_fn)
```

If FAIL: fix root cause -> re-run build -> re-run recalc -> re-run validate. Never skip to done.

### Non-Excel output path
1. Run the build script
2. Verify output file(s) exist
3. Run any validation commands from the plan
4. For visual outputs (charts, docs): prompt user to review before marking complete

---

## Flat Execution Flow (legacy)

### 1. Read and Understand
- Read the ENTIRE plan carefully
- Understand all tasks and their dependencies
- Note the validation commands to run

### 2. Execute Tasks in Order
For EACH task in "Tasks":
- Navigate to the file and action required
- Read existing related files if modifying
- Follow the detailed specifications exactly
- Maintain consistency with existing code patterns

### 3. Run Validation Commands
Execute ALL validation commands from the plan in order.
If any command fails: fix the issue, re-run, continue only when it passes.

### 4. Final Verification
- Script runs without error
- Recalc returns status: success (zero formula errors)
- Validation returns PASS
- Output opened in Excel — no visible errors

---

## Phased Execution Flow

### Per Task: Inline Check

After completing each numbered task within a phase:
- Script runs without crashing
- Expected output file(s) exist
- No import errors or syntax errors
- `-> validation` test from the task passes

If inline check fails: fix immediately before moving to next task.

### Per Phase: Phase Checkpoint

After all tasks in a phase are complete, run the full checkpoint:

1. **BUILD** -> run the script
2. **RECALC** -> `python -m lib.recalc <output>`
3. **VALIDATE** -> `python -m lib.validation <output> -c scripts.contract`
4. **EVALUATE** -> **conditional sub-agent gate:**
   - If phase has **≤2 tasks** AND validation returned **PASS with no warnings**: skip evaluator sub-agent, mark phase PASS, proceed.
   - If phase has **3+ tasks** OR validation raised **warnings**: spawn `execution-evaluator` as a **sub-agent with a fresh context window** (no build history). Pass these parameters:
   - `PRD_PATH`: path to the PRD (in `.agents/plans/{slug}/3_prd.md`)
   - `PLAN_PATH`: path to the plan file (in `.agents/plans/{slug}/4_plan.md`)
   - `PLAN_PHASE`: the current phase's acceptance criteria + spot-checks
   - `OUTPUT_FILES`: paths to output files
   - `QA_CHECKLIST_PATH`: `.agents/plans/_reference/2_excel_qa_checklist.md`
   - `EVALUATION_MODE`: `phase`
   - `CONTRACT_PATH`: `.agents/plans/{slug}/6_contract-phase-{n}.json` (if exists)
5. **UPDATE PROGRESS** -> write/update `.agents/plans/{slug}/{slug}.progress.json` (see Progress File below)

#### Evaluator failure handling:
If the evaluator sub-agent fails to return a verdict (crash, timeout, malformed output):
1. Retry ONCE with the same parameters
2. If second attempt fails, treat as BLOCK("Evaluator failed — manual review required")

#### Structured Retry (scores 5-7 = TASK verdict)

When any criterion scores 5-7 (soft failure):
1. **Collect** per-criterion targeted feedback from evaluator (criterion_id, file_path, location, expected, actual, fix_hint)
2. **Feed ONLY the targeted feedback** back to the generator — not the full eval report
3. **Fix** -> re-run BUILD/RECALC/VALIDATE -> re-evaluate
4. **Max 2 auto-retries per phase** — if still failing after 2 retries, escalate to user with full eval report
5. Update `retry_count` in progress file after each retry

#### Phase checkpoint issue routing:
- **BLOCK** (any criterion scores 1-4) -> print to console, halt execution. Do NOT proceed to next phase. No auto-retry.
- **TASK** (scores 5-7, retries exhausted) -> append to `.agents/plans/{slug}/{slug}.issues.md`, continue to next phase.
- **PASS** (all scores >= pass_threshold) -> proceed to next phase.

### Final Gate

After ALL phases are complete:

1. **BUILD** -> full rebuild
2. **RECALC** -> `python -m lib.recalc <output>`
3. **VALIDATE** -> `python -m lib.validation <output> -c scripts.contract`
4. **CROSS-VERSION** -> `python -m lib.validation <output> -c scripts.contract --reference <prior_version>` (if prior version exists)
5. **FINAL EVALUATE** -> spawn `execution-evaluator` as a **sub-agent with a fresh context window** (no build history). Pass these parameters:
   - `PRD_PATH`: path to the PRD (in `.agents/plans/{slug}/3_prd.md`)
   - `PLAN_PATH`: path to the plan file (in `.agents/plans/{slug}/4_plan.md`)
   - `PLAN_PHASE`: ALL phases' acceptance criteria
   - `OUTPUT_FILES`: all output files
   - `QA_CHECKLIST_PATH`: `.agents/plans/_reference/2_excel_qa_checklist.md`
   - `EVALUATION_MODE`: `final`
   - `CONTRACT_PATH`: `.agents/plans/{slug}/6_contract-phase-*.json` (all phase contracts)

#### Final gate issue routing:
- **BLOCK** -> print to console, halt. Fix before declaring done. Then skip to **Session End** (skip evaluator final, still run session-summary).
- **TASK** -> append to `.agents/plans/{slug}/{slug}.issues.md`
- **PASS** -> execution complete. Proceed to **Session End**.

---

## Progress File

Maintain `.agents/plans/{slug}/{slug}.progress.json` throughout execution:

```json
{
  "plan_path": ".agents/plans/{slug}/4_plan.md",
  "status": "in_progress",
  "current_phase": 2,
  "current_task": 4,
  "retry_count": 1,
  "last_checkpoint": "2026-04-01T14:30:00",
  "phase_results": [
    {"phase": 1, "verdict": "PASS", "scores": {"AC-1": 9, "AC-2": 8}},
    {"phase": 2, "verdict": "IN_PROGRESS"}
  ]
}
```

**Write/update after:**
- Each phase checkpoint (verdict + scores)
- Each retry attempt (increment retry_count)
- Completion: set `"status": "complete"`
- Final BLOCK: set `"status": "blocked"`

---

## Post-Execution Chain (mandatory)

Run after final gate completes (PASS or TASK) or after a BLOCK interruption. Do NOT skip these steps. Do NOT declare done before running both.

1. `/review-codebase` → sweeps for stale files, orphaned artifacts, drift
2. `/session-summary` → writes `.agents/sessions/session-{date}-{n}.md`

On **BLOCK interruption**: skip evaluator final mode, but still run both steps above.

On **mid-session break** (no execution): run `/handoff` → then steps 1-2.

---

## Issues File Format

See [issues-template.md](issues-template.md)

---

## Done when:
- [ ] All phases executed (or all flat tasks completed)
- [ ] Each phase checkpoint passed (phased mode)
- [ ] Final gate passed (phased mode)
- [ ] Zero BLOCKs outstanding
- [ ] All TASKs logged to issues file
- [ ] Output opened in Excel — no visible errors
- [ ] `/review-codebase` run (stale files, orphans, drift swept)
- [ ] Session summary written to `.agents/sessions/`

## Output Report

Provide summary of completed tasks, files created/modified, validation results, and any logged TASK issues.

## Post-Run Capture
Read and follow `.claude/skills/_shared/post-run-capture.md`
