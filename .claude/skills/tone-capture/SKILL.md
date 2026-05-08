---
name: tone-capture
description: Ingest 8-15 of Yuri's past LinkedIn posts from `4_VoiceNotes/raw-posts.md` and extract reusable tone rules (`tone-rules.md`) + verbatim phrase bank (`phrase-bank.md`). Input gate refuses <5 posts; warns 5-7; silent 8-15; caps >15 to most-recent 15. Run at Step 2 of /onboard.
when_to_use: After Yuri pastes 8-15 LinkedIn posts into `4_VoiceNotes/raw-posts.md` (separated by `---`).
example: |
  /tone-capture
---

# /tone-capture — Tone Rules + Phrase Bank Extractor

## Pre-Execution

1. Read `4_VoiceNotes/raw-posts.md`.
2. Run input gate:

   ```python
   from lib.tone_input_gate import gate
   d = gate()
   ```

3. **Branch on `d.status`**:
   - `BLOCK`: print `d.message` verbatim and exit. Verbatim string: `I need at least 5 posts to extract reliable tone rules`.
   - `WARN`: print `d.message` then proceed.
   - `SILENT`: proceed quietly.
   - `CAP`: print `d.message` (`capped at most-recent 15`) then proceed with `d.posts`.

## Action

Read the input posts (`d.posts` list of strings). Extract two outputs:

### Output 1: `4_VoiceNotes/tone-rules.md`

A numbered list of ≥5 voice/tone rules describing how Yuri writes. Each rule must be derived from observable patterns across the input posts, not invented.

Format:
```markdown
# Tone Rules

1. **Rule label** — one-sentence description of the pattern + when to apply it.
2. ...
```

Aim for 6-10 rules covering: opener style, sentence length, contrarian framing, use of specifics (numbers / logos / regions), use of imperative voice, sign-off pattern, what to avoid (jargon, corporate-speak).

### Output 2: `4_VoiceNotes/phrase-bank.md`

A flat list of ≥8 verbatim phrases extracted from the input posts. Each phrase is something Yuri actually wrote, ≥3 words, useful for reuse in future drafts. Case-insensitive dedupe.

Format:
```markdown
# Phrase Bank

- "exact phrase from a post"
- "another exact phrase"
- ...
```

**Grounding rule**: every phrase in `phrase-bank.md` MUST be a verbatim substring (case-insensitive) of at least one input post. Validate before writing — drop any LLM-hallucinated phrase that isn't actually in the input.

## Validation

Before exit, verify:
- `tone-rules.md`: ≥5 numbered/bulleted lines under `# Tone Rules` heading.
- `phrase-bank.md`: ≥8 distinct lines (case-insensitive); every phrase grep-able in `raw-posts.md`.

If either fails, retry the extraction. Do not write a malformed output.

## Output

Confirm to Yuri: "Wrote `4_VoiceNotes/tone-rules.md` ({N} rules) and `phrase-bank.md` ({M} phrases). Review and edit — these power every future draft."
