from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p088m/p097w/p098c/C0754a.java")

def main():
    root = Path(".")
    args = sys.argv[1:]
    if args and args[-1] != "--check-only":
        root = Path(args[-1])
    p = root / TARGET
    if not p.is_file():
        raise SystemExit(f"Missing target: {p}")
    s = p.read_text(encoding="utf-8")
    old_import = "import android.content.res.Resources;\n"
    new_import = "import android.content.res.Resources;\nimport android.util.Log;\nimport java.io.IOException;\n"
    if s.count(old_import) != 1:
        raise SystemExit(f"import anchor expected once, found {s.count(old_import)}")
    s = s.replace(old_import, new_import, 1)
    old = """        return C0777u.m2489f(this.f4405b, this.f4404a.mo2287a(datatype, i, i2, c0647o));"""
    new = """        try {
            return C0777u.m2489f(this.f4405b, this.f4404a.mo2287a(datatype, i, i2, c0647o));
        } catch (IOException e) {
            if (Log.isLoggable("DrawableDecoder", 5)) {
                Log.w("DrawableDecoder", "Failed to decode BitmapDrawable", e);
            }
            return null;
        }"""
    if s.count(old) != 1:
        raise SystemExit(f"decode anchor expected once, found {s.count(old)}")
    s = s.replace(old, new, 1)
    if "--check-only" not in args:
        p.write_text(s, encoding="utf-8")
    print("Round208 validated" if "--check-only" in args else "Round208 applied")

if __name__ == "__main__":
    main()
