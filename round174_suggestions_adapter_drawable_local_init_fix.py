#!/usr/bin/env python3
"""Round174: initialize the cached activity-icon Drawable before checked lookup failures."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p008b/p018i/ViewOnClickListenerC0282r0.java")
SIGNATURE = "public void mo1122a(View view, Context context, Cursor cursor)"
OLD = "        Drawable drawable;"
NEW = "        Drawable drawable = null;"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()

    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")

    original = path.read_text(encoding="utf-8")
    start = original.find(SIGNATURE)
    if start < 0:
        raise SystemExit("Missing ViewOnClickListenerC0282r0.mo1122a method")
    end = original.find("\n    /* JADX", start + 1)
    if end < 0:
        end = original.find("\n    @Override", start + 1)
    if end < 0:
        end = original.find("\n}", start + 1)
    if end < 0:
        raise SystemExit("Missing mo1122a method end")

    method = original[start:end]
    if NEW in method:
        updated = original
    else:
        count = method.count(OLD)
        if count != 1:
            raise SystemExit(f"Expected one drawable local in mo1122a, found {count}")
        method = method.replace(OLD, NEW, 1)
        updated = original[:start] + method + original[end:]

    updated_start = updated.find(SIGNATURE)
    updated_end = updated.find("\n    /* JADX", updated_start + 1)
    if updated_end < 0:
        updated_end = updated.find("\n    @Override", updated_start + 1)
    if updated_end < 0:
        updated_end = updated.find("\n}", updated_start + 1)
    if updated_start < 0 or NEW not in updated[updated_start:updated_end]:
        raise SystemExit("Round174 post-validation failed")

    if args.check_only:
        print(f"Round174 validation passed: {path}")
        return

    if updated != original:
        backup = path.with_suffix(path.suffix + ".round174.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round174 applied: {path}")
    else:
        print(f"Round174 already applied: {path}")


if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round174-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
