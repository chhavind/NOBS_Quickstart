---
name: prime
description: Prime agent with NOBS_Quickstart context — load progress.md, business brain, recent session
model: opus
effort: medium
---

# Prime: Load Project Context

## Step 0 — Heartbeat

Run silently before loading context. Report findings under `## Heartbeat`.

1. **Onboarding state?** Read `.agents/onboarding/progress.md`. Note `current_step` and the most-recent `### {date} — Step {N}` log entry. If progress.md is missing, flag `⚠ progress.md not bootstrapped — run /onboard first`.
2. **Active plan?** Scan `.agents/plans/*/4_plan.md`. If found, note plan name + last modified date. If none, note "no active plan".
3. **Untriaged feedback?** Check `.claude/feedback/runs/` for YAML files where `promoted: false`. If >0, flag count.
4. **Git activity?** Run `git log --oneline -5` and `git status --porcelain`. Report last 5 commits + clean/dirty tree.

### Heartbeat output format

```
## Heartbeat
- Onboarding: current_step=3 — last session 2026-05-08 ICP fill
- Active plan: (none)
- Feedback: 0 unpromoted
- Git: ✓ clean | recent: a1b2c3d initial commit
```

Use ✓ for passing checks; ⚠ for items needing attention. Do NOT act on findings — just report.

---

## Step 1 — Always Load

Read in order:

1. `CLAUDE.md` — project rules + top-3 directive + privacy note
2. `1_BusinessBrain/company-overview.md` — Yuri's voice + business context
3. `.agents/onboarding/progress.md` — onboarding state spine
4. `4_VoiceNotes/tone-rules.md` — tone signature (if exists; created at Step 2)
5. `4_VoiceNotes/phrase-bank.md` — verbatim phrase library (if exists)
6. `1_BusinessBrain/icp.md` — ICP definition (if exists; created at Step 3)

Then output a concise status brief:
- What's done vs. open (from progress.md checklist)
- Any blockers (e.g., Chrome MCP not installed but at Step ≥ 6)
- Recommended next action

### Ingestion Receipt

```
## Ingestion Receipt
- CLAUDE.md: top-3 directive present, privacy warning present
- company-overview.md: 8 sections, founders + tagline + recurring phrases loaded
- progress.md: current_step=3, started 2026-05-01, last session 2026-05-08 (Step 2 ICP fill)
- tone-rules.md: 8 rules
- phrase-bank.md: 12 phrases
```

**Stop here unless the task needs deeper context.**

---

## Step 2 — Load On-Demand

| Need | File |
|------|------|
| Per-client work | `6_ClientBrains/{slug}/brief.md` (+ `tone.md`, `notes.md` if present) |
| Proposal drafting | `5_ReferenceFiles/sample-proposals/template.html` |
| Lead-gen recommendations | `1_BusinessBrain/lead-process.md` (if exists; from Step 8) |
| Skill menu | `SKILLS_GUIDE.md` (auto-generated; refresh via `/generate-skills-guide`) |

Read only what the current task touches.
