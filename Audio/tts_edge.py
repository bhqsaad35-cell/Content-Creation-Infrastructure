#!/usr/bin/env python3
# =============================================================
# ماذا يفعل: يحوّل نصاً عربياً إلى ملف صوتي MP3 بصوت طبيعي (بدون مفتاح ولا حساب).
# يحتاج: Python 3.9+  +  pip install edge-tts  +  إنترنت وقت التشغيل.
# التشغيل:  python3 tts_edge.py "النص العربي هنا" voice.mp3
# الأصوات المتاحة:  edge-tts --list-voices | grep ar-
# الصعوبة: 🟢 أمسية واحدة.
# الرخصة: المشروع edge-tts مرخّص LGPL-3.0 (ملف واحد MIT). أنت تستعمل الخدمة، لا تعيد بيعها.
# =============================================================
import asyncio
import sys

import edge_tts

VOICE = "ar-EG-SalmaNeural"  # صوت مصري نسائي. للرجل: ar-EG-ShakirNeural
RATE = "+0%"                 # السرعة: "+10%" أسرع، "-10%" أبطأ


async def main() -> None:
    if len(sys.argv) < 2:
        print('الاستخدام: python3 tts_edge.py "النص" [voice.mp3]')
        raise SystemExit(1)
    text = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else "voice.mp3"
    await edge_tts.Communicate(text, VOICE, rate=RATE).save(out)
    print("تم إنشاء الملف الصوتي:", out)


if __name__ == "__main__":
    asyncio.run(main())
