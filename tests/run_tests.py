"""Minimal pytest-free runner.

Discovers test_*.py files in this dir (or a path passed as argv[1]) and calls
every callable named test_*. Module-scope fixtures resolve from module-level
zero-arg callables matching the parameter name.

Pytest-compatible: when pytest IS available, it picks the same files up directly.
"""
from __future__ import annotations

import importlib.util
import inspect
import sys
import traceback
from pathlib import Path
from types import ModuleType


def _load_module(p: Path) -> ModuleType:
    spec = importlib.util.spec_from_file_location(p.stem, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _resolve_fixtures(mod: ModuleType, func) -> dict:
    sig = inspect.signature(func)
    kwargs = {}
    for name, _ in sig.parameters.items():
        if name == "tmp_path":
            import tempfile
            kwargs[name] = Path(tempfile.mkdtemp())
        else:
            fixture = getattr(mod, name, None)
            if callable(fixture):
                try:
                    kwargs[name] = fixture()
                except TypeError:
                    pass
    return kwargs


def main(argv) -> int:
    here = Path(__file__).parent
    if len(argv) > 1:
        target = Path(argv[1])
        if target.is_dir():
            test_files = sorted(target.glob("test_*.py"))
        else:
            test_files = [target]
    else:
        test_files = sorted(here.glob("test_*.py"))

    # Make project root importable (so `from lib.x import y` works).
    project_root = here.parent
    if str(project_root) not in sys.path:
        sys.path.insert(0, str(project_root))

    total = 0
    failed = []
    skipped = []

    for f in test_files:
        try:
            mod = _load_module(f)
        except Exception:
            failed.append((f.name, "<module-load>", traceback.format_exc()))
            print(f"FAIL  {f.name}::<module-load>\n{traceback.format_exc()}")
            continue

        for name in sorted(dir(mod)):
            if not name.startswith("test_"):
                continue
            obj = getattr(mod, name)
            if not callable(obj):
                continue
            total += 1
            try:
                kwargs = _resolve_fixtures(mod, obj)
                obj(**kwargs)
                print(f"PASS  {f.name}::{name}")
            except SystemExit as e:
                if "skip" in str(e).lower():
                    skipped.append(f"{f.name}::{name}: {e}")
                    print(f"SKIP  {f.name}::{name}: {e}")
                else:
                    failed.append((f.name, name, traceback.format_exc()))
                    print(f"FAIL  {f.name}::{name}")
            except Exception as e:
                if e.__class__.__name__ == "Skipped":
                    skipped.append(f"{f.name}::{name}: {e}")
                    print(f"SKIP  {f.name}::{name}: {e}")
                else:
                    failed.append((f.name, name, traceback.format_exc()))
                    print(f"FAIL  {f.name}::{name}\n{traceback.format_exc()}")

    print(f"\n=== {total - len(failed) - len(skipped)} passed, {len(failed)} failed, {len(skipped)} skipped ===")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
