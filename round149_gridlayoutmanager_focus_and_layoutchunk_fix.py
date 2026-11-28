#!/usr/bin/env python3
"""Round149: repair GridLayoutManager focus-search defaults and remove duplicated layoutChunk branches."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/androidx/recyclerview/widget/GridLayoutManager.java")

OLD_DECLS = """        int iMin;
        boolean z;"""
NEW_DECLS = """        int iMin = 0;
        boolean z = false;"""

OLD_LOOP = """        int i20 = 0;
        while (i20 < i12) {
            View view5 = this.f854J[i20];
            C0116b c0116b3 = (C0116b) view5.getLayoutParams();
            if (this.f869r == 1) {
                if (m483s1()) {
                    iM584M = m584M() + this.f853I[this.f852H - c0116b3.f859e];
                    iMo2046d = iM584M - this.f871t.mo2046d(view5);
                } else {
                    int iM584M2 = m584M() + this.f853I[c0116b3.f859e];
                    i9 = iMo2046d2;
                    i7 = iM584M2;
                    i8 = iM588O;
                    iMo2046d3 = this.f871t.mo2046d(view5) + iM584M2;
                }
                m599Y(view5, i7, i8, iMo2046d3, i9);
                if (c0116b3.m628c() || c0116b3.m627b()) {
                    c0119b.f885c = true;
                }
                c0119b.f886d |= view5.hasFocusable();
                i20++;
                iMo2046d2 = i9;
                iM584M = iMo2046d3;
                iM588O = i8;
                iMo2046d = i7;
            } else {
                iM588O = this.f853I[c0116b3.f859e] + m588O();
                iMo2046d2 = this.f871t.mo2046d(view5) + iM588O;
            }
            i9 = iMo2046d2;
            iMo2046d3 = iM584M;
            i8 = iM588O;
            i7 = iMo2046d;
            m599Y(view5, i7, i8, iMo2046d3, i9);
            if (c0116b3.m628c()) {
                c0119b.f885c = true;
            } else {
                c0119b.f885c = true;
            }
            c0119b.f886d |= view5.hasFocusable();
            i20++;
            iMo2046d2 = i9;
            iM584M = iMo2046d3;
            iM588O = i8;
            iMo2046d = i7;
        }
        Arrays.fill(this.f854J, (Object) null);"""

NEW_LOOP = """        int i20 = 0;
        while (i20 < i12) {
            View child = this.f854J[i20];
            C0116b params = (C0116b) child.getLayoutParams();
            if (this.f869r == 1) {
                if (m483s1()) {
                    iM584M = m584M() + this.f853I[this.f852H - params.f859e];
                    iMo2046d = iM584M - this.f871t.mo2046d(child);
                } else {
                    iMo2046d = m584M() + this.f853I[params.f859e];
                    iM584M = iMo2046d + this.f871t.mo2046d(child);
                }
            } else {
                iM588O = this.f853I[params.f859e] + m588O();
                iMo2046d2 = this.f871t.mo2046d(child) + iM588O;
            }
            m599Y(child, iMo2046d, iM588O, iM584M, iMo2046d2);
            if (params.m628c() || params.m627b()) {
                c0119b.f885c = true;
            }
            c0119b.f886d |= child.hasFocusable();
            i20++;
        }
        Arrays.fill(this.f854J, (Object) null);"""

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")
    original = path.read_text(encoding="utf-8")
    source = original
    if source.count(NEW_DECLS) != 1:
        if source.count(OLD_DECLS) != 1:
            raise SystemExit("Expected exactly one GridLayoutManager focus-search local declaration anchor")
        source = source.replace(OLD_DECLS, NEW_DECLS, 1)
    if source.count(NEW_LOOP) != 1:
        if source.count(OLD_LOOP) != 1:
            raise SystemExit("Expected exactly one GridLayoutManager layoutChunk duplicated-loop anchor")
        source = source.replace(OLD_LOOP, NEW_LOOP, 1)
    if source.count(NEW_DECLS) != 1 or source.count(NEW_LOOP) != 1:
        raise SystemExit("Round149 post-validation failed")
    if args.check_only:
        print(f"Round149 validation passed: {path}")
        return
    if source != original:
        backup = path.with_suffix(path.suffix + ".round149.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(source, encoding="utf-8")
        print(f"Round149 applied: {path}")
    else:
        print(f"Round149 already applied: {path}")

if __name__ == "__main__":
    main()
