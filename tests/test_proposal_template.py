"""Tests for lib.proposal_template — adversarial CSS-safe `{{var}}` replace."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from lib.proposal_template import fill_template  # noqa: E402


def test_simple_replace():
    out = fill_template("Hello {{name}}!", {"name": "Yuri"})
    assert out == "Hello Yuri!"


def test_css_single_curly_preserved():
    """body { color: red; } must be byte-identical after fill."""
    css = "body { color: red; } .x { padding: 0 }"
    out = fill_template(css, {"name": "anything"})
    assert out == css


def test_at_media_with_nested_blocks():
    """@media { .x {} } — the empty-block pattern is single-curly inner; preserved."""
    src = "@media print { .x { color: blue } }"
    out = fill_template(src, {})
    assert out == src


def test_triple_brace_with_non_word_inner():
    """`.cls{{margin:0}}` — inner is `margin:0` which has `:`; regex requires \\w+ so no match."""
    src = ".cls{{margin:0}}"
    out = fill_template(src, {"margin": "x"})
    assert out == src  # unchanged


def test_missing_var_left_literal():
    src = "Hello {{client_name}}, your fee is {{undefined_var}}."
    out = fill_template(src, {"client_name": "Acme"})
    assert "Hello Acme, your fee is {{undefined_var}}." == out


def test_full_adversarial_template():
    """Mixed: CSS curly, real placeholders, missing var."""
    src = """<style>body { color: red; } @media { .x {} } .cls{{margin:0}}</style>
<body>Welcome {{client_name}}. Your fee is {{undefined_var}}.</body>"""
    out = fill_template(src, {"client_name": "Acme"})
    # Real placeholder substituted
    assert "Welcome Acme." in out
    # CSS untouched
    assert "body { color: red; }" in out
    assert "@media { .x {} }" in out
    assert ".cls{{margin:0}}" in out
    # Missing var literal
    assert "{{undefined_var}}" in out


def test_template_file_has_all_placeholders():
    """Sample template ships with all 4 required placeholders."""
    p = Path(__file__).parent.parent / "5_ReferenceFiles" / "sample-proposals" / "template.html"
    text = p.read_text(encoding="utf-8")
    for ph in ("{{client_name}}", "{{services}}", "{{pricing}}", "{{contact}}"):
        assert ph in text, f"missing placeholder {ph}"
    assert p.stat().st_size >= 1024, "template should be ≥1KB"


def test_template_file_parses_via_html_parser():
    from html.parser import HTMLParser
    p = Path(__file__).parent.parent / "5_ReferenceFiles" / "sample-proposals" / "template.html"
    text = p.read_text(encoding="utf-8")
    parser = HTMLParser()
    parser.feed(text)


def test_template_file_parses_via_html5lib():
    p = Path(__file__).parent.parent / "5_ReferenceFiles" / "sample-proposals" / "template.html"
    text = p.read_text(encoding="utf-8")
    try:
        import html5lib
    except ImportError:
        return  # gracefully skip if html5lib unavailable
    html5lib.parse(text)
