---
name: create-quick-plan
description: "Create a lightweight task plan for standalone work (add columns, build model, fix formulas, one-off scripts) and saved to .agents/plans/{slug}/4_plan.md. Use after /evaluate-plan passes, when the task is too small for a full PRD. Do NOT trigger for prototyping (use /prototype), PRD creation (use /create-prd), or plan evaluation (use /evaluate-plan). NOT for building code (use /execute)."
model: opus
effort: medium
next_step: /grill-plan
---

## Pre-Execution
If `.claude/skills/create-quick-plan/LEARNINGS.md` exists, read it before executing. These are hard constraints from prior failures.

# Create Quick Plan: Task Implementation Plan

> **Note:** For PRD-based work, use `/prd-to-plan` instead. This command is for standalone tasks only (quick fixes, one-off scripts, isolated changes that don't warrant a full PRD).

## When to use
Run after /evaluate-plan, before /execute. For standalone tasks (add columns, build model, fix formulas, generate output). NOT for new product design — use /create-prd for that.

## Precondition Check

Before proceeding, verify:
1. **Grill summary exists** with `Status: POST-EVALUATION` — if not, stop and suggest `/evaluate-plan`
2. **`scripts/contract.py` exists** — every task must map to a contract item

## Required Reads

| # | File | Purpose | How to use |
|---|------|---------|-----------|
| 1 | Grill summary (`.agents/plans/{slug}/`) | Evaluated goals | Extract goals → tasks |
| 2 | `../1_SystemOverview/3_Projects_Index/1_Index.md` | Project index | Check for reusable scripts/modules |
| 3 | `scripts/contract.py` | Contract definitions | Every task must trace to a contract item |
| 4 | `.agents/plans/` (existing plans) | Existing plans | Next sequence number |

## Process

1. **Project index check** — scan `../1_SystemOverview/3_Projects_Index/1_Index.md` and the most relevant sub-index for existing scripts, modules, or patterns that could be reused or adapted for this task. If a match exists, note it in the plan as "Reuse from: {project}/{script}" with the file path.
2. Determine the slug from the task name
3. Create `.agents/plans/{slug}/` if it doesn't exist
4. Write the plan using the template in [plan-template.md](plan-template.md)
5. Save to `.agents/plans/{slug}/4_plan.md`
6. **Handoff:** proceed to Next Step below

Do NOT start coding without a saved plan.

## Next Step

Say: "Plan saved to `.agents/plans/{slug}/4_plan.md`. Contract coverage verified against `scripts/contract.py`. When ready, run `/grill-plan .agents/plans/{slug}/4_plan.md`"

## Complexity Guide
- Simple: single script, clear spec, low risk
- Medium: multiple sheets, conditional logic, moderate formula complexity
- Complex: break into sub-plans before executing

## Post-Run Capture
Read and follow `.claude/skills/_shared/post-run-capture.md`
