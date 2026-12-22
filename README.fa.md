> **آخرین پیش‌انتشار عمومی: [نسخهٔ v1.0.0-rc.9](https://github.com/reallabsprojects/real-skill-founder/releases/tag/v1.0.0-rc.9)** · [وب‌سایت](https://reallabsprojects.github.io/real-skill-founder/)
> نامزد خصوصی RC10 شامل بهبودهای RC9 و کنترل مسیر پیش از تأیید است. آخرین بستهٔ عمومی همان RC9 است؛ این نسخه هنوز پایدار یا عمومی نیست.

# RealSkillFounder — ریل اسکیل فاندر
ساختهٔ **امیر میرباقری** از **Real Labs**.

محصول Real Labs برای پیدا کردن، بررسی و مدیریت اسکیل‌های هوش مصنوعی. نسخهٔ ۱٫۰٫۰ RC10 نامزد انتشار است، نه نسخهٔ پایدار.

در پوشهٔ سورس با Python 3.10 یا جدیدتر، محیط مجازی بسازید و پس از فعال‌سازی آن اجرا کنید:

```sh
python -m venv .venv
python -m pip install -r requirements.txt
python real-skill-founder/scripts/rsf.py pack "طراحی رابط کاربری"
```

جست‌وجوی آنلاین اختیاری است؛ برای فعال‌کردن آن `--online` بزنید و به‌جای اطلاعات محرمانهٔ پروژه از کلیدواژه‌های عمومی استفاده کنید. اگر GitHub درخواست‌ها را محدود کند، برنامه جست‌وجوی همان نوبت را متوقف می‌کند و پیشنهادهای محلی را نگه می‌دارد. [راهنمای دستورات](real-skill-founder/references/usage.md) مسیر بررسی فایل‌ها، تأیید بسته و مقصد، و نصب را توضیح می‌دهد. برنامه خودش کد اسکیل دانلودی را اجرا نمی‌کند. پرامپت قابل‌حمل به معنی نصب بومی نیست.

[گزارش آزمون](docs/QA.md) · [جدول سازگاری](docs/COMPATIBILITY.md) · [مسیر انتشار](docs/PUBLISH-FIRST-FA.md) · [مجوز MIT](LICENSE) · [محدودهٔ حقوق و مجوز](docs/RIGHTS-AND-LICENSE.md)
