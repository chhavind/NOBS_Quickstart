"""Defensive Chrome MCP detection for skills that require it.

Verbatim error string (P3-AC-3 + P4-AC-5):
    "Step 4 (Chrome MCP setup) not complete. Run `/onboard` to resume Step 4 first."

The check is conservative: looks for `chrome` (case-insensitive) in `claude mcp list`
output. If the command isn't available or returns non-zero, treats as not configured.
"""
from __future__ import annotations

import subprocess


CHROME_NOT_READY_MESSAGE = (
    "Step 4 (Chrome MCP setup) not complete. "
    "Run `/onboard` to resume Step 4 first."
)


def chrome_mcp_available() -> bool:
    """Return True iff `claude mcp list` output mentions chrome (case-insensitive)."""
    try:
        out = subprocess.run(
            ["claude", "mcp", "list"],
            capture_output=True,
            text=True,
            timeout=5,
        )
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return False
    if out.returncode != 0:
        return False
    return "chrome" in out.stdout.lower()


def require_chrome_or_exit() -> None:
    """Print verbatim defensive message and exit non-zero if Chrome MCP missing."""
    if not chrome_mcp_available():
        print(CHROME_NOT_READY_MESSAGE)
        raise SystemExit(1)
