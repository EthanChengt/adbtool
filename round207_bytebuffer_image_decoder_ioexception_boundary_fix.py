from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p088m/p097w/p098c/C0764h.java")

def main():
    root = Path(".")
    args = sys.argv[1:]
    if args and args[-1] != "--check-only":
        root = Path(args[-1])
    p = root / TARGET
    if not p.is_file():
        raise SystemExit(f"Missing target: {p}")
    s = p.read_text(encoding="utf-8")
    old_import = "import android.graphics.ImageDecoder;\n"
    new_import = "import android.graphics.ImageDecoder;\nimport android.util.Log;\nimport java.io.IOException;\n"
    if s.count(old_import) != 1:
        raise SystemExit(f"import anchor expected once, found {s.count(old_import)}")
    s = s.replace(old_import, new_import, 1)
    old = """        return this.f4425a.mo2287a(ImageDecoder.createSource(byteBuffer), i, i2, c0647o);"""
    new = """        try {
            return this.f4425a.mo2287a(ImageDecoder.createSource(byteBuffer), i, i2, c0647o);
        } catch (IOException e) {
            if (Log.isLoggable("ByteBufferImageDecoder", 5)) {
                Log.w("ByteBufferImageDecoder", "Failed to decode bitmap from ByteBuffer", e);
            }
            return null;
        }"""
    if s.count(old) != 1:
        raise SystemExit(f"decode anchor expected once, found {s.count(old)}")
    s = s.replace(old, new, 1)
    if "--check-only" not in args:
        p.write_text(s, encoding="utf-8")
    print("Round207 validated" if "--check-only" in args else "Round207 applied")

if __name__ == "__main__":
    main()
