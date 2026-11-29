#!/usr/bin/env python3
"""Round186: preserve Throwable propagation in Glide request resource cleanup."""
from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p107q/C0848h.java")
OLD = """            throw th3;
        }
    }

    /* JADX INFO: renamed from: q */"""
NEW = """            C0848h.<RuntimeException>m2586s(th3);
        }
    }

    @SuppressWarnings("unchecked")
    private static <T extends Throwable> void m2586s(Throwable throwable) throws T {
        throw (T) throwable;
    }

    /* JADX INFO: renamed from: q */"""

def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    check_only = "--check-only" in sys.argv[2:]
    path = root / TARGET
    if not path.is_file():
        raise SystemExit(f"Round186 target not found: {TARGET}")
    source = path.read_text(encoding="utf-8")
    old_count = source.count(OLD)
    applied = source.count(NEW)
    if old_count == 1 and applied == 0:
        if check_only:
            print("Round186 validation passed: exactly one Throwable rethrow anchor found.")
            return
        path.write_text(source.replace(OLD, NEW, 1), encoding="utf-8")
        print(f"Round186 applied: {TARGET}")
        return
    if old_count == 0 and applied == 1:
        print("Round186 already applied: Throwable propagation bridge is present.")
        return
    raise SystemExit(
        f"Round186 stopped safely: expected one original anchor or one applied patch; "
        f"found original={old_count}, patched={applied}."
    )

if __name__ == "__main__":
    main()
