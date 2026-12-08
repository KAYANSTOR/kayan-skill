---
name: adaptive-brand-palette
description: Use when expanding one or more brand colors into accessible light and dark palettes with target contrast ratios, semantic roles, and exportable design tokens. Use Adobe Leonardo as the pinned upstream reference; validate the final palette in the actual UI context and do not use this skill to invent a logo or select fonts.
license: Apache-2.0
---
# Adaptive Brand Palette

## الغرض

توليد لوحة ألوان متكيفة من ألوان العلامة ونسب تباين مستهدفة.

## المدخلات

ألوان العلامة الأساسية، لون/ألوان الخلفية، أدوار الاستخدام، ونسب التباين المطلوبة مثل 3:1 و4.5:1 و7:1.

## المخرجات

درجات ألوان light/dark، semantic tokens بصيغ HEX/CSS، وجدول يوضح نسبة التباين وحالات النجاح والفشل.

## سير العمل

ابدأ من ألوان العلامة المؤكدة. استخدم الاستيفاء المناسب، ثم اختبر النص العادي والكبير وحالات hover وfocus وdisabled في السياق الفعلي. لا تعتبر الناتج حكمًا على دلالة اللون أو جودة الهوية.

## المصدر المثبت

- المصدر: [`adobe-leonardo`](../../../upstream-addons/design-tools/adobe-leonardo/)
- المستودع الأصلي: [GitHub](https://github.com/adobe/leonardo)
- استخدم المصدر كمرجع ثابت؛ لا تشغّل سكربتاته أو تثبّت تبعياته تلقائيًا.

## حدود الاستخدام

هذه المهارة تساعد في الحساب والتنظيم والاقتراح، لكنها لا تعتمد وحدها لاعتماد هوية بصرية أو شعار أو خط. راجع الترخيص وحقوق العلامات التجارية والخطوط قبل إعادة التوزيع أو الاستخدام التجاري.
