# Public pre-release — v1.0.0-rc.10

RC10 is published as a **pre-release**, not stable. The release tag remains `22171fbf019b2b90b5eef7372da0349388e32e3b`.

[Skill ZIP](https://github.com/reallabsprojects/real-skill-founder/releases/download/v1.0.0-rc.10/RealSkillFounder-1.0.0-rc.10-Skill.zip) · [Code & docs ZIP (artwork omitted)](https://github.com/reallabsprojects/real-skill-founder/releases/download/v1.0.0-rc.10/RealSkillFounder-1.0.0-rc.10-CodeDocs-Source.zip) · [SHA-256 checksums](https://github.com/reallabsprojects/real-skill-founder/releases/download/v1.0.0-rc.10/RealSkillFounder-1.0.0-rc.10-SHA256SUMS.txt)

Original immutable raw snapshot (brand artwork is not MIT): [Release notes](https://github.com/reallabsprojects/real-skill-founder/releases/tag/v1.0.0-rc.10) · [Skill ZIP](https://raw.githubusercontent.com/reallabsprojects/real-skill-founder/4297f2468e8bc6e44655dc3806a6f30325e6af8d/release-assets/RealSkillFounder-1.0.0-rc.10-Skill.zip) · [Full source snapshot (brand artwork excluded from MIT)](https://raw.githubusercontent.com/reallabsprojects/real-skill-founder/4297f2468e8bc6e44655dc3806a6f30325e6af8d/release-assets/RealSkillFounder-1.0.0-rc.10-Source.zip) · [SHA-256 checksums](https://raw.githubusercontent.com/reallabsprojects/real-skill-founder/4297f2468e8bc6e44655dc3806a6f30325e6af8d/release-assets/RealSkillFounder-1.0.0-rc.10-SHA256SUMS.txt)

These original commit-pinned raw downloads remain complete and verified. GitHub Releases is the canonical entry point; The three native attachments were independently downloaded anonymously on Windows and matched their staged SHA-256 digests. They are separate from the original raw snapshot.

- [x] Linux Python 3.12: 81 local regressions passed.
- [x] Windows Python 3.12: 78 local regressions passed, 3 symbolic-link creation tests skipped; no failures.
- [x] Skill archive contents match the tested source package; public commit-pinned ZIPs rehashed against published checksum manifest.
- [x] Captured live anonymous search and separate fixture review/install/verify demo; no third-party skill execution or host activation.
- [x] MIT applies only to original source and associated developer documentation: [license scope](RIGHTS-AND-LICENSE.md).
- [ ] Complete GitHub Actions on this exact runtime commit across Linux, Windows and macOS with Python 3.10/3.12. Record actual runner architecture; an Intel run cannot certify ARM.
- [ ] Complete [Host acceptance](HOST-ACCEPTANCE.md) before advertising working model-driven activation per host.

Do not mark as stable until remaining applicable gates pass. Previous public tag v1.0.0-rc.9 remains the rollback link. Published package ZIPs and tags are not modified by later documentation revisions.
