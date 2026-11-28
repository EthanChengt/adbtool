#!/usr/bin/env python3
"""Round107: preserve the weighted-centering constant in C0326e.m1304b."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p026f/p027a/C0326e.java")

OLD = """            if (f <= 0.0f) {
                c0323bM1315m.f2215c.m1294h(c0328g, -1.0f);
                c0323bM1315m.f2215c.m1294h(c0328g2, 1.0f);
                f2 = i;
            } else if (f >= 1.0f) {
                c0323bM1315m.f2215c.m1294h(c0328g3, -1.0f);
                c0323bM1315m.f2215c.m1294h(c0328g4, 1.0f);
                f2 = i2;
            } else {
                float f3 = 1.0f - f;
                c0323bM1315m.f2215c.m1294h(c0328g, f3 * 1.0f);
                c0323bM1315m.f2215c.m1294h(c0328g2, f3 * (-1.0f));
                c0323bM1315m.f2215c.m1294h(c0328g3, (-1.0f) * f);
                c0323bM1315m.f2215c.m1294h(c0328g4, 1.0f * f);
                if (i > 0 || i2 > 0) {
                    c0323bM1315m.f2214b = (i2 * f) + ((-i) * f3);
                }
            }
            c0323bM1315m.f2214b = f2;"""

NEW = """            if (f <= 0.0f) {
                c0323bM1315m.f2215c.m1294h(c0328g, -1.0f);
                c0323bM1315m.f2215c.m1294h(c0328g2, 1.0f);
                c0323bM1315m.f2214b = i;
            } else if (f >= 1.0f) {
                c0323bM1315m.f2215c.m1294h(c0328g3, -1.0f);
                c0323bM1315m.f2215c.m1294h(c0328g4, 1.0f);
                c0323bM1315m.f2214b = i2;
            } else {
                float f3 = 1.0f - f;
                c0323bM1315m.f2215c.m1294h(c0328g, f3);
                c0323bM1315m.f2215c.m1294h(c0328g2, -f3);
                c0323bM1315m.f2215c.m1294h(c0328g3, -f);
                c0323bM1315m.f2215c.m1294h(c0328g4, f);
                if (i > 0 || i2 > 0) {
                    c0323bM1315m.f2214b = (i2 * f) - (i * f3);
                }
            }"""

def transform(source):
    if OLD not in source:
        if NEW in source:
            return source
        raise SystemExit("C0326e.m1304b weighted-centering block not found")
    if source.count(OLD) != 1:
        raise SystemExit(f"Expected one weighted-centering block, found {source.count(OLD)}")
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
        print("Round107 validation passed")
        return
    if new != old:
        backup = path.with_suffix(path.suffix + ".round107.bak")
        if not backup.exists():
            backup.write_text(old, encoding="utf-8")
        path.write_text(new, encoding="utf-8")
    print("Round107 C0326e weighted-centering repair applied")

if __name__ == "__main__":
    main()
