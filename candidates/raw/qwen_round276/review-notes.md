# Qwen / Alibaba parallel ontology review — round 276

## Scope

Checked the current ABox against official Alibaba / Model Studio / DashScope / AgentScope / QwenLM public repositories and documented product anchors. Only entries that mapped to an existing controlled TBox class, had a closed public source trail, and a non-empty source list were moved into the formal ABox.

## Formal ABox additions this round

1. `model_piccolo_decision_family` — AgentScope Piccolo open-weight decision model family (4B / 9B / 27B and VL checkpoints).
2. `repo_piccolo_github` — `agentscope-ai/Piccolo` official source repository.
3. `product_agentteams` — AgentTeams collaborative multi-agent runtime platform.
4. `repo_agentteams_github` — `agentscope-ai/AgentTeams` official source repository.
5. `skill_modelstudio_skills` — Model Studio official verified Agent Skills collection.
6. `repo_modelstudio_skills_github` — `modelstudioai/skills` official source repository.
7. `integration_dashscope_claude_code_config` — `@dashscope-js/claude-code-config` DashScope router configuration package.

The additions reuse existing TBox classes (`ModelService`, `RepositoryArtifact`, `Product`, `Skill`, `IntegrationArtifact`) and existing relation signatures. No TBox class, relation signature, standard term, alignment dimension or boundary was added or changed.

## Retained outside the formal ABox

- Benchmark / evaluation dataset and training-workload repositories: retained as candidates unless the TBox later adds an evidence-backed evaluation artifact class.
- Robotics, VLA, navigation and simulated-world repositories: retained outside the ABox pending a dedicated class and closed deployment evidence.
- Archived or superseded AgentScope runtime / UI repositories: retained outside the ABox; the archived upstream status and successor relationship prevent a current runtime claim.
- Repositories without a closed repository license, package manifest or official product anchor: remain in the candidate cache rather than being assigned a formal license status.
- Prompt collections, blog sites and documentation-only hubs are not modeled as standalone software products or skills.

## Boundary rules preserved

- Open-weight repository / checkpoint licenses are kept separate from hosted Model Studio, DashScope and Qwen API service terms, credentials and billing.
- A router configuration package is distinct from a model client SDK.
- The AgentTeams orchestration layer is distinct from the worker agent runtimes it coordinates.
