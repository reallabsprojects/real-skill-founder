# RC10 terminal workflow — captured example

The 30-second GIF renders excerpts from actual RealSkillFounder v1.0.0-rc.10 CLI output captured on Windows on 22 December 2026. Commands are abbreviated to `rsf.py` and the demonstration directory is normalized to `[demo]` for readability; the one-time test digest is truncated. This is not a host activation recording.

1. Anonymous public GitHub search returned the RealSkillFounder repository.
2. Discovery pinned the exact public RC10 commit `22171fbf019b2b90b5eef7372da0349388e32e3b` and reported its skill path.
3. No public search result was installed: the demo switched to a local, harmless one-file skill named `example`.
4. The fixture review required manual approval; a deliberately incorrect digest was refused and wrote nothing.
5. The matching test digest was supplied to install that fixture only into a disposable project.
6. Verification returned `manifest-matches`. No skill instructions were executed and actual host activation remains unverified.

Reproduce with Python 3.10+ and the pinned dependency from the project in a **new disposable workspace**, using a harmless fixture named example with SKILL.md and a separate empty project directory. Approve only after independently reviewing the content and destination; the digest is not a signature or proof of human consent. Public search requires network access and may be limited by GitHub.
