> **Latest public release candidate: [v1.0.0-rc.9](https://github.com/reallabsprojects/real-skill-founder/releases/tag/v1.0.0-rc.9)** · [Website](https://reallabsprojects.github.io/real-skill-founder/) · [فارسی](README.fa.md)
> This private RC10 candidate incorporates the tagged RC9 improvements and additional filesystem preflight checks. For the last publicly distributed version, use the RC9 link above. RC10 is not stable or publicly released.

# RealSkillFounder

![RealSkillFounder](brand/assets/lockup.svg)

**Find / Verify / Empower** · A Real Labs product · v1.0.0-rc.10

Review-first meta-skill and Python CLI for discovering public GitHub Agent Skills, mapping capability gaps, comparing candidates and managing approved project-local installations. Formerly RealSkillX.

## About
Created by **Amir Mirbagheri** · **Real Labs**. Run `python real-skill-founder/scripts/rsf.py about` for machine-readable credits and version.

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

## What's included
- Local Persian/English capability planning, bounded shortlist generation, lexical relevance ranking and inventory.
- GitHub metadata discovery and commit-pinned text package staging, Git blob checks and SHA-256 manifest.
- Heuristic risk screening, manual review, target-bound approval, no-overwrite first installation.
- Managed integrity verification, update from reviewed same-source stages, recoverable removal and archive restoration.
- Six named project adapters plus generic layout. Manual import for supported hosted environments and prompt fallback for other models.
- Optional experimental read-only MCP bridge (local stdio, no install or update tools).
- Industrial Intelligence identity, bilingual GitHub Pages landing page, CI workflow and release documentation.

## Limitations
This is a release candidate, not a certified security product. Ranking is lexical; binary packages, automatic dependency execution and global/account writes are not supported. The regression suite uses local fixtures. Separate live GitHub discovery and search passed on Linux and Windows; Codex listed the packaged skill in an isolated Linux test. Model-driven activation, other native hosts, optional MCP wire integration and GitHub Actions are unverified. Use trusted single-writer workspaces; checks do not protect against a hostile concurrent filesystem writer, forged local records or all prompt injections. A digest binds data, not human identity. Review licenses before redistribution. The original source code in this candidate is under MIT, copyright 2026 Amir Mirbagheri. Third-party dependencies and skills keep their own terms; brand assets and marks are excluded. Check GitHub Releases for published candidates.

[Persian guide](README.fa.md) · [Compatibility](docs/COMPATIBILITY.md) · [Security](SECURITY.md) · [QA](docs/QA.md) · [Release](docs/RELEASE.md) · [Identity](brand/IDENTITY.md)

[MIT License](LICENSE) · [Rights and scope](docs/RIGHTS-AND-LICENSE.md).

[Native host test scope](docs/HOST-ACCEPTANCE.md).

[GitHub-first publishing guide (Persian)](docs/PUBLISH-FIRST-FA.md).
