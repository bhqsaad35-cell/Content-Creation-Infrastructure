#!/usr/bin/env bash
# =============================================================
# ماذا يفعل: ينظّف ضجيج الخلفية (مروحة، شارع، همهمة) من تسجيل صوتي.
# يحتاج: ffmpeg  +  pip install deepfilternet  (يجرّ معه PyTorch ≈ 800 ميغا)
# التشغيل:  bash denoise.sh raw.wav clean.wav
# ملاحظة صريحة: لم أستطع اختبار هذا الملف عند كتابة المستودع (تنزيل PyTorch كبير)،
#               الأوامر مأخوذة من توثيق DeepFilterNet. جرّبه واقرأ رسالة الخطأ إن ظهرت.
# الصعوبة: 🟡 يحتاج إعداد (تنزيل ثقيل).
# الرخصة: DeepFilterNet مزدوج الترخيص Apache-2.0 أو MIT.
# =============================================================
set -euo pipefail

IN="${1:?الاستخدام: bash denoise.sh <دخل.wav> <خرج.wav>}"
OUT="${2:?الاستخدام: bash denoise.sh <دخل.wav> <خرج.wav>}"
TMP="$(mktemp -d)"

# DeepFilterNet يعمل على WAV بمعدل 48 كيلوهرتز
ffmpeg -y -i "$IN" -ar 48000 -ac 1 "$TMP/in.wav"
deepFilter "$TMP/in.wav" -o "$TMP"
RESULT="$(find "$TMP" -name '*_DeepFilterNet3.wav' | head -1)"
if [ -z "$RESULT" ]; then
  echo "لم أجد ملف الخرج. تأكد أن الأمر deepFilter يعمل: deepFilter --help"
  exit 1
fi
ffmpeg -y -i "$RESULT" "$OUT"
rm -rf "$TMP"
echo "تم: $OUT"
