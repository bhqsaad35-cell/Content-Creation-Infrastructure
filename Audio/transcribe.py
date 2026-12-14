#!/usr/bin/env python3
# =============================================================
# ماذا يفعل: يستخرج الكلام من ملف صوت أو فيديو ويكتب ملف .srt (ترجمة) وملف .txt.
# يحتاج: pip install faster-whisper  +  أول تشغيل ينزّل الموديل (small ≈ 500 ميغا).
# التشغيل:  python3 transcribe.py voice.mp3            (يخرج voice.srt و voice.txt)
#           python3 transcribe.py reel.mp4 ar           (لغة عربية صريحة)
# الصعوبة: 🟢 أمسية واحدة على CPU (بطيء لكنه يعمل). الكارت الرسومي يسرّعه كثيراً.
# الرخصة: faster-whisper مرخّص MIT.
# =============================================================
import os
import sys
from pathlib import Path

from faster_whisper import WhisperModel

MODEL = os.environ.get("WHISPER_MODEL", "small")   # tiny أسرع وأقل دقة، medium أدق وأبطأ
DEVICE = os.environ.get("WHISPER_DEVICE", "cpu")    # إن عندك كارت إنفيديا: cuda
COMPUTE = os.environ.get("WHISPER_COMPUTE", "int8") # على cuda استعمل float16


def stamp(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main() -> None:
    if len(sys.argv) < 2:
        print("الاستخدام: python3 transcribe.py <ملف صوت أو فيديو> [لغة مثل ar]")
        raise SystemExit(1)
    src = Path(sys.argv[1])
    lang = sys.argv[2] if len(sys.argv) > 2 else None

    model = WhisperModel(MODEL, device=DEVICE, compute_type=COMPUTE)
    segments, info = model.transcribe(str(src), language=lang, vad_filter=True)
    print(f"اللغة المكتشفة: {info.language} ({info.language_probability:.0%})")

    srt_lines, text_lines = [], []
    for i, seg in enumerate(segments, start=1):
        text_lines.append(seg.text.strip())
        srt_lines += [
            str(i),
            f"{stamp(seg.start)} --> {stamp(seg.end)}",
            seg.text.strip(),
            "",
        ]

    srt_path = src.with_suffix(".srt")
    txt_path = src.with_suffix(".txt")
    srt_path.write_text("\n".join(srt_lines), encoding="utf-8")
    txt_path.write_text("\n".join(text_lines) + "\n", encoding="utf-8")
    print("تم:", srt_path, "و", txt_path)


if __name__ == "__main__":
    main()
