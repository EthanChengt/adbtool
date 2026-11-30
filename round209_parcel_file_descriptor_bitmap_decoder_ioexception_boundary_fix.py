from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p088m/p097w/p098c/C0778v.java")

def main():
    root = Path(".")
    args = sys.argv[1:]
    if args and args[-1] != "--check-only":
        root = Path(args[-1])
    p = root / TARGET
    if not p.is_file():
        raise SystemExit(f"Missing target: {p}")
    s = p.read_text(encoding="utf-8")
    old_import = "import android.os.ParcelFileDescriptor;\n"
    new_import = "import android.os.ParcelFileDescriptor;\nimport android.util.Log;\nimport java.io.IOException;\n"
    if s.count(old_import) != 1:
        raise SystemExit(f"import anchor expected once, found {s.count(old_import)}")
    s = s.replace(old_import, new_import, 1)
    old = """        C0769m c0769m = this.f4480a;
        return c0769m.m2477a(new InterfaceC0775s.b(parcelFileDescriptor, c0769m.f4454d, c0769m.f4453c), i, i2, c0647o, C0769m.f4448k);"""
    new = """        C0769m c0769m = this.f4480a;
        try {
            return c0769m.m2477a(new InterfaceC0775s.b(parcelFileDescriptor, c0769m.f4454d, c0769m.f4453c), i, i2, c0647o, C0769m.f4448k);
        } catch (IOException e) {
            if (Log.isLoggable("ParcelFileDescriptorDecoder", 5)) {
                Log.w("ParcelFileDescriptorDecoder", "Failed to decode bitmap from ParcelFileDescriptor", e);
            }
            return null;
        }"""
    if s.count(old) != 1:
        raise SystemExit(f"decode anchor expected once, found {s.count(old)}")
    s = s.replace(old, new, 1)
    if "--check-only" not in args:
        p.write_text(s, encoding="utf-8")
    print("Round209 validated" if "--check-only" in args else "Round209 applied")

if __name__ == "__main__":
    main()
# Re-run canonical patched build after restoring Round25 dependency (2026-11-30)
