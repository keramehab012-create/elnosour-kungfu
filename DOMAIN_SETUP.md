# ربط دومين أكاديمية النسور بـ GitHub Pages

الدومين المقترح: `elnosourkungfu.com`. **لا تفترض أنه محجوز أو مملوك حتى يتم التأكد من ذلك.**

1. احجز الدومين من شركة تسجيل نطاقات، أو تأكد من امتلاكك له.
2. من GitHub > Settings > Pages فعّل النشر من `main` و `/(root)`.
3. يُنصح بالتحقق من ملكية الدومين من إعدادات GitHub قبل الربط.
4. في Settings > Pages > Custom domain أدخل `elnosourkungfu.com` واضغط Save. سيضيف GitHub ملف `CNAME` تلقائيًا عند النشر من الفرع.
5. من لوحة DNS لدى شركة الدومين، أضف سجلات A للاسم `@` بالقيم التالية:
   - `185.199.108.153`
   - `185.199.109.153`
   - `185.199.110.153`
   - `185.199.111.153`
6. أضف سجل `CNAME` للاسم `www` إلى `keramehab012-create.github.io` (بدون مسار المستودع).
7. بعد انتشار DNS، تأكد من نجاح فحص DNS في Pages وفعّل `Enforce HTTPS` عند إتاحته.

قد يستغرق انتشار DNS حتى 24 ساعة. لا تنشئ سجلات متعارضة للاسم نفسه. GitHub Pages يستضيف صفحات ثابتة فقط؛ قاعدة البيانات ونظام تسجيل اللاعبين يحتاجان خادمًا منفصلًا مؤمنًا.

المصدر الرسمي: https://<scrubbed-url-domain>/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site
