"""Tone Path Resolver.

Resolves the active `tone.md` for `/content-draft`:
    - if `client_slug` is provided AND `6_ClientBrains/{slug}/tone.md` exists -> client path
    - else -> base path `4_VoiceNotes/tone-rules.md`

Pure override (no merge logic).
"""
from __future__ import annotations

from pathlib import Path
from typing import Optional


BASE_TONE_PATH = Path("4_VoiceNotes/tone-rules.md")
CLIENT_DIR = Path("6_ClientBrains")


def resolve_tone_path(
    client_slug: Optional[str],
    *,
    base_path: Path = BASE_TONE_PATH,
    client_dir: Path = CLIENT_DIR,
) -> Path:
    """Return the active tone.md path."""
    if not client_slug:
        return base_path
    candidate = client_dir / client_slug / "tone.md"
    if candidate.exists():
        return candidate
    return base_path
