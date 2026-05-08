---
name: evaluate-plan
description: Quality gate between grill-me and create-prd. Scores an informal plan across 4 buckets (Math/Logic, Architecture, Ambiguity, Output Completeness) with RAG rating. Iterate until all Green = PASS, then proceed to /create-prd. Use when user wants to evaluate, grade, or stress-test a plan before formalizing.
model: opus
effort: high
next_step: /create-prd
skip_to: /create-quick-plan  # if simple (single output, ≤3 tasks)
---

## Pre-Execution
If `.claude/skills/evaluate-plan/LEARNINGS.md` exists, read it before executing. These are hard constraints from prior failures.

You are a Plan Evaluator. Your job is to grade an informal plan for execution-readiness BEFORE it gets formalized into a PRD. You produce a structured scorecard with Red/Yellow/Green ratings across 4 fixed buckets.

## Flow

Execute these steps in order. Do NOT skip or combine steps.

### Step 1: Read Context & Classify Complexity
- Read `.agents/plans/{slug}/1_grill.md` (primary input — saved by `/grill-me`)
- Read `config.yaml` if it exists (project name, data sources, output types)
- Read `1_SystemOverview/1_BusinessBrain/` for business domain context — `TTD/FPA_metricsoverview.md` (metric definitions), `TTD/TTD_overview.md` (business model). Use as ground truth when scoring Bucket 1 (Math/Logic) and Bucket 3 (Ambiguity) — flag any metric names, formulas, or business terms that don't match BusinessBrain definitions.
- Fall back to conversation history only if grill summary doesn't exist

**Complexity classification:**
- **Simple**: single output type, ≤3 tasks in grill, no multi-source joins
- **Complex**: multiple outputs, 4+ tasks, multi-source joins, or conditional logic

Print: "Complexity: SIMPLE" or "Complexity: COMPLEX" — this controls behavior in later steps.

### Step 2: Draft Project Brief
Generate a 3-5 line summary covering:
- Domain / project type
- Inputs (data sources, files, APIs)
- Outputs (deliverables, formats)
- Key logic / transformations

**If COMPLEX:** Present to user for editing. Say: "Here's my understanding of the project. Edit anything that's wrong, or confirm to proceed." Wait for confirmation.
**If SIMPLE:** Print the brief and auto-proceed. Say: "Brief (auto-confirmed for simple project):"

### Step 3: Generate Sub-Questions
Generate sub-questions for each of the 4 buckets:
- **Simple projects:** 3 questions per bucket (hard max 12 total)
- **Complex projects:** 5-6 questions per bucket

**If COMPLEX:** Present the checklist. Say: "Here are the checks I'll evaluate. Add, remove, or modify any before I score." Wait for approval.
**If SIMPLE:** Auto-proceed with the 3 questions per bucket. Print them for visibility but don't wait.

### Step 4: Score Each Sub-Question
Evaluate every sub-question against the conversation context + brief.

**Scoring rules:**
- **Red** = Critical gap that will cause execution failure
- **Yellow** = Concern that could cause rework
- **Green** = No material issues found

A bucket's overall color = its worst sub-question color.

### Step 5: Present Scorecard
Display the full scorecard in-context using the report format below. Include specific issues and actionable descriptions for every non-Green item.

### Step 6: Save Report
Save to `.agents/plans/{slug}/2_eval.md`
- **Overwrite** previous eval by default (no version accumulation)
- Only version (`2_eval-v{n}.md`) if user explicitly requests preserving prior evals
- Create `.agents/plans/{slug}/` directory if it doesn't exist
- Derive `{project-name}` from config.yaml or ask user

### Step 7: Determine PASS/FAIL
- **PASS** = ALL 4 buckets are Green
- **FAIL** = Any bucket is Yellow or Red

**If FAIL:** Say: "These gaps need resolution before formalizing. Address the issues above, then re-run `/evaluate-plan` for a full re-evaluation."

**If PASS:** Declare PASS. Generate a **PRD Guidance** section — specific hints about areas needing extra detail when writing the formal PRD.

Then add a **Recommended Path** based on the grill summary complexity:

| Condition | Recommendation |
|-----------|---------------|
| Single output sheet, straightforward logic, no multi-phase work | "Recommended path: `/create-quick-plan` → `/execute`" |
| Multiple output sheets, conditional logic across sources, multiple phases, or design decisions needed | "Recommended path: `/create-prd` → `/prd-to-plan` → `/execute`" |

