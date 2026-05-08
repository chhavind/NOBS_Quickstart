---
name: content-draft
description: Generate 5 LinkedIn post drafts in Yuri's voice on a given topic. Reads `4_VoiceNotes/tone-rules.md` + `phrase-bank.md` + `1_BusinessBrain/company-overview.md`. Each draft 50-300 words, distinct angle, ≥2 phrase-bank phrases reused verbatim across the 5. Optional `--client {slug}` for per-client tone override (Phase 4).
when_to_use: At Step 5 of /onboard, or anytime Yuri wants 5 ranged drafts on a topic before posting.
example: |
  /content-draft "founder lessons APAC GTM"
  /content-draft "GenAI HRTech buying signals" --client clientA
---

# /content-draft — LinkedIn Drafts

## Required Read

Always read these files first:
1. `4_VoiceNotes/tone-rules.md` — the voice rules (or per-client tone if `--client` flag, see Phase 4).
2. `4_VoiceNotes/phrase-bank.md` — verbatim phrases to weave in.
3. `1_BusinessBrain/company-overview.md` — services, ICP, recurring phrases, positioning.

If any of these files are missing, fail with a clear pointer to the missing step (Step 2 for tone files; Step 1 for company overview).

## Pre-Execution

Parse positional argument as the topic. If no topic provided, prompt: "What topic should I draft on? (1-2 sentences)".

**Per-client override** (Phase 4): if `--client {slug}` flag is present, resolve tone path via `lib.tone_path.resolve_tone_path(slug)`. Otherwise use `4_VoiceNotes/tone-rules.md`.

**Chrome MCP**: NOT required. Do not check for it.

## Action

Produce **exactly 5 LinkedIn-post drafts** on the topic. Format the output as:

```markdown
# Drafts: {topic}

## Draft 1 — {one-line angle label}

{post body}

---

## Draft 2 — {one-line angle label}

{post body}

---

(... 5 total)
```

Each draft must:
- Be 50-300 words (LinkedIn post length).
- Take a **distinct angle** from the others (e.g., contrarian / story / data / framework / question — no two drafts should be ≥80% token-overlap).
- Apply the rules from `tone-rules.md` (opener style, sentence length, voice).
- Reference Yuri's services / ICP / positioning where natural.
- Across the 5 drafts, **≥2 distinct phrases from `phrase-bank.md` must appear verbatim** (case-insensitive).

Do **not** auto-publish. Output is for Yuri's review and copy-paste.

## Validation

Self-check before final output:
- Exactly 5 drafts (regex `^## Draft [1-5]` matches 5 times).
- Each body 50-300 words.
- ≥2 distinct phrase-bank entries appear verbatim across the 5.
- No two drafts >80% token overlap (rough check: tokenize on whitespace, compute Jaccard).

If any check fails, regenerate the failing draft(s).

## Output

Print all 5 drafts inline. Save a copy to `Output/drafts-{date}-{topic-slug}.md` for later reference.
