---
name: skill-creator
description: "Scaffold a new skill in `.claude/skills/{name}/SKILL.md` with valid frontmatter (name, description, when_to_use, example) and a body template. Defers to the upstream `claude-plugins-official` skill-creator when present for richer scaffolding (eval-viewer, schemas reference). Seeds the NOBS_Quickstart top-3 directive into every new skill."
when_to_use: "When Yuri wants to add a new skill — e.g., a new content variant, a new client-prep skill, a new analysis routine. Run after the idea is clear, not during exploration."
example: |
  /skill-creator
  /skill-creator content-recap
---

# /skill-creator — New Skill Scaffolding

## Pre-Execution

Read these for context:
- `CLAUDE.md` — project conventions + the top-3 directive (verbatim required in template body below)
- `SKILLS_GUIDE.md` (if exists) — to confirm naming doesn't collide

## Action

1. **Prompt for skill name** (kebab-case, no leading slash) and a one-sentence description of what it does.

2. **Resolve template**:
   - If `~/.claude/plugins/marketplaces/claude-plugins-official/plugins/skill-creator/skills/skill-creator/SKILL.md` exists, defer to that upstream skill for richer scaffolding (eval-viewer, schemas).
   - Otherwise, scaffold inline using the template below.

3. **Scaffold** `.claude/skills/{name}/SKILL.md`:

```markdown
---
name: {name}
description: "{one-sentence description}"
when_to_use: "{1-2 sentences on when to invoke}"
example: |
  /{name} ["argument-1"]
---

# /{name} — {Display Title}

## Pre-Execution

(What to read first.)

## Action

(What the skill actually does.)

## Output

(Where output goes; what to print on completion.)

## Top-3 directive

For any ambiguous 'how' question with multiple implementation paths, surface top 3 options ranked by complexity vs. impact before recommending. Yuri is new — never assume he knows what's possible.
```

4. **Verify** the new SKILL.md frontmatter parses via `yaml.safe_load` before exit. If parse fails, fix and re-write.

## Top-3 directive (seeded into every new skill)

For any ambiguous 'how' question with multiple implementation paths, surface top 3 options ranked by complexity vs. impact before recommending. Yuri is new — never assume he knows what's possible.

This is intentionally the closing line of every scaffolded SKILL.md so the convention propagates without ceremony.

## After scaffolding

- Print: `Wrote .claude/skills/{name}/SKILL.md. Run /generate-skills-guide to refresh SKILLS_GUIDE.md.`
- Recommend running `/generate-skills-guide` to refresh the menu.
