---
name: kayan-component-catalog-maintainer
description: أدر كتالوج مكونات Kayan-UI وتوكنزه وسجل مصادره وترحيلاته، واستخرج مكونات متكررة من صفحات أو منتجات إلى سجلات قابلة للتحقق. استخدمها عند إضافة عنصر جديد، تحديث حالة مكوّن، أو تجهيز حزمة مكونات لمستودع التصميم.
---

# Kayan Component Catalog Maintainer

اعتبر `catalog/` السجل القانوني للمكونات، و`tokens/source/tokens.json` المصدر الوحيد للتوكنز. حافظ على IDs ثابتة وتوافق رجعي.

## الإضافة

1. ابحث عن ID مشابه في taxonomy/components/patterns.
2. اختر `kind` الصحيح: `primitive`, `component`, `pattern`, `effect`, أو `template`.
3. سجّل المنصات والحالات والنسخ والدعم (`rtl`, `dark`, `light`, `reduced_motion`, `keyboard`).
4. سجّل `provenance.type` والترخيص و`source_id`; لا تستخدم `kayan-original` لمجرد أن التنفيذ جديد إذا كان مستوحى من مصدر خارجي.
5. أضف مسار التنفيذ وملف العرض ووثيقة الاستخدام، ثم حدّث migration inventory.
6. لا تعدّل الملفات المولدة يدويًا. ولّد CSS/Dart من المصدر بالأداة المعتمدة.

## استخراج RVIOS

استخدم `references/rvios-component-inventory.json` كبداية لمكونات الموقع المركبة. اربط primitives الموجودة مثل button/card/metric-card/adaptive-grid قبل إضافة عناصر جديدة. سجّل العناصر المستنتجة من الموقع كـ`external-reference` أو `kayan-original` فقط بعد إعادة البناء المستقلة.

## بوابة التسليم

تحقق من مخطط JSON، التراخيص، عدم وجود أسرار أو أصول غير موثقة، `git diff --check`، اختبارات Web/Flutter المتأثرة، واختبار RTL وreduced motion. أخرج تقريرًا يتضمن المصدر والترخيص والقرار والملفات والتوكنز والتغطية والحدود.
