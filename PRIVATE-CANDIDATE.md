# Private engineering candidate - 2026-12-27
**NOT A PUBLIC RELEASE; do not install or publish automatically.**

- Public baseline: v1.0.0-rc.10.
- Verified public main: `ecffd5a2d96d12faca4a1acdef1efc45d71fa042`.
- Candidate modifications: P01 hardlink alias rejection in local candidate and stage, review, managed integrity and lifecycle; eight original regression tests restored. Optional token guidance is read-only/least-privilege.
- Source and standalone archive build metadata identify the private candidate commit separately. The runtime version stays at the public baseline until an approved new version/tag; archive labels explicitly say PRIVATE, and historic public release assets remain immutable.
- Local QA: 89/89 Python offline tests passed on integrated working tree. No actual third-party skill, token, network, host activation or macOS tested. Candidate extraction/reproducibility evidence is supplied separately.
- Release blockers: Verify supported hosts, macOS, actual isolated installation/rollback and security review before a release.
- No new license grant, user count, stable claim, public release, tag, or signed publisher assertion is made. Preserve all existing rights notices and relevant third-party terms. No owner approval to publish this candidate is inferred from the engineering handoff.

Review [release checklist](RELEASE_CHECKLIST.md), [95-control evidence register](docs/RELEASE_STANDARD_V2.md), and [support/recovery](docs/SUPPORT.md).
