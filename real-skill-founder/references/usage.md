# RealSkillFounder CLI and host guide
Run from the extracted repository with Python 3.10+ and PyYAML in a virtual environment. For skill-only ZIP, the script is `real-skill-founder/scripts/rsf.py` after extraction.

```sh
python -m pip install -r requirements.txt
python real-skill-founder/scripts/rsf.py targets
python real-skill-founder/scripts/rsf.py plan "React design and testing" --project . --agent codex
python real-skill-founder/scripts/rsf.py recommend "frontend testing" --limit 3
python real-skill-founder/scripts/rsf.py discover OWNER/REPO
python real-skill-founder/scripts/rsf.py prepare OWNER/REPO --ref COMMIT --path skills/example --out review-example
python real-skill-founder/scripts/rsf.py approval review-example --project . --agent codex
# Review the entire package and the exact destination; obtain human approval first.
python real-skill-founder/scripts/rsf.py install review-example --project . --agent codex --approve APPROVAL_SHA256
python real-skill-founder/scripts/rsf.py list --project . --agent codex
```
For a root skill omit --path. For local folder use prepare-local. `search` offers repository search and optional authenticated code search. `recommend` inspects at most five SKILL.md files per repository, across up to five repositories. Scores are keyword relevance, not quality or security ratings. `plan` is local and uses a small Persian/English rule set. Inventory checks the selected project target only; the assistant must also check global/native skills. Review every file and dependency. GITHUB_TOKEN is optional for public requests; prefer anonymous discovery. If authentication is necessary, use a dedicated short-lived token with minimum read-only access for the chosen public API operation, never broad private-repository, administration or write permissions. Do not paste tokens into chat, commands, logs or review packages. Unset the temporary environment when finished; revoke exposed tokens. No telemetry or downloaded code execution.

| Target | Project path / mechanism |
|---|---|
| Codex | `.agents/skills` |
| Claude Code | `.claude/skills` |
| Copilot | `.github/skills` |
| Gemini CLI | `.gemini/skills` |
| Cursor | `.cursor/skills` (verify host version) |
| OpenCode | `.opencode/skills` |
| generic | `.agents/skills` layout only |
| ChatGPT / Claude web | native import when supported by account; no CLI account write |
| DeepSeek / Gemini web / other models | portable prompt or external agent host; no native installation assumed |

Project-directory writes are implemented and tested locally; actual activation inside hosts is not tested. See repository `docs/COMPATIBILITY.md` for sources and `portable/` for the prompt-only mode. A digest binds bytes and target, not human identity; the caller must obtain approval.

## Offline RC10 walkthrough (disposable local fixture)

Use a fresh directory, separate from your real project and host skill folders. In a shell (POSIX example), from the extracted source root:

```sh
mkdir -p qa-local/demo-fixture qa-local/project
cat > qa-local/demo-fixture/SKILL.md <<'EOF'
---
name: demo-fixture
description: Harmless local installation test
license: MIT
---
Read this sample text; do not execute commands.
EOF
python real-skill-founder/scripts/rsf.py prepare-local qa-local/demo-fixture --out qa-local/review
python real-skill-founder/scripts/rsf.py approval qa-local/review --project qa-local/project --agent codex
```

The folder name must match the `name` in `SKILL.md`; the staging output must not already exist. Review the fixture, staged files and `review.json` manually. Check the exact `destination` in the second command, then obtain explicit human approval for that review and destination. Only then copy **`approval_sha256`** (not `review_sha256`) into the next command:

```sh
python real-skill-founder/scripts/rsf.py install qa-local/review --project qa-local/project --agent codex --approve APPROVAL_SHA256
python real-skill-founder/scripts/rsf.py verify demo-fixture --project qa-local/project --agent codex
```

Expected: installation below `qa-local/project/.agents/skills/demo-fixture` and `status: manifest-matches`. A wrong digest or changed target must fail; the same fixture cannot overwrite an existing skill. `activation: not verified` is correct: no host is launched. This offline workflow needs no GitHub token or network search. Keep the test folder separate, and use a newly named disposable directory for a repeat run. A digest binds the review and target, not the person's identity.

## Release candidate lifecycle
```sh
python real-skill-founder/scripts/rsf.py pack "React design" --project . --agent codex
python real-skill-founder/scripts/rsf.py verify example --project . --agent codex
python real-skill-founder/scripts/rsf.py remove example --project . --agent codex
# After human approval repeat with --approve DIGEST to quarantine.
python real-skill-founder/scripts/rsf.py archives example --project . --agent codex
python real-skill-founder/scripts/rsf.py restore example --archive-id ID --project . --agent codex
python real-skill-founder/scripts/rsf.py update example --stage review-new --project . --agent codex
```
`restore` and `update` also require a second invocation with the approved digest. Update requires a reviewed stage with the same repository/path and a different commit. To roll back, quarantine the current version and restore the old archive ID. The vault is `.rsf-vault/`; back it up separately. Do not run lifecycle operations concurrently. A process crash between moving and installing may require manual restore. `pack --online` sends only curated generic capability terms, never the input task itself.
