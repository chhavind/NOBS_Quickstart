# CLAUDE.md — NOBS_Quickstart

## Run /onboard first.

On first session, run `/onboard` before anything else. It bootstraps `.agents/onboarding/progress.md` and walks Yuri through Step 1 of 12. On every return session, run `/onboard` again — it reads `current_step` from the state spine and routes to the right sub-flow.

End every session with `/wrap-session` so the next session knows where you left off.

## Top-3 directive

For any ambiguous 'how' question with multiple implementation paths, surface top 3 options ranked by complexity vs. impact before recommending. Yuri is new — never assume he knows what's possible.

## Privacy

If you push this to GitHub, make the fork PRIVATE — `6_ClientBrains/` is gitignored but other notes may have client info.

## Environment

- macOS or Windows (auto-detect)
- Python 3 stdlib + PyYAML; `html5lib` only used in proposal-template tests
- Use forward slashes in paths
- Outputs go to `Output/` (gitignored)

## Path roots

- Project root: this directory (`NOBS_Quickstart/`)
- Brain: 6 folders at root (`1_BusinessBrain/` … `6_ClientBrains/`)
- Skills: `.claude/skills/` (one dir per skill with `SKILL.md`)
- Commands: `.claude/commands/` (single `.md` files)
- State spine: `.agents/onboarding/progress.md`

## General rules

- Stay in planning mode unless told to implement; ask before switching.
- One source of truth: `.agents/onboarding/progress.md`. No parallel `.agents/sessions/*.md` files.
- Reuse > rebuild. Check `SKILLS_GUIDE.md` (run `/generate-skills-guide` if stale) before scaffolding new skills.
- Every output for a CRO/CFO-like reader: lead with the conclusion, then evidence, then ask.

## Decision heuristics

- Speed > polish for drafts; accuracy > speed for proposals (the latter goes to clients with money on the line).
- Ambiguity: present top 3 options (see directive above), then recommend.
- Scope creep: log to `.agents/plans/` if it's a bigger build; do not silently expand.

## Anti-patterns

- Do not auto-publish to LinkedIn or anywhere else. Drafts are for Yuri's review and manual copy-paste.
- Do not generate fake metrics — if you don't know a number, ask Yuri or omit it.
- Do not retrofit a CRM or sequencing tool into the workflow without `/assess-leadgen` evidence justifying the build.
- Do not propagate generated `{client}/tone.md` files to git (they're gitignored by `6_ClientBrains/*/`).
- Do not skip `/wrap-session` at end of session — without it, next-session resume breaks.

## File naming

- Outputs: `Output/{kind}-{slug}-{YYYY-MM-DD}.{ext}` (e.g., `Output/proposal-clientA-2026-05-15.html`).
- Drafts: `Output/drafts-{YYYY-MM-DD}-{topic-slug}.md`.
- Research: `Output/research-{YYYY-MM-DD}-{topic-slug}.md`.
- Per-client work: `6_ClientBrains/{slug}/` (gitignored).

## Skip safety

Yuri can manually edit `current_step` to skip ahead. Skills with prerequisites check input file existence and fail with a pointer to the missing earlier step. The state spine is the source of truth — Yuri owns it.
