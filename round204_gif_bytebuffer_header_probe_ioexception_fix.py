#!/usr/bin/env python3
"""Round204: treat a failed ByteBuffer image-header probe as an unknown/non-GIF format."""
from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p088m/p097w/p102g/C0792a.java")
OLD = """    public boolean mo2288b(ByteBuffer byteBuffer, C0647o c0647o) {
        ByteBuffer byteBuffer2 = byteBuffer;
        if (!((Boolean) c0647o.m2285c(C0800i.f4549b)).booleanValue()) {
            if ((byteBuffer2 == null ? ImageHeaderParser.ImageType.UNKNOWN : m.m1979w(this.f4506b, new C0639g(byteBuffer2))) == ImageHeaderParser.ImageType.GIF) {
                return true;
            }
        }
        return false;
    }"""
NEW = """    public boolean mo2288b(ByteBuffer byteBuffer, C0647o c0647o) {
        ByteBuffer byteBuffer2 = byteBuffer;
        if (!((Boolean) c0647o.m2285c(C0800i.f4549b)).booleanValue()) {
            try {
                if ((byteBuffer2 == null ? ImageHeaderParser.ImageType.UNKNOWN : m.m1979w(this.f4506b, new C0639g(byteBuffer2))) == ImageHeaderParser.ImageType.GIF) {
                    return true;
                }
            } catch (java.io.IOException e) {
                if (Log.isLoggable("BufferGifDecoder", 3)) {
                    Log.d("BufferGifDecoder", "Failed to read image header while checking for GIF", e);
                }
                return false;
            }
        }
        return false;
    }"""

def main():
    args = sys.argv[1:]
    root = Path(args[0]) if args and args[0] != "--check-only" else Path(".")
    check_only = "--check-only" in args
    path = root / TARGET
    if not path.is_file():
        raise SystemExit(f"Round204 target not found: {TARGET}")
    source = path.read_text(encoding="utf-8")
    old_count, new_count = source.count(OLD), source.count(NEW)
    if old_count == 1 and new_count == 0:
        pass
    elif old_count == 0 and new_count == 1:
        print("Round204 already applied.")
        return
    else:
        raise SystemExit(f"Round204 stopped safely: expected old=1/new=0 or old=0/new=1; found old={old_count}, new={new_count}")
    if check_only:
        print("Round204 validation passed.")
        return
    path.write_text(source.replace(OLD, NEW, 1), encoding="utf-8")
    print(f"Round204 updated {TARGET}")

if __name__ == "__main__":
    main()
