# البنية التحتية لصناعة المحتوى

مستودع واحد يجمع كل ما تحتاجه لصناعة فيديو قصير (ريلز / شورتس / تيك توك) من الفكرة إلى الملف النهائي،
بأدوات **مجانية ومفتوحة المصدر فقط**. كل أداة هنا تحقّقتُ من وجودها على GitHub، ومن أنها ما زالت تُصان،
ومن رخصتها. لا يوجد اشتراك، ولا نسخة تجريبية، ولا رابط إحالة.

## لمن هذا المستودع

لمن يبدأ من الصفر. لا تحتاج خبرة برمجية، لكنك ستكتب أوامر في نافذة طرفية (Terminal).
كل ملف قالب يبدأ بتعليق يقول: ماذا يفعل، ماذا يحتاج، وكيف تشغّله.

## كيف يعمل الخط

```
فكرة  →  سكربت  →  صوت  →  تنظيف الصوت  →  ترجمة (.srt)
                                              ↓
        ملف نهائي MP4  ←  حرق الترجمة  ←  تجميع الصور مع الصوت
```

| المرحلة | المجلد | ما يحدث فيها | الأداة الأساسية |
|---------|--------|---------------|------------------|
| 1. الفكرة والنص | `Scripts` | تختار فكرة، تبحث، تكتب السكربت | قوالب جاهزة (+ Ollama اختياري) |
| 2. الصوت | `Audio` | نص إلى كلام، ثم توحيد مستوى الصوت | edge-tts، ffmpeg-normalize |
| 3. الترجمة | `Audio` | صوت إلى نص + ملف `.srt` | faster-whisper |
| 4. الصور والمشاهد | `Visuals` | قص، حذف خلفية، توليد صور | rembg، ImageMagick، Pillow |
| 5. التجميع | `Video_Automation` | صور + صوت + ترجمة = MP4 | MoviePy، FFmpeg |

## الطريقة السريعة: أمر واحد

بعد تثبيت المكتبات مرة واحدة، يمكنك تشغيل الخط كله بأمر واحد:

```bash
bash pipeline.sh Scripts/script_example.txt مجلد_الصور
```

ينتج `final_subs.mp4` مباشرة: صوت مولّد، مستوى صوت موحّد، ترجمة عربية، صور مقصوصة 1080x1920، وترجمة محروقة.
الملفات الوسيطة تبقى في مجلد `work/`.

## قبل أن تبدأ: ثلاث أدوات على جهازك

| الأداة | ويندوز | ماك | أوبونتو/لينكس |
|--------|--------|-----|----------------|
| Python 3.10+ | من python.org | `brew install python` | `sudo apt install python3 python3-pip python3-venv` |
| FFmpeg | `winget install ffmpeg` | `brew install ffmpeg` | `sudo apt install ffmpeg` |
| ImageMagick | `winget install ImageMagick.ImageMagick` | `brew install imagemagick` | `sudo apt install imagemagick` |

للتأكد أنها مثبتة:

```bash
python3 --version
ffmpeg -version
magick -version
```

## التثبيت مرة واحدة

من جذر المستودع:

```bash
python3 -m venv .venv
source .venv/bin/activate          # على ويندوز: .venv\Scripts\activate
pip install -r Audio/requirements.txt -r Video_Automation/requirements.txt
pip install rembg pillow           # لمجلد Visuals
```

## أو خطوة بخطوة (تفهم ما يحدث)

لكل فيديو جديد:

```bash
# 1) النص إلى صوت (صوت مصري نسائي)
python3 Audio/tts_edge.py "$(cat script.txt)" voice.mp3

# 2) توحيد مستوى الصوت
bash Audio/clean_audio.sh voice.mp3 voice_clean.m4a

# 3) استخراج الترجمة
python3 Audio/transcribe.py voice_clean.m4a ar

# 4) تجهيز الصور لمقاس الريلز (يحتاج ImageMagick)
bash Visuals/resize_batch.sh صوري جاهز

# 5) تجميع الفيديو ثم حرق الترجمة
python3 Video_Automation/assemble.py voice_clean.m4a final.mp4 جاهز/*.jpg
bash Video_Automation/burn_subtitles.sh final.mp4 voice_clean.srt final_subs.mp4
```

النتيجة: ملف `final_subs.mp4` بمقاس 1080x1920، صوت AAC، ترجمة عربية محروقة.

## المجلدات

- **[`Scripts`](Scripts/README.md)**: قوالب الفكرة والبحث والسكربت، وأداة توليد مسودة بموديل محلي.
- **[`Audio`](Audio/README.md)**: تحويل النص إلى كلام، تنظيف الصوت، تحويل الكلام إلى نص.
- **[`Visuals`](Visuals/README.md)**: الصور: حذف الخلفية، القص والتكبير، توليد الصور، Blender والرسوم.
- **[`Video_Automation`](Video_Automation/README.md)**: المونتاج البرمجي، حذف السكتات، الترجمة، التجميع.

## كل الأدوات في جدول واحد

