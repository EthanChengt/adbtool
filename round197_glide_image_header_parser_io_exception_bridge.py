#!/usr/bin/env python3
"""Round197: bridge parser IOException through Glide's non-throwing decode helper interface."""
from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p088m/p097w/p098c/InterfaceC0775s.java")
REPLACEMENTS = {
    "            return m.m1978v(this.f4473c, this.f4471a.mo2301a(), this.f4472b);":
    "            try {\n                return m.m1978v(this.f4473c, this.f4471a.mo2301a(), this.f4472b);\n            } catch (java.io.IOException e) {\n                throw new RuntimeException(e);\n            }",
    "            return m.m1973q(this.f4473c, this.f4471a.mo2301a(), this.f4472b);":
    "            try {\n                return m.m1973q(this.f4473c, this.f4471a.mo2301a(), this.f4472b);\n            } catch (java.io.IOException e) {\n                throw new RuntimeException(e);\n            }",
    "            return m.m1979w(this.f4475b, new C0640h(this.f4476c, this.f4474a));":
    "            try {\n                return m.m1979w(this.f4475b, new C0640h(this.f4476c, this.f4474a));\n            } catch (java.io.IOException e) {\n                throw new RuntimeException(e);\n            }",
    "            return m.m1974r(this.f4475b, new C0642j(this.f4476c, this.f4474a));":
    "            try {\n                return m.m1974r(this.f4475b, new C0642j(this.f4476c, this.f4474a));\n            } catch (java.io.IOException e) {\n                throw new RuntimeException(e);\n            }",
}

def main():
    args = sys.argv[1:]
    root = Path(args[0]) if args and args[0] != "--check-only" else Path(".")
    check_only = "--check-only" in args
    path = root / TARGET
    if not path.is_file():
        raise SystemExit(f"Round197 target not found: {TARGET}")
    source = path.read_text(encoding="utf-8")
    pending = []
    for old, new in REPLACEMENTS.items():
        a, b = source.count(old), source.count(new)
        if a == 1 and b == 0:
            pending.append((old, new))
        elif a == 0 and b == 1:
            continue
        else:
            raise SystemExit(f"Round197 stopped safely: anchor count={a}, patched count={b}: {old}")
    if check_only:
        print(f"Round197 validation passed: {len(pending)} parser calls remain to bridge.")
        return
    for old, new in pending:
        source = source.replace(old, new, 1)
    path.write_text(source, encoding="utf-8")
    print(f"Round197 bridged {len(pending)} parser IOException calls in {TARGET}")

if __name__ == "__main__":
    main()
