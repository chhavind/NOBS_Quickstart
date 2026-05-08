"""Tests for lib.tone_path.resolve_tone_path — exactly 4 cases per P4-AC-1."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from lib.tone_path import resolve_tone_path  # noqa: E402


def test_slug_none_returns_base(tmp_path):
    base = tmp_path / "base-tone.md"
    base.write_text("base", encoding="utf-8")
    client_dir = tmp_path / "clients"
    p = resolve_tone_path(None, base_path=base, client_dir=client_dir)
    assert p == base


def test_slug_missing_client_returns_base(tmp_path):
    base = tmp_path / "base-tone.md"
    base.write_text("base", encoding="utf-8")
    client_dir = tmp_path / "clients"
    p = resolve_tone_path("ghost", base_path=base, client_dir=client_dir)
    assert p == base


def test_slug_present_client_returns_client_path(tmp_path):
    base = tmp_path / "base-tone.md"
    base.write_text("base", encoding="utf-8")
    client_dir = tmp_path / "clients"
    client_tone = client_dir / "clientA" / "tone.md"
    client_tone.parent.mkdir(parents=True)
    client_tone.write_text("client tone here", encoding="utf-8")
    p = resolve_tone_path("clientA", base_path=base, client_dir=client_dir)
    assert p == client_tone


def test_slug_empty_string_returns_base(tmp_path):
    base = tmp_path / "base-tone.md"
    base.write_text("base", encoding="utf-8")
    client_dir = tmp_path / "clients"
    p = resolve_tone_path("", base_path=base, client_dir=client_dir)
    assert p == base
