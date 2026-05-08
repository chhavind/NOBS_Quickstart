---
name: wrap-session
description: End-of-session checkpoint. Ticks current step's checkbox in `.agents/onboarding/progress.md`, appends a dated bullet log of what was done, advances `current_step += 1`, updates `last_updated`. Run before stopping work — without it, next session won't know where you left off.
when_to_use: At the end of every session, before closing Claude Code.
example: |
  /wrap-session
---

# /wrap-session — Session Checkpoint

## Pre-Execution

Read `.agents/onboarding/progress.md` — confirm `current_step` is 1-12.

## Action

1. Identify `N = current_step`.
2. Ask Yuri (1-2 sentences): "What did we do this session for Step N? (3-5 bullets)"
3. Call `lib.progress_state` to mutate state:

   ```python
   from lib.progress_state import mark_complete, append_log, advance_step
   mark_complete(N)
   append_log({"step": N, "bullets": [
       "<bullet 1>",
       "<bullet 2>",
       # ...
   ]})
   advance_step()
   ```

4. Confirm to Yuri: "Step N done. Next session will resume at Step {N+1}."

## Edge cases

- **Already at step 13+**: print "Onboarding complete. No advance needed." and exit.
- **No bullets given**: append `- (no notes)` so the log entry isn't malformed.
- **Step skipped via manual edit**: still ticks the listed `current_step` and advances by 1; no validation that prior steps are complete (Yuri's choice — `progress.md` is single source of truth).

## Output

Single confirmation line; no new files.
