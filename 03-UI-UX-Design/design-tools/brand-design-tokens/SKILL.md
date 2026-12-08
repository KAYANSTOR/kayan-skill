---
name: brand-design-tokens
description: Use when converting an approved visual identity into a maintainable design-token system for colors, typography, spacing, themes, and component states. Use Primer Primitives as the pinned upstream reference; adapt the architecture rather than copying GitHub branding.
license: MIT
---
# Brand Design Tokens

## الغرض

تحويل الهوية البصرية المعتمدة إلى design tokens قابلة لإعادة الاستخدام.

## المدخلات

ألوان العلامة، قواعد الطباعة، المسافات، الثيمات المطلوبة، وحالات المكونات.

## المخرجات

base tokens وsemantic tokens وملفات JSON/CSS variables ومصفوفة حالات مع تقرير تحقق.

## سير العمل

افصل القيم الأساسية عن الأدوار الدلالية. أنشئ light/dark/high-contrast عند الحاجة، واربط أدوار typography بالحجم وارتفاع السطر والوزن، ثم افحص التباين والتسمية والاتساق. لا تنسخ توكنات Primer أو هوية GitHub حرفيًا.

## المصدر المثبت

- المصدر: [`primer-primitives`](../../../upstream-addons/design-tools/primer-primitives/)
- المستودع الأصلي: [GitHub](https://github.com/primer/primitives)
- استخدم المصدر كمرجع ثابت؛ لا تشغّل سكربتاته أو تثبّت تبعياته تلقائيًا.

## حدود الاستخدام

هذه المهارة تساعد في الحساب والتنظيم والاقتراح، لكنها لا تعتمد وحدها لاعتماد هوية بصرية أو شعار أو خط. راجع الترخيص وحقوق العلامات التجارية والخطوط قبل إعادة التوزيع أو الاستخدام التجاري.
