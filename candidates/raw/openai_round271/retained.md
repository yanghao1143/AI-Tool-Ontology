# OpenAI round 271 retained candidates

## Formal ABox entries this round

- `plugin_openai_developers_cursor` + `repo_openai_developers_cursor`: official OpenAI Developers plugin for Cursor. The bundle declares a Cursor plugin manifest, bundles the public OpenAI Docs MCP server configuration, and provides documentation, API Key setup, troubleshooting, Agents SDK, and ChatGPT Apps skills.
- `plugin_openai_developers_claude` + `repo_openai_developers_claude`: official OpenAI Developers plugin for Claude Code. The marketplace/plugin manifest bundles the public OpenAI Docs MCP server and the same developer-workflow skills for Claude Code.
- `plugin_openai_codex_claude_code` + `repo_openai_codex_plugin_cc`: official `@openai/codex-plugin-cc` plugin for Claude Code. It wraps the local Codex CLI/app server for read-only Codex reviews, adversarial review, rescue delegation, session transfer, and background job status/result/cancel commands.

Only closed, schema-safe ABox edges were written: TBox `instance_of` classification and `documented_by` repository evidence edges. Existing historical TBox domain/range warnings were left unchanged rather than expanded with new plugin-to-harness or protocol edges.

## Retained outside the formal ABox

- `openai/evals`: evaluation framework; the controlled TBox still has no dedicated Benchmark/Dataset/Eval class, so the repository remains in the candidate layer.
- `openai/openai-codemod`: skills-only Codex plugin workflow; retained until plugin packaging, marketplace, and official documentation anchors map cleanly to an existing TBox subclass.
- `openai/openai-live-esp32`: experimental and unsupported Live API ESP32 proof of concept; retained because OpenAI does not commit to stability or support.
- `openai/plugins` and `openai/community-plugins`: plugin examples and public marketplace collection; retained until plugin manifest, skill, and MCP packaging boundaries map to existing ontology classes.
- `openai/openai-realtime-console` and `openai/openai-realtime-agents`: official MIT Realtime API example/demonstration repositories. Retained as reference examples without a standalone SDK, API surface, or closed product anchor.
- `openai/homebrew-tools`, `openai/orchard`, `openai/softnet`, `openai/snap-o`, `openai/math`, and `openai/git`: distribution tap, infrastructure/networking, inspection, research-manuscript, or helper artifacts; they do not form a closed AI coding-tool, agent-runtime, SDK, protocol, or permission-boundary relation in the existing TBox.

## Evidence boundary

Only openai.com, platform/developers OpenAI documentation, official OpenAI GitHub repositories, and official repository README/LICENSE/manifest files were used for this round. Community reverse engineering, unpublished algorithms, secret constants, and unreleased model codenames were not collected.
