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
For a root skill omit --path. For local folder use prepare-local. `search` offers repository search and optional authenticated code search. `recommend` inspects at most five SKILL.md files per repository, across up to five repositories. Scores are keyword relevance, not quality or security ratings. `plan` is local and uses a small Persian/English rule set. Inventory checks the selected project target only; the assistant must also check global/native skills. Review every file and dependency. GITHUB_TOKEN is optional for public requests; never paste tokens into chat. No telemetry or downloaded code execution.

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
