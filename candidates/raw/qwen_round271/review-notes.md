# Qwen / Model Studio round 271 candidate review

## Official sources checked

- `https://github.com/QwenLM` repository listing
- `https://github.com/agentscope-ai` repository listing
- `https://github.com/dashscope` repository listing
- `https://github.com/modelstudioai` repository listing
- `https://help.aliyun.com/en/model-studio/models`
- README and LICENSE fetches for plausible active Model Studio repositories.

## Closed candidates written to the ABox

1. `product_openagentpack` + `repo_openagentpack_github`
   - OpenAgentPack: declarative managed-agent control plane with CLI, project/YAML workflow, state/plan/apply drift handling, provider adapters and TypeScript SDK.
   - Apache-2.0 LICENSE fetched from the official `modelstudioai/OpenAgentPack` repository.
2. `product_openagentkit` + `repo_openagentkit_github`
   - OpenAgentKit: Managed Agent application plaza/console/server, reusable chat UI, session runtime, React hooks and development skills.
   - Apache-2.0 LICENSE fetched from the official `modelstudioai/OpenAgentKit` repository.
3. `product_openwork` + `repo_openwork_github`
   - OpenWork: local-first ModelStudio desktop agent workflow application for macOS, Windows and Linux.
   - Apache-2.0 LICENSE fetched from the official `modelstudioai/openwork` repository.
4. `repo_modelstudio_cmaas_github`
   - Confidential Model as a Service TEE attestation/encryption solution with Go SDK, CLI, OpenAI- and Anthropic-compatible proxies and audit tool.
   - Apache-2.0 LICENSE fetched from the official `dashscope/dashscope-confidential-maas` repository.

## Candidates retained outside the formal ABox

- Benchmark, evaluation, dataset, world-simulation and agent-data repositories: no closed Benchmark/Dataset TBox class and/or no closed product/tool anchor in the current ABox.
- Archived or superseded AgentScope runtime/UI repositories: retained for provenance only; current `agentscope-ai/agentscope` framework entry already anchors the active AgentScope runtime capabilities.
- Repositories without a fetched LICENSE file or with an unresolved license/anchor: not promoted to ABox.
- Research robotics, autonomous-driving, VLA and manipulation/navigation repositories: public weight/license evidence and closed existing agent/tool anchor are not established in this round.
- `QwenWork` in the Model Studio help page footer is a unrelated product link and is not a hosted Qwen model entry.

## Boundary notes

- OpenAgentPack supports several managed-agent providers; the ABox entry records Bailian/Model Studio as one provider and does not claim the toolkit is Qwen-only.
- Apache-2.0 source/repository licenses are kept separate from hosted Model Studio Managed Agent, API, model-permission and billing service terms.
