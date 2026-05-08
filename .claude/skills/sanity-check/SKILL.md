---
name: sanity-check
description: Break an idea into goal, approach, outcome, codebase impact, and brutal over-engineering assessment. Use before committing to any new feature, skill, or architectural change. Trigger on "sanity check", "is this too much", "am I overengineering", "gut check this", "reality check".
model: opus
effort: medium
next_step: /grill-me
---

## Pre-Execution
If `.claude/skills/sanity-check/LEARNINGS.md` exists, read it before executing. These are hard constraints from prior failures.

# Sanity Check

Take a raw idea and pressure-test it through 5 lenses before any planning or building begins.

## Input

User provides an idea — can be a sentence, a paragraph, or a rambling thought. No structure required.

## Process

Read the idea, then produce exactly these 5 sections. Be direct. No fluff.

### 1. Goal

One sentence. What does this actually solve? Strip away implementation details — what's the *problem* or *need*?

If the goal is unclear or circular ("build X so we have X"), say so.

### 2. How We Get There

3-5 bullet max. Concrete steps, not vague phases. Each bullet should be independently actionable. If a bullet requires its own sub-plan, the idea is too big — flag it.

### 3. Desired Outcome

What does "done" look like? Be specific: what file exists, what behavior changes, what the user can now do that they couldn't before. If the outcome is fuzzy ("better workflow", "more organized"), push back and ask for specifics.

### 4. Impact on Codebase

- **Files added/modified**: estimate count and locations
- **New dependencies**: any new skills, libs, or cross-project refs introduced
- **Maintenance burden**: will this need ongoing attention or is it set-and-forget?
- **Coupling**: does this increase coupling between projects/skills or keep things independent?

### 5. Brutal Assessment

Answer these honestly:

- **Is this solving a real problem that's happened more than once?** Or is it preemptive engineering for a hypothetical?
- **Could this be solved with something that already exists?** (existing skill, simple script, manual step that takes 30 seconds)
- **Complexity-to-value ratio**: on a scale of 1-5 effort vs 1-5 payoff, where does this land? Anything below a 1:2 ratio (effort > 2x payoff) is a red flag.
- **Will this actually get used?** Be honest. If the answer is "maybe" or "when I remember to", it's not worth building.
- **Over-engineering verdict**: YES / BORDERLINE / NO — with one sentence explaining why.

## Output Format

Print all 5 sections directly to the user. No file output. End with one of:

- **PROCEED** — idea is sound, go to `/grill-me` or `/create-quick-plan`
- **SIMPLIFY** — core idea has value but scope needs cutting. Suggest the simpler version.
- **KILL** — not worth the complexity. Explain what to do instead (or nothing).

## Rules

1. Never be polite about section 5. The whole point is catching over-engineering before it starts.
2. If the user's idea is genuinely good and simple, say so quickly — don't manufacture objections.
3. Do NOT proceed to any planning or building. This skill is assessment only.
4. If the idea duplicates or overlaps an existing skill/script, name the overlap explicitly.

## Post-Run Capture
Read and follow `.claude/skills/_shared/post-run-capture.md`
