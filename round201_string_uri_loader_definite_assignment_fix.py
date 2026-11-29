#!/usr/bin/env python3
"""Round201: restore String-to-Uri path branching in C0743u."""
from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p088m/p095v/C0743u.java")
OLD = """    public InterfaceC0736n.a mo2426a(String str, int i, int i2, C0647o c0647o) {
        Uri uriFromFile;
        File file;
        String str2 = str;
        if (TextUtils.isEmpty(str2)) {
            uriFromFile = null;
        } else {
            if (str2.charAt(0) == '/') {
                file = new File(str2);
            } else {
                uriFromFile = Uri.parse(str2);
                if (uriFromFile.getScheme() == null) {
                    file = new File(str2);
                }
            }
            uriFromFile = Uri.fromFile(file);
        }
        if (uriFromFile == null || !this.f4359a.mo2427b(uriFromFile)) {
            return null;
        }
        return this.f4359a.mo2426a(uriFromFile, i, i2, c0647o);
    }"""
NEW = """    public InterfaceC0736n.a mo2426a(String str, int i, int i2, C0647o c0647o) {
        Uri uriFromFile;
        String str2 = str;
        if (TextUtils.isEmpty(str2)) {
            uriFromFile = null;
        } else if (str2.charAt(0) == '/') {
            uriFromFile = Uri.fromFile(new File(str2));
        } else {
            uriFromFile = Uri.parse(str2);
            if (uriFromFile.getScheme() == null) {
                uriFromFile = Uri.fromFile(new File(str2));
            }
        }
        if (uriFromFile == null || !this.f4359a.mo2427b(uriFromFile)) {
            return null;
        }
        return this.f4359a.mo2426a(uriFromFile, i, i2, c0647o);
    }"""

def main():
    args = sys.argv[1:]
    root = Path(args[0]) if args and args[0] != "--check-only" else Path(".")
    check_only = "--check-only" in args
    path = root / TARGET
    if not path.is_file():
        raise SystemExit(f"Round201 target not found: {TARGET}")
    source = path.read_text(encoding="utf-8")
    old_count, new_count = source.count(OLD), source.count(NEW)
    if old_count == 1 and new_count == 0:
        pass
    elif old_count == 0 and new_count == 1:
        print("Round201 already applied.")
        return
    else:
        raise SystemExit(
            "Round201 stopped safely: expected old=1/new=0 or old=0/new=1; "
            f"found old={old_count}, new={new_count}"
        )
    if check_only:
        print("Round201 validation passed.")
        return
    path.write_text(source.replace(OLD, NEW, 1), encoding="utf-8")
    print(f"Round201 updated {TARGET}")

if __name__ == "__main__":
    main()
