from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p088m/p097w/p098c/C0763g.java")

def main():
    root = Path(sys.argv[-1]) if len(sys.argv) > 1 and sys.argv[-1] not in ("--check-only",) else Path(".")
    p = root / TARGET
    if not p.is_file():
        raise SystemExit(f"Missing target: {p}")
    s = p.read_text(encoding="utf-8")
    old_import = "import android.graphics.Bitmap;\n"
    new_import = "import android.graphics.Bitmap;\nimport android.util.Log;\nimport java.io.IOException;\n"
    if s.count(old_import) != 1:
        raise SystemExit(f"import anchor expected once, found {s.count(old_import)}")
    s = s.replace(old_import, new_import, 1)
    old = """        AtomicReference<byte[]> atomicReference = C0866a.f4717a;
        return this.f4424a.m2478b(new C0866a.a(byteBuffer), i, i2, c0647o, C0769m.f4448k);"""
    new = """        AtomicReference<byte[]> atomicReference = C0866a.f4717a;
        try {
            return this.f4424a.m2478b(new C0866a.a(byteBuffer), i, i2, c0647o, C0769m.f4448k);
        } catch (IOException e) {
            if (Log.isLoggable("ByteBufferBitmapDecoder", 5)) {
                Log.w("ByteBufferBitmapDecoder", "Failed to decode bitmap from ByteBuffer", e);
            }
            return null;
        }"""
    if s.count(old) != 1:
        raise SystemExit(f"decode anchor expected once, found {s.count(old)}")
    s = s.replace(old, new, 1)
    if "--check-only" not in sys.argv:
        p.write_text(s, encoding="utf-8")
    print("Round206 C0763g IOException boundary validated" if "--check-only" in sys.argv else "Round206 C0763g IOException boundary applied")

if __name__ == "__main__":
    main()
