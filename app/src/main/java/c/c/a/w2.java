package c.c.a;

/**
 * Compatibility bridge for native code that still resolves the original
 * obfuscated class name c.c.a.w2.
 *
 * JADX renamed the original class to ActivityC1119w2 in Java source, but
 * native code uses the original binary name through JNI Class.forName.
 */
public class w2 extends ActivityC1119w2 {
    // Keep this exact binary name for JNI lookups.
}
