"""Input gate for /tone-capture.

Counts post blocks in `4_VoiceNotes/raw-posts.md` (separated by `^---$` lines)
and returns a gate decision: BLOCK / WARN / SILENT / CAP.

Block message is verbatim (used for AC P2-AC-1 grep-check):
    "I need at least 5 posts to extract reliable tone rules"
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Literal


BLOCK_MESSAGE = "I need at least 5 posts to extract reliable tone rules"
CAP_LIMIT = 15


@dataclass
class GateDecision:
    status: Literal["BLOCK", "WARN", "SILENT", "CAP"]
    posts: list[str]
    message: str = ""


def parse_posts(text: str) -> list[str]:
    """Split a raw-posts.md file by `^---$` separators. Drops empty + the H1
    intro paragraph. A post is any non-empty block of text between `---`s."""
    # Strip first H1 + intro line(s) up to first `---`.
    parts = re.split(r"(?m)^---\s*$", text)
    posts = []
    for p in parts:
        stripped = p.strip()
        if not stripped:
            continue
        # Skip the intro section (starts with `# ` heading).
        if stripped.startswith("# "):
            continue
        # Skip empty placeholders.
        if "(empty" in stripped.lower() and len(stripped) < 80:
            continue
        posts.append(stripped)
    return posts


def gate(raw_posts_path: Path = Path("4_VoiceNotes/raw-posts.md")) -> GateDecision:
    text = Path(raw_posts_path).read_text(encoding="utf-8")
    posts = parse_posts(text)
    n = len(posts)
    if n < 5:
        return GateDecision(status="BLOCK", posts=[], message=BLOCK_MESSAGE)
    if n <= 7:
        return GateDecision(
            status="WARN",
            posts=posts,
            message=f"Only {n} posts — extracting tone but rules may be thin. Recommend 8-15 for reliable signal.",
        )
    if n <= CAP_LIMIT:
        return GateDecision(status="SILENT", posts=posts)
    # n > CAP_LIMIT: cap to most-recent CAP_LIMIT.
    capped = posts[-CAP_LIMIT:]
    return GateDecision(
        status="CAP",
        posts=capped,
        message=f"capped at most-recent {CAP_LIMIT}",
    )
