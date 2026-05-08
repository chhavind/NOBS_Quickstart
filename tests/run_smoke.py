"""Smoke aggregator — runs 7 PRD smoke tests, writes per-test logs to Output/smoke/.

Smoke #1 (fresh clone) runs in a temp dir copied from the project root, isolated
from the working tree (clone-simulation). Other smokes run against the working
project where possible.

Exit 0 only if all 7 emit PASS.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path


PROJECT_ROOT = Path(__file__).parent.parent
SMOKE_DIR = PROJECT_ROOT / "Output" / "smoke"


def _log(name: str, status: str, detail: str = "") -> None:
    SMOKE_DIR.mkdir(parents=True, exist_ok=True)
    p = SMOKE_DIR / f"{name}.log"
    body = f"{name}\n{'=' * len(name)}\nDate: {date.today().isoformat()}\nStatus: {status}\n"
    if detail:
        body += f"\n{detail}\n"
    p.write_text(body, encoding="utf-8")
    print(f"  {status}  {name}")


def _clone_project_to_temp() -> Path:
    """Copy project to a temp dir, simulating a fresh clone."""
    tmp = Path(tempfile.mkdtemp(prefix="nobs-smoke-"))
    dst = tmp / "NOBS_Quickstart"
    shutil.copytree(
        PROJECT_ROOT,
        dst,
        ignore=shutil.ignore_patterns(".git", "Output", "__pycache__", ".pytest_cache"),
    )
    return dst


def smoke_1_onboard_fresh_clone() -> tuple[bool, str]:
    """Fresh clone -> bootstrap creates progress.md with current_step=1."""
    project = _clone_project_to_temp()
    sys_path_orig = sys.path[:]
    sys.path.insert(0, str(project))
    # Force module reload for the temp project root.
    for mod in list(sys.modules):
        if mod.startswith("lib."):
            del sys.modules[mod]
    try:
        from lib.progress_state import bootstrap_if_missing, read_step  # noqa: WPS433
        progress_path = project / ".agents" / "onboarding" / "progress.md"
        progress_path.unlink()  # simulate fresh clone (no progress.md)
        bootstrap_if_missing(progress_path)
        step = read_step(progress_path)
        seeded = (project / "1_BusinessBrain" / "company-overview.md").exists()
        if step == 1 and seeded:
            return True, f"current_step=1; company-overview.md present in temp clone at {project}"
        return False, f"step={step}, seeded={seeded}"
    finally:
        sys.path = sys_path_orig
        for mod in list(sys.modules):
            if mod.startswith("lib."):
                del sys.modules[mod]


def smoke_2_wrap_session_advances() -> tuple[bool, str]:
    """After mark_complete + advance, current_step:1 -> 2; checkbox flipped; log entry appended."""
    sys.path.insert(0, str(PROJECT_ROOT))
    for mod in list(sys.modules):
        if mod.startswith("lib."):
            del sys.modules[mod]
    from lib.progress_state import bootstrap_if_missing, mark_complete, append_log, advance_step, read_step  # noqa
    tmp = Path(tempfile.mkdtemp())
    p = tmp / "progress.md"
    bootstrap_if_missing(p)
    mark_complete(1, p)
    append_log({"step": 1, "bullets": ["smoke test"], "date": "2026-05-08"}, p)
    new_step = advance_step(p)
    text = p.read_text(encoding="utf-8")
    if new_step == 2 and "- [x] Step 1 — " in text and "smoke test" in text:
        return True, f"step:1 -> {new_step}; checkbox flipped; log entry present"
    return False, f"step={new_step}, text snippet: {text[:200]}"


def smoke_3_reonboard_resumes() -> tuple[bool, str]:
    """After wrap-session, second bootstrap is no-op and shows step:2."""
    sys.path.insert(0, str(PROJECT_ROOT))
    for mod in list(sys.modules):
        if mod.startswith("lib."):
            del sys.modules[mod]
    from lib.progress_state import bootstrap_if_missing, mark_complete, append_log, advance_step, read_step  # noqa
    tmp = Path(tempfile.mkdtemp())
    p = tmp / "progress.md"
    bootstrap_if_missing(p)
    mark_complete(1, p)
    append_log({"step": 1, "bullets": ["session 1"], "date": "2026-05-01"}, p)
    advance_step(p)
    # Second bootstrap should be no-op
    created2 = bootstrap_if_missing(p)
    text = p.read_text(encoding="utf-8")
    step = read_step(p)
    if not created2 and step == 2 and "session 1" in text:
        return True, f"second bootstrap no-op; resumes at step={step} with prior log present"
    return False, f"created2={created2}, step={step}"


def smoke_4_content_draft_format() -> tuple[bool, str]:
    """Verify a sample drafts file has 5 drafts each 50-300 words."""
    import re
    drafts = sorted((PROJECT_ROOT / "Output").glob("drafts-*.md"))
    if not drafts:
        return False, "no Output/drafts-*.md found (run /content-draft first)"
    text = drafts[-1].read_text(encoding="utf-8")
    sections = re.split(r"^## Draft \d+", text, flags=re.MULTILINE)[1:]
    if len(sections) != 5:
        return False, f"expected 5 drafts, got {len(sections)}"
    for i, s in enumerate(sections, 1):
        body = s.split("---")[0]
        wc = len(body.split())
        if not (50 <= wc <= 300):
            return False, f"draft {i} has {wc} words (out of 50-300)"
    # Tone-rules referenced check (file exists)
    tone_rules_present = (PROJECT_ROOT / "4_VoiceNotes" / "tone-rules.md").exists()
    return True, f"5 drafts in {drafts[-1].name}; all 50-300 words; tone-rules.md present={tone_rules_present}"


def smoke_5_skills_guide_generates() -> tuple[bool, str]:
    """Run /generate-skills-guide-equivalent and confirm SKILLS_GUIDE.md has ≥21 rows."""
    sys.path.insert(0, str(PROJECT_ROOT))
    for mod in list(sys.modules):
        if mod.startswith("lib."):
            del sys.modules[mod]
    from lib.skills_guide_extractor import write_guide  # noqa
    out = write_guide(
        output_path=PROJECT_ROOT / "SKILLS_GUIDE.md",
        skills_dir=PROJECT_ROOT / ".claude" / "skills",
        commands_dir=PROJECT_ROOT / ".claude" / "commands",
    )
    text = out.read_text(encoding="utf-8")
    rows = [l for l in text.splitlines() if l.startswith("| ") and not l.startswith("|---") and not l.startswith("| name")]
    if len(rows) >= 21:
        return True, f"{len(rows)} data rows in SKILLS_GUIDE.md"
    return False, f"only {len(rows)} rows (need ≥21)"


def smoke_6_gitignore_clientA() -> tuple[bool, str]:
    """Create dummy clientA/notes.md, git check-ignore confirms ignore; _template/ tracked."""
    if not (PROJECT_ROOT / ".git").exists():
        return False, "no git repo at project root (run `git init` first)"
    dummy = PROJECT_ROOT / "6_ClientBrains" / "clientA" / "notes.md"
    dummy.parent.mkdir(parents=True, exist_ok=True)
    dummy.write_text("test", encoding="utf-8")
    try:
        check = subprocess.run(
            ["git", "check-ignore", str(dummy.relative_to(PROJECT_ROOT))],
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
        )
        ignored = check.returncode == 0
        ls = subprocess.run(
            ["git", "ls-files", "6_ClientBrains/_template/"],
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
        )
        tracked_count = len([l for l in ls.stdout.splitlines() if l])
        if ignored and tracked_count >= 1:
            return True, f"clientA ignored; _template/ tracked={tracked_count} files"
        return False, f"ignored={ignored}, _template tracked={tracked_count}"
    finally:
        # Clean up the dummy
        shutil.rmtree(dummy.parent, ignore_errors=True)


def smoke_7_template_clone() -> tuple[bool, str]:
    """Confirm temp-cloned project has the structural elements needed for fresh /onboard."""
    project = _clone_project_to_temp()
    required = [
        "CLAUDE.md", "README.md", "config.yaml", ".gitignore",
        ".claude/skills/onboard/SKILL.md",
        ".claude/skills/wrap-session/SKILL.md",
        "1_BusinessBrain/company-overview.md",
        ".agents/onboarding/progress.md",
        "lib/progress_state.py",
    ]
    missing = [r for r in required if not (project / r).exists()]
    if missing:
        return False, f"missing in fresh clone: {missing}"
    return True, f"all {len(required)} required files present in temp clone at {project}"


SMOKES = [
    ("test-1-onboard-fresh-clone", smoke_1_onboard_fresh_clone),
    ("test-2-wrap-session-advances", smoke_2_wrap_session_advances),
    ("test-3-reonboard-resumes", smoke_3_reonboard_resumes),
    ("test-4-content-draft-format", smoke_4_content_draft_format),
    ("test-5-skills-guide-generates", smoke_5_skills_guide_generates),
    ("test-6-gitignore-clientA", smoke_6_gitignore_clientA),
    ("test-7-template-clone", smoke_7_template_clone),
]


def main() -> int:
    print("Running 7 smoke tests...")
    failures = 0
    for name, fn in SMOKES:
        try:
            ok, detail = fn()
        except Exception as e:
            ok = False
            detail = f"EXCEPTION {type(e).__name__}: {e}"
        status = "PASS" if ok else "FAIL"
        _log(name, status, detail)
        if not ok:
            failures += 1
    print(f"\n=== {len(SMOKES) - failures} passed, {failures} failed ===")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
