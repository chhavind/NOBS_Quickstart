---
name: init
description: Initialize CLAUDE.md with codebase documentation (built-in Claude Code command)
model: haiku
effort: low
---

# /init — Initialize CLAUDE.md

`/init` is a built-in Claude Code command that scans the repository and generates a `CLAUDE.md` file documenting the project's structure, conventions, and entry points.

In NOBS_Quickstart, a `CLAUDE.md` is already pre-written and shipped with the template — it captures the top-3 directive, the privacy warning, and the onboarding-first instruction. Yuri should NOT need to run `/init` on a fresh clone.

## When to run

- After substantial structural changes to the project (new top-level folders, new tech stack).
- When CLAUDE.md feels stale and you want a fresh codebase summary regenerated.

## When NOT to run

- On first session — the shipped CLAUDE.md is intentional. Running `/init` will overwrite it.
- After every onboarding step — that's what `/wrap-session` is for.

## After running

If you run `/init`, re-paste these three sentences into the regenerated CLAUDE.md (otherwise the public template loses its identity):

1. *"For any ambiguous 'how' question with multiple implementation paths, surface top 3 options ranked by complexity vs. impact before recommending. Yuri is new — never assume he knows what's possible."*
2. *"If you push this to GitHub, make the fork PRIVATE — `6_ClientBrains/` is gitignored but other notes may have client info."*
3. *"Run `/onboard` first."*
