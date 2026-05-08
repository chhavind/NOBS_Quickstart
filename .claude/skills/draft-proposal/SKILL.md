---
name: draft-proposal
description: "Generate a client-facing HTML proposal by filling `5_ReferenceFiles/sample-proposals/template.html` with values from `6_ClientBrains/{slug}/brief.md`. Uses `{{var}}` regex replace (CSS-safe, missing-var passthrough). Output written to `Output/proposal-{slug}-{date}.html`. Run at Steps 10-12 of /onboard."
when_to_use: "At Step 10 (MVP1), Step 11 (MVP2 — pricing block), or Step 12 (MVP3 — branded styling) of /onboard. Or anytime Yuri needs to send a proposal to a named client."
example: |
  /draft-proposal --client clientA
---

# /draft-proposal — Client-Facing HTML Proposal

## Pre-Execution

1. Parse `--client {slug}` arg. If absent, prompt: "Which client slug?" Validate that `6_ClientBrains/{slug}/brief.md` exists; if not, fail with: `No brief at 6_ClientBrains/{slug}/brief.md — fill it first using the structure in 6_ClientBrains/_template/README.md`.

2. Read inputs:
   - `5_ReferenceFiles/sample-proposals/template.html` (the HTML template)
   - `6_ClientBrains/{slug}/brief.md` (per-client values)

## Action

Parse `brief.md` into a `variables` dict. Suggested mapping (the brief structure in `6_ClientBrains/_template/README.md` mirrors these keys):

- `client_name` ← from the H1 in brief.md
- `services` ← from the `## Engagement scope` section, rendered as HTML `<ul><li>...</li></ul>` or paragraph as appropriate
- `pricing` ← from the `## Pricing` section
- `contact` ← from the `## Contact` section, primary contact email or full block

Run the template fill:

```python
from lib.proposal_template import fill_from_files
from pathlib import Path
output = Path(f"Output/proposal-{slug}-{today}.html")
fill_from_files(
    Path("5_ReferenceFiles/sample-proposals/template.html"),
    output,
    variables,
)
```

`fill_template` is CSS-safe: `body { color: red }` and `@media { .x {} }` patterns are byte-identical in output. Single-curly anywhere is preserved. Only `{{name}}` (double-curly + word-only inner) is substituted.

If a placeholder appears in the template but not in `variables`, it stays literal (`{{undefined_var}}`) so Yuri sees it in the rendered HTML and can fix the brief or template.

## Output

Print: `Wrote Output/proposal-{slug}-{date}.html ({N} placeholders filled, {M} unfilled — review before sending).`

Open in browser to review.

## MVP progression (Steps 10-12)

- **Step 10 (MVP1)**: ship the base template with the 4 placeholders. Goal: end-to-end works.
- **Step 11 (MVP2)**: extend `template.html` with a structured pricing block (line items, totals) and an expanded service catalog. New placeholders if needed (`{{pricing_table}}`, `{{addons}}`).
- **Step 12 (MVP3)**: add branded styling (logo, brand colors, footer block, watermark for draft state) and multi-page sections (cover page, exec summary, scope, pricing, terms, signature). Test against ≥2 clients to verify the per-client variable substitution holds at scale.
