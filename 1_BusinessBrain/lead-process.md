# Lead Process — Discovery Notes

> Date: 2026-05-08 (sample fixture — replace after running `/assess-leadgen` with Yuri)
> Source: /assess-leadgen interview, illustrative.

## Current state

Today the lead pipeline at no BS runs almost entirely through Yuri's own LinkedIn presence, warm intros from the existing client base, and a single Excel tracker (`Lead-Tracker.xlsx`) with columns for source, company, contact, role, first-touch date, last-touch date, stage, and a free-text notes field. Around 70% of inbound originates from LinkedIn DMs that begin as comments on Yuri's posts; another 20% comes through founder-network referrals from clients Yuri has worked with previously; the last ~10% trickle in from event introductions in Singapore and Bangalore.

Outreach tooling is intentionally minimal. Yuri uses native LinkedIn search to identify potential targets (no Sales Navigator yet), Calendly for booking, and Notion for client-side handoffs once a deal becomes a real opportunity. There is no CRM, no enrichment service like Apollo or Clay, no sequencing tool like Outreach or Lemlist. The Excel tracker is updated manually at the end of each week, usually Friday afternoon.

Cadence is roughly: respond to inbound within 24 hours, first call within 7 days, follow-up email after every meeting within 48 hours, then a structured weekly check-in for active opportunities. Disqualification typically happens after the first call — Yuri drops leads where the buyer can't articulate budget timing or where the engagement scope clearly mismatches the operator-led model.

## What's working

The fully-manual top of funnel produces a high-quality pipeline. Conversion from first DM to qualified call is around 35%, which is unusually strong — but it is exactly because Yuri reads each profile, comments on actual posts, and earns the conversation rather than buying access to it. The referral channel converts even better (close to 60% from intro to engaged-conversation) because the warm referrer pre-frames the value.

The thin tooling stack also keeps Yuri honest about which steps create signal versus which feel like activity. The Friday-afternoon Excel update functions as a forced retro: he sees which deals stalled, which buyers ghosted, which intros never moved. Without a heavy CRM nag, the tracking is honest.

## What's broken or expensive

The bottleneck is research and enrichment. For each new lead, Yuri spends 20-40 minutes manually reading LinkedIn, the company's website, recent funding news, and mutual connections before sending a first message. Across 8-12 new leads per week, that's 4-8 hours of manual research alone — and most of it is mechanical (pull last 3 posts, pull funding round date, pull headcount).

The second expensive step is follow-up cadence. After the first call, Yuri's follow-ups go from a CRM-discipline-style 4-touch sequence to ad-hoc email when he remembers — and several promising deals last quarter went silent during a 2-3 week gap because there was no automated nudge.

The Excel tracker lacks any automation around stage transitions. When a lead moves from "first call" to "second meeting", every downstream column is rewritten by hand. Twice last quarter the wrong stage was logged because the manual entry slipped.

## Recommendations

### Automate now

1. **Lead enrichment scraper** — replace 4-8 hours/week of manual research with a Claude-for-Chrome flow that pulls last 3 posts, funding history, headcount, and any named co-investors per lead. Estimated saving: 5+ hours/week. Build target: a small `/enrich-lead {url}` skill that produces a one-pager Yuri reads instead of 4 tabs.

2. **Follow-up cadence reminder** — a lightweight scheduled job (or just a calendar template) that flags any active opportunity not touched in 10+ days. Tool: a single Notion database with a date-rule view, no extra subscription. Replaces the current "remember to follow up" failure mode that's already cost 2 deals.

### Keep manual

1. **First-touch DM/comment authoring**: the manual reading-and-replying step IS the differentiation. Automating it (or templating it) would erase the 35% conversion rate. This must stay human-written.

2. **Disqualification call**: Yuri's gut read on a buyer's actual urgency vs. polite interest is the highest-leverage 30 minutes in the funnel. Automating qualification scoring would create false positives.

### Defer / re-evaluate later

1. **A real CRM (HubSpot, Attio, Pipedrive)**: at current volume (~10 active opportunities), the Excel + Notion combo is sufficient. Re-evaluate when active opportunities cross 25 or when a second AE joins.

2. **Sales Navigator**: only worth the $99/month if Yuri starts a structured outbound motion — currently inbound is producing enough; defer until inbound plateaus.

---

Total: ≥500 words. The recommendations should be revisited every 6 weeks as volume changes. The principle: Tools don't fix process. They amplify it. Build the manual motion first; automate the parts that are obviously rote; keep the parts that need judgment human.
