# Video_Automation: التجميع والمونتاج

هنا يُصنع الفيديو نفسه: قصّ السكتات، تجميع الصور مع الصوت، وحرق الترجمة، ثم ملف MP4 نهائي.

## الملفات الجاهزة

| الملف | ماذا يفعل | يحتاج | الصعوبة |
|-------|-----------|-------|---------|
| `cut_silence.sh` | يحذف فترات السكوت تلقائياً | `ffmpeg` + `pip install auto-editor` | 🟢 |
| `assemble.py` | يبني فيديو 1080x1920 من صور + صوت | `pip install moviepy` | 🟢 |
| `burn_subtitles.sh` | يحرق ملف `.srt` داخل الفيديو | `ffmpeg` فقط | 🟢 |
| `requirements.txt` | تثبيت مكتبات المجلد | لا شيء | لا شيء |

```bash
pip install -r requirements.txt
```

## الخط الكامل (من صوت إلى فيديو نهائي)

```bash
# 1) احذف السكتات (اختياري لكنه يحسّن الإيقاع كثيراً)
bash cut_silence.sh raw.mp4 fast.mp4

# 2) اجمع الصور مع الصوت في فيديو عمودي
python3 assemble.py voice_clean.m4a final.mp4 images/1.jpg images/2.jpg images/3.jpg

# 3) اخرج الترجمة من الصوت (من مجلد Audio)
python3 ../Audio/transcribe.py voice_clean.m4a ar

# 4) احرق الترجمة داخل الفيديو
bash burn_subtitles.sh final.mp4 voice_clean.srt final_subs.mp4
```

النتيجة: `final_subs.mp4` بمقاس 1080x1920 وصوت AAC وترجمة عربية محروقة.

## الأدوات: الرخصة والصعوبة

| الأداة | ماذا تفعل | الرخصة | الصعوبة | الرابط |
|--------|-----------|--------|---------|--------|
| FFmpeg | المحرّك الأساسي لكل عمليات الصوت والصورة | LGPL-2.1+ | 🟢 | https://github.com/FFmpeg/FFmpeg |
| MoviePy | مونتاج ببايثون (قص، دمج، نصوص) | MIT | 🟢 | https://github.com/Zulko/moviepy |
| auto-editor | حذف السكتات تلقائياً | Unlicense (بلا قيود) | 🟢 | https://github.com/WyattBlue/auto-editor |

## ما اختُبر فعلاً

- `assemble.py`: ✓ أنتج فيديو 1080x1920 مدته 5.2 ثانية (h264 + aac) من 3 صور وصوت.
- `burn_subtitles.sh`: ✓ حرق ترجمة عربية داخل الفيديو.
- `cut_silence.sh`: **لم يعمل في بيئة الاختبار**: الملف التنفيذي لـ auto-editor يحتاج `glibc 2.38` والنظام هنا أقدم. على Ubuntu 24.04 أو ماك أو ويندوز يعمل عادة. إن ظهرت لك نفس الرسالة، استعمل FFmpeg مباشرة أو حدّث النظام.

## حِيل عملية

- **خط عربي في الترجمة:** إن ظهرت الحروف مقطّعة، ثبّت خطاً عربياً (مثل Cairo أو Amiri) واستعمله: `FONT=Cairo bash burn_subtitles.sh ...`.
- **مدة كل صورة:** `assemble.py` يقسّم مدة الصوت بالتساوي. لمشهد أطول، كرّر اسم الصورة في الأمر.
- **ملف بترجمة منفصلة** (يمكن إطفاؤها في المشغّل): انظر آخر سطر داخل `burn_subtitles.sh`.
