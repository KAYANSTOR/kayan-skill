---
name: color-engineering
description: Use when generating, transforming, interpolating, comparing, or auditing colors across RGB, LAB, LCH, Oklab, Oklch, CMYK, WCAG, APCA, and Delta E workflows. Use chroma.js as the pinned upstream reference; keep design judgment and print validation human-reviewed.
license: BSD-3-Clause / Apache-2.0 components
---
# Color Engineering

## الغرض

توفير طبقة حسابية لمعالجة الألوان وتوليد المقاييس ومقارنة العينات.

## المدخلات

ألوان HEX/RGB، فضاء الاستيفاء، عدد الدرجات، الاستخدام، وحدود التباين أو Delta E.

## المخرجات

مقاييس لونية وتدرجات، تحويلات CSS، نتائج WCAG/APCA، وفروق Delta E مع سجل الإعدادات.

## سير العمل

اختر فضاء اللون بناءً على المهمة، وثبّت الإعدادات، ثم افحص التباين في السياق الفعلي واختبر عينات الشاشة والطباعة. راجع تراخيص المكونات المضمنة مثل ColorBrewer قبل إعادة التوزيع.

## المصدر المثبت

- المصدر: [`gka-chroma.js`](../../../upstream-addons/design-tools/gka-chroma.js/)
- المستودع الأصلي: [GitHub](https://github.com/gka/chroma.js)
- استخدم المصدر كمرجع ثابت؛ لا تشغّل سكربتاته أو تثبّت تبعياته تلقائيًا.

## حدود الاستخدام

هذه المهارة تساعد في الحساب والتنظيم والاقتراح، لكنها لا تعتمد وحدها لاعتماد هوية بصرية أو شعار أو خط. راجع الترخيص وحقوق العلامات التجارية والخطوط قبل إعادة التوزيع أو الاستخدام التجاري.
