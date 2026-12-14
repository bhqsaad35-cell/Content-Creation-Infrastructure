# Audio: الصوت

هذا المجلد يغطي ثلاث خطوات: **نص ← صوت**، ثم **تنظيف الصوت**، ثم **صوت ← نص** (للترجمة).

## الملفات الجاهزة

| الملف | ماذا يفعل | يحتاج | الصعوبة |
|-------|-----------|-------|---------|
| `tts_edge.py` | يحوّل نصاً عربياً إلى MP3 بصوت طبيعي | `pip install edge-tts` + إنترنت | 🟢 |
| `clean_audio.sh` | يوحّد مستوى الصوت ويحوّله M4A | `ffmpeg` + `pip install ffmpeg-normalize` | 🟢 |
| `transcribe.py` | يستخرج النص ويكتب `.srt` و `.txt` | `pip install faster-whisper` | 🟢 |
| `denoise.sh` | يزيل ضجيج الخلفية | `pip install deepfilternet` | 🟡 |
| `requirements.txt` | تثبيت كل ما سبق | لا شيء | لا شيء |

التثبيت مرة واحدة:

```bash
pip install -r requirements.txt
```

## الاستعمال

```bash
# 1) نص إلى صوت (صوت مصري نسائي)
python3 tts_edge.py "أهلاً بكم، هذا اختبار الصوت" voice.mp3

# قائمة الأصوات العربية المتاحة
edge-tts --list-voices | grep ar-

# 2) تنظيف مستوى الصوت
bash clean_audio.sh voice.mp3 voice_clean.m4a

# 3) استخراج النص والترجمة
python3 transcribe.py voice_clean.m4a ar
```

## الأدوات: الرخصة والصعوبة

| الأداة | ماذا تفعل | الرخصة | الصعوبة | الرابط |
|--------|-----------|--------|---------|--------|
| edge-tts | تحويل نص إلى كلام (خدمة Edge المجانية، بلا مفتاح) | LGPL-3.0 (ملف واحد MIT) | 🟢 | https://github.com/rany2/edge-tts |
| faster-whisper | تحويل كلام إلى نص، سريع على CPU | MIT | 🟢 | https://github.com/SYSTRAN/faster-whisper |
| ffmpeg-normalize | توحيد مستوى الصوت (LUFS) | MIT | 🟢 | https://github.com/slhck/ffmpeg-normalize |
| WhisperX | توقيت دقيق لكل كلمة (ممتاز للترجمة) | BSD-2-Clause | 🟡 | https://github.com/m-bain/whisperX |
| DeepFilterNet | إزالة ضجيج الخلفية | Apache-2.0 أو MIT | 🟡 | https://github.com/Rikorose/DeepFilterNet |
| Demucs | فصل الصوت عن الموسيقى | MIT | 🟡 | https://github.com/adefossez/demucs |
| Piper | كلام بلا إنترنت (يعمل دون اتصال) | GPL-3.0 | 🟡 | https://github.com/OHF-Voice/piper1-gpl |

### أوامر الأدوات الاختيارية

```bash
# WhisperX: توقيت لكل كلمة (يكتب .srt و .txt بجانب الملف)
pip install whisperx
whisperx --language ar voice.mp3

# Demucs: فصل الغناء عن الموسيقى (ينتج separated/htdemucs/<اسم>/vocals.wav)
pip install demucs
demucs --two-stems=vocals song.mp3

# Piper: كلام بلا إنترنت (نزّل ملف الصوت .onnx من صفحة المشروع أولاً)
pip install piper-tts
echo "نص عربي" | piper -m ar_JO-kareem-medium.onnx -f out.wav
```

## ما اختُبر فعلاً

- `tts_edge.py`: ✓ أنتج ملف MP3 عربياً مدته 5.1 ثانية.
- `clean_audio.sh`: ✓ عمل، مع تحذير طبيعي عن `true peak` (يمكن تجاهله).
- `transcribe.py`: ✓ عمل بموديل `tiny` في الاختبار؛ القالب يستعمل `small` (أدق وأبطأ).
- `denoise.sh`، WhisperX، Demucs، Piper: **لم تُختبر** في بيئة كتابة المستودع (تنزيلات ثقيلة). الأوامر مأخوذة من توثيق كل مشروع.

## ملاحظات صريحة

- `edge-tts` يحتاج إنترنت وقت التشغيل (يستعمل خدمة مايكروسوفت). لا يحتاج مفتاحاً ولا حساباً.
- لا يوجد هنا أي أداة مدفوعة أو نسخة تجريبية.
