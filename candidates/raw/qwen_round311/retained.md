# Qwen round311 retained candidates (not admitted to ABox)

Dedupe against existing 115 Qwen/Alibaba instances and 301 relations by instance ID,
label, source URL and triple. GitHub org REST listing anonymous 403; org HTML scraping used.

## Admitted
- repo_qwen_flashqla_github — QwenLM/FlashQLA, MIT LICENSE verified on raw main branch;
  high-performance linear attention kernel library (TileLang / GDN Chunked Prefill).
  RepositoryArtifact; instance_of + vendor_alibaba offers edges closed.

## Retained at candidate layer
- QwenLM/Omnilingua-Bench: multilingual omni-modal evaluation benchmark dataset; TBox has no
  Benchmark/Dataset/Eval class, and root LICENSE not readable on main; must be added at TBox layer first.
- QwenLM/qwen-mm-plugins-hub: documentation/tool-reference/cookbook hub for Qwen-MM-Plugins;
  content site and docs collection, no standalone open-source license anchor; carried by existing
  plugin_qwen_mm_plugins node.
- QwenLM/qwen-code-docs: documentation translation tooling (Nextra + Qwen API); internal docs-site
  generator, not an AI agent/SDK/model entry; no closed product anchor in official Model Studio docs.
- Model list subvariants (qwen-audio-3.1-*, qwen-image-3.0-pro, qwen3.7-embedding/rerank,
  qwen3.8-omni-flash, qwen4-max, qwen3.7-plus): carried by existing Audio / Image / Embedding /
  Omni / family representative nodes; open-weight and hosted API terms stay modeled separately.
- Benchmark/eval, Robotics/VLA/navigation/autonomous-driving, AgentID identity, archived
  bricks/runtime/studio, cookbook/examples/templates: same retention reasons as rounds 296–309.

Anonymous 403 / Cloudflare pages: official model list and llms.txt fetched; platform GitHub org
REST unavailable. No secrets, unpublished codenames, reverse-engineered internals admitted.
