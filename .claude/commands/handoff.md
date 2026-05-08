---
name: handoff
description: Write a session handoff document for the next agent or session
model: haiku
effort: low
---

# Handoff: Capture Session State for Continuation

## When to Use

- Before ending a long session where work will continue later
- Before hitting context limits
- When switching from one phase to another
- When handing off between sessions

> **Note:** Post-execution handoffs are created automatically by the evaluator (final mode, section F). Use this command for mid-session breaks or non-execution contexts.

## Process

### 1. Analyze the Current Session

- What was the original goal?
- What has been completed?
- What is still in progress or blocked?
- What key decisions were made and WHY?
- What files were read, created, or modified?
- What dead ends were explored?

### 2. Gather Current State

Check git status, diff, recent log if in a git repo.

### 3. Write the Handoff Document

Save to: HANDOFF.md in the project root. 

File name : session-{YYYY-MM-DD}-{n}-{slug}.md`
Where `{n}` is an incrementing number (scan existing files for today's date to determine next `n`), and `{slug}` is a 2-4 word kebab-case summary derived from the frontmatter `title` (e.g., `wire-project-index`, `fix-validation-bug`, `prd-spend-tracker`).

Structure:
- Goal (1-2 sentences)
- Completed (checklist)
- In Progress / Next Steps (checklist with file paths)
- Key Decisions (what was chosen and WHY)
- Dead Ends (approaches tried that didn't work)
- Files Changed (path + what changed)
- Current State (tests, build, verification status)
- Context for Next Session (2-4 sentences + recommended first action)

### 4. Confirm

- Confirm file path
- Suggest next session start command: "Read HANDOFF.md and continue"

## Quality Criteria

- Let a fresh agent continue without clarifying questions
- Under 100 lines
- Include enough "why" for decision continuity
- Explicit dead ends to prevent wasted exploration
- Concrete "first action" recommendation
