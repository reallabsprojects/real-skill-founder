> **Latest public pre-release: [v1.0.0-rc.10](https://github.com/reallabsprojects/real-skill-founder/releases/tag/v1.0.0-rc.10)** · [Website](https://reallabsprojects.github.io/real-skill-founder/) · [فارسی](README.fa.md)

**Main-branch CI note (2026-12-30):** [run 52270318843](https://github.com/reallabsprojects/real-skill-founder/actions/runs/52270318843) passed all four Ubuntu/Windows Python 3.10/3.12 regression jobs; both macOS jobs were cancelled before running, so the overall run is not green and macOS remains unverified. The [separate live smoke](https://github.com/reallabsprojects/real-skill-founder/actions/runs/52270318914) succeeded. These results do not change the RC10 release tag.
> Review-first, not stable; no claim of automatic host activation.

# RealSkillFounder

![RealSkillFounder](brand/assets/lockup.svg)

**Find / Verify / Empower** · A Real Labs product · v1.0.0-rc.10

Review-first meta-skill and Python CLI for discovering public GitHub Agent Skills, mapping capability gaps, comparing candidates and managing approved project-local installations. Formerly RealSkillX.

## About
Created by **Amir Mirbagheri** · **Real Labs**. Run `python real-skill-founder/scripts/rsf.py about` for machine-readable credits and version.

## Try RC10

[Skill ZIP](https://github.com/reallabsprojects/real-skill-founder/releases/download/v1.0.0-rc.10/RealSkillFounder-1.0.0-rc.10-Skill.zip) · [Code & docs ZIP (artwork omitted)](https://github.com/reallabsprojects/real-skill-founder/releases/download/v1.0.0-rc.10/RealSkillFounder-1.0.0-rc.10-CodeDocs-Source.zip) · [SHA-256 checksums](https://github.com/reallabsprojects/real-skill-founder/releases/download/v1.0.0-rc.10/RealSkillFounder-1.0.0-rc.10-SHA256SUMS.txt)

Original immutable raw snapshot (brand artwork is not MIT): [Skill ZIP](https://raw.githubusercontent.com/reallabsprojects/real-skill-founder/4297f2468e8bc6e44655dc3806a6f30325e6af8d/release-assets/RealSkillFounder-1.0.0-rc.10-Skill.zip) · [Full source snapshot (brand artwork excluded from MIT)](https://raw.githubusercontent.com/reallabsprojects/real-skill-founder/4297f2468e8bc6e44655dc3806a6f30325e6af8d/release-assets/RealSkillFounder-1.0.0-rc.10-Source.zip) · [SHA-256 checksums](https://raw.githubusercontent.com/reallabsprojects/real-skill-founder/4297f2468e8bc6e44655dc3806a6f30325e6af8d/release-assets/RealSkillFounder-1.0.0-rc.10-SHA256SUMS.txt)

![30-second RC10 CLI walkthrough: live search and disposable fixture installation](docs/demo/rsf-rc10-cli.gif)

The 30-second walkthrough renders actual Windows CLI output: anonymous GitHub search, pinned discovery, local sample review, an intentionally wrong digest refused, matching test approval, and manifest verification in a disposable project. It does not install a third-party skill or activate a host. [Demo details](docs/demo/README.md).

**Verified:** Linux Python 3.12: 81 tests passed. Windows Python 3.12: 78 passed, 3 skipped because symbolic-link creation was unavailable; no failures. RC10 native macOS and model-driven host activation are not verified.

## Quick start
Requires Python 3.10+ and a virtual environment. From extracted source:

```sh
python -m venv .venv
# Activate the virtual environment before continuing.
python -m pip install -r requirements.txt
python real-skill-founder/scripts/rsf.py --help
python real-skill-founder/scripts/rsf.py pack "React design and testing"
python real-skill-founder/scripts/rsf.py pack "React design and testing" --online
```

Import the `real-skill-founder/` folder in an Agent Skills-compatible host, or use the [portable prompt](portable/UNIVERSAL-PROMPT.md) in other chat models. Follow the [CLI guide](real-skill-founder/references/usage.md) for staging, reviewing, approving and installing exact source revisions. No candidate code executes automatically. The CLI writes files; native host activation is separate.

For a token-free practice run, use the [disposable local fixture walkthrough](real-skill-founder/references/usage.md#offline-rc10-walkthrough-disposable-local-fixture). It explains where to read the review, which digest to approve, and how to verify the installed files without launching a host.

## What's included
- Local Persian/English capability planning, bounded shortlist generation, lexical relevance ranking and inventory.
- GitHub metadata discovery and commit-pinned text package staging, Git blob checks and SHA-256 manifest.
- Heuristic risk screening, manual review, target-bound approval, no-overwrite first installation.
- Managed integrity verification, update from reviewed same-source stages, recoverable removal and archive restoration.
- Six named project adapters plus generic layout. Manual import for supported hosted environments and prompt fallback for other models.
- Optional experimental read-only MCP bridge (local stdio, no install or update tools).
- Industrial Intelligence identity, bilingual GitHub Pages landing page, CI workflow and release documentation.

## Limitations
This is a release candidate, not a certified security product. Ranking is lexical; binary packages, automatic dependency execution and global/account writes are not supported. The regression suite uses local fixtures. Separate live GitHub discovery and search passed on Linux and Windows; Codex listed the packaged skill in an isolated Linux test. Model-driven activation, other native hosts, optional MCP wire integration and complete RC10 hosted CI are unverified. Use trusted single-writer workspaces; checks do not protect against a hostile concurrent filesystem writer, forged local records or all prompt injections. A digest binds data, not human identity. Review licenses before redistribution. The original source code in this candidate is under MIT, copyright 2026 Amir Mirbagheri. Third-party dependencies and skills keep their own terms; brand assets and marks are excluded. Check GitHub Releases for published candidates.

[Persian guide](README.fa.md) · [Compatibility](docs/COMPATIBILITY.md) · [Security](SECURITY.md) · [QA](docs/QA.md) · [Release](docs/RELEASE.md) · [Identity](brand/IDENTITY.md)

[MIT License](LICENSE) · [Rights and scope](docs/RIGHTS-AND-LICENSE.md).

[Native host test scope](docs/HOST-ACCEPTANCE.md).

[GitHub-first publishing guide (Persian)](docs/PUBLISH-FIRST-FA.md).

[Release readiness checklist / چک‌لیست انتشار و وضعیت آزمون‌ها](RELEASE_CHECKLIST.md)

### Optional authenticated discovery
The default for public discovery is anonymous. If GitHub requires authentication for a chosen read-only request, use a dedicated, short-lived, minimally privileged token; never use broad private-repository or write access. Set GITHUB_TOKEN only in a secure temporary process environment, never in source, chat, command arguments or logs. Review [security and token handling](SECURITY.md#optional-github-access-token). Offline fixture tests require no token.

## Start exploring in about 60 seconds

With Python 3.10+ and dependencies already prepared, inspect the RC10 disposable local fixture walkthrough, digest review and CLI help; no token or host activation.

This is a short orientation, not an installation-time promise. Prepare documented prerequisites before running local examples. See the [release readiness checklist](RELEASE_CHECKLIST.md) for known limits and exact version evidence.

[Roadmap and feedback priorities](docs/ROADMAP.md) · [راهنمای فارسی](README.fa.md)

**Feedback:** Report unclear fixture step and redacted OS/Python output. [Issues](https://github.com/reallabsprojects/real-skill-founder/issues). Use SECURITY for vulnerability reports; no private data.
