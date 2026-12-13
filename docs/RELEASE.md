# Public release gate — v1.0.0-rc.6
Publication staging only. Do not mark the candidate stable by renaming it.

- [x] Local Linux and Windows regression and live GitHub smoke evidence for RC6 runtime; see [QA](QA.md).
- [x] Packaged skill discovery through Codex on isolated Linux; model use remains untested.
- [x] Apply MIT to the original source code, copyright 2026 Amir Mirbagheri; see [license](../LICENSE).
- [ ] Verify applicable third-party notices and rights to use the brand assets for the intended publication; see [rights](RIGHTS-AND-LICENSE.md).
- [ ] With authorization, stage the source contents in a private repository; include hidden workflows and exclude test workspaces, credentials and historical private reports.
- [ ] Run GitHub Actions against the exact release commit. Save all six regression matrix results and live smoke output. A failed or skipped relevant gate is not a pass.
- [ ] If suitable for a public preview, release as a **pre-release** with tag `v1.0.0-rc.6`. Attach the release assets and their regenerated SHA-256 manifest. Preserve the approved MIT notice and keep any third-party terms distinct. A stable release is a separate promotion with updated artifacts, tests and claims.
- [ ] After final publication approval, verify visibility, download each asset without authentication and compare its checksum. Recheck links before activating public GitHub Pages from `main:/docs` or promoting the release.
