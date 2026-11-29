#!/usr/bin/env python3
"""Round176: restore the root-menu popup path after the submenu branch returns."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p008b/p016h/p017i/ViewOnKeyListenerC0226d.java")
START = """        dVar = null;
        childAt = null;
        if (childAt != null) {"""

REPLACEMENT = """        dVar = null;
        if (this.f1597s) {
            c0272m0.f1904g = this.f1599u;
        }
        if (this.f1598t) {
            c0272m0.m1094n(this.f1600v);
        }
        rect = this.f1698b;
        if (rect != null) {
            rect2 = new Rect(rect);
        } else {
            rect2 = null;
        }
        c0272m0.f1922y = rect2;
        this.f1588j.add(new d(c0272m0, c0229g, this.f1596r));
        c0272m0.mo922f();
        C0258f0 c0258f4 = c0272m0.f1901d;
        c0258f4.setOnKeyListener(this);"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()

    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")

    original = path.read_text(encoding="utf-8")
    if "c0258f4.setOnKeyListener(this);" in original and START not in original:
        updated = original
    else:
        start = original.find(START)
        end = original.rfind("\n    }\n}")
        if start < 0 or end < start:
            raise SystemExit("Expected C0226d root-menu duplicate branch boundaries")
        if original.count(START) != 1:
            raise SystemExit(f"Expected one C0226d root-menu duplicate branch, found {original.count(START)}")
        updated = original[:start] + REPLACEMENT + original[end:]

    if START in updated:
        raise SystemExit("Round176 post-validation found stale duplicate branch")
    if "method.invoke(c0272m0.f1898A, Boolean.FALSE);" in updated:
        # The normal submenu path retains its separately guarded reflection call.
        remaining = updated.count("method.invoke(c0272m0.f1898A, Boolean.FALSE);")
        if remaining != 1:
            raise SystemExit(f"Expected exactly one guarded submenu reflection call, found {remaining}")
    if "c0272m0.f1922y = rect2;" not in updated or "c0258f4.setOnKeyListener(this);" not in updated:
        raise SystemExit("Round176 root-menu popup post-validation failed")

    if args.check_only:
        print(f"Round176 validation passed: {path}")
        return

    if updated != original:
        backup = path.with_suffix(path.suffix + ".round176.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round176 applied: {path}")
    else:
        print(f"Round176 already applied: {path}")


if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round176-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
