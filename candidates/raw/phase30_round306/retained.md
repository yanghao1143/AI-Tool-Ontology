# phase30 round306 retained candidates (not promoted to ABox)

Source: https://code.claude.com/docs/en/env-vars (official), changelog 2.1.332.

## Promoted this round
- 20 VERTEX_REGION_CLAUDE_* per-model region routing vars (Capability, integrates_with channel_vertex_agent_platform).
- 5 retired/no-op environment variables (Capability, constrained_by provider auth grouping):
  CLAUDE_CODE_AUTO_BACKGROUND_WORKER_CHECKIN_SECONDS, CLAUDE_CODE_CONNECT_TIMEOUT_MS,
  CLAUDE_CODE_ENABLE_OPUS_4_7_FAST_MODE, CLAUDE_CODE_OPUS_4_6_FAST_MODE_OVERRIDE,
  CLAUDE_SUBAGENT_BG_SHELL_MAX_MS.

## Deferred (kept out of ABox)
- Pinned-model /model picker display variables (ANTHROPIC_DEFAULT_{FABLE,HAIKU,OPUS,SONNET}_MODEL_NAME /
  _DESCRIPTION / _SUPPORTED_CAPABILITIES): display-name/description/capability overrides for a pinned tier model.
  Concept already anchored by doc_cloud_provider_default_model_pin_env_vars; per-tier micro-vars deferred as an
  aggregate config rather than 12 parallel leaf instances. Promote later only if TBox model-picker display
  config needs a dedicated subclass.
- CSS theme tokens (--accent-*, --bg-*, --border-*, --banner-height etc.) on CLI/settings pages: UI styling,
  not CLI flags, no ontology concept.
