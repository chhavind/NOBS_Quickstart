# Client Brain Template

Per-client folder pattern. Copy this directory to `6_ClientBrains/{client-slug}/` for each new client. Sibling client folders (anything NOT named `_template`) are gitignored — your real client work doesn't leak into the template repo.

## Files

### `brief.md` (REQUIRED)

Single-page client context. Fill before running `/draft-proposal --client {slug}`. Suggested structure:

```markdown
# {Client Name}

## Who they are
1-2 sentences: industry, stage, geography, team size.

## What they need
3-5 bullets on the actual problem statement they raised.

## Engagement scope
- Services included (mirror /content-draft, /assess-leadgen, etc.)
- Cadence (weekly hours, on-site days, async only, etc.)
- Term (3 months, 6 months, retainer, milestone-based)

## Pricing
- Fee structure
- Payment terms
- Renewal logic

## Contact
- Primary: {name, role, email}
- Secondary: {name, role, email}
```

### `tone.md` (OPTIONAL — overrides base tone)

If this file exists, `/content-draft --client {slug}` uses it instead of `4_VoiceNotes/tone-rules.md`. Pure override (no merge). Use when ghostwriting for this client and their voice differs from Yuri's.

Format mirrors `tone-rules.md`: numbered/bulleted rules describing how this person writes. Plus an optional phrase bank specific to them.

### `notes.md` (SUGGESTED — anything else)

Free-form working notes — meeting recaps, deal-stage status, follow-ups, who-said-what. Keeps the engagement narrative in one place across sessions.

## Directory shape

```
6_ClientBrains/
├── _template/          ← TRACKED (this file)
│   └── README.md
├── clientA/            ← gitignored
│   ├── brief.md
│   ├── tone.md         ← optional
│   └── notes.md
└── clientB/            ← gitignored
    └── brief.md
```

## Gitignore behavior

The pattern `6_ClientBrains/*/` ignores all child directories EXCEPT `_template/` (negated by `!6_ClientBrains/_template/`). Verify after creating a new client folder:

```bash
git status
# clientA should NOT appear; _template/ should remain tracked.
```
