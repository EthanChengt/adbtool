#!/usr/bin/env python3
"""Round182: carry GIF decoder row offsets through the averaged-pixel branch."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p087l/C0632e.java")
OLD = """                            i67 = i76;
                            i55 = i77;
                            i56 = i6;
                        }
                    }
                    i59++;"""
NEW = """                            i67 = i76;
                            i55 = i77;
                            i56 = i6;
                        }
                        i4 = i55;
                        i5 = i56;
                    }
                    i59++;"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()

    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")

    original = path.read_text(encoding="utf-8")
    if NEW in original:
        updated = original
    else:
        count = original.count(OLD)
        if count != 1:
            raise SystemExit(f"Expected one GIF averaged-pixel row-state anchor, found {count}")
        updated = original.replace(OLD, NEW, 1)

    if NEW not in updated:
        raise SystemExit("Round182 post-validation failed: row-state carry missing")
    if updated.count("i4 = i55;\n                        i5 = i56;") != 2:
        raise SystemExit("Round182 post-validation failed: expected both fast and averaged branches to carry state")

    if args.check_only:
        print(f"Round182 validation passed: {path}")
        return

    if updated != original:
        backup = path.with_suffix(path.suffix + ".round182.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round182 applied: {path}")
    else:
        print(f"Round182 already applied: {path}")


if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round182-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
