# تقرير استيراد المهارات الرسمية من Google وAnthropic

- **الفرع:** `import-official-skills`
- **قاعدة العمل:** `main` عند commit `51cd632d10a863e6e3e4a6ff793d47ab2104ad46`
- **تاريخ الفحص:** 2026-12-22
- **الحالة:** جاهز للمراجعة البشرية، ولم يُدمج إلى `main`.

## الملخص العددي

| البند | قبل | بعد الفرع | ملاحظة |
|---|---:|---:|---|
| ملفات `SKILL.md` الكلية | 624 | 633 | +9 ملفات |
| المهارات النشطة في الفهرس | 524 | 533 | بعد إعادة البناء وإزالة التكرار |
| ملفات المصدر المضافة | 0 | 64 | تشمل السكربتات والمراجع والأصول والتراخيص |
| Google المكتشفة | 281 | 5 معتمدة | 250 من `google/skills`، و6 من `gemini-skills`، و25 من `gemini-cli` |
| Anthropic المكتشفة | 82 | 4 معتمدة جديدة | 20 من `anthropics/skills`، و62 من `claude-plugins-official`، ولا توجد SKILL.md مستقلة في `claude-code` |

## المهارات المعتمدة وتقييمها

التقييم من 100 وفق الأوزان المطلوبة: التعليمات 20، التنفيذ 20، الشمول 15، الأدوات 15، الأمان 10، التوافق 10، الحداثة 10.

| المهارة | المصدر | المسار | التقييم | سبب الاعتماد |
|---|---|---|---:|---|
| `gemini-api` | Google | `05-AI-Infrastructure/google/gemini-api` | 90 | إرشادات API عملية مع مراجع، تبعيات واضحة، وتحذيرات استخدام آمن |
| `agent-platform-deploy` | Google | `05-AI-Infrastructure/google/agent-platform-deploy` | 92 | ضوابط تأكيد وتكلفة ومنع عمليات خطرة مع سكربتات مساندة |
| `google-cloud-solution-architecture` | Google | `12-DevOps-Cloud/google/google-cloud-solution-architecture` | 91 | سير عمل شامل لاكتشاف المتطلبات والتحقق والتوثيق مع مراجع معمارية |
| `gcloud` | Google | `12-DevOps-Cloud/google/gcloud` | 94 | تحقق إلزامي للأوامر، تقليل مخرجات، تحديد النطاق، وضوابط أمان قوية |
| `gerrit-code-review` | Google | `14-API-Integrations/google/gerrit-code-review` | 93 | أداة Python كاملة، عزل المحتوى غير الموثوق، وحاجز موافقة لكل عملية كتابة |
| `build-mcp-app` | Anthropic | `05-AI-Infrastructure/anthropic/claude-plugin-development/build-mcp-app` | 89 | إرشادات عملية لبناء واجهات MCP مع مراجع وأمثلة |
| `build-mcpb` | Anthropic | `05-AI-Infrastructure/anthropic/claude-plugin-development/build-mcpb` | 88 | مسار تعبئة MCPB محمول ومتكامل دون تكرار دليل MCP العام |
| `plugin-structure` | Anthropic | `05-AI-Infrastructure/anthropic/claude-plugin-development/plugin-structure` | 90 | يشرح بنية الإضافة والملفات والتحميل التدريجي والتوافق |
| `skill-development` | Anthropic | `05-AI-Infrastructure/anthropic/claude-plugin-development/skill-development` | 91 | دورة تطوير واختبار وتحسين المهارات مع قواعد بنية واضحة |

## المهارات المرفوضة أو المؤجلة

- **Google `skills`:** رُفضت أو أُجّلت 245 مهارة؛ السبب أنها متخصصة جدًا بمنتج واحد، أو متداخلة مع مهارة موجودة، أو تحتاج تقييمًا منفصلًا لا يبرر تضخيم الفهرس في هذه الدفعة؛ لم تُنسخ عشوائيًا.
- **Google `gemini-skills`:** رُفضت المهارات الخمس غير المختارة لأنها تكرر تغطية Gemini API أو تعتمد قدرات preview/provider-specific دون قيمة إضافية كافية؛ لم تُحذف من المصدر.
- **Google `gemini-cli`:** رُفضت المهارات المضمنة والأمثلة لأنها قصيرة/اختبارية أو تتداخل مع `code-review` وعمليات GitHub وPR الموجودة.
- **Anthropic `skills`:** لم تُضف نسخ جديدة؛ المقارنة أثبتت وجود النسخ النشطة أو المؤرشفة، ومنها `webapp-testing` و`mcp-builder`، وفق سياسة نسخة أساسية واحدة.
- **Anthropic `claude-plugins-official`:** لم تُنقل أمثلة الإضافات، والمهارات التصنيعية، ومهارات الاتصال الخارجية؛ السبب نطاق ضيق أو اعتماد سياقي أو عدم ملاءمة عامة.
- **Anthropic `claude-code`:** لا يحتوي ملفات `SKILL.md` مستقلة في النسخة المفحوصة، لذلك لا توجد مادة مهارية قابلة للاستيراد.

## المقارنة والتداخل

- لم تُستبدل أي مهارة حالية ولم تُحذف ملفات؛ المهارات Anthropic المتكررة بقيت في أماكنها الحالية مع اعتماد الفهرس للنسخة الأساسية.
- `build-mcp-app` و`build-mcpb` يضيفان مسارين متخصصين إلى `mcp-builder` بدل نسخ دليل `build-mcp-server` المتداخل.
- مهارات Google الجديدة توسّع التغطية إلى Gemini وVertex/Agent Platform وgcloud وGerrit، وهي فجوات غير مغطاة في المهارات النشطة.

## التراخيص والمصادر

- Google: `https://github.com/google/skills`، ترخيص Apache-2.0، commit `50f46fa074ee77168d1d3ea8b01bc859b33a95be`.
- Google Gemini Skills: `https://github.com/google-gemini/gemini-skills`، ترخيص Apache-2.0، commit `f4f25e3c8b55af599231b0a00f97dfd56d031cb2`.
- Google Gemini CLI: `https://github.com/google-gemini/gemini-cli`، ترخيص Apache-2.0، commit `153967b395520a79fb9c1839eaa47c0fb73764c`.
- Anthropic Skills: `https://github.com/anthropics/skills`، تراخيص كل مهارة في `LICENSE.txt` و`THIRD_PARTY_NOTICES.md`، commit `c82f95bc9d46711013adb11f692bcd915f559ce0`.
- Anthropic Official Plugins: `https://github.com/anthropics/claude-plugins-official`، ترخيص Apache-2.0، commit `c9308d8f85c0dd11919e9c9620743e5246980241`.
- Claude Code: `https://github.com/anthropics/claude-code`، ترخيص Apache-2.0، commit `5871ec6ea95113fc2d9de352db98b91eb6a48862`.

## التحقق المنفذ

- فحص المسارات ووجود كل `SKILL.md` والملفات التابعة.
- نسخ التراخيص داخل كل حزمة مستوردة.
- فحص التداخل بالأسماء والتصنيف قبل النسخ.
- أُعيد توليد `registry/SKILLS_REGISTRY.json` وأصبح الفهرس 633 ملفًا و533 مهارة فريدة مع 100 مجموعة تكرار.
- مرّ `scripts/validate-skills` بنجاح، ومرّت اختبارات `python3 -m unittest discover -s tests -v` وعددها 7 اختبارات.
- `pytest` غير مثبت في البيئة؛ استُخدم مشغل `unittest` الموجود في المستودع بدلًا منه.