| الأداة | المجلد | ماذا تفعل | الرخصة | الصعوبة |
|--------|--------|-----------|--------|---------|
| FFmpeg | Video_Automation | المحرّك الأساسي لكل عمليات الصوت والفيديو | LGPL-2.1+ | 🟢 |
| MoviePy | Video_Automation | مونتاج ببايثون | MIT | 🟢 |
| auto-editor | Video_Automation | حذف السكتات تلقائياً | Unlicense | 🟢 |
| edge-tts | Audio | تحويل نص إلى كلام | LGPL-3.0 | 🟢 |
| faster-whisper | Audio | تحويل كلام إلى نص | MIT | 🟢 |
| ffmpeg-normalize | Audio | توحيد مستوى الصوت | MIT | 🟢 |
| WhisperX | Audio | توقيت دقيق لكل كلمة | BSD-2-Clause | 🟡 |
| DeepFilterNet | Audio | إزالة ضجيج الخلفية | Apache-2.0 أو MIT | 🟡 |
| Demucs | Audio | فصل الصوت عن الموسيقى | MIT | 🟡 |
| Piper | Audio | كلام بلا إنترنت | GPL-3.0 | 🟡 |
| Pillow | Visuals | معالجة الصور ببايثون | MIT-CMU | 🟢 |
| ImageMagick | Visuals | قص وضغط الصور بالأوامر | ImageMagick License (Apache-2.0) | 🟢 |
| rembg | Visuals | حذف خلفية الصور | MIT | 🟢 |
| Upscayl | Visuals | تكبير الصور (تطبيق سطح مكتب) | AGPL-3.0 | 🟢 |
| Motion Canvas | Visuals | رسوم متحركة بالكود | MIT | 🟡 |
| diffusers | Visuals | توليد صور بالكود | Apache-2.0 | 🔴 |
| ComfyUI | Visuals | توليد صور بواجهة عُقد | GPL-3.0 | 🔴 |
| Blender | Visuals | ثلاثي الأبعاد وتحريك | GPL-3.0 | 🔴 |
| Ollama | Scripts | موديل لغوي محلي للأفكار والنصوص | MIT | 🟡 |
| Fabric | Scripts | قوالب أوامر للبحث والتلخيص | MIT | 🟢 |

### مفتاح الصعوبة

- 🟢 **أمسية واحدة**: تثبيت بأمر واحد، ويعمل على CPU.
- 🟡 **يحتاج إعداداً**: تنزيل كبير، أو خطوة إضافية، أو ملف موديل.
- 🔴 **يحتاج إعداداً حقيقياً**: GPU أو برنامج كبير أو وقت تعلّم.

## ما اختُبر فعلاً

اختُبرت هذه القوالب فعلياً (على Linux، بلا GPU) وأنتجت ملفات حقيقية:

- `Audio/tts_edge.py` → صوت عربي MP3 (5.1 ثانية).
- `Audio/clean_audio.sh` → صوت موحّد المستوى M4A.
- `Audio/transcribe.py` → ملف `.srt` و `.txt` بالعربية.
- `Visuals/remove_background.py` → PNG بخلفية شفافة.
- `Visuals/resize_batch.sh` → صور 1080x1920.
- `Visuals/make_cover.py` → غلاف 1080x1920.
- `Video_Automation/assemble.py` → MP4 عمودي (h264 + aac).
- `Video_Automation/burn_subtitles.sh` → ترجمة عربية محروقة داخل الفيديو.
- `pipeline.sh` → شغّل الخط كاملاً من ملف نص + مجلد صور، فأنتج فيديو مدته 37.1 ثانية (1080x1920، h264 + aac، ترجمة عربية محروقة). راجعتُ إطارين منه بالعين: الترجمة العربية تظهر موصولة الحروف وواضحة.

**لم تُختبر** (وتحتاج GPU أو تنزيلاً كبيراً أو برنامجاً خارجياً): `cut_silence.sh` (يحتاج نظاماً أحدث من بيئة الاختبار)،
`denoise.sh`، WhisperX، Demucs، Piper، `generate_outline.py`، Fabric، `gen_image_diffusers.py`،
ComfyUI، Motion Canvas، Blender، Upscayl. الأوامر في تلك الملفات مأخوذة من توثيق كل مشروع، مكتوبة كما هي.

## عن الرخص: ماذا تعني لك عملياً

- **MIT / Apache-2.0 / BSD / MIT-CMU / Unlicense**: استعمل وعدّل ووزّع بحرية، مع حفظ حق المؤلف.
- **LGPL-2.1 / LGPL-3.0** (FFmpeg، edge-tts): استعملها كما هي في مشاريعك بحرية. القيد يظهر فقط إن عدّلت المكتبة نفسها ووزّعتها.
- **GPL-3.0** (Blender، ComfyUI، Piper): إنتاج فيديوهاتك بها ملكك بالكامل. القيد يخص توزيع البرنامج المعدّل.
- **AGPL-3.0** (Upscayl): إن قدّمت خدمة على شبكة مبنية على الكود المعدّل، يجب أن تنشر الكود.
- **رخصة الموديل** تختلف عن رخصة الكود: الموديلات (Stable Diffusion وأمثالها) لها شروطها، اقرأ صفحتها قبل الاستعمال التجاري.

## ما لن تجده هنا

- لا أدوات مدفوعة، ولا نسخ تجريبية، ولا خدمات بمفتاح مدفوع.
- لا شيء يعمل بلا إنترنت في كل الحالات: `edge-tts` يحتاج اتصالاً وقت التشغيل (Piper بديل يعمل بلا إنترنت).
- لا مكتبات ميتة: كل رابط هنا تحقّقتُ منه، وحُذفت المشاريع المتوقفة أو ذات رخصة بحثية غير صالحة للنشر.

## تحديث نسختك

```bash
git pull
```

---

هذا المستودع مِلكك: أضف إليه ما يخدم خطك، واحذف ما لا تستعمله. الملفات القصيرة أوضح من الطويلة.
