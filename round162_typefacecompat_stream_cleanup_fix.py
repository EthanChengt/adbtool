#!/usr/bin/env python3
"""Round162: repair TypefaceCompat base stream cleanup and checked throwable handling."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p032h/p036d/C0379j.java")

def replace_method(source, signature, replacement, label):
    start = source.find(signature)
    if start < 0:
        raise SystemExit(f"Missing {label} method")
    end = source.find("\n    /* JADX", start + len(signature))
    if end < 0:
        end = source.find("\n}", start)
    if end < 0:
        raise SystemExit(f"Missing {label} method end")
    old = source[start:end]
    if replacement.strip() in old:
        return source
    return source[:start] + replacement.rstrip() + source[end:]

def patch_method(source, signature, old, new, label):
    start = source.find(signature)
    if start < 0:
        raise SystemExit(f"Missing {label} method")
    end = source.find("\n    /* JADX", start + len(signature))
    if end < 0:
        end = source.find("\n}", start + len(signature))
    if end < 0:
        raise SystemExit(f"Missing {label} method end")
    method = source[start:end]
    if new in method:
        return source
    if method.count(old) != 1:
        raise SystemExit(f"Expected one {label} anchor, found {method.count(old)}")
    method = method.replace(old, new, 1)
    return source[:start] + method + source[end:]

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

    stream_method = """public Typeface mo1498b(Context context, CancellationSignal cancellationSignal, C0393e.c[] cVarArr, int i) {
        if (cVarArr.length < 1) {
            return null;
        }
        try (InputStream inputStream = context.getContentResolver().openInputStream(
                ((C0393e.c) m1514e(cVarArr, i, new C0377h(this))).f2646a)) {
            return m1516c(context, inputStream);
        } catch (IOException unused) {
            return null;
        }
    }"""
    source = replace_method(source, "public Typeface mo1498b(", stream_method, "mo1498b")

    source = patch_method(source, "public Typeface m1516c(",
        """        } catch (RuntimeException unused) {
            return null;
        } finally {""",
        """        } catch (RuntimeException unused) {
            return null;
        } catch (Throwable throwable) {
            throw new RuntimeException(throwable);
        } finally {""",
        "m1516c throwable bridge")

    source = patch_method(source, "public Typeface mo1503d(",
        """        } catch (RuntimeException unused) {
            return null;
        } finally {""",
        """        } catch (RuntimeException unused) {
            return null;
        } catch (Throwable throwable) {
            throw new RuntimeException(throwable);
        } finally {""",
        "mo1503d throwable bridge")

    if "try (InputStream inputStream = context.getContentResolver().openInputStream(" not in source:
        raise SystemExit("Round162 stream cleanup post-validation failed")
    if source.count("catch (Throwable throwable)") < 2:
        raise SystemExit("Round162 Throwable bridges post-validation failed")

    if args.check_only:
        print(f"Round162 validation passed: {path}")
        return
    if source != original:
        backup = path.with_suffix(path.suffix + ".round162.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(source, encoding="utf-8")
        print(f"Round162 applied: {path}")
    else:
        print(f"Round162 already applied: {path}")

if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round162-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
