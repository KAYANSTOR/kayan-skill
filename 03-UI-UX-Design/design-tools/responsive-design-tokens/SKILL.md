---
name: responsive-design-tokens
description: Use when accelerating a technical design system with reusable color, typography, spacing, shadow, gradient, motion, and responsive CSS tokens. Use Open Props as the pinned upstream reference, but treat its defaults as implementation primitives rather than final brand decisions.
license: MIT
---
# Responsive Design Tokens

## الغرض

تسريع إنشاء tokens متجاوبة للألوان والطباعة والمسافات والظلال.

## المدخلات

هوية اللون المعتمدة، مقياس الطباعة، المسافات، نقاط التوقف، وأدوار المكونات.

## المخرجات

CSS variables وJSON وتكوين Figma/Style Dictionary عند الحاجة، مع تقرير يميز اقتراحات التنفيذ عن قرارات العلامة.

## سير العمل

ثبّت إصدار المصدر، ابدأ من tokens العلامة لا من defaults العامة، وولّد semantic roles ثم افحص contrast وresponsive behavior. لا تعتبر الخطوط أو الألوان الافتراضية هوية معتمدة.

## المصدر المثبت

- المصدر: [`argyleink-open-props`](../../../upstream-addons/design-tools/argyleink-open-props/)
- المستودع الأصلي: [GitHub](https://github.com/argyleink/open-props)
- استخدم المصدر كمرجع ثابت؛ لا تشغّل سكربتاته أو تثبّت تبعياته تلقائيًا.

## حدود الاستخدام

هذه المهارة تساعد في الحساب والتنظيم والاقتراح، لكنها لا تعتمد وحدها لاعتماد هوية بصرية أو شعار أو خط. راجع الترخيص وحقوق العلامات التجارية والخطوط قبل إعادة التوزيع أو الاستخدام التجاري.
