package c.c.a;

import android.os.Bundle;
import b.b.c.j;

/* JADX INFO: renamed from: c.c.a.w2 */
/* JADX INFO: loaded from: classes.dex */
public class ActivityC1119w2 extends j {
    @Override // b.b.c.j, p006b.p056m.p057b.ActivityC0459e, androidx.activity.ComponentActivity, p006b.p032h.p033b.ActivityC0361g, android.app.Activity
    public void onCreate(Bundle bundle) {
        super.onCreate(bundle);
        C0973s2.f4898a.add(this);
    }

    @Override // b.b.c.j, p006b.p056m.p057b.ActivityC0459e, android.app.Activity
    public void onDestroy() {
        super.onDestroy();
        C0973s2.f4898a.remove(this);
    }
}
