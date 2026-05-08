---
name: onboard
description: Resumable multi-session onboarding driver for NOBS_Quickstart. Reads `current_step` from `.agents/onboarding/progress.md` and routes to the right sub-flow (1-12). First-run bootstraps progress.md from stub. Run this every session — it tells you what we're doing today.
when_to_use: Start of every session. First-run setup OR resume after gap.
example: |
  /onboard
---

# /onboard — Onboarding Router

## Required Read
Before any sub-flow, read these files (always):
- `.agents/onboarding/progress.md` — current state
- `CLAUDE.md` — project rules + top-3 directive
- `1_BusinessBrain/company-overview.md` — Yuri's voice + business context

## Pre-Execution

1. **Bootstrap if missing**: if `.agents/onboarding/progress.md` does not exist, call `lib.progress_state.bootstrap_if_missing()` (Python). It creates the stub with `current_step: 1` + today's date in `started:`.

   ```bash
   python3 -c "from lib.progress_state import bootstrap_if_missing; bootstrap_if_missing()"
   ```

2. **Read current step**: parse the frontmatter to get `current_step` (int 1-12).

3. **Show last log**: if Session Log has entries, show the most-recent `### {date} — Step {N}` block as "Last session:".

4. **Route by `current_step`** to the matching sub-flow below.

---

## 12-case switch on `current_step`

### Step 1 — Brain bootstrap

Show seeded `1_BusinessBrain/company-overview.md`. Walk Yuri through 15-20 gap questions:

- Who are your top 3 ideal-client logos so far? Why those?
- What's your strongest 30-second pitch when someone asks "what does no BS do"?
- Top 3 services you sell most often this quarter?
- Top 3 services you wish you sold more of?
- Recurring objections from new prospects? How do you handle them?
- Last 3 wins — what did you do that worked?
- Last 3 losses — what was the failure mode?
- Who do you ghostwrite for (clients) vs. post as yourself?
- What are 3 industry sources/people you read every week?
- What does a great-fit prospect signal look like in their LinkedIn or company page?
- (continue until ≥15 distinct gap questions answered)

Append answers to `1_BusinessBrain/company-overview.md` under a new `## Gap Interview ({date})` section. Then `/wrap-session`.

### Step 2 — Tone of voice

Walk Yuri through pasting 8-15 of his LinkedIn posts into `4_VoiceNotes/raw-posts.md` (one per `---` block). Then invoke `/tone-capture`. Output: `tone-rules.md` + `phrase-bank.md`. Then `/wrap-session`.

### Step 3 — ICP & client roster

Prompt Yuri to fill `1_BusinessBrain/icp.md`. Ask each in turn:

- **Firmographics**: what headcount band, revenue band, industries, geos define a great-fit account?
- **Pains**: what are the top 3 problems they hire you to solve?
- **Triggers**: what events typically precede them reaching out — new funding round, exec hire, missed quarter?
- **Buyer persona**: who's the buyer — title, seniority, day-in-the-life?
- **Decision criteria**: what makes them say yes vs. no?
- **Deal size**: what's a typical fee — retainer vs. project, monthly vs. one-shot?
- **Sales cycle**: how many weeks from first contact to closed-won?

Then `/wrap-session`.

### Step 4 — Claude-for-Chrome MCP install + auth

Walk Yuri through Claude-for-Chrome MCP install. Reference: `https://docs.anthropic.com/mcp` for current setup steps.

Verify command at end:
```bash
claude mcp list
```
The output should include a Chrome MCP entry. If not, troubleshoot before advancing.

Then `/wrap-session`.

### Step 5 — Content MVP1 (`/content-draft`)

Prompt Yuri for a topic. Invoke `/content-draft "<topic>"`. Review the 5 drafts. Pick 1, edit, post manually. Then `/wrap-session`.

### Step 6 — Content MVP2 (+ /content-research)

Verify Chrome MCP is installed (Step 4 done). Invoke `/content-research "<industry-or-topic>"` → 3 topic suggestions. Pick one and pipe to `/content-draft "<chosen topic>"`. Output stored to `Output/research-{date}.md`. Then `/wrap-session`.

### Step 7 — Content MVP3 (per-client tone override)

Pick a client slug. Confirm `6_ClientBrains/{slug}/tone.md` exists (else prompt Yuri to draft it). Invoke `/content-draft "<topic>" --client {slug}`. Compare drafts against base-tone output. Then `/wrap-session`.

### Step 8 — Lead-gen discovery (/assess-leadgen)

Invoke `/assess-leadgen`. Walk Yuri through his Excel lead tracker (paste headers/screenshots/notes). Output: `1_BusinessBrain/lead-process.md` (free prose, ≥500 words). Then `/wrap-session`.

### Step 9 — LinkedIn analysis (/analyze-li)

Verify Chrome MCP. Prompt for a LinkedIn profile URL. Invoke `/analyze-li <url>`. Output: markdown report with `## Cadence`, `## Hooks`, `## Engagement Signals`. Then `/wrap-session`.

### Step 10 — HTML proposal MVP1

Pick a client slug. Confirm `6_ClientBrains/{slug}/brief.md` exists (or prompt Yuri to draft it). Invoke `/draft-proposal --client {slug}` → `Output/proposal-{slug}-{date}.html`. Open in browser. Then `/wrap-session`.

### Step 11 — HTML proposal MVP2

Add pricing block + service catalog placeholders (`{{pricing}}`, `{{services}}`) to `5_ReferenceFiles/sample-proposals/template.html`. Re-run `/draft-proposal --client {slug}`. Then `/wrap-session`.

### Step 12 — HTML proposal MVP3

Add branded styling + multi-page sections to `5_ReferenceFiles/sample-proposals/template.html` (logo, color tokens, footer). Re-run `/draft-proposal --client {slug}` for at least 2 distinct clients to verify the per-client variable substitution. Then `/wrap-session`. Onboarding complete — `current_step: 13` (out-of-range; subsequent `/onboard` runs show "Onboarding complete — pick a sub-skill directly").

---

## Out-of-range step

If `current_step > 12`: print `Onboarding complete — pick a sub-skill directly. Run /generate-skills-guide if you want the menu.` and exit.

## Skip safety

If Yuri manually edited `current_step` to skip ahead, downstream skills with prerequisites (e.g., `/content-draft` needs `tone-rules.md`; `/content-research` needs Chrome MCP) check inputs and fail with a clear pointer to the missing earlier step.
