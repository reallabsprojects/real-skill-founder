> **آخرین پیش‌انتشار عمومی: [نسخهٔ v1.0.0-rc.10](https://github.com/reallabsprojects/real-skill-founder/releases/tag/v1.0.0-rc.10)** · [وب‌سایت](https://reallabsprojects.github.io/real-skill-founder/#fa) · [English](README.md)

**وضعیت CI شاخهٔ main (۳۰ دسامبر ۲۰۲۶):** [اجرای آزمون‌ها](https://github.com/reallabsprojects/real-skill-founder/actions/runs/52270318843) هر چهار ترکیب اوبونتو و ویندوز با پایتون ۳٫۱۰ و ۳٫۱۲ را موفق گزارش کرد. دو اجرای macOS پیش از شروع لغو شدند، بنابراین CI کامل سبز نیست و macOS تأیید نشده. [آزمون جداگانهٔ زنده](https://github.com/reallabsprojects/real-skill-founder/actions/runs/52270318914) موفق بود. تگ RC10 بدون تغییر باقی مانده است.
> این نسخه پایدار نیست و فعال‌سازی خودکار در محیط مقصد هنوز تأیید نشده است.

# RealSkillFounder — ریل اسکیل فاندر
ساختهٔ **امیر میرباقری** از **Real Labs**.

محصول Real Labs برای پیدا کردن، بررسی و مدیریت اسکیل‌های هوش مصنوعی. نسخهٔ ۱٫۰٫۰ RC10 نامزد انتشار است، نه نسخهٔ پایدار.

## دریافت و دموی RC10

[بستهٔ اسکیل](https://github.com/reallabsprojects/real-skill-founder/releases/download/v1.0.0-rc.10/RealSkillFounder-1.0.0-rc.10-Skill.zip) · [کد و مستندات (بدون نشان‌های بصری)](https://github.com/reallabsprojects/real-skill-founder/releases/download/v1.0.0-rc.10/RealSkillFounder-1.0.0-rc.10-CodeDocs-Source.zip) · [چک‌سام SHA-256](https://github.com/reallabsprojects/real-skill-founder/releases/download/v1.0.0-rc.10/RealSkillFounder-1.0.0-rc.10-SHA256SUMS.txt)

پیوند تاریخی ثابت (بستهٔ کامل شامل هویت بصری خارج از MIT): [بستهٔ اسکیل](https://raw.githubusercontent.com/reallabsprojects/real-skill-founder/4297f2468e8bc6e44655dc3806a6f30325e6af8d/release-assets/RealSkillFounder-1.0.0-rc.10-Skill.zip) · [تصویر کامل منبع (نشان‌های بصری خارج از MIT)](https://raw.githubusercontent.com/reallabsprojects/real-skill-founder/4297f2468e8bc6e44655dc3806a6f30325e6af8d/release-assets/RealSkillFounder-1.0.0-rc.10-Source.zip) · [هش SHA-256](https://raw.githubusercontent.com/reallabsprojects/real-skill-founder/4297f2468e8bc6e44655dc3806a6f30325e6af8d/release-assets/RealSkillFounder-1.0.0-rc.10-SHA256SUMS.txt)

![دموی ۳۰ ثانیه‌ای فرآیند واقعی RC10 روی خط فرمان](docs/demo/rsf-rc10-cli.gif)

دمو از خروجی واقعی خط فرمان ویندوز ساخته شده است: جست‌وجوی عمومی GitHub، شناسایی کامیت دقیق، بررسی اسکیل محلی نمونه، رد هش نادرست، تأیید آزمایشی درست و بررسی نصب در پروژهٔ موقت. هیچ اسکیل شخص ثالث نصب نشده و فعال‌سازی در میزبان ادعا نمی‌شود. [جزئیات دمو](docs/demo/README.md).

**نتیجهٔ آزمون:** لینوکس با Python 3.12: هر ۸۱ آزمون موفق؛ ویندوز با Python 3.12: ۷۸ موفق و ۳ آزمون به علت امکان‌نداشتن ساخت لینک نمادین اجرا نشدند؛ بدون شکست. آزمون بومی RC10 در مک و فعال‌سازی واقعی میزبان هنوز تأیید نشده است.

در پوشهٔ سورس با Python 3.10 یا جدیدتر، محیط مجازی بسازید و پس از فعال‌سازی آن اجرا کنید:

```sh
python -m venv .venv
python -m pip install -r requirements.txt
python real-skill-founder/scripts/rsf.py pack "طراحی رابط کاربری"
```

جست‌وجوی آنلاین اختیاری است؛ برای فعال‌کردن آن `--online` بزنید و به‌جای اطلاعات محرمانهٔ پروژه از کلیدواژه‌های عمومی استفاده کنید. اگر GitHub درخواست‌ها را محدود کند، برنامه جست‌وجوی همان نوبت را متوقف می‌کند و پیشنهادهای محلی را نگه می‌دارد. [راهنمای دستورات](real-skill-founder/references/usage.md) مسیر بررسی فایل‌ها، تأیید بسته و مقصد، و نصب را توضیح می‌دهد. برنامه خودش کد اسکیل دانلودی را اجرا نمی‌کند. پرامپت قابل‌حمل به معنی نصب بومی نیست.

برای تمرین آفلاین، [نمونهٔ محلی و یک‌بارمصرف](real-skill-founder/references/usage.md#offline-rc10-walkthrough-disposable-local-fixture) را در پوشهٔ جداگانه بسازید. نام پوشه باید با `name` اسکیل یکی باشد. پس از بررسی فایل‌ها و تأیید صریح مقصد، مقدار `approval_sha256` (نه `review_sha256`) را برای نصب وارد کنید؛ `manifest-matches` فقط صحت فایل‌ها را تأیید می‌کند، نه فعال‌سازی میزبان.

[گزارش آزمون](docs/QA.md) · [جدول سازگاری](docs/COMPATIBILITY.md) · [مسیر انتشار](docs/PUBLISH-FIRST-FA.md) · [مجوز MIT](LICENSE) · [محدودهٔ حقوق و مجوز](docs/RIGHTS-AND-LICENSE.md)

[Release readiness checklist / چک‌لیست انتشار و وضعیت آزمون‌ها](RELEASE_CHECKLIST.md)

### دسترسی اختیاری GitHub
برای جست‌وجوی مخزن عمومی ابتدا حالت بدون توکن را استفاده کنید. در صورت نیاز، توکن اختصاصی کوتاه‌مدت و فقط با حداقل دسترسی خواندن لازم انتخاب کنید؛ دسترسی نوشتن، مدیریت یا مخازن خصوصی گسترده لازم نیست. GITHUB_TOKEN را در چت، کد، آرگومان فرمان یا گزارش‌ها قرار ندهید. برای تست آفلاین نیازی به توکن نیست. [راهنمای امنیت و توکن](SECURITY.md#optional-github-access-token).

## آشنایی حدود ۶۰ ثانیه

راهنمای تمرین RC10 را در محیط ایزوله و بدون فعال‌کردن host مرور کن.

این زمان برای آشنایی با نمونه، نه تضمین زمان نصب است. پیش‌نیازها باید آماده باشند. [راهنمای انگلیسی](README.md) · [نقشه راه](docs/ROADMAP.md) · [چک‌لیست انتشار](RELEASE_CHECKLIST.md).

برای بازخورد، نسخه و محیط و مراحل بازتولید را بدون داده یا مسیر شخصی، توکن و کلید در Issue همان مخزن بنویسید؛ مسائل امنیتی طبق SECURITY.
