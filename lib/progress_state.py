"""Progress State Manager — pure file I/O against `.agents/onboarding/progress.md`.

State spine: YAML frontmatter (project, started, last_updated, current_step) +
Onboarding Checklist (12 items) + Session Log (append-only).

Mutation strategy: targeted regex per section. No AST library.
"""
from __future__ import annotations

import re
from datetime import date
from pathlib import Path
from typing import Optional

import yaml


DEFAULT_PROGRESS_PATH = Path(".agents/onboarding/progress.md")

STEP_TITLES = [
    "Brain bootstrap",
    "Tone of voice",
    "ICP & client roster",
    "Claude-for-Chrome MCP install + auth",
    "Content MVP1 (/content-draft)",
    "Content MVP2 (+ /content-research)",
    "Content MVP3 (per-client tone override)",
    "Lead-gen discovery (/assess-leadgen)",
    "LinkedIn analysis (/analyze-li)",
    "HTML proposal MVP1",
    "HTML proposal MVP2",
    "HTML proposal MVP3",
]

FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)
CHECKLIST_LINE_RE = re.compile(r"^- \[([ x])\] Step (\d+) — (.+)$", re.MULTILINE)


def _stub_text(today: str) -> str:
    lines = [
        "---",
        "project: NOBS_Quickstart",
        f"started: {today}",
        f"last_updated: {today}",
        "current_step: 1",
        "---",
        "",
        "## Onboarding Checklist",
    ]
    for i, title in enumerate(STEP_TITLES, start=1):
        lines.append(f"- [ ] Step {i} — {title}")
    lines.append("")
    lines.append("## Session Log")
    lines.append("")
    return "\n".join(lines)


def _today() -> str:
    return date.today().isoformat()


def bootstrap_if_missing(progress_path: Path = DEFAULT_PROGRESS_PATH) -> bool:
    """Create progress.md from stub if absent. Returns True if bootstrapped."""
    p = Path(progress_path)
    if p.exists():
        return False
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(_stub_text(_today()), encoding="utf-8")
    return True


def _read(p: Path) -> str:
    return Path(p).read_text(encoding="utf-8")


def _split_frontmatter(text: str) -> tuple[dict, str, str]:
    """Return (parsed_dict, raw_frontmatter_block, body_after)."""
    m = FRONTMATTER_RE.match(text)
    if not m:
        raise ValueError("progress.md missing YAML frontmatter")
    raw = m.group(1)
    body = text[m.end():]
    parsed = yaml.safe_load(raw) or {}
    return parsed, raw, body


def read_step(progress_path: Path = DEFAULT_PROGRESS_PATH) -> int:
    text = _read(progress_path)
    fm, _, _ = _split_frontmatter(text)
    return int(fm["current_step"])


def _write_frontmatter_field(text: str, key: str, value) -> str:
    """Targeted regex update of a single frontmatter scalar field."""
    fm, raw, body = _split_frontmatter(text)
    pattern = re.compile(rf"^{re.escape(key)}\s*:\s*.*$", re.MULTILINE)
    replacement = f"{key}: {value}"
    if pattern.search(raw):
        new_raw = pattern.sub(replacement, raw)
    else:
        new_raw = raw.rstrip() + f"\n{replacement}"
    return f"---\n{new_raw}\n---\n{body}"


def advance_step(progress_path: Path = DEFAULT_PROGRESS_PATH) -> int:
    """Increment current_step by 1, update last_updated. Returns new step."""
    text = _read(progress_path)
    fm, _, _ = _split_frontmatter(text)
    new_step = int(fm["current_step"]) + 1
    text = _write_frontmatter_field(text, "current_step", new_step)
    text = _write_frontmatter_field(text, "last_updated", _today())
    Path(progress_path).write_text(text, encoding="utf-8")
    return new_step


def mark_complete(step_n: int, progress_path: Path = DEFAULT_PROGRESS_PATH) -> None:
    """Flip `- [ ] Step N — ...` to `- [x] Step N — ...`. No-op if already checked."""
    text = _read(progress_path)
    pattern = re.compile(rf"^- \[ \] Step {step_n} — (.+)$", re.MULTILINE)
    if not pattern.search(text):
        # Already complete or step not in checklist — no-op for idempotence.
        return
    text = pattern.sub(rf"- [x] Step {step_n} — \1", text, count=1)
    Path(progress_path).write_text(text, encoding="utf-8")


def append_log(entry: dict, progress_path: Path = DEFAULT_PROGRESS_PATH) -> None:
    """Append a dated section to Session Log.

    `entry` keys: `step` (int), `bullets` (list[str]), optional `date` (str).
    """
    p = Path(progress_path)
    text = _read(p)
    if "## Session Log" not in text:
        raise ValueError("progress.md missing '## Session Log' section")

    d = entry.get("date") or _today()
    step = entry["step"]
    bullets = entry.get("bullets") or []

    block_lines = [f"### {d} — Step {step}"]
    for b in bullets:
        block_lines.append(f"- {b}")
    block = "\n".join(block_lines) + "\n"

    # Append at end of file (Session Log is append-only at the bottom).
    if not text.endswith("\n"):
        text += "\n"
    if not text.endswith("\n\n"):
        text += "\n"
    text += block
    p.write_text(text, encoding="utf-8")


def read_frontmatter(progress_path: Path = DEFAULT_PROGRESS_PATH) -> dict:
    """Convenience: full parsed frontmatter dict."""
    fm, _, _ = _split_frontmatter(_read(progress_path))
    return fm
