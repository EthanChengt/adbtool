#!/usr/bin/env python3
"""Round151: repair StaggeredGridLayoutManager move offsets, anchor calculations, and layout defaults."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/androidx/recyclerview/widget/StaggeredGridLayoutManager.java")

OLD_MOVE = """        if (i3 == 8) {
            if (i < i2) {
                i4 = i2 + 1;
            } else {
                i4 = i + 1;
                i5 = i2;
            }"""
NEW_MOVE = """        if (i3 == 8) {
            i5 = Math.min(i, i2);
            if (i < i2) {
                i4 = i2 + 1;
            } else {
                i4 = i + 1;
            }"""

OLD_ANCHOR = """                        if (this.f1018C != Integer.MIN_VALUE) {
                            if (c0153b.f1042c) {
                                iMo2053k = this.f1032t.mo2049g() - this.f1018C;
                                iMo2047e = this.f1032t.mo2044b(viewMo484t);
                            } else {
                                iMo2053k = this.f1032t.mo2053k() + this.f1018C;
                                iMo2047e = this.f1032t.mo2047e(viewMo484t);
                            }
                            iMo2049g = iMo2053k - iMo2047e;
                        } else {
                            if (this.f1032t.mo2045c(viewMo484t) > this.f1032t.mo2054l()) {
                                iMo2049g2 = c0153b.f1042c ? this.f1032t.mo2049g() : this.f1032t.mo2053k();
                            } else {
                                int iMo2047e2 = this.f1032t.mo2047e(viewMo484t) - this.f1032t.mo2053k();
                                if (iMo2047e2 < 0) {
                                    iMo2049g2 = -iMo2047e2;
                                } else {
                                    iMo2049g = this.f1032t.mo2049g() - this.f1032t.mo2044b(viewMo484t);
                                    if (iMo2049g >= 0) {
                                        c0153b.f1041b = RecyclerView.UNDEFINED_DURATION;
                                    }
                                }
                            }
                            c0153b.f1041b = iMo2049g2;
                        }
                        c0153b.f1041b = iMo2049g;"""
NEW_ANCHOR = """                        if (this.f1018C != Integer.MIN_VALUE) {
                            if (c0153b.f1042c) {
                                c0153b.f1041b = (this.f1032t.mo2049g() - this.f1018C)
                                        - this.f1032t.mo2044b(viewMo484t);
                            } else {
                                c0153b.f1041b = (this.f1032t.mo2053k() + this.f1018C)
                                        - this.f1032t.mo2047e(viewMo484t);
                            }
                        } else if (this.f1032t.mo2045c(viewMo484t) > this.f1032t.mo2054l()) {
                            c0153b.f1041b = c0153b.f1042c
                                    ? this.f1032t.mo2049g() : this.f1032t.mo2053k();
                        } else {
                            int startOffset = this.f1032t.mo2047e(viewMo484t)
                                    - this.f1032t.mo2053k();
                            if (startOffset < 0) {
                                c0153b.f1041b = -startOffset;
                            } else {
                                int endOffset = this.f1032t.mo2049g()
                                        - this.f1032t.mo2044b(viewMo484t);
                                c0153b.f1041b = endOffset >= 0
                                        ? RecyclerView.UNDEFINED_DURATION : endOffset;
                            }
                        }"""

OLD_LAYOUT_LOCALS = """        boolean z5 = (c0153b.f1044e && this.f1017B == -1 && this.f1023H == null) ? false : true;"""
NEW_LAYOUT_LOCALS = """        boolean z2 = false;
        boolean z5 = (c0153b.f1044e && this.f1017B == -1 && this.f1023H == null) ? false : true;"""

OLD_SCROLL_LOCALS = """        int iMo2054l;
        int iMo2054l2;
        RecyclerView recyclerView;"""
NEW_SCROLL_LOCALS = """        int iMo2054l = 0;
        int iMo2054l2 = 0;
        RecyclerView recyclerView;"""

def replace_once(source, old, new, label):
    if source.count(new) == 1:
        return source
    if source.count(old) != 1:
        raise SystemExit(f"Expected exactly one {label} anchor")
    return source.replace(old, new, 1)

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
    source = replace_once(source, OLD_MOVE, NEW_MOVE, "StaggeredGridLayoutManager move-offset")
    source = replace_once(source, OLD_ANCHOR, NEW_ANCHOR, "StaggeredGridLayoutManager anchor-offset")
    source = replace_once(source, OLD_LAYOUT_LOCALS, NEW_LAYOUT_LOCALS, "StaggeredGridLayoutManager layout default")
    source = replace_once(source, OLD_SCROLL_LOCALS, NEW_SCROLL_LOCALS, "StaggeredGridLayoutManager scroll default")
    if source.count(NEW_MOVE) != 1 or source.count(NEW_ANCHOR) != 1 or source.count(NEW_LAYOUT_LOCALS) != 1 or source.count(NEW_SCROLL_LOCALS) != 1:
        raise SystemExit("Round151 post-validation failed")
    if args.check_only:
        print(f"Round151 validation passed: {path}")
        return
    if source != original:
        backup = path.with_suffix(path.suffix + ".round151.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(source, encoding="utf-8")
        print(f"Round151 applied: {path}")
    else:
        print(f"Round151 already applied: {path}")

if __name__ == "__main__":
    main()
