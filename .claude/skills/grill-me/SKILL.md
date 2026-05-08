---
name: grill-me
description: Plan Mode only | Interview the user relentlessly about a plan or design until reaching shared understanding, resolving each branch of the decision tree. Use when user wants to stress-test a plan, get grilled on their design, or mentions "grill me".
model: opus
effort: high
next_step: /evaluate-plan
---

## Pre-Execution
If `.claude/skills/grill-me/LEARNINGS.md` exists, read it before executing. These are hard constraints from prior failures.

I want to PLAN ONLY — do not read files, run code, or explore the codebase. Help me design [X]. When the plan is finalized, I will explicitly say 'implement this' before you touch any files.

Interview me relentlessly about every aspect of this plan until we reach a shared understanding. Walk down each branch of the design tree, resolving dependencies between decisions one-by-one.

If a question can be answered by exploring the codebase, explore the codebase instead.

## Prototype Pre-Read

Before starting the interview, check `.agents/plans/*/0_prototype-log.md` for a log matching the current topic. If found:
- Treat **Locked Decisions** as pre-answered checklist items — confirm them with the user rather than re-asking from scratch
- Prioritize **Open Questions** from the prototype log — these are the known gaps to resolve first
- Reference any spot-check results from `check` mode iterations as starting points for checklist item 9

## Business Context Pre-Read

Before starting the interview, read `1_SystemOverview/1_BusinessBrain/` for domain context:
- `TTD/TTD_overview.md` — company overview, business model, key terminology
- `TTD/FPA_metricsoverview.md` — metric definitions, how metrics are calculated
- `APAC_Brief_v4_Metrics.xlsx` — metric column definitions and structure

Use this context to ask sharper questions, catch metric definition gaps, and validate that the user's logic aligns with established business definitions. Reference specific metrics or terms from BusinessBrain when probing checklist items 1, 4, and 8.

## Data File Pre-Read

If the grill topic mentions a data file path (e.g., `/path/to/foo.xlsx`, `Reference Files/bar.csv`, an absolute or relative path):

- **One-shot prompt:** suggest `Run /data:explore-data <file> first?` so the grill log opens with a confirmed data shape rather than assumptions.
- **Per-topic-file dedup:** fire once per topic-file. If `/data:explore-data` has already run on this file in the current grill session (transcript contains a standalone line matching `^(Explored|Profiled): <file_basename>` case-insensitive), skip the prompt.
- **No data-file mention → no prompt.** This is conditional, not unconditional.
- **Suggestion only — never auto-chain.** User dismisses with `skip` or accepts.

## Minimum Checklist

Before declaring shared understanding, ALL of these must be answered. Ask about any that are unclear:

1. What exact columns/fields are we working with?
2. What specific outcome = success? (numbers, format, criteria)
3. What happens with nulls, duplicates, errors?
4. What is the manual process? (Excel formula or step-by-step)
5. How will the user verify correctness?
6. What is the exact output? (file, sheet, columns, format)
7. What are the inputs? (file paths, sheets, key columns)
8. What formulas/logic must the output use? (no Python hardcoding)
9. 3-5 spot-check examples: input -> expected output
10. Edge cases or constraints? (zeros, missing data, cross-sheet refs)

## Hallucination Validation (WebSearch)

After resolving checklist items 6 (Logic & Formulas) and 9 (Spot-Check Examples), run a validation pass on any claims that fall into these 5 risk categories:

1. **Statistical methods / formulas** — wrong method for the use case (e.g. std dev on skewed data, wrong normalization)
2. **Metrics & benchmarks** — fabricated "industry standard" thresholds or rates
3. **Library functions & code** — non-existent functions cited from pandas/numpy/financial libraries
4. **Citations & references** — fake papers, DOIs, study results
5. **Numerical precision** — wrong financial figures presented as fact (margins, ratios, actuals)

### Trigger rules
- **Auto-trigger** when the conversation contains claims in any of the 5 categories above
- **Skip** if the claim is basic/obvious (e.g. "use SUM to total a column")
- User can say "skip validation" to bypass for speed

### How to validate
- Use WebSearch to verify each non-trivial claim (method exists, applies to the use case, benchmark is real)
- Append findings to the grill summary under `## Validation Notes`

## Save Grill Summary

When shared understanding is reached, save a structured summary to `.agents/plans/{slug}/1_grill.md` (create `.agents/plans/{slug}/` if it doesn't exist)

```markdown
# Grill Summary: {topic}
> Date: {YYYY-MM-DD}
> Status: PRE-EVALUATION

## Goal
[One sentence]

## Inputs
- [file/source, sheet, key columns]

## Outputs
- [file, sheet, column layout, format]

## Logic & Formulas
- [calculations, aggregations, business rules]

## Edge Cases & Constraints
- [nulls, zeros, missing data, cross-sheet refs]

## Spot-Check Examples
| Input | Expected Output |
|-------|-----------------|
| ... | ... |

## Validation Notes
- ✅ [claim]: confirmed — [source/link]
- ⚠️ [claim]: could not confirm via search

## Open Questions
- [anything unresolved]
```

Then end with:
> "Grill summary saved. When ready, run `/evaluate-plan` to grade this plan before formalizing."

## Post-Run Capture
Read and follow `.claude/skills/_shared/post-run-capture.md`
