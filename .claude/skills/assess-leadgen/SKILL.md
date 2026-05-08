---
name: assess-leadgen
description: Interview Yuri about his current Excel-based lead-tracking workflow and produce a discovery document (`1_BusinessBrain/lead-process.md`, ≥500 words) recommending what to automate vs. what to keep manual. Free prose; not a structured schema. Run at Step 8 of /onboard.
when_to_use: Step 8 of /onboard, when Yuri wants an evidence-based build/no-build call on lead-gen automation.
example: |
  /assess-leadgen
---

# /assess-leadgen — Lead-Gen Discovery

## Pre-Execution

Read for context (if they exist):
- `1_BusinessBrain/icp.md` — to ground recommendations in target buyer reality
- `1_BusinessBrain/company-overview.md` — services + positioning

## Action — Interview

Walk Yuri through his current lead-tracking workflow. Ask each in turn (single question per turn — don't dump them all at once):

1. **Sources**: where do current leads come from today (inbound, referrals, LinkedIn outbound, conferences, partner channels)? Estimated split %?
2. **Capture**: where does each new lead get logged — Excel column structure, CRM, Notion, somewhere else?
3. **Enrichment**: what do you do manually to research a lead before reaching out (LinkedIn check, company news, mutual connections, funding announcements)?
4. **Outreach cadence**: first message, follow-up timing, channel (email, LI DM, intro request)?
5. **Disqualification**: what signals make you drop a lead and not pursue?
6. **Hand-off**: when a lead becomes a qualified opportunity, what changes in your workflow — separate doc, different cadence, calendar handoff to a co-founder?
7. **Pain points**: which step takes the longest each week and feels mechanical?
8. **What would change in your week if step X took 1 hour instead of 5?**

Capture answers verbatim where Yuri uses specific tool names (Apollo, Clay, Outreach, Notion, etc.) or named workflow steps.

## Output

Write `1_BusinessBrain/lead-process.md` with this structure (free prose; ≥500 words):

```markdown
# Lead Process — Discovery Notes

> Date: {YYYY-MM-DD}
> Source: /assess-leadgen interview with Yuri.

## Current state
{free prose — how leads flow today, named tools, named columns, named cadences. Quote Yuri verbatim where useful. ≥150 words.}

## What's working
{2-4 paragraphs on parts of the workflow that are producing signal. Specific evidence — close rates, response rates, deal counts where Yuri provided them.}

## What's broken or expensive
{2-4 paragraphs on the manual steps that are eating Yuri's time. Quantify if possible.}

## Recommendations

### Automate now
{1-3 specific automation candidates. Each with: what it replaces, estimated time saved, recommended tool or approach. Cite a specific step Yuri described.}

### Keep manual
{1-3 specific steps that should stay human-judgment. Each with: why automating would degrade quality.}

### Defer / re-evaluate later
{1-2 candidates that are interesting but premature given Yuri's current volume.}
```

## Validation

Before exit:
- ≥500 words total (run `wc -w` if uncertain).
- Tokens "automate" and "manual" each appear ≥2 times (case-insensitive).
- Has a `## Recommendations` (or `## Recs`) section header.
- References ≥1 specific tool name or named workflow step Yuri mentioned in the interview.

## Output

Print: "Wrote `1_BusinessBrain/lead-process.md` ({N} words). Review and edit before acting on the recommendations."
