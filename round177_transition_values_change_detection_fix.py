#!/usr/bin/env python3
"""Round177: restore Transition.isTransitionRequired value-change detection."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p073w/AbstractC0584i.java")
SIGNATURE = "public boolean mo2097r(C0592q c0592q, C0592q c0592q2)"
END = """
    /* JADX INFO: renamed from: s */
    public boolean m2125s(View view) {"""

REPLACEMENT = """public boolean mo2097r(C0592q c0592q, C0592q c0592q2) {
        if (c0592q == null || c0592q2 == null) {
            return false;
        }
        String[] transitionProperties = mo2092p();
        if (transitionProperties == null) {
            for (String property : c0592q.f3622a.keySet()) {
                if (m2106t(c0592q, c0592q2, property)) {
                    return true;
                }
            }
            return false;
        }
        for (String property : transitionProperties) {
            if (m2106t(c0592q, c0592q2, property)) {
                return true;
            }
        }
        return false;
    }
"""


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
    end = original.find(END, start + 1) if start >= 0 else -1
    if start < 0 or end < 0:
        raise SystemExit("Expected AbstractC0584i.mo2097r method boundaries")

    updated = original[:start] + REPLACEMENT + original[end:]
    method_start = updated.find(SIGNATURE)
    method_end = updated.find(END, method_start + 1)
    method = updated[method_start:method_end]

    if "if (m2106t(c0592q, c0592q2, property))" not in method:
        raise SystemExit("Round177 post-validation: value-change predicate missing")
    if "return true;" not in method or method.count("return false;") != 3:
        raise SystemExit("Round177 post-validation: expected early true returns and three false exits")
    if "return false;\\n        return true;" in method:
        raise SystemExit("Round177 post-validation: unreachable return remains")

    if args.check_only:
        print(f"Round177 validation passed: {path}")
        return

    if updated != original:
        backup = path.with_suffix(path.suffix + ".round177.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round177 applied: {path}")
    else:
        print(f"Round177 already applied: {path}")


if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round177-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
