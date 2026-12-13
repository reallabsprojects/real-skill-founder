# RealSkillFounder v1.0.0-rc.6 — release notes draft

**English:** This release candidate improves Persian recognition of privacy and data-protection requests and handles GitHub rate limits without automatically retrying. It preserves local suggestions when remote discovery is limited. The review-first workflow ties approvals to exact content and destination; it does not execute downloaded skills.

**فارسی:** این نسخه تشخیص «حریم خصوصی» و «حفاظت از داده‌ها» را در درخواست فارسی بهتر می‌کند. در صورت محدودیت GitHub، جست‌وجوی همان نوبت متوقف می‌شود و پیشنهادهای محلی باقی می‌مانند. نصب بسته به بررسی فایل‌ها و تأیید بسته و مقصد نیاز دارد. اسکیل دریافتی خودکار اجرا نمی‌شود.

Linux: 62 pass. Windows: 61 pass, one symlink case not run. Live GitHub discovery and search passed on both. Isolated Linux Codex listed the skill. Initial private CI passed both Linux jobs and the live public-read smoke. Two fixture-only path comparisons exposed platform aliases on macOS and Windows; these fixtures now compare paths from a canonical scratch root. The patched CI matrix must be checked on the exact release commit. macOS host activation, integrated MCP and other actual hosts are not verified.

Pre-release only. Include only authorized files and link the exact uploaded assets after publication.
