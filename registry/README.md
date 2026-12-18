# Registry

- `SKILLS_REGISTRY.json`: الفهرس المسموح للوكيل بقراءته أولًا. يحوي كل المهارات النشطة وأرشيف `upstream-addons` مع المسار والوصف والكلمات المفتاحية وبصمة المحتوى، ولا يحوي نص المهارات. عناصر الأرشيف موسومة `upstream-archive` ولا تدخل الاختيار الافتراضي.
- `SOURCES_MANIFEST.json`: مصادر upstream وحالة النقل وحقول المراجعة.
- `COMPATIBILITY_MATRIX.json`: مسارات الاكتشاف المقترحة وحالة التحقق لكل أداة.

شغّل `scripts/build-registry` بعد تحديث metadata، ثم `scripts/validate-skills` قبل Commit.

لا يقرأ الوكيل ملفات المهارات مباشرة أثناء الاختيار. استخدم `scripts/select-skill --task` من الفهرس، ثم `scripts/load-skill <id>` لتحميل مهارة واحدة فقط. يحفظ `load-skill` النسخة في `~/.cache/kayan-skill` خارج المستودع، ويعيد استخدامها ما دامت بصمة المحتوى مطابقة.
