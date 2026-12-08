---
name: contrast-audit
description: Use when auditing a brand palette for readable foreground/background pairs in digital interfaces. Use colorable as a pinned upstream reference for pair enumeration and WCAG AA/AAA reporting; treat the result as a technical check, not proof of overall brand quality.
license: MIT declared in project metadata; verify before redistribution
---
# Contrast Audit

## الغرض

فحص جميع أزواج ألوان لوحة الهوية للنص والخلفية وفق WCAG.

## المدخلات

أسماء وأكواد ألوان العلامة، نوع النص، الحد الأدنى المطلوب، وحالات الواجهة.

## المخرجات

جدول الأزواج، نسبة التباين، نتائج AA/AAA للنص العادي والكبير، والأزواج المرفوضة.

## سير العمل

افحص كل الأزواج ذات الصلة، ميّز النص العادي عن الكبير، ثم أعد الاختبار بعد أي تعديل. وثّق أن النتيجة لا تغطي التدرجات والصور والطباعة أو الانسجام العام. راجع حالة الترخيص قبل إعادة توزيع الكود.

## المصدر المثبت

- المصدر: [`jxnblk-colorable`](../../../upstream-addons/design-tools/jxnblk-colorable/)
- المستودع الأصلي: [GitHub](https://github.com/jxnblk/colorable)
- استخدم المصدر كمرجع ثابت؛ لا تشغّل سكربتاته أو تثبّت تبعياته تلقائيًا.

## حدود الاستخدام

هذه المهارة تساعد في الحساب والتنظيم والاقتراح، لكنها لا تعتمد وحدها لاعتماد هوية بصرية أو شعار أو خط. راجع الترخيص وحقوق العلامات التجارية والخطوط قبل إعادة التوزيع أو الاستخدام التجاري.
