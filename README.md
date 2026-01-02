# 🎌 Anime Recommendation Telegram Bot

![Telegram](https://img.shields.io/badge/Platform-Telegram-blue?style=flat-square)
![Python](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active-success?style=flat-square)

---

## 🔥 نظرة عامة

هذا المشروع عبارة عن **بوت تلجرام لتوصية الأنمي**، يمكنه عرض:

- 📺 **مسلسلات أنمي**
- 🎬 **أفلام أنمي**
- 🧠 توصيات ذكية حسب التصنيف:
  - ⚔️ أكشن
  - 🧙 فنتازيا
  - 😂 كوميدي
  - 😢 دراما
  - 👻 رعب
  - 💖 رومانسي
- 🖼 **عرض بوستر الأنمي**
- ⭐ **عرض تقييم الأنمي**

> البوت يعتمد على **Web Scraping** من عدة مواقع شهيرة للأنمي، بدون استخدام أي API خارجي.

---

## 🚀 الميزات الرئيسية

- واجهة مستخدم سهلة وبسيطة داخل تلجرام
- قائمة تصنيفات Anime (Genres)
- اختيار عشوائي من عدة مصادر (MyAnimeList, Anime-Planet, وغيرها)
- Fallback ذكي إذا فشل مصدر
- تصميم مرتب للرسائل مع صورة + تقييم
- مستقر وقابل للتطوير

---

## ⚡️ المتطلبات

- Python 3.8+
- مكتبات Python:

```bash
pip install python-telegram-bot requests beautifulsoup4
