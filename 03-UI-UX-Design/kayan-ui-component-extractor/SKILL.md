---
name: kayan-ui-component-extractor
description: استخرج مكونات UI والأنماط والحركات من موقع أو مستودع إلى Kayan-UI وفق عقد AGENT_EXTRACTION_CONTRACT، مع فصل المؤكد عن المستنتج وفحص الترخيص والتكرار والتوكنز. استخدمها عند تحويل مرجع بصري إلى مكونات Web أو Flutter قابلة لإعادة الاستخدام.
---

# Kayan UI Component Extractor

اتبع عقد `docs/AGENT_EXTRACTION_CONTRACT.md` حرفيًا. لا تعتبر صفحة أو لقطة شاشة مصدرًا للكود؛ استخرج السلوك والمبدأ وأعد بناء التنفيذ بشكل أصلي.

## المدخلات

سجّل: المصدر والرابط والنسخة/التاريخ، نوع العنصر، المطلوب، المنصات، القيود، ومستوى المطابقة. صنّف كل ملاحظة إلى `observed`, `inferred`, أو `proposed`.

## خطوات الاستخراج

1. افحص الترخيص. إذا كان Proprietary أو Unknown فلا تنسخ الكود أو الأصول أو النصوص؛ أعد البناء من الصفر مع `external-reference` و`inspired-by`.
2. افحص `catalog/components.json`, `component-taxonomy.json`, و`patterns.json` للتكرار قبل إنشاء ID جديد.
3. أنشئ جدول token mapping للقيم البصرية والحركة. أضف التوكن المصدر أولًا ثم ولّد الملفات المشتقة.
4. صمّم API واضحًا دون نصوص صلبة، مع RTL وdark/light وkeyboard وreduced motion.
5. نفّذ على Web و/أو Flutter داخل المسارات القائمة. لا تضف تبعية جديدة دون توثيقها وترخيصها.
6. أضف Storybook أو Showcase، واختبارات للحالات الحرجة والتفاعل والاتجاه RTL.
7. حدّث الكتالوج وسجل المصدر والهجرة، ثم شغّل بوابة التحقق وراجع diff والملفات غير المقصودة.

## قالب قرار

لكل عنصر أخرج: ID، النية، anatomy، props، variants، states، token mapping، accessibility، platforms، implementation path، showcase path، source/license، وما لم يُنقل ولماذا.

## قاعدة الجودة

فضّل توسيع مكوّن موجود على إنشاء مكرر. لا تعتبر وجود ملف اختبار دليلًا على نجاح الاختبار؛ سجّل الأمر والنتيجة والعائق الحقيقي إن وجد.
