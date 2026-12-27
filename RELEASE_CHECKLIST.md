# Release checklist · RealSkillFounder

## Current main and release scope - 2026-12-27

v1.0.0-rc.10 prerelease (source and skill). Main documentation/CI commit [5fe493726eb6f74ffb384b7ddb31f476c968347a](https://github.com/reallabsprojects/real-skill-founder/commit/5fe493726eb6f74ffb384b7ddb31f476c968347a); not a new release. 81 offline Linux tests passed locally on this exact commit. GitHub Tests run 52123013014: four Ubuntu/Windows Python 3.10/3.12 jobs succeeded, two macOS15 jobs still queued at check time. Live GitHub smoke run 52123012984 succeeded. [Tests](https://github.com/reallabsprojects/real-skill-founder/actions/runs/52123013014) · [Live smoke](https://github.com/reallabsprojects/real-skill-founder/actions/runs/52123012984).

[95-control Real Labs release evidence register](docs/RELEASE_STANDARD_V2.md) and [support/recovery](docs/SUPPORT.md). Historical checklist below is preserved; references labelled current in older dated records refer to those historical snapshots. Keep unfinished P0 gates open.

# چک‌لیست انتشار

[Real Labs master checklist](https://github.com/reallabsprojects/reallabsprojects/blob/main/RELEASE_CHECKLIST.md) · [Current public release](https://github.com/reallabsprojects/real-skill-founder/releases/tag/v1.0.0-rc.10) · [Website](https://reallabsprojects.github.io/real-skill-founder/)

**Audit date / تاریخ بررسی:** 2026-12-22. **Tag:** `v1.0.0-rc.10`. **Main evidence snapshot:** [`a2825e5`](https://github.com/reallabsprojects/real-skill-founder/tree/a2825e52b5f1da112dfd0893a097452356bfdf44).

**Scope / دامنه:** MIT code RC10; review-first, approval-based skill installation; not a certified security product. / کد MIT، نسخهٔ RC10؛ نصب فقط با تأیید.

`[x]` = documented evidence at the pinned snapshot (not a blanket certification). `[ ]` = pending or not verified for the stated build; do not tick without evidence. / تایید فقط برای شواهد مشخص این نسخه؛ موارد باز باید مستند و آزموده شوند.

## Current-release record / وضعیت نسخهٔ فعلی

- [x] Release stage and exact public scope / نوع انتشار و محدوده: MIT code RC10; review-first, approval-based skill installation; not a certified security product. / کد MIT، نسخهٔ RC10؛ نصب فقط با تأیید.
- [x] Tag and public download identity / تطبیق تگ و فایل: `v1.0.0-rc.10`; public release API identifies it as a prerelease. README identifies the current release; website and release page returned HTTP 200 on this audit. Review all labels again for each new build.
- [x] Recorded QA and limits / گزارش آزمون و محدودیت: Linux Python 3.12: 81 tests; Windows 78 passed, 3 symlink skips; main fixture-only correction passed four Windows/Linux hosted jobs; both macOS jobs were cancelled without a runner in two attempts ([CI](https://github.com/reallabsprojects/real-skill-founder/actions/runs/51049681910)). / میزبان واقعی و macOS نسخهٔ RC10 تأیید نشده.
- [ ] Clean installation/upgrade/rollback or supported portable/host startup / نصب و ارتقا و بازگردانی کامل: only the checks documented above are evidenced; complete outstanding product-specific gates below.
- [x] Direct release assets, SHA-256 manifest and downloads / پیوست ریلیز و هش: All three native release assets independently downloaded on Windows and matched the staged SHA-256 digests. Original immutable raw links remain below. / هر سه پیوست مستقیم با دانلود ناشناس ویندوز و هش تطبیق داده شدند. A checksum is not a publisher signature; see links below. Retest exact bytes and manifest before new release.
- [x] Visual evidence is scoped / تصویر و دمو: The CLI demonstration illustrates review and approval; do not imply real host activation or certified security. / دمو مسیر تایید است، نه گواهی امنیت.
- [x] License and third-party rights are documented / حقوق و مجوز: [MIT code](LICENSE), [rights and scope](docs/RIGHTS-AND-LICENSE.md); skills, dependencies and brand assets retain separate terms.
- [x] Existing project guides and support / راهنما، مستندات و گزارش مشکل: [QA](docs/QA.md), [release](docs/RELEASE.md), [security](SECURITY.md), [compatibility](docs/COMPATIBILITY.md), [changelog](CHANGELOG.md). Issue templates exist. Creator: Amir Mirbagheri · Real Labs.
- [ ] Scan source/artifact secrets for the next release and record SHA-256/SBOM/provenance for new artifact / بررسی مجدد اسرار و فایل‌ها؛ no new build is produced by this documentation change.
- [ ] Final public verification before announcing a new release / بررسی پروفایل، صفحهٔ ریلیز، سایت، دانلود برای نسخهٔ بعدی.

## Versioned downloads / دانلود و صحت فایل

All three native release assets independently downloaded on Windows and matched the staged SHA-256 digests. Original immutable raw links remain below. / هر سه پیوست مستقیم با دانلود ناشناس ویندوز و هش تطبیق داده شدند.

- [Skill ZIP](https://github.com/reallabsprojects/real-skill-founder/releases/download/v1.0.0-rc.10/RealSkillFounder-1.0.0-rc.10-Skill.zip) — Windows anonymous GET, matching SHA-256
- [Code/docs source ZIP](https://github.com/reallabsprojects/real-skill-founder/releases/download/v1.0.0-rc.10/RealSkillFounder-1.0.0-rc.10-CodeDocs-Source.zip) — Windows anonymous GET, matching SHA-256
- [SHA-256 manifest](https://github.com/reallabsprojects/real-skill-founder/releases/download/v1.0.0-rc.10/RealSkillFounder-1.0.0-rc.10-SHA256SUMS.txt) — Windows anonymous GET, matching staged bytes

Historical original snapshot (includes separately reserved artwork):

- [Skill ZIP](https://raw.githubusercontent.com/reallabsprojects/real-skill-founder/4297f2468e8bc6e44655dc3806a6f30325e6af8d/release-assets/RealSkillFounder-1.0.0-rc.10-Skill.zip) — HTTP 200 on audit
- [Source ZIP](https://raw.githubusercontent.com/reallabsprojects/real-skill-founder/4297f2468e8bc6e44655dc3806a6f30325e6af8d/release-assets/RealSkillFounder-1.0.0-rc.10-Source.zip) — HTTP 200 on audit
- [SHA-256 manifest](https://raw.githubusercontent.com/reallabsprojects/real-skill-founder/4297f2468e8bc6e44655dc3806a6f30325e6af8d/release-assets/RealSkillFounder-1.0.0-rc.10-SHA256SUMS.txt) — HTTP 200 on audit

## Product-specific release gates / آزمون‌های لازم قبل از نسخهٔ بعدی

- [ ] Verify macOS matrix and record exact commit/run, remaining real Codex/Claude/Gemini host checks and optional MCP checks separately. / تست macOS و میزبان واقعی.
- [ ] Check tampered plans, symlinks/junctions, reserved names, stale approvals, malware/credential exclusion, rollback and dry-run in isolated workspace. / مسیر امن و بازیابی.
- [x] Verified the attached RC10 code/docs-only source, Skill ZIP and checksum via anonymous Windows downloads; preserved immutable raw links. / دانلود ناشناس و تطبیق هش پیوست‌های جدید تأیید شد.

## Required for every next release / الزامات هر انتشار بعدی

- [ ] Record exact tag, commit, version, supported platforms, release type, build commands, artifact names, platform/architecture, and rollback path. / ثبت نسخه، محیط و مسیر بازگردانی.
- [ ] Run automated tests and user-visible smoke; record pass/fail/skip and unsupported paths; distinguish live device/network from simulation. / ثبت نتایج واقعی.
- [ ] Verify checksums against exact downloadable bytes, verify publisher signatures if claimed, and ensure download links work. / هش و امضای واقعی.
- [ ] Update FA/EN README, About, changelog, versioned release notes, site, actual current-build image/demo and known limitations. / هماهنگی تمام مستندات و رسانه‌ها.
- [ ] Check third-party licenses, artwork/fonts, privacy/security documentation and source/asset secret scans; do not publish private data or broaden licensing. / بررسی حقوق، حریم خصوصی و امنیت.
- [ ] Confirm backup/restore where user data is held, accessibility and performance; preserve existing release tags and assets. / حفظ داده و نسخه‌های قبلی.
- [ ] Verify public links and actual release state after publishing, then announce to approved channels; track genuine feedback, issues and traffic. / بررسی پس از انتشار و بازخورد واقعی.

**Release sign-off / تأیید نهایی:** pending for the next release. A documentation audit is not a new binary release, stability claim or security certification.
