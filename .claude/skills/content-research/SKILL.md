---
name: content-research
description: Use Claude-for-Chrome MCP to scan LinkedIn + named industry sources and surface 3 distinct content topic suggestions for a given industry/topic. Each suggestion has a `Rationale:` of ≥20 words; ≥1 cites a source URL or LinkedIn post. Requires Chrome MCP (Step 4 of /onboard).
when_to_use: At Step 6 of /onboard, or anytime Yuri wants fresh topic ideas grounded in current industry signal before drafting.
example: |
  /content-research "GenAI HRTech"
---

# /content-research — Industry Topic Discovery (Chrome-MCP-backed)

## Defensive Check

Before doing anything else, verify Chrome MCP is configured:

```python
from lib.mcp_check import require_chrome_or_exit
require_chrome_or_exit()
```

If Chrome MCP is not detected, print **exactly** this string and exit:

```
Step 4 (Chrome MCP setup) not complete. Run `/onboard` to resume Step 4 first.
```

No other output. No partial work.

## Pre-Execution

Parse positional argument as the input topic/industry. If absent, prompt:
"What industry or topic should I research? (e.g., 'GenAI HRTech', 'APAC fintech founders')"

Read these for context:
- `1_BusinessBrain/company-overview.md` — Yuri's services + positioning
- `1_BusinessBrain/icp.md` (if exists) — ICP for relevance scoring

## Action

Use Chrome MCP to:

1. **Scan LinkedIn** — search the input term, sort by recent (last 14 days), pull top 8-12 posts with engagement signal (>50 likes or >10 comments). Capture: post text, author, post URL, engagement counts.
2. **Scan named industry sources** — for the input term, identify 2-3 industry-specific outlets (e.g., for "GenAI HRTech": HR Brew, SHRM, a16z, Sequoia content). Pull recent (last 30 days) headlines.
3. **Identify patterns** — what 2-3 themes recur across the captures? What's underdiscussed? What's the contrarian angle Yuri could take?

Then synthesize **exactly 3 distinct topic suggestions** for Yuri to draft on. Format:

```markdown
# Content Research: {input topic verbatim}

Date: {YYYY-MM-DD}
Sources scanned: LinkedIn (last 14d) + {N named industry outlets}.

## Suggestion 1: {one-line topic angle}

Rationale: {≥20 words explaining why this topic, what signal supports it, who it speaks to in Yuri's ICP. Cite at least one of: a specific LinkedIn post URL, a named author, or an industry headline. At least one of the 3 suggestions MUST include a URL or named LinkedIn post.}

## Suggestion 2: {one-line topic angle}

Rationale: {≥20 words ...}

## Suggestion 3: {one-line topic angle}

Rationale: {≥20 words ...}
```

Constraints:
- Exactly 3 numbered/labeled suggestions.
- Each Rationale ≥20 words.
- Pairwise token-overlap between suggestions <60% (distinct angles).
- The input term must appear verbatim in the output (e.g., "GenAI HRTech" appears at least once).
- ≥1 suggestion's Rationale cites a URL or named LinkedIn post.

## Output

Write to `Output/research-{date}-{topic-slug}.md`. Print the path to confirm.

If running from /onboard Step 6, the next /onboard run will prompt Yuri to pick one suggestion and pipe it into `/content-draft`.
