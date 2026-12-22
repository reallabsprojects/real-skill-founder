# Changelog

## v1.0.0-rc.10 (public pre-release)

- Reconcile main with tagged RC9 and preserve the existing public release history.
- Reject Windows reserved console device names and filesystem redirection in staging, review, approval, install, inventory and lifecycle paths before mutation. The Windows reparse check uses portable lstat metadata, not Python 3.12-only junction APIs.
- Skip incomplete repository metadata without losing independent recommendations, reject malformed trees and omit symlink SKILL.md entries from discovery.
- New offline safety and malformed-provider regressions; no native host activation claim.

## v1.0.0-rc.9 (candidate)

- Recognize Persian and Arabic planning keywords with vowel marks or elongation in local discovery.
- Added five offline CLI regressions, including mixed-language detection and word boundaries.

## v1.0.0-rc.8 (candidate)

- Missing or invalid search result collections now produce a readable retry message; a valid empty result remains distinct. Independent shortlist searches continue after one unreadable response.
- Added a manual alternate Intel runner for CI capacity incidents without replacing the normal Apple Silicon coverage.

## v1.0.0-rc.7

- Malformed GitHub response bodies now return a clean, actionable error; later independent shortlist entries can still be checked.
- Added a read-only `about` command with creator credits and version.

## 1.0.0-rc.6
- Distinguish GitHub rate limits from unrelated access denials and stop remaining remote calls for the current search.
- Preserve local recommendations and report the retry window when supplied. No automatic retry.

## 1.0.0-rc.5
- Recognize privacy and data-protection phrases in Persian.

## 1.0.0-rc.4
- Prevent the CLI and bridge from writing Python bytecode into the reviewed skill folder.
- Three new subprocess regressions for Persian planning, privacy and repeated staging.
- GitHub-first release order; site redesign deferred until repository publication.

## 1.0.0-rc.3
- Seven packaged CLI adapter subprocess tests (51 total passing locally).
- Expanded live GitHub CI smoke; independent host acceptance instructions.
- Updated private release site and legal gate.

## 1.0.0-rc.2
- Harden cross-platform directory collisions, reserved Windows paths, repository visibility and update approval binding.
- 44 local tests and manual live smoke workflow; release and rights gates.
## 0.9.0-rc.1
- Industrial Intelligence brand refresh (no violet), new vector mark and Pages site.
- Project packs, managed verification, reviewed updates, quarantine and restore.
- Experimental local read-only MCP bridge, network opt-in.
- Persian README, release candidate checklist and regression tests.
## 0.2.0-alpha
- Renamed RealSkillFounder; local bilingual planning, ranking and project adapters.
## 0.1.0-alpha
- Initial reviewed GitHub installer.
