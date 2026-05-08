"""SKILLS_GUIDE Extractor — hybrid frontmatter + body extraction.

Extracts (name, description, when_to_use, example) tuples from .claude/skills/*/SKILL.md
and .claude/commands/*.md.

Resolution order (per PRD D1 lock):
  - name:        frontmatter `name`, else filename stem
  - description: frontmatter `description` (required — files missing this are skipped with a warning)
  - when_to_use: frontmatter `when_to_use` -> body `## When to use` heading paragraph -> `description`
  - example:     frontmatter `example` -> first fenced code block in body -> `argument-hint` -> "—"

Skipped files: those whose frontmatter cannot be parsed by yaml.safe_load.
"""
from __future__ import annotations

import re
import sys
import warnings
from pathlib import Path
from typing import NamedTuple

import yaml


FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)
WHEN_HEADING_RE = re.compile(r"^##\s+When\s+to\s+use\s*$", re.MULTILINE | re.IGNORECASE)
FENCED_BLOCK_RE = re.compile(r"```[a-zA-Z0-9_]*\n(.*?)```", re.DOTALL)


class SkillRow(NamedTuple):
    name: str
    description: str
    when_to_use: str
    example: str


def _parse_frontmatter(text: str) -> tuple[dict | None, str]:
    m = FRONTMATTER_RE.match(text)
    if not m:
        return None, text
    try:
        fm = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        return None, text
    if not isinstance(fm, dict):
        return None, text
    body = text[m.end():]
    return fm, body


def _first_paragraph_after(body: str, pattern: re.Pattern) -> str | None:
    """Find heading match; return the next non-empty paragraph (until next heading or blank-blank)."""
    m = pattern.search(body)
    if not m:
        return None
    start = m.end()
    # Skip blank lines after heading
    rest = body[start:].lstrip("\n")
    # Take until next heading (#) or end-of-paragraph (blank line)
    para_lines = []
    for line in rest.splitlines():
        if line.startswith("#"):
            break
        if not line.strip():
            if para_lines:
                break
            continue
        para_lines.append(line.strip())
    return " ".join(para_lines) if para_lines else None


def _first_fenced_block(body: str) -> str | None:
    m = FENCED_BLOCK_RE.search(body)
    if not m:
        return None
    return m.group(1).strip()


def extract_skill(path: Path) -> SkillRow | None:
    """Extract one row from a SKILL.md or command.md. Returns None if unparseable."""
    text = Path(path).read_text(encoding="utf-8")
    fm, body = _parse_frontmatter(text)
    if fm is None:
        warnings.warn(f"{path}: frontmatter unparseable, skipping")
        return None

    # name: frontmatter `name`, else stem (and for skills like .claude/skills/onboard/SKILL.md, use parent dir name)
    name = fm.get("name")
    if not name:
        if path.name == "SKILL.md":
            name = path.parent.name
        else:
            name = path.stem

    description = fm.get("description")
    if not description:
        warnings.warn(f"{path}: missing description, skipping")
        return None

    # when_to_use
    when = fm.get("when_to_use")
    if not when:
        when = _first_paragraph_after(body, WHEN_HEADING_RE)
    if not when:
        when = description

    # example
    example = fm.get("example")
    if example is not None:
        example = str(example).strip()
    if not example:
        block = _first_fenced_block(body)
        if block:
            example = block
    if not example:
        argh = fm.get("argument-hint")
        if argh:
            example = str(argh).strip()
    if not example:
        example = "—"

    # Normalize: collapse multi-line example to single line for table rendering
    example_clean = re.sub(r"\n+", " ", example).strip()
    when_clean = re.sub(r"\n+", " ", str(when)).strip()
    desc_clean = re.sub(r"\n+", " ", str(description)).strip()

    return SkillRow(
        name=str(name).strip(),
        description=desc_clean,
        when_to_use=when_clean,
        example=example_clean,
    )


def collect_skills(skills_dir: Path, commands_dir: Path) -> list[SkillRow]:
    """Glob both directories, extract, sort alphabetically by name, dedupe."""
    rows: list[SkillRow] = []
    for p in sorted(Path(skills_dir).glob("*/SKILL.md")):
        row = extract_skill(p)
        if row:
            rows.append(row)
    for p in sorted(Path(commands_dir).glob("*.md")):
        row = extract_skill(p)
        if row:
            rows.append(row)
    # Dedupe by name (keep first)
    seen = set()
    unique = []
    for r in rows:
        if r.name in seen:
            continue
        seen.add(r.name)
        unique.append(r)
    unique.sort(key=lambda r: r.name)
    return unique


def render_table(rows: list[SkillRow]) -> str:
    """Render markdown table with header `name | description | when_to_use | example`."""
    def esc(s: str) -> str:
        return s.replace("|", "\\|").replace("\n", " ")

    lines = [
        "| name | description | when_to_use | example |",
        "|------|-------------|-------------|---------|",
    ]
    for r in rows:
        lines.append(f"| {esc(r.name)} | {esc(r.description)} | {esc(r.when_to_use)} | `{esc(r.example)}` |")
    return "\n".join(lines)


def write_guide(
    output_path: Path = Path("SKILLS_GUIDE.md"),
    skills_dir: Path = Path(".claude/skills"),
    commands_dir: Path = Path(".claude/commands"),
) -> Path:
    rows = collect_skills(skills_dir, commands_dir)
    table = render_table(rows)
    header = (
        "# SKILLS_GUIDE\n\n"
        "> Auto-generated by `/generate-skills-guide`. Do not edit by hand — re-run after adding skills.\n\n"
    )
    Path(output_path).write_text(header + table + "\n", encoding="utf-8")
    return Path(output_path)


if __name__ == "__main__":
    out = write_guide()
    print(f"Wrote {out}")
