# QA — v1.0.0-rc.6
Evidence applies to unchanged RC6 runtime and packaged skill. Publication staging updates documentation and CI configuration, not runtime files.

| Check | Result | Scope |
|---|---|---|
| Linux regressions | 62 passed | Local fixtures, CLI adapters, Persian handling, rate-limit behavior |
| Windows 10 regressions | 61 passed; 1 skipped; no failures | Windows 10 build 19045, Python 3.12.16; symlink fixture was not exercised |
| Live GitHub | Passed on Linux and Windows | 20 paths, 20 public hits per environment; pinned commit `c82f95bc9d46711013adb11f692bcd915f559ce0` of `anthropics/skills`; no remote installation or execution |
| Linux Codex | Skill listing succeeded | Clean local profile, named packaged skill discovered; no model interaction |
| GitHub Actions, macOS, integrated MCP, other host activations | Not verified | Don't represent these as supported through end-to-end testing |

Persian summary: لینوکس ۶۲ آزمون موفق؛ ویندوز ۶۱ موفق و یک آزمون لینک نمادین اجرا نشد. کشف و جست‌وجوی واقعی GitHub روی هر دو سیستم موفق بود. شناخته‌شدن اسکیل در فهرست Codex روی لینوکس تأیید شد، نه استفاده توسط مدل. بررسی GitHub Actions، macOS، یکپارچگی MCP و فعال‌سازی سایر میزبان‌ها باز است.
