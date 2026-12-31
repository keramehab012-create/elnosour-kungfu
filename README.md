# elnosour-kungfu

موقع أكاديمية النسور للكونغ فو — صفحة تعريفية عربي RTL، بتتنشر على GitHub Pages.

**مباشر:** https://keramehab012-create.github.io/elnosour-kungfu/

## الملفات

- `index.html` — الصفحة كاملة (HTML + CSS + JS، من غير أي اعتماديات)
- `server.py` — سكربت بيجهّز قاعدة SQLite محلية (`nusour.db`) للتجارب، مش سيرفر إنتاج
- `DEPLOYMENT.md` — خطوات النشر على Pages
- `DOMAIN_SETUP.md` — ربط دومين مخصص (سجلات DNS وفحص GitHub)

## التشغيل محليًا

    python3 -m http.server 8080

وبعدين افتح `http://localhost:8080`.

## النشر

الصفحة بتتنشر من فرع `main` على الجذر، و`.nojekyll` موجود عشان الملفات تتحمل زي ما هي.
