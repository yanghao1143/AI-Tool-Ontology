# OpenAI round 265 retained candidates

## Formal ABox entries this round

- `boundary_openai_fence`: SecurityBoundary for the official `openai/fence` GitHub Action runner egress filtering, sudo/Docker lockdown, audit reporting, and runner service checks.
- `repo_openai_fence`: RepositoryArtifact source repository for the Fence Action, README, security documentation, license, and tests.

## Retained outside the formal ABox

- `openai/evals`: evaluation framework. The controlled TBox still has no dedicated Benchmark/Dataset/Eval class, so the repository remains in the candidate layer.
- `openai/openai-codemod`: skills-only Codex plugin workflow; retained until plugin packaging, marketplace, and official documentation anchors map cleanly to an existing TBox subclass.
- `openai/openai-live-esp32`: experimental and unsupported Live API ESP32 proof of concept; retained because OpenAI does not commit to stability or support.
- `openai/plugins` and `openai/community-plugins`: Codex plugin examples and public marketplace collection; retained until plugin manifest, skill, and MCP packaging boundaries map to existing ontology classes.
- `openai/openai-realtime-console` and `openai/openai-realtime-agents`: official MIT Realtime API example/demonstration repositories. Retained as reference examples without a standalone SDK, API surface, or closed product anchor.
- `openai/homebrew-tools`, `openai/orchard`, `openai/softnet`, `openai/snap-o`, and `openai/math`: reviewed against the repository listing. These are distribution tap, VM networking/infrastructure, mobile app inspection, or research-manuscript artifacts; they do not form a closed AI coding-tool, agent-runtime, SDK, protocol, or permission-boundary relation in the existing TBox.

## Evidence boundary

Only openai.com, platform/developers OpenAI documentation, official OpenAI GitHub repositories, and official repository README/LICENSE files were used for this round. Community reverse engineering, unpublished algorithms, secret constants, and unreleased model codenames were not collected.
