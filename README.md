# كتالوج مهارات الذكاء الاصطناعي

> **خاص ومملوك لـ Kayan Soft. ممنوع الاستخدام أو النسخ أو النقل أو إعادة التوزيع أو الـFork أو الاستخراج أو دمج أي محتوى مملوك لكيان في مشروع آخر دون إذن كتابي مسبق.** راجع [PROPRIETARY_NOTICE.md](./PROPRIETARY_NOTICE.md) و[LICENSE](./LICENSE).

هذا المستودع كتالوج مهارات، وليس ملفًا يُقرأ كاملًا عند كل مهمة. يجب على الوكيل المصرح له من Kayan Soft قراءة الفهرس فقط أولًا، ثم اختيار وقراءة المهارة اللازمة وحدها. يعرض الفهرس نسخة canonical واحدة لكل مهارة؛ وعند التكرار يعتمد النسخة النشطة والأكثر اكتمالًا.

## الاستخدام الإلزامي للوكيل المصرح له

- [Kayan Full Project Audit](./01-Core-Workflows/kayan-full-project-audit/SKILL.md): تدقيق شامل للمشروع أو المرحلة أو التغييرات، يجمع Alibaba OCR Delegation وGraphify والمهارات المتخصصة مع سجل تغطية قابل للتحقق. الاستدعاء: `/kayan-full-project-audit full` أو `phase` أو `diff`.

- [Kayan GrillMe — بوابة الفهم والاعتماد](./01-Core-Workflows/kayan-grillme/SKILL.md): مرحلة إلزامية قبل بدء مشروع أو مرحلة أو موضوع مهم أو قرار جوهري؛ استدعاء صريح بـ `/grillme`. مثال: `scripts/select-skill --task "ابدأ المرحلة السادسة" --stage new-phase`. لا يبدأ التنفيذ قبل اعتماد النطاق ومعايير القبول.

```bash
# 1) الاختيار من الفهرس فقط — لا يفتح أي SKILL.md
scripts/select-skill --task "وصف المهمة الحالية"

# 2) تحميل المهارة المختارة فقط — يستخدم Cache خارجيًا عند توفره
scripts/load-skill 03-UI-UX-Design/frontend-design
```

ممنوع منعًا باتًا قراءة جميع ملفات `SKILL.md` أو استخدام بحث تكراري لاكتشافها. لا تقرأ `upstream-addons/` أو مراجع المهارات الأخرى. راجع [سياسة اكتشاف المهارات](./00-MASTER/STRICT_SKILL_DISCOVERY_POLICY.md) قبل الدمج مع أي وكيل.

> **تنبيه ترخيص:** بعض المهارات أو المراجع أو الإضافات واردة من مشاريع خارجية. تلك المواد تبقى خاضعة لتراخيص أصحابها الأصليين، ولا يشملها منع Kayan Soft إلا بقدر ما تملكه Kayan Soft من إضافات أو تعديلات أصلية عليها.

فهرس مبسط لمهارات الوكيل ومجالات استخدامها:

