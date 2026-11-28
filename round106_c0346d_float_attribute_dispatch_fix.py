#!/usr/bin/env python3
"""Round106: restore the decompiled ConstraintLayout float-attribute dispatch."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p026f/p029b/C0346d.java")

OLD = """                } else {
                    if (index == 16) {
                        f = this.f2516v0;
                    } else if (index == 17) {
                        this.f2517w0 = typedArrayObtainStyledAttributes.getFloat(index, this.f2517w0);
                    } else if (index == 25) {
                        f = 0.0f;
                    }
                    this.f2516v0 = typedArrayObtainStyledAttributes.getFloat(index, f);
                }"""

NEW = """                } else if (index == 16) {
                    this.f2516v0 = typedArrayObtainStyledAttributes.getFloat(index, this.f2516v0);
                } else if (index == 17) {
                    this.f2517w0 = typedArrayObtainStyledAttributes.getFloat(index, this.f2517w0);
                } else if (index == 25) {
                    this.f2516v0 = typedArrayObtainStyledAttributes.getFloat(index, 0.0f);
                }"""

def transform(source):
    if OLD not in source:
        if NEW in source:
            return source
        raise SystemExit("C0346d float-attribute dispatch anchor not found")
    if source.count(OLD) != 1:
        raise SystemExit(f"Expected one C0346d dispatch block, found {source.count(OLD)}")
    return source.replace(OLD, NEW, 1)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")
    old = path.read_text(encoding="utf-8")
    new = transform(old)
    if args.check_only:
        print("Round106 validation passed")
        return
    if new != old:
        backup = path.with_suffix(path.suffix + ".round106.bak")
        if not backup.exists():
            backup.write_text(old, encoding="utf-8")
        path.write_text(new, encoding="utf-8")
    print("Round106 C0346d float-attribute dispatch repair applied")

if __name__ == "__main__":
    main()
