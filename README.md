# NOBS_Quickstart

A Claude Code template for **no BS** (https://www.nobs.asia) — a second brain plus 9 sales-automation skills (LinkedIn drafting, content research, lead-gen discovery, LinkedIn analysis, HTML proposals) wrapped in a resumable 12-step onboarding flow.

## Use this template

[Click "Use this template"](https://github.com/) on the repo page (top-right) → create your fork (PRIVATE — see warning below) → clone locally → open in Claude Code → run the command in the box below.

## Get started

```
/onboard
```

That's it. `/onboard` reads the current step from `.agents/onboarding/progress.md`, walks you through what to do today, and ends with `/wrap-session` which checkpoints progress so you can resume next session — even after a 4-day gap.

## What you'll build over ~12 sessions

- **1_BusinessBrain/** — your founder voice + ICP + services pre-seeded from public nobs.asia content; you fill the gaps in Step 1.
- **4_VoiceNotes/** — `tone-rules.md` + `phrase-bank.md` extracted from 8-15 of your past LinkedIn posts (Step 2).
- **6_ClientBrains/** — per-client folders (gitignored) with optional per-client tone overrides for ghostwriting (Step 7).
- **5_ReferenceFiles/sample-proposals/** — branded HTML proposal template you fill via `/draft-proposal --client {slug}` (Steps 10-12).
- **SKILLS_GUIDE.md** — auto-generated menu of every command available; refresh via `/generate-skills-guide`.

## The 12 onboarding steps

1. Brain bootstrap (review seeded company overview + 15-20 gap questions)
2. Tone of voice (paste 8-15 LI posts → `/tone-capture`)
3. ICP & client roster (fill `1_BusinessBrain/icp.md`)
4. Claude-for-Chrome MCP install (one-time setup, `https://docs.anthropic.com/mcp`)
5. Content MVP1 — `/content-draft "<topic>"` produces 5 LinkedIn drafts in your voice
6. Content MVP2 — add `/content-research` for industry-grounded topic suggestions
7. Content MVP3 — add `--client {slug}` for per-client tone override
8. Lead-gen discovery — `/assess-leadgen` produces `lead-process.md` recommendations
9. LinkedIn profile analysis — `/analyze-li <url>` outputs cadence + hooks + engagement report
10. HTML proposal MVP1 — base template + `/draft-proposal --client {slug}`
11. HTML proposal MVP2 — pricing block + service catalog
12. HTML proposal MVP3 — branded styling + multi-page

## Privacy warning

If you push this to GitHub, make the fork PRIVATE — `6_ClientBrains/` is gitignored but other notes may have client info.

## Skill menu

The full list is in [SKILLS_GUIDE.md](SKILLS_GUIDE.md) — auto-generated, regenerated via `/generate-skills-guide` after you add new skills.

## Tech stack (locked)

- Python 3 stdlib + PyYAML only (and `html5lib` for proposal validation)
- No CRM, no CRM-adjacent SaaS at template ship; Step 4 walks Claude-for-Chrome MCP install if you want web-scrape skills
- Custom `tests/run_tests.py` (importlib-based; no pytest dep, pytest-compatible)

## What this template does NOT do

- It will never auto-publish to LinkedIn — drafts are for you to copy-paste, manually.
- It does not integrate a CRM, Apollo, Clay, or sequencing tools — `/assess-leadgen` may flag those as v2 candidates after you've run the manual motion long enough to know what to automate.
- It does not pre-build for hypothetical needs — every skill earns its place from a step Yuri actually completes.

## Skip safety

You can manually edit `current_step` in `.agents/onboarding/progress.md` to skip ahead. Skills with prerequisites (e.g., `/content-draft` needs `tone-rules.md`; Chrome-MCP-backed skills need Step 4 done) check inputs and fail with a clear pointer to the missing earlier step.

## License

MIT (see LICENSE if shipped). Adapt freely.
