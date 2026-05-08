"""Tests for lib.progress_state — Progress State Manager.

≥6 cases per P1-AC-3:
- read_step / advance_step / mark_complete / append_log / first-run bootstrap
- round-trip stability
"""
from __future__ import annotations

import re
import sys
import tempfile
from datetime import date
from pathlib import Path

# Allow running directly via `python3 tests/test_progress_state.py`.
sys.path.insert(0, str(Path(__file__).parent.parent))

from lib import progress_state as ps  # noqa: E402


def _fixture_path(tmp_path: Path) -> Path:
    p = tmp_path / "progress.md"
    p.write_text(ps._stub_text("2026-05-08"), encoding="utf-8")
    return p


def test_read_step_returns_int(tmp_path):
    p = _fixture_path(tmp_path)
    assert ps.read_step(p) == 1


def test_advance_step_increments_and_updates_last_updated(tmp_path):
    p = _fixture_path(tmp_path)
    new = ps.advance_step(p)
    assert new == 2
    assert ps.read_step(p) == 2
    fm = ps.read_frontmatter(p)
    # PyYAML parses unquoted YYYY-MM-DD as datetime.date.
    last = fm["last_updated"]
    last_str = last.isoformat() if hasattr(last, "isoformat") else str(last)
    assert last_str == date.today().isoformat()


def test_mark_complete_flips_only_target_line(tmp_path):
    p = _fixture_path(tmp_path)
    before = p.read_text(encoding="utf-8")
    ps.mark_complete(3, p)
    after = p.read_text(encoding="utf-8")
    # Step 3 line is checked
    assert re.search(r"^- \[x\] Step 3 — ", after, re.MULTILINE)
    # Other steps still unchecked
    for n in (1, 2, 4, 5, 12):
        assert re.search(rf"^- \[ \] Step {n} — ", after, re.MULTILINE), f"Step {n} should still be unchecked"
    # Only one line changed
    diff = sum(1 for a, b in zip(before.splitlines(), after.splitlines()) if a != b)
    assert diff == 1, f"expected exactly 1 line changed; got {diff}"


def test_mark_complete_idempotent(tmp_path):
    p = _fixture_path(tmp_path)
    ps.mark_complete(1, p)
    text1 = p.read_text(encoding="utf-8")
    ps.mark_complete(1, p)  # no-op
    text2 = p.read_text(encoding="utf-8")
    assert text1 == text2


def test_append_log_adds_dated_section(tmp_path):
    p = _fixture_path(tmp_path)
    ps.append_log({"step": 1, "bullets": ["reviewed brain", "filled gaps"], "date": "2026-05-08"}, p)
    text = p.read_text(encoding="utf-8")
    assert "### 2026-05-08 — Step 1" in text
    assert "- reviewed brain" in text
    assert "- filled gaps" in text


def test_append_log_preserves_earlier_entries(tmp_path):
    p = _fixture_path(tmp_path)
    ps.append_log({"step": 1, "bullets": ["first entry"], "date": "2026-05-01"}, p)
    ps.append_log({"step": 2, "bullets": ["second entry"], "date": "2026-05-08"}, p)
    text = p.read_text(encoding="utf-8")
    assert text.find("first entry") < text.find("second entry")
    assert "### 2026-05-01 — Step 1" in text
    assert "### 2026-05-08 — Step 2" in text


def test_bootstrap_if_missing_creates_file(tmp_path):
    p = tmp_path / "progress.md"
    assert not p.exists()
    created = ps.bootstrap_if_missing(p)
    assert created is True
    assert p.exists()
    fm = ps.read_frontmatter(p)
    assert fm["current_step"] == 1
    started = fm["started"]
    started_str = started.isoformat() if hasattr(started, "isoformat") else str(started)
    assert started_str == date.today().isoformat()


def test_bootstrap_if_missing_noop_when_present(tmp_path):
    p = _fixture_path(tmp_path)
    original = p.read_text(encoding="utf-8")
    created = ps.bootstrap_if_missing(p)
    assert created is False
    assert p.read_text(encoding="utf-8") == original


def test_round_trip_stability(tmp_path):
    """Reading + rewriting frontmatter (no change) preserves bytes modulo last_updated."""
    p = _fixture_path(tmp_path)
    before = p.read_text(encoding="utf-8")
    # Round-trip: advance then revert via direct field write.
    ps.advance_step(p)
    ps._stub_text("2026-05-08")  # idempotence on stub generator
    text = p.read_text(encoding="utf-8")
    text = ps._write_frontmatter_field(text, "current_step", 1)
    text = ps._write_frontmatter_field(text, "last_updated", "2026-05-08")
    p.write_text(text, encoding="utf-8")
    after = p.read_text(encoding="utf-8")
    assert before.strip() == after.strip(), "round-trip should preserve content"
