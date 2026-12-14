# Visuals: الصور والمشاهد

كل ما يُرى في الفيديو قبل المونتاج: توليد الصور، حذف الخلفية، القص والتكبير، والرسوم المتحركة.

## الملفات الجاهزة

| الملف | ماذا يفعل | يحتاج | الصعوبة |
|-------|-----------|-------|---------|
| `remove_background.py` | يحذف خلفية صورة ويجعلها شفافة | `pip install rembg pillow` | 🟢 |
| `resize_batch.sh` | يجهّز مجلد صور كامل لمقاس 1080x1920 | ImageMagick 7 (`magick`) | 🟢 |
| `make_cover.py` | يصنع صورة غلاف بشريط عنوان | `pip install pillow` | 🟢 |
| `gen_image_diffusers.py` | يولّد صورة من وصف نصي | `torch` + `diffusers` | 🔴 |
| `blender_render.sh` | يرندر مشهد Blender إلى MP4 | Blender مثبت | 🔴 |

## الاستعمال

```bash
pip install rembg pillow

# حذف الخلفية
python3 remove_background.py photo.jpg photo_nobg.png

# تجهيز كل الصور لمقاس الريلز
bash resize_batch.sh ./صوري ./جاهز

# غلاف بعنوان
python3 make_cover.py جاهز/1.jpg cover.jpg "عنوان الفيديو"
```

## الأدوات: الرخصة والصعوبة

| الأداة | ماذا تفعل | الرخصة | الصعوبة | الرابط |
|--------|-----------|--------|---------|--------|
| Pillow | معالجة الصور ببايثون | MIT-CMU | 🟢 | https://github.com/python-pillow/Pillow |
| ImageMagick | قص وضغط وتحويل الصور بالأوامر | ImageMagick License (مبنية على Apache-2.0) | 🟢 | https://github.com/ImageMagick/ImageMagick |
| rembg | حذف خلفية الصور | MIT | 🟢 | https://github.com/danielgatis/rembg |
| Upscayl | تكبير الصور بجودة عالية (تطبيق سطح مكتب) | AGPL-3.0 | 🟢 | https://github.com/upscayl/upscayl |
| Motion Canvas | رسوم متحركة بالكود (TypeScript) | MIT | 🟡 | https://github.com/motion-canvas/motion-canvas |
| diffusers | توليد صور بالكود | Apache-2.0 | 🔴 | https://github.com/huggingface/diffusers |
| ComfyUI | توليد صور بواجهة عُقد | GPL-3.0 | 🔴 | https://github.com/comfyanonymous/ComfyUI |
| Blender | ثلاثي الأبعاد وتحريك | GPL-3.0 | 🔴 | https://github.com/blender/blender |

### أدوات تحتاج إعداداً حقيقياً

```bash
# توليد صور بالكود (يحتاج PyTorch، وGPU يجعل الفرق كبيراً)
pip install torch diffusers transformers accelerate
python3 gen_image_diffusers.py "a calm desert at sunrise, cinematic" out.png

# ComfyUI (واجهة عُقد لتوليد الصور)
git clone https://github.com/comfyanonymous/ComfyUI
cd ComfyUI && pip install -r requirements.txt && python main.py

# Motion Canvas (رسوم متحركة بالكود)
npm init @motion-canvas@latest

# Blender من سطر الأوامر (بدون واجهة)
blender -b scene.blend -a
```

**Upscayl** تطبيق سطح مكتب، ليس له سطر أوامر: نزّله من صفحة الإصدارات في المشروع وارفع الصورة داخله.

## ما اختُبر فعلاً

- `remove_background.py`: ✓ حذف الخلفية من صورة اختبار (نزّل موديل 176 ميغا تلقائياً).
- `resize_batch.sh`: ✓ أنتج صوراً 1080x1920.
- `make_cover.py`: ✓ أنتج غلافاً 1080x1920.
- `gen_image_diffusers.py`، `blender_render.sh`، ComfyUI، Motion Canvas، Upscayl: **لم تُختبر** هنا (تحتاج GPU أو برامج كبيرة). الأوامر مأخوذة من توثيق كل مشروع.

## ملاحظات صريحة

- النص العربي داخل الصور (`make_cover.py`) يحتاج خطاً عربياً في نظامك ونسخة Pillow مبنية مع `libraqm`، وإلا قد تظهر الحروف مقطّعة. الطريقة الآمنة: اكتب النص في محرر صور، أو احرقه بالترجمة في FFmpeg.
- الموديلات المفتوحة للصور لها رخصتها الخاصة (تختلف عن رخصة الكود). اقرأ صفحة الموديل قبل أي استعمال تجاري.
