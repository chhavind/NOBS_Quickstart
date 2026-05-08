"""Tests for lib.skills_guide_extractor — ≥7 cases per P6-AC-1."""
from __future__ import annotations

import sys
import warnings
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from lib.skills_guide_extractor import (  # noqa: E402
    extract_skill,
    collect_skills,
    render_table,
)


def _write(tmp_path, name: str, content: str) -> Path:
    p = tmp_path / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return p


def test_frontmatter_keys_preferred(tmp_path):
    p = _write(tmp_path, "skill1/SKILL.md", """---
name: skill1
description: Does X
when_to_use: When you need to X
example: |
  /skill1
---

## When to use

This body section should be IGNORED in favor of the frontmatter key.

```bash
/skill1 also-here
```
""")
    row = extract_skill(p)
    assert row.name == "skill1"
    assert row.description == "Does X"
    assert row.when_to_use == "When you need to X"
    assert row.example == "/skill1"


def test_body_parse_fallback_when_to_use(tmp_path):
    p = _write(tmp_path, "skill2/SKILL.md", """---
name: skill2
description: Does Y
---

## When to use

Use Y when the input includes Z and you want to do something specific to it.

## Action

(rest of body)
""")
    row = extract_skill(p)
    assert "Use Y when" in row.when_to_use
    assert "specific to it" in row.when_to_use
    assert row.example == "—"


def test_fenced_block_fallback_for_example(tmp_path):
    p = _write(tmp_path, "skill3/SKILL.md", """---
name: skill3
description: Does Z
---

```bash
/skill3 --client clientA
```

(other body)
""")
    row = extract_skill(p)
    # when_to_use falls back to description
    assert row.when_to_use == "Does Z"
    # example falls back to fenced block
    assert "/skill3 --client clientA" in row.example


def test_argument_hint_fallback(tmp_path):
    p = _write(tmp_path, "skill4/SKILL.md", """---
name: skill4
description: Does W
argument-hint: <topic-string>
---

(no fenced blocks, no when-to-use heading)
""")
    row = extract_skill(p)
    assert row.example == "<topic-string>"


def test_dash_when_no_example(tmp_path):
    p = _write(tmp_path, "skill5/SKILL.md", """---
name: skill5
description: Does V
---

No fenced blocks. No argument-hint.
""")
    row = extract_skill(p)
    assert row.example == "—"


def test_glob_picks_up_skills_and_commands(tmp_path):
    skills = tmp_path / "skills"
    cmds = tmp_path / "commands"
    _write(tmp_path, "skills/alpha/SKILL.md", """---
name: alpha
description: A
---
""")
    _write(tmp_path, "commands/zulu.md", """---
description: Z
---
""")
    rows = collect_skills(skills, cmds)
    names = [r.name for r in rows]
    assert "alpha" in names
    assert "zulu" in names


def test_alphabetical_sort(tmp_path):
    skills = tmp_path / "skills"
    cmds = tmp_path / "commands"
    cmds.mkdir(parents=True)
    for n in ("zulu", "alpha", "mike"):
        _write(tmp_path, f"skills/{n}/SKILL.md", f"""---
name: {n}
description: D
---
""")
    rows = collect_skills(skills, cmds)
    names = [r.name for r in rows]
    assert names == sorted(names) == ["alpha", "mike", "zulu"]


def test_unparseable_frontmatter_skipped_gracefully(tmp_path):
    skills = tmp_path / "skills"
    cmds = tmp_path / "commands"
    cmds.mkdir(parents=True)
    # Bad: invalid YAML (unclosed)
    _write(tmp_path, "skills/broken/SKILL.md", """---
name: broken
description: "unterminated
---

body
""")
    _write(tmp_path, "skills/good/SKILL.md", """---
name: good
description: ok
---
""")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        rows = collect_skills(skills, cmds)
    names = [r.name for r in rows]
    assert "good" in names
    assert "broken" not in names


def test_render_table_has_header(tmp_path):
    from lib.skills_guide_extractor import SkillRow
    rows = [SkillRow("alpha", "A", "use A", "/alpha"), SkillRow("zulu", "Z", "use Z", "/zulu")]
    out = render_table(rows)
    assert "| name | description | when_to_use | example |" in out
    assert "|------|" in out
    assert "alpha" in out
    assert "zulu" in out


def test_dedupe_by_name(tmp_path):
    from lib.skills_guide_extractor import SkillRow
    # Direct test on collect_skills with duplicate names — write 2 SKILL.md files with same name
    _write(tmp_path, "skills/alpha/SKILL.md", """---
name: shared
description: A
---
""")
    _write(tmp_path, "skills/beta/SKILL.md", """---
name: shared
description: B
---
""")
    skills = tmp_path / "skills"
    cmds = tmp_path / "commands"
    cmds.mkdir(parents=True)
    rows = collect_skills(skills, cmds)
    names = [r.name for r in rows]
    assert names.count("shared") == 1
