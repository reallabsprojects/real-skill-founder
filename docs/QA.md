# QA — v1.0.0-rc.10

Current RC10 evidence is below. The following RC6 section is retained as historical evidence only.

## Historical RC6 baseline
Evidence applies to unchanged RC6 runtime and packaged skill. Publication staging updates documentation and CI configuration, not runtime files.

| Check | Result | Scope |
|---|---|---|
| Linux regressions | 62 passed | Local fixtures, CLI adapters, Persian handling, rate-limit behavior |
| Windows 10 regressions | 61 passed; 1 skipped; no failures | Windows 10 build 19045, Python 3.12.16; symlink fixture was not exercised |
| Live GitHub | Passed on Linux and Windows | 20 paths, 20 public hits per environment; pinned commit `c82f95bc9d46711013adb11f692bcd915f559ce0` of `anthropics/skills`; no remote installation or execution |
| Linux Codex | Skill listing succeeded | Clean local profile, named packaged skill discovered; no model interaction |
| GitHub Actions at initial private staging commit | Live public-read smoke and both Linux regression jobs passed; Windows and macOS jobs exposed two fixture pathname-alias assertions | These two test fixtures now normalize the existing scratch directory before constructing expected paths. Re-run the matrix for this exact patch before promoting; this change does not modify runtime checks. |
| macOS native host activation, integrated MCP, other host activations | Not verified | Passing regressions are not an end-to-end host activation test |

Persian summary: لینوکس ۶۲ آزمون موفق؛ ویندوز ۶۱ موفق و یک آزمون لینک نمادین اجرا نشد. کشف و جست‌وجوی واقعی GitHub روی هر دو سیستم موفق بود. شناخته‌شدن اسکیل در فهرست Codex روی لینوکس تأیید شد، نه استفاده توسط مدل. در اجرای اول CI، آزمون زنده و دو نوبت لینوکس موفق بودند؛ دو مقایسهٔ مسیر در تست‌های ویندوز و مک اصلاح شدند و نتیجه فقط پس از اجرای دوبارهٔ ماتریس روی همین تغییر قابل اعلام است. فعال‌سازی در مک و میزبان‌های دیگر و یکپارچگی MCP هنوز تأیید نشده‌اند.

## Hosted macOS runner capacity

In [RC7 Tests #5](https://github.com/reallabsprojects/real-skill-founder/actions/runs/49150636125), both macOS jobs were never acquired by hosted runners. This was an infrastructure failure, not a macOS application pass or fail. GitHub also reported an internal server error.

Push and PR keep the six-job matrix (Linux, Windows, macOS ARM, Python 3.10/3.12). If the ARM runner does not acquire a job, retry at the same commit, or dispatch **Tests** for the same commit with `macos-15-intel`, where available. Record the runner architecture in release notes: an Intel pass does not certify Apple Silicon. Keep pending gates explicit and avoid repeated retries while capacity is constrained.

## Private RC10 check (2026-12-22)

- Current public main was RC7 runtime with RC9 download notices. The isolated candidate merges the exact RC9 tag into current main without modifying the public history.
- 81 offline tests pass locally on Linux Python 3.12.16; previous RC9 merged baseline passed 72. New checks cover preflight, filesystem redirection, reserved device names, incomplete metadata, malformed trees and regular-file-only discovery.
- Windows reparse metadata behavior is covered in synthetic fixtures; actual RC10 Windows and macOS/Junction behavior is not yet verified.
- Historical public main CI run [51027444044](https://github.com/reallabsprojects/real-skill-founder/actions/runs/51027444044) completed Ubuntu and Windows on Python 3.10/3.12 successfully; both macOS jobs were cancelled with no executed steps. This is not a macOS application pass or fail. RC10 must run its own matrix.
- Model-driven activation and optional MCP wire integration remain unverified.


## RC10 public pre-release and Windows verification (2026-12-22)

- Exact released runtime commit: `22171fbf019b2b90b5eef7372da0349388e32e3b`. The current post-release documentation does not alter that tag or its assets.
- Windows Python 3.12: 78 tests passed, 3 symbolic-link creation tests skipped due to unavailable privileges; no failures. Linux Python 3.12: all 81 tests passed.
- A credential-free live Windows CLI search returned the public project and discovery pinned the RC10 commit. A separate disposable fixture verified staging, incorrect digest refusal before any write, matching test digest installation and managed manifest verification. [Captured 30-second demo](demo/README.md).
- RC10 macOS, complete hosted CI matrix and model-driven native host activation remain gates, not achievements.


## RC10 hosted test fixture correction (2026-12-22)

The exact public runtime tag [run 51043311508](https://github.com/reallabsprojects/real-skill-founder/actions/runs/51043311508) passed both Ubuntu jobs (Python 3.10/3.12). Both Windows jobs ran all 81 tests, with 80 passing and one failing assertion in the same simulated path-redirection test ([3.10 log](https://github.com/reallabsprojects/real-skill-founder/actions/runs/51043311508/job/157596694492#step:5:95), [3.12 log](https://github.com/reallabsprojects/real-skill-founder/actions/runs/51043311508/job/157596694793#step:5:95)). Both macOS jobs were cancelled without execution; macOS remains unverified.

The simulated test matched the original temporary directory spelling even though the runtime correctly canonicalizes the project path before checking its target. The test-only main correction explicitly exercises an alias, matches the canonical target and verifies the simulated redirection probe was called. This reproduced the fixture problem and preserves the actual rejection assertion. No released runtime code, tag or ZIP was changed.

After the fixture correction: Linux Python 3.12 all 81 passed; native Windows Python 3.12: 78 passed, three real symlink-creation cases skipped as unavailable, no failures. Corrected hosted CI results are recorded below; the old release run remains historical.

## RC10 independent recheck (2026-12-24)

- Exact tag source and code/docs-only derivative each passed 81 local Linux tests. Exact Skill ZIP passed a separate disposable fixture CLI review, target/digest rejection, explicit test approval, install, tamper detection and recovery. No real host was launched.
- The current main [Tests run](https://github.com/reallabsprojects/real-skill-founder/actions/runs/51590113117) produced Linux/Windows job artifacts. GitHub reported internal server error and both macOS runners could not be acquired; this is an infrastructure limitation, not an observed macOS product failure or pass.
- Original source/skill and checksum raw URLs returned their expected bytes. Their exact original hashes are in the immutable manifest linked from [release](RELEASE.md). The source snapshot contains separately reserved identity artwork.

- Independent Windows anonymous native downloads verified: code/docs-only source 54,402 bytes (SHA-256 43e0de3faa4c9787801bfccbde5cc499ad5ff6755dc993c9c699583227c34b70), Skill 18,984 bytes (2f59a174c35fc459e64a9c40a499c66c075cc33d981571e6090b0d64718a5dfe), manifest 220 bytes (b7adeed84bf46148c162b54761006f7dcbf6451e38b6706d1a31d06d83f52bff). All matched staged hashes. This evidence is not a publisher signature.
