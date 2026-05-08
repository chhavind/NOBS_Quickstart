---
name: analyze-li
description: Use Claude-for-Chrome MCP to navigate a LinkedIn profile and produce a markdown report on cadence, hooks, and engagement signals. Three H2 sections — `## Cadence`, `## Hooks`, `## Engagement Signals`. Requires Chrome MCP (Step 4 of /onboard). Run at Step 9.
when_to_use: At Step 9 of /onboard, or anytime Yuri wants a quick read on a prospect's or candidate's LinkedIn voice without 30 min of doom-scrolling.
example: |
  /analyze-li https://linkedin.com/in/yuri
---

# /analyze-li — LinkedIn Profile Analysis (Chrome-MCP-backed)

## Defensive Check

Before doing anything else:

```python
from lib.mcp_check import require_chrome_or_exit
require_chrome_or_exit()
```

If Chrome MCP is not detected, print **exactly**:

```
Step 4 (Chrome MCP setup) not complete. Run `/onboard` to resume Step 4 first.
```

No other output. No partial work.

## Pre-Execution

Parse positional argument as a LinkedIn profile URL. If absent, prompt:
"Which LinkedIn profile URL should I analyze?"

Validate URL shape: must contain `linkedin.com/in/` (case-insensitive).

## Action

Use Chrome MCP to navigate to the profile and scroll through the most-recent 12-15 posts. Extract:

1. **Cadence** — how often this person posts. Count posts in the last 30 days, last 90 days. Compute posts/week and posts/month.
2. **Hooks** — the opening 1-2 sentences of each post (what they use to grab attention). Capture verbatim.
3. **Engagement signals** — likes, comments, reposts on each captured post. Identify outliers — which posts got 5x median engagement, and what was different about them.

## Output

Write `Output/li-analysis-{profile-slug}-{date}.md`:

```markdown
# LinkedIn Analysis: {profile name or URL}

Date: {YYYY-MM-DD}
URL: {full URL}
Posts sampled: {N posts spanning {date range}}

## Cadence

{2-4 sentences. Include numeric posts/week or posts/month. State trend (rising / steady / declining) over the sampled window.}

## Hooks

{≥3 verbatim post openers, each in quotes. Then 2-4 sentences identifying patterns — do they open with questions, contrarian claims, story moments, numbered lists?}

Examples:
- "{verbatim opener 1}"
- "{verbatim opener 2}"
- "{verbatim opener 3}"

## Engagement Signals

{2-4 sentences. Cite ≥1 numeric metric — average likes, top-post likes, comment ratio. Identify which themes/formats over-perform on this profile.}
```

## Validation

Before exit:
- File at expected path.
- Contains all 3 H2 headers exactly: `## Cadence`, `## Hooks`, `## Engagement Signals`.
- Cadence section contains a number followed by `/week` or `/month`.
- Hooks section quotes ≥3 verbatim post openers (regex: 3+ quoted lines).
- Engagement Signals contains ≥1 number (likes, comments, ratio).

If validation fails, retry the extraction. Don't write a malformed report.
