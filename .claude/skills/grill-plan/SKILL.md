---
name: grill-plan
description: "Score each task in a plan against its contract (data source, output format, validation). Flags gaps as FAIL with fix instructions, outputs markdown scorecard. Use when user wants to verify a plan covers all contract requirements before executing. NOT for evaluating informal plans (use /evaluate-plan), NOT for interviewing about design (use /grill-me)."
argument-hint: [path-to-plan]
model: opus
effort: high
next_step: /execute
---

## Pre-Execution
If `.claude/skills/grill-plan/LEARNINGS.md` exists, read it before executing. These are hard constraints from prior failures.

# Grill Plan: Score Plan Tasks Against Contract

Pre-execution quality gate. Ensures every task in a plan is traceable to the project contract and has complete data source, output format, and validation coverage.

## When to Use

Run AFTER `/create-quick-plan` or `/prd-to-plan`, BEFORE `/execute`. Catches gaps that would cause build/validate failures during execution.

## Required Reads

| # | File | Purpose | Maps to criterion |
|---|------|---------|------------------|
| 1 | Plan file (`$ARGUMENTS`) | Tasks to score | All 3 criteria |
| 2 | `scripts/contract.py` | SheetSpec, ColumnSpec, BudgetCheck, SpotCheckDef, PreflightCheck | Criteria 1 (Data Source) + 2 (Output Format) |
| 3 | `config.yaml` | Project name, data sources | Context for scoring |

### Scoring with contract.py

- **Criterion 1 (Data Source)** → task input must match contract input spec
- **Criterion 2 (Output Format)** → task output must map to SheetSpec/ColumnSpec
- **Criterion 3 (Validation)** → task must have `-> validation test:` line
- **Contract orphans** → items in contract but not in any task

## Flow

Execute steps in order. Do NOT skip steps.

### Step 1: Read Inputs

1. **Plan file**: read `$ARGUMENTS` (the plan to score)
2. **Contract**: check if `scripts/contract.py` exists.
   - **If no contract exists**: skip this skill entirely. Say: "No `scripts/contract.py` found — nothing to score against. Proceeding to `/execute`." Then stop.
   - **If contract exists**: read and extract all `SheetSpec`, `ColumnSpec`, `BudgetCheck`, `SpotCheckDef`, and `PreflightCheck` definitions
3. **Config**: read `config.yaml` if it exists (project name, data sources)
If `$ARGUMENTS` is empty or missing, scan `.agents/plans/*/4_plan.md` for available plans — show the user available plans and ask which to score.

### Step 2: Extract Task List

Parse the plan's `## Tasks` section. For each numbered task, extract:
- **Task ID**: the task number
- **Description**: what the task does
- **Data source**: where input data comes from (file, sheet, column)
- **Output target**: what it produces (sheet, columns, format)
- **Validation test**: the `-> validation test:` line (if present)

### Step 3: Score Each Task

Score every task against **3 criteria**. Each criterion is PASS or FAIL.

#### Criterion 1: Data Source Coverage
- Does the task specify WHERE data comes from? (file path, sheet name, column names)
- Do referenced columns exist in the contract's input specs or are they clearly defined?
- **FAIL if**: data source is vague ("get the data"), column names don't match contract, or source file/sheet is unspecified

#### Criterion 2: Output Format Alignment
- Does the task's output map to a `SheetSpec` / `ColumnSpec` in the contract?
- Are column names, dtypes, and value_ranges consistent with contract definitions?
- Does the task respect formula rules (Excel formulas vs hardcoded values)?
- **FAIL if**: output sheet/column not in contract, dtype mismatch, or missing from contract entirely

#### Criterion 3: Validation Completeness
- Does the task have a `-> validation test:` line?
- Is the validation test specific enough to catch failures? (not just "check it works")
- Does the contract define relevant `BudgetCheck`, `SpotCheckDef`, or `PreflightCheck` that the task should reference?
- **FAIL if**: no validation test, validation is vague, or contract defines checks the task ignores

### Step 4: Check Contract Orphans

Scan the contract for any `SheetSpec`, `ColumnSpec`, `BudgetCheck`, or `SpotCheckDef` that NO task addresses. These are contract requirements with no plan coverage — flag each as an orphan.

### Step 5: Output Scorecard

Display the scorecard in this format:

```markdown
# Plan Scorecard: {plan-name}
> Date: {YYYY-MM-DD} | Plan: {plan-path} | Contract: scripts/contract.py

## Task Scores

| Task | Description | Data Source | Output Format | Validation | Verdict |
|------|-------------|-------------|---------------|------------|---------|
| 1 | {desc} | PASS/FAIL | PASS/FAIL | PASS/FAIL | PASS/FAIL |
| 2 | {desc} | PASS/FAIL | PASS/FAIL | PASS/FAIL | PASS/FAIL |

## Failed Tasks — Fix Instructions

### Task {n}: {description}
- **Data Source**: {what's wrong} → Fix: {specific instruction}
- **Output Format**: {what's wrong} → Fix: {specific instruction}
- **Validation**: {what's wrong} → Fix: {specific instruction}

## Contract Orphans (no task coverage)

| Contract Item | Type | Gap |
|---------------|------|-----|
| {sheet/column/check} | SheetSpec/BudgetCheck/etc | No task produces or validates this |

## Overall: Ready for PRD / Fixes Needed

{If all PASS and no orphans}: "Ready for PRD — all tasks align with contract."
{If any FAIL or orphans exist}: "Fixes needed — {N} task failures, {M} contract orphans. Address gaps above, then re-run `/grill-plan {plan-path}`."
```

### Step 6: Save Report

Save to `.agents/plans/{slug}/5_grill-scorecard.md`
- **Overwrite** previous scorecard by default (no version accumulation)
- Only version (`5_grill-scorecard-v{n}.md`) if user explicitly requests preserving prior scorecards
- Create directory if needed
- Derive `{slug}` from the plan's parent folder name

---

## Next Step

- **Ready** (all PASS, no orphans) → say: "Ready — run `/execute {plan-path}`"
- **Fixes Needed** (any FAIL or orphans) → say: "Fixes needed — address gaps above, then re-run `/grill-plan {plan-path}`"
- Do NOT suggest `/execute` when any task has FAIL

## Rules

- Never mark a vague task as PASS — specificity is required
- A task with ANY criterion as FAIL gets an overall FAIL verdict
- Contract orphans alone trigger "Fixes Needed" even if all tasks pass
- Do not modify the plan — only report. User fixes, then re-runs
- Stay in plan mode — do not run scripts or build anything

## Post-Run Capture
Read and follow `.claude/skills/_shared/post-run-capture.md`