- [`01-Core-Workflows/`](./01-Core-Workflows/): سير العمل الأساسي والمهام العامة التي يعتمد عليها الوكيل.
- [`02-Architecture-Quality/`](./02-Architecture-Quality/): الهندسة المعمارية، جودة الكود، الاختبارات، والأمان والأداء، بما فيها [`ui-ux-behavior-qa-audit`](./02-Architecture-Quality/ui-ux-behavior-qa-audit/SKILL.md) للتدقيق البصري والسلوكي الشامل.
- [`03-UI-UX-Design/`](./03-UI-UX-Design/): مهارات تصميم واجهات المستخدم وتجربة المستخدم، بما فيها [`brand-first-ui-refinement`](./03-UI-UX-Design/brand-first-ui-refinement/SKILL.md) لمراجعة الواجهة وفق العلامة والجمهور.
- [`تقسيم الشاشات لمشاريع لوحة الإدارات`](./03-UI-UX-Design/admin-dashboard-screen-layout/SKILL.md): قواعد عامة لتوزيع مكونات الشاشات الإدارية والتنقل والقوائم والتفاصيل والإعدادات على الجوال وسطح المكتب دون فرض هوية بصرية.
- [`Kayan Flutter Toolkit`](./03-UI-UX-Design/kayan-flutter-toolkit/SKILL.md): مهارة توجيه إلى مستودع Flutter الخاص، لاختيار المهارات والمكونات المناسبة دون تكرار الأرشيف.
- [`design-tools/`](./03-UI-UX-Design/design-tools/): مهارات الألوان، التوكنات، أصول الشعارات، تدقيق التباين، واستكشاف أزواج الخطوط، مع لقطات المصادر في [`upstream-addons/design-tools/`](./upstream-addons/design-tools/).
- [مرجع اختياري: Awesome Design MD](./upstream-addons/awesome-design-md/README.md): مجموعة 134 وثيقة `DESIGN.md` للاستلهام من الأنماط؛ ليست مهارة نشطة ولا تصريحًا بنسخ هويات العلامات أو أصولها. راجع [سجل المصدر والترخيص](./UPSTREAM_ADDONS.md#10-voltagentawesome-design-md).
- [`Image to Code`](./03-UI-UX-Design/image-to-code/SKILL.md): مهارة كيان الأصلية لتحويل الصور إلى واجهات قابلة للدمج والمقارنة البصرية الدقيقة، دون تغيير منطق الأعمال.
- [`Frontend Design`](./03-UI-UX-Design/frontend-design/SKILL.md): مهارة Anthropic الرسمية المحفوظة محليًا، لتصميم واجهات متمايزة ومتقنة.
- [`Kayan RVIOS Design System`](./03-UI-UX-Design/kayan-rvios-design-system/SKILL.md): تصميم واجهات عربية RTL وبناء صفحات الخدمات والمنتجات بمعايير Kayan.
- [`Kayan UI Component Extractor`](./03-UI-UX-Design/kayan-ui-component-extractor/SKILL.md): استخراج المكونات والحركات والتأثيرات وفق عقد Kayan مع فحص الترخيص والتوكنز.
- [`Kayan Component Catalog Maintainer`](./03-UI-UX-Design/kayan-ui-component-catalog-maintainer/SKILL.md): تحديث كتالوج المكونات والمصادر والتوكنز وسجلات الترحيل.
- [منهج سالم للتسليم](./01-Core-Workflows/salem-eight-step-delivery/SKILL.md): ثماني خطوات من المعمارية إلى التحقق بعد النشر، مع مرجع اختياري لتكليف Paperclip واحد.
- [اختبار رحلات المستخدم بـPlaywright](./15-Testing-QA/playwright-testing/SKILL.md): قبول المسارات الفعلية على الجوال والكمبيوتر مع أدلة وحالات PASS / FAIL / BLOCKED.
- [قياس الأداء قبل التوسّع](./02-Architecture-Quality/performance-optimization/SKILL.md): قارن خط أساس لصفحات وصور وAPI وقاعدة البيانات قبل تغيير البنية.
- [تدقيق أمان قاعدة البيانات](./08-Security-Auditing/security-audit-27/SKILL.md#3-قاعدة-البيانات-والمدخلات-من-المستخدم): مراجعة دفاعية لمعاملات SQL وفصل أدوار التشغيل والترحيلات.
- [ريل تجريبي بهوية العلامة](./07-SEO-Marketing/brand-reel-pilot/SKILL.md): بطاقة هوية وسيناريو ولقطات من المنتج ومراجعة يدوية دون نشر تلقائي.
- [`Playwright CLI`](./15-Testing-QA/playwright-cli/SKILL.md): مهارة Microsoft الرسمية الكاملة مع المراجع المحلية لاختبارات المتصفح والتفاعل والمقارنة البصرية.
- [`GSAP — الحركات المتقدمة`](./03-UI-UX-Design/gsap/README.md): ثماني مهارات GreenSock الرسمية، مع ملفاتها وتراخيصها المحلية.
- [`04-Web-Frameworks/`](./04-Web-Frameworks/): أطر وأدوات تطوير الويب مثل React وNext.js.
- [`05-AI-Infrastructure/`](./05-AI-Infrastructure/): بوابات وموجهات الذكاء الاصطناعي مثل [`FreeLLMAPI`](./05-AI-Infrastructure/freellmapi/SKILL.md) وOmniRoute وAI Router.
- [`06-Code-Analysis/`](./06-Code-Analysis/): أدوات تحليل قواعد الكود وبناء الرسوم البيانية المعرفية مثل Graphify.
- [`07-SEO-Marketing/`](./07-SEO-Marketing/): مهارات تدقيق SEO وGEO والمحتوى والتقنيات التسويقية، بما فيها `claude-seo`.
- [`08-Security-Auditing/`](./08-Security-Auditing/): مهارات التدقيق الأمني، تحليل الثغرات، SAST، تصنيف المخاطر، وسلسلة توريد البرمجيات.
- [`08-Security-Auditing/upstream/anthropic/claude-security/`](./08-Security-Auditing/upstream/anthropic/claude-security/): إضافة Claude Security الرسمية مع مهارات فحص الكود وتحليل سطح الهجوم ونمذجة التهديدات ومراجعة CI.
- [`15-Testing-QA/ai-agentic-web-testing/`](./15-Testing-QA/ai-agentic-web-testing/SKILL.md): تنسيق اختبار المواقع بالوكلاء من منظور الزائر والعميل والمجرب ومحلل API والوصول والمظهر، ثم تحويل النتائج إلى Playwright وCI.
- [`00-MASTER/`](./00-MASTER/): السياسات المركزية للأمان والتوافق وسير العمل والصلاحيات.
- [`registry/`](./registry/): سجل المهارات ومصادرها ومصفوفة توافق الأدوات.
- [`upstream-addons/`](./upstream-addons/): نسخ كاملة قابلة للمراجعة من إضافات الفيديو، مع فهرس المصادر في [`UPSTREAM_ADDONS.md`](./UPSTREAM_ADDONS.md).
- [`SELECTED_ADDONS.md`](./SELECTED_ADDONS.md): الإضافات الجديدة التي اجتازت فلترة التكرار وأضيفت للمجموعات النشطة.
- [`scripts/`](./scripts/): أدوات التثبيت والتحقق وتدقيق المصادر والتحديث الآمن.
- [`CHANGELOG.md`](./CHANGELOG.md): سجل تغييرات الكتالوج وإصداراته.
- [`CONTRIBUTING.md`](./CONTRIBUTING.md): قواعد إضافة المهارات وتحديث المصادر.
- [`SECURITY.md`](./SECURITY.md): سياسة الإبلاغ والتعامل مع المخاطر.
- [`DOCUMENTATION.md`](./DOCUMENTATION.md): دليل الدمج والتثبيت وإدارة المجموعات الثماني والتحقق الآلي.

للاطلاع على قواعد العمل العامة للوكيل، راجع [`MASTER_AGENT_INSTRUCTIONS.md`](./MASTER_AGENT_INSTRUCTIONS.md).
