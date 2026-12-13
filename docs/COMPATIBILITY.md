# Compatibility matrix — 1.0 release candidate
Host capability is different from model capability. A model cannot install files or add account skills unless its host exposes an authorized mechanism. The packaged skill was listed by Codex in an isolated Linux profile. Model-driven activation and other end-to-end host tests remain pending.

- ChatGPT: upload via Skills where supported; see https://help.openai.com/en/articles/20001066-skills-in-chatgpt . CLI cannot install into the account.
- Codex: project `.agents/skills`; https://developers.openai.com/api/reference/cli .
- Claude Code: project `.claude/skills`; https://code.claude.com/docs/en/skills . Claude hosted import depends on account and host.
- Gemini CLI: project `.gemini/skills`; https://geminicli.com/docs/cli/tutorials/skills-getting-started/ . Gemini web is separate.
- OpenCode: project `.opencode/skills`; https://opencode.ai/docs/skills/ .
- Cursor: project `.cursor/skills` adapter, verify installed host version; https://cursor.com/docs/skills .
- GitHub Copilot: project `.github/skills` adapter retained from 0.1; verify host version.
- DeepSeek and other API or chat models: use portable prompt or an external tool-enabled agent; no native skill marketplace integration is claimed. Direct model API integration remains a roadmap item.

Standard: https://agentskills.io/specification . All filesystem adapters were tested with temporary project folders, not the actual applications.

## RC optional MCP bridge
In a separate virtual environment: `python -m pip install -r requirements-mcp.txt`, then `python real-skill-founder/scripts/bridge.py --project /absolute/project --agent codex`. Configure this command in a host that supports local stdio MCP. The default exposes local analysis and inventory; network recommendations require startup flag `--enable-network` and curated generic queries. No lifecycle writes are exposed. MCP SDK v1 usage: https://py.sdk.modelcontextprotocol.io/v1/ . SDK and host wire integration were not run locally; Python tool functions were tested. Remote hosted model APIs need an external host or native import, not this stdio process alone.
