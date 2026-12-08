---
name: semantic-color-system
description: Use when building a structured UI color system from a brand accent, neutral scale, and semantic states such as success, warning, error, surfaces, borders, and text. Use Radix Colors as the pinned upstream reference and preserve its accessibility-oriented role mapping.
license: MIT
---
# Semantic Color System

## الغرض

بناء نظام ألوان دلالي يربط درجات اللون بأدوار الواجهة.

## المدخلات

لون العلامة، الاستخدامات، السمة الفاتحة/الداكنة، وحالات النص والسطح والحدود والتنبيه.

## المخرجات

accent/gray/semantic scales، CSS variables، ومخطط يربط خطوات اللون بأدوار الواجهة.

## سير العمل

حدّد AppBg وSurface وBorder وSolid وText قبل اختيار القيم. استخدم سلالم العلامة بجانب السلالم المرجعية، واختبر contrast وhover وfocus وdisabled. لا تعدّل السلالم الجاهزة عشوائيًا دون إعادة التحقق.

## المصدر المثبت

- المصدر: [`radix-ui-colors`](../../../upstream-addons/design-tools/radix-ui-colors/)
- المستودع الأصلي: [GitHub](https://github.com/radix-ui/colors)
- استخدم المصدر كمرجع ثابت؛ لا تشغّل سكربتاته أو تثبّت تبعياته تلقائيًا.

## حدود الاستخدام

هذه المهارة تساعد في الحساب والتنظيم والاقتراح، لكنها لا تعتمد وحدها لاعتماد هوية بصرية أو شعار أو خط. راجع الترخيص وحقوق العلامات التجارية والخطوط قبل إعادة التوزيع أو الاستخدام التجاري.
