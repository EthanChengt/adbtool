#!/usr/bin/env python3
"""Round205: contain checked image-header/decode IO failures in the stream GIF adapter."""
from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p088m/p097w/p102g/C0801j.java")
OLD_DECODE = """        return this.f4551b.mo2287a(ByteBuffer.wrap(byteArray), i, i2, c0647o);"""
NEW_DECODE = """        try {
            return this.f4551b.mo2287a(ByteBuffer.wrap(byteArray), i, i2, c0647o);
        } catch (IOException e2) {
            if (Log.isLoggable("StreamGifDecoder", 5)) {
                Log.w("StreamGifDecoder", "Error decoding GIF data from stream", e2);
            }
            return null;
        }"""
OLD_HEADER = """    public boolean mo2288b(InputStream inputStream, C0647o c0647o) {
        return !((Boolean) c0647o.m2285c(C0800i.f4549b)).booleanValue() && m.m1978v(this.f4550a, inputStream, this.f4552c) == ImageHeaderParser.ImageType.GIF;
    }"""
NEW_HEADER = """    public boolean mo2288b(InputStream inputStream, C0647o c0647o) {
        if (((Boolean) c0647o.m2285c(C0800i.f4549b)).booleanValue()) {
            return false;
        }
        try {
            return m.m1978v(this.f4550a, inputStream, this.f4552c) == ImageHeaderParser.ImageType.GIF;
        } catch (IOException e) {
            if (Log.isLoggable("StreamGifDecoder", 5)) {
                Log.w("StreamGifDecoder", "Error reading image header from stream", e);
            }
            return false;
        }
    }"""

def main():
    args = sys.argv[1:]
    root = Path(args[0]) if args and args[0] != "--check-only" else Path(".")
    check_only = "--check-only" in args
    path = root / TARGET
    if not path.is_file():
        raise SystemExit(f"Round205 target not found: {TARGET}")
    source = path.read_text(encoding="utf-8")
    pairs = ((OLD_DECODE, NEW_DECODE), (OLD_HEADER, NEW_HEADER))
    pending = []
    for old, new in pairs:
        oc, nc = source.count(old), source.count(new)
        if oc == 1 and nc == 0:
            pending.append((old, new))
        elif oc == 0 and nc == 1:
            continue
        else:
            raise SystemExit(f"Round205 stopped safely: expected old=1/new=0 or old=0/new=1; found old={oc}, new={nc}")
    if check_only:
        print(f"Round205 validation passed; {len(pending)} replacements pending.")
        return
    for old, new in pending:
        source = source.replace(old, new, 1)
    path.write_text(source, encoding="utf-8")
    print(f"Round205 applied {len(pending)} checked-IOException handlers to {TARGET}")

if __name__ == "__main__":
    main()
