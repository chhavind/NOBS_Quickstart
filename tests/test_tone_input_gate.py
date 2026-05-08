"""Tests for lib.tone_input_gate — input gate for /tone-capture."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from lib.tone_input_gate import gate, parse_posts, BLOCK_MESSAGE, CAP_LIMIT  # noqa: E402


def _write(tmp_path, n_posts):
    parts = ["# Raw Posts", "(intro)"]
    for i in range(n_posts):
        parts.append("---")
        parts.append(f"This is post {i+1}. " + ("Some body. " * 5))
    p = tmp_path / "raw-posts.md"
    p.write_text("\n\n".join(parts), encoding="utf-8")
    return p


def test_block_under_5(tmp_path):
    p = _write(tmp_path, 3)
    d = gate(p)
    assert d.status == "BLOCK"
    assert d.message == BLOCK_MESSAGE


def test_warn_5_to_7(tmp_path):
    for n in (5, 7):
        p = _write(tmp_path, n)
        d = gate(p)
        assert d.status == "WARN", f"expected WARN at {n}, got {d.status}"
        assert len(d.posts) == n


def test_silent_8_to_15(tmp_path):
    for n in (8, 12, 15):
        p = _write(tmp_path, n)
        d = gate(p)
        assert d.status == "SILENT", f"expected SILENT at {n}, got {d.status}"
        assert len(d.posts) == n


def test_cap_above_15(tmp_path):
    p = _write(tmp_path, 20)
    d = gate(p)
    assert d.status == "CAP"
    assert len(d.posts) == CAP_LIMIT
    assert "capped at most-recent 15" in d.message
    # Capped to most-recent
    assert "post 20" in d.posts[-1]
    assert "post 6" in d.posts[0]  # 20-15+1


def test_parse_posts_skips_intro_and_empty(tmp_path):
    text = """# Raw Posts

intro paragraph here

---

(empty — paste posts here)

---

Real post body that is long enough to count.
"""
    p = tmp_path / "raw.md"
    p.write_text(text)
    posts = parse_posts(text)
    assert len(posts) == 1
    assert "Real post body" in posts[0]
