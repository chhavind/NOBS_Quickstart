"""HTML proposal templating: `{{var}}` regex replace.

CSS-safe: only replaces `{{name}}` (double-curly), leaves `{single}` and
multi-paragraph CSS rules like `body { color: red; }` byte-identical.

Missing-variable behavior: leave `{{undefined_var}}` literal in output (no KeyError).
This is by design — if a variable isn't supplied, the placeholder remains visible
so Yuri can spot it in the rendered HTML and fix the brief or the template.

Triple-brace edge cases like `.cls{{margin:0}}` (no word-only inner): the regex
`\{\{(\w+)\}\}` requires the inner content to be a single bare identifier (word
characters only). `.cls{{margin:0}}` does not match because `margin:0` contains
non-word characters. So such CSS is left untouched.
"""
from __future__ import annotations

import re
from pathlib import Path
from typing import Mapping


PLACEHOLDER_RE = re.compile(r"\{\{(\w+)\}\}")


def fill_template(html: str, variables: Mapping[str, str]) -> str:
    """Replace `{{name}}` with `variables[name]`. Leave unknown placeholders literal.

    Args:
        html: source HTML with `{{var}}` placeholders.
        variables: mapping from placeholder name to substitution string.

    Returns:
        filled HTML.
    """
    def lookup(match: re.Match) -> str:
        name = match.group(1)
        if name in variables:
            return str(variables[name])
        return match.group(0)  # leave literal

    return PLACEHOLDER_RE.sub(lookup, html)


def fill_from_files(
    template_path: Path,
    output_path: Path,
    variables: Mapping[str, str],
) -> Path:
    html = Path(template_path).read_text(encoding="utf-8")
    filled = fill_template(html, variables)
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    Path(output_path).write_text(filled, encoding="utf-8")
    return Path(output_path)