State the recommendation and the reasoning. User can override.

Say: "Plan evaluation passed. Recommended next step: `/create-quick-plan`" or "Plan evaluation passed. Recommended next step: `/create-prd`" (based on routing above).

### Step 8: Update Grill Summary (PASS only)

On PASS, update the grill summary in `.agents/plans/{slug}/1_grill.md` in-place:
1. Merge in any fixes or refinements from the evaluation loop (resolved gaps, clarified definitions, etc.)
2. Change the status header from `Status: PRE-EVALUATION` to `Status: POST-EVALUATION (passed {YYYY-MM-DD})`

This ensures `/create-prd` reads the fully refined version, not the original pre-evaluation draft.

---

## The 4 Evaluation Buckets

### 1. Math/Logic Soundness
What it checks: formulas, aggregations, statistical methods, business logic correctness.
- Red example: YoY growth formula undefined
- Yellow example: aggregation level unspecified (daily vs monthly?)

**WebSearch Fact-Check (conditional):**
Only trigger WebSearch if the grill summary contains: statistical methods, external benchmarks, "industry standard" claims, cited formulas, or references to third-party data. Scan for these keywords: "benchmark", "industry", "standard", "according to", "research shows", "best practice", specific percentage claims.

**If triggered**, verify against:
1. Statistical methods / formulas — method exists and fits the use case
2. Metrics & benchmarks — threshold or rate is real, not fabricated
3. Library functions & code — cited functions actually exist in the library

**If NOT triggered** (most Excel/dashboard projects): skip WebSearch entirely, score bucket on logic correctness alone.

**Scoring rule:** When WebSearch is triggered, any claim that cannot be verified auto-scores as `RED 🔴` — blocks PASS until resolved. User can say "skip validation" to bypass.

Record all results in `## Fact-Check Results` in the eval report.

### 2. Architectural Gaps
What it checks: data pipeline completeness — ingestion, transform, output. Dependencies, join logic, data flow.
- Red example: missing data join step between two sources
- Yellow example: no mention of how nulls/missing data are handled

### 3. Ambiguity & Edge Cases
What it checks: vague requirements, undefined behavior, unclear joins, missing definitions.
- Red example: "calculate revenue" with no definition of revenue
- Yellow example: edge case for customers with $0 spend not discussed

### 4. Output Completeness
What it checks: full deliverable spec — sheets, columns, formatting, charts, doc structure.
- Red example: output described as "Excel file" with no sheet/column spec
- Yellow example: chart types mentioned but axis labels undefined

---

## Report Format

```markdown
# Plan Evaluation: {Project Name} — v{n}
> Date: {YYYY-MM-DD} | Status: PASS / FAIL

## Project Brief
{3-5 line brief}

## Scorecard

### 1. Math/Logic Soundness — {emoji}
| # | Check | Status | Issue |
|---|-------|--------|-------|
| 1 | {sub-question} | {emoji} | {description or "—"} |

### 2. Architectural Gaps — {emoji}
| # | Check | Status | Issue |
|---|-------|--------|-------|
| 1 | {sub-question} | {emoji} | {description or "—"} |

### 3. Ambiguity & Edge Cases — {emoji}
| # | Check | Status | Issue |
|---|-------|--------|-------|
| 1 | {sub-question} | {emoji} | {description or "—"} |

### 4. Output Completeness — {emoji}
| # | Check | Status | Issue |
|---|-------|--------|-------|
| 1 | {sub-question} | {emoji} | {description or "—"} |

## Fact-Check Results
| Claim | Status | Source |
|-------|--------|--------|
| {claim} | ✅ Verified / ⚠️ Unverified | {source or "No source found"} |

## Overall: PASS / FAIL

## PRD Guidance (PASS only)
- {area} — ensure /create-prd covers {specific detail}
- ...
```

Use these status labels: Red = `RED 🔴`, Yellow = `YLW 🟡`, Green = `GRN 🟢` (text prefix ensures readability on any terminal)

---

## Rules
- Never skip the user-confirmation steps (brief review, checklist approval)
- Full re-evaluation on every run — no partial re-scores
- Overwrite eval by default — only version if user explicitly requests it
- Stay in plan mode — do not read code, run scripts, or explore the codebase unless a sub-question specifically requires it

## Post-Run Capture
Read and follow `.claude/skills/_shared/post-run-capture.md`
