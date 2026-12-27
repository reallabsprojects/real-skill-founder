# RealSkillFounder support and recovery

Use the documented [local disposable fixture walkthrough](../real-skill-founder/references/usage.md#offline-rc10-walkthrough-disposable-local-fixture) before reviewing external skills. The published tool is review-first, not a sandbox, and installation is not proof of host safety.

- Setup/help: [README](../README.md), [compatibility](COMPATIBILITY.md), [host acceptance](HOST-ACCEPTANCE.md) and [QA](QA.md). Run the documented help command from extracted source in a supported virtual environment.
- Missing dependencies or host support: check Python version and supported host/documented locations first. Do not silently switch to an unsupported host or bypass OS security.
- Review refusal, hash mismatch, or stale approval: stop installation. Recreate and inspect the review in a disposable project, then approve only the specific reviewed candidate. Do not modify the manifest to suppress a mismatch.
- Recovery/rollback: retain a separate copy of the project-local skill folder and metadata before changing an existing installation. Use only the documented lifecycle operations after checking the affected path. Verify the restored manifest and host state in a disposable workspace. Never delete global or unrelated skills. Complete native-host recovery tests are pending separately.
- Public GitHub access can be rate limited; use an offline fixture or wait. Never share tokens. If a token is intentionally supplied, use minimum necessary access. Do not include it in logs or reports.

Report an issue with release/commit, Python/OS/host version, sanitized reproduction, and expected vs actual output. Use the [security reporting route](../SECURITY.md) for vulnerabilities; [contribution guide](../CONTRIBUTING.md) for tests. Never attach credentials, private source or an unreviewed third-party skill.
