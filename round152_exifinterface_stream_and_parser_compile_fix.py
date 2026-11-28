#!/usr/bin/env python3
"""Round152: repair ExifInterface stream contracts and decompiler control-flow defects."""
from pathlib import Path
import argparse

STAGGERED = Path("app/src/main/java/androidx/recyclerview/widget/StaggeredGridLayoutManager.java")
EXIF = Path("app/src/main/java/p006b/p054l/p055a/C0449a.java")

def replace_once(source, old, new, label):
    if source.count(new) == 1:
        return source
    if source.count(old) != 1:
        raise SystemExit(f"Expected exactly one {label} anchor")
    return source.replace(old, new, 1)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    root = Path(args.root)
    staggered_path = root / STAGGERED
    exif_path = root / EXIF
    if not staggered_path.is_file() or not exif_path.is_file():
        raise SystemExit("Missing Round152 target source")

    staggered_original = staggered_path.read_text(encoding="utf-8")
    staggered = staggered_original
    method_start = staggered.find("public final void m679p1(")
    if method_start < 0:
        raise SystemExit("Missing m679p1 method")
    method_end = staggered.find("\n    /* JADX INFO: renamed from:", method_start)
    if method_end < 0:
        method_end = len(staggered)
    method = staggered[method_start:method_end]
    if method.count("        boolean z2;") != 1:
        raise SystemExit("Expected original m679p1 z2 declaration")
    method = method.replace("        boolean z2 = false;\n        boolean z5 =", "        boolean z5 =", 1)
    method = method.replace("        boolean z2;", "        boolean z2 = false;", 1)
    staggered = staggered[:method_start] + method + staggered[method_end:]

    original = exif_path.read_text(encoding="utf-8")
    source = original

    # The nested TIFF stream adapter implements DataInput/InputStream; its delegates
    # legitimately propagate IOException and the constructor's available() call does too.
    source = replace_once(source, "public b(InputStream inputStream) {",
                          "public b(InputStream inputStream) throws IOException {", "Exif stream constructor")
    source = replace_once(source, "public b(byte[] bArr) {", "public b(byte[] bArr) throws IOException {", "Exif byte-array stream constructor")
    signatures = [
        ("public long m1701a() {", "public long m1701a() throws IOException {"),
        ("public int available() {", "public int available() throws IOException {"),
        ("public int read() {", "public int read() throws IOException {"),
        ("public boolean readBoolean() {", "public boolean readBoolean() throws IOException {"),
        ("public byte readByte() throws EOFException {", "public byte readByte() throws IOException {"),
        ("public char readChar() {", "public char readChar() throws IOException {"),
        ("public double readDouble() {", "public double readDouble() throws IOException {"),
        ("public float readFloat() {", "public float readFloat() throws IOException {"),
        ("public int readUnsignedByte() {", "public int readUnsignedByte() throws IOException {"),
        ("public String readUTF() {", "public String readUTF() throws IOException {"),
        ("public int skipBytes(int i) {", "public int skipBytes(int i) throws IOException {"),
    ]
    for old, new in signatures:
        source = replace_once(source, old, new, old)

    # m1707e and m1710h catch parser failures internally and expose no checked Throwable.
    source = source.replace("public double m1707e(ByteOrder byteOrder) throws Throwable {",
                            "public double m1707e(ByteOrder byteOrder) {", 1)
    # m1710h's outer Throwable cleanup used a never-assigned InputStream local.
    source = replace_once(source, "            InputStream inputStream;\n", "            InputStream inputStream = null;\n", "m1710h inputStream local")
    source = source.replace("public Object m1710h(ByteOrder byteOrder) throws Throwable {",
                            "public Object m1710h(ByteOrder byteOrder) {", 1)
    m_start = source.find("        public Object m1710h(ByteOrder byteOrder) {")
    m_end = source.find("        public String toString()", m_start)
    if m_start < 0 or m_end < 0:
        raise SystemExit("Missing m1710h method boundaries")
    m = source[m_start:m_end]
    m = m.replace("throw th;", "throw new RuntimeException(th);")
    m = m.replace("throw th2;", "throw new RuntimeException(th2);")
    m = m.replace("""            } catch (IOException e16) {
                e = e16;
                bVar = null;
            } catch (Throwable th2) {""", """            } catch (Throwable th2) {""")

    m = m.replace("""                if (inputStream2 != null) {
                    inputStream2.close();
                }""", """                if (inputStream2 != null) {
                    try {
                        inputStream2.close();
                    } catch (IOException closeError) {
                        Log.e("ExifInterface", "IOException occurred while closing InputStream", closeError);
                    }
                }""")
    source = source[:m_start] + m + source[m_end:]
    source = replace_once(source, "                                            if (this.f2920c[i] != bArr[i]) {\n                                                z = false;\n                                            } else {",
                          "                                            if (this.f2920c[i] != bArr[i]) {\n                                                z = false;\n                                                break;\n                                            } else {", "ASCII prefix comparison break")
    # Return null after the outer IOException cleanup path in m1710h.
    marker = """            } catch (Throwable th2) {
                th = th2;
                if (inputStream2 != null) {
                    try {
                        inputStream2.close();
                    } catch (IOException closeError) {
                        Log.e("ExifInterface", "IOException occurred while closing InputStream", closeError);
                    }
                }
                throw new RuntimeException(th);
            }
        }

        public String toString()"""
    replacement = """            } catch (Throwable th2) {
                th = th2;
                if (inputStream2 != null) {
                    try {
                        inputStream2.close();
                    } catch (IOException closeError) {
                        Log.e("ExifInterface", "IOException occurred while closing InputStream", closeError);
                    }
                }
                throw new RuntimeException(th);
            }
            return null;
        }

        public String toString()"""
    source = replace_once(source, marker, replacement, "m1710h terminal return")

    # Methods that only wrap m1710h convert parser failures to unchecked failures,
    # preserving the original API's no-checked-exception contract.
    parser_call_old = "            Object objM1710h = m1710h(byteOrder);"
    parser_call_new = """            Object objM1710h;
            try {
                objM1710h = m1710h(byteOrder);
            } catch (Throwable th) {
                throw new RuntimeException(th);
            }"""
    def patch_method(text, signature, end_marker, label):
        start = text.find(signature)
        end = text.find(end_marker, start + len(signature))
        if start < 0 or end < 0:
            raise SystemExit(f"Missing {label} method boundary")
        method = text[start:end]
        method = replace_once(method, parser_call_old, parser_call_new, label)
        method = method.replace(" throws Throwable {", " {", 1)
        return text[:start] + method + text[end:]
    source = patch_method(source,
        "        public int m1708f(ByteOrder byteOrder) throws Throwable {",
        "        public String m1709g(ByteOrder byteOrder) throws Throwable {", "m1708f")
    source = patch_method(source,
        "        public String m1709g(ByteOrder byteOrder) throws Throwable {",
        "        public Object m1710h(ByteOrder byteOrder) {", "m1709g")

    # Constructor's map initialization cannot throw IOException; remove the impossible catch.
    old_init = """        for (int i = 0; i < f2875U.length; i++) {
            try {
                try {
                    this.f2898e[i] = new HashMap<>();
                } catch (Throwable th) {
                    m1678a();
                    if (f2884q) {
                        m1694s();
                    }
                    throw th;
                }
            } catch (IOException e2) {
                boolean z2 = f2884q;
                if (z2) {
                    Log.w("ExifInterface", "Invalid image: ExifInterface got an unsupported image format file(ExifInterface supports JPEG and some RAW image formats only) or a corrupted JPEG file to ExifInterface.", e2);
                }
                m1678a();
                if (!z2) {
                    return;
                }
            }
        }"""
    new_init = """        for (int i = 0; i < f2875U.length; i++) {
            try {
                this.f2898e[i] = new HashMap<>();
            } catch (Throwable th) {
                m1678a();
                if (f2884q) {
                    m1694s();
                }
                throw new RuntimeException(th);
            }
        }"""
    source = replace_once(source, old_init, new_init, "Exif constructor map initialization")

    # Convert the format-detection and tag-reading Throwable paths to the declared IOException API.
    source = replace_once(source, "            this.f2896c = m1683h(bufferedInputStream);",
                          """            try {
                this.f2896c = m1683h(bufferedInputStream);
            } catch (Throwable th) {
                throw th instanceof IOException ? (IOException) th : new IOException(th);
            }""", "Exif format detection exception bridge")

    old_parse = """        if (!this.f2897d) {
            switch (this.f2896c) {"""
    new_parse = """        try {
        if (!this.f2897d) {
            switch (this.f2896c) {"""
    source = replace_once(source, old_parse, new_parse, "Exif parser switch start")
    old_parse_end = """        m1698w(bVar);
        m1678a();"""
    new_parse_end = """        m1698w(bVar);
        } catch (Throwable th) {
            throw th instanceof IOException ? (IOException) th : new IOException(th);
        }
        m1678a();"""
    source = replace_once(source, old_parse_end, new_parse_end, "Exif parser switch end")

    # Initialize decompiler-lost branch locals to neutral parser states.
    source = replace_once(source, "        boolean z3;\n        b bVar3;", "        boolean z3 = false;\n        b bVar3;", "m1683h z3")
    source = replace_once(source, "        boolean z4;\n        b bVar5;", "        boolean z4 = false;\n        b bVar5;", "m1683h z4")
    source = replace_once(source, "        boolean z5;\n        int i;", "        boolean z5 = false;\n        int i;", "m1683h z5")
    source = replace_once(source, "        boolean z7;\n        b bVar7;", "        boolean z7 = false;\n        b bVar7;", "m1683h z7")

    # Remove duplicated consecutive break instructions left by JADX.
    import re
    source = re.sub(r"(?m)^(\s*)break;\n\s*break;\s*$", r"\1break;", source)

    # Initialize decompiled locals in the TIFF directory and preview parsers.
    source = replace_once(source, "        int[] iArr;\n        long j;", "        int[] iArr;\n        long j = 0L;", "m1684i preview parser j")
    source = replace_once(source, "        short s;\n        short s2;\n        boolean z;\n        long j;\n        boolean z2;",
                          "        short s = 0;\n        short s2 = 0;\n        boolean z = false;\n        long j = 0L;\n        boolean z2 = false;", "TIFF directory locals")
    source = source.replace("        int unsignedShort;\n", "        int unsignedShort = 0;\n")

    if "boolean z2;" in method:
        raise SystemExit("Round152 m679p1 z2 remains uninitialized")
    if "int unsignedShort;\n" in source:
        raise SystemExit("Round152 unsignedShort locals remain uninitialized")
    if args.check_only:
        print(f"Round152 validation passed: {STAGGERED} and {EXIF}")
        return
    if staggered != staggered_original:
        backup = staggered_path.with_suffix(staggered_path.suffix + ".round152.bak")
        if not backup.exists():
            backup.write_text(staggered_original, encoding="utf-8")
        staggered_path.write_text(staggered, encoding="utf-8")
    if source != original:
        backup = exif_path.with_suffix(exif_path.suffix + ".round152.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        exif_path.write_text(source, encoding="utf-8")
    print("Round152 applied")

if __name__ == "__main__":
    main()
