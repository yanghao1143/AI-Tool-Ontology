# Phase 15 round304 retained candidates (not promoted to ABox)

Dedupe against 5413 instances / 11087 relations; TBox 32 classes, 14 relation signatures.

## No closed new concept this round
- Official docs llms.txt: 232 links; after stripping `.md`, all English doc pages map to existing instance sources; only multilingual index files (`_llms/*.txt`) remain unmatched, which are not ontology concepts.
- Changelog: latest remains 2.1.332 (no 2.1.333); all CLI flags and environment-variable tokens in the 332 segment match existing instances.

## Retained, not promoted
1. Per-model Vertex Agent Platform region override env vars (`VERTEX_REGION_CLAUDE_*`): family-representative already recorded (`entry_2_1_332_vertex_region_env_sonnet`); per-model parallel instances not created. FABLE-codename variants excluded per red line (no unreleased model codename).
2. Retired / no-op environment variables (`CLAUDE_CODE_AUTO_BACKGROUND_WORKER_CHECKIN_SECONDS`, `CLAUDE_CODE_CONNECT_TIMEOUT_MS`, `CLAUDE_CODE_ENABLE_OPUS_4_7_FAST_MODE`, `CLAUDE_CODE_OPUS_4_6_FAST_MODE_OVERRIDE`, `CLAUDE_SUBAGENT_BG_SHELL_MAX_MS`, `TASK_MAX_OUTPUT_LENGTH`): removed-var boundary; kept here for a future规范层 retirement-var grouping rather than isolated ABox instances.
3. Statusline template shell variables (`BAR_WIDTH`, `SPEND_USD`, `CACHE_FILE`, `REPO_NAME`, `COST_FMT`, `DEVNULL`, `DURATION_SEC`, `BAR_COLOR`, `CACHE_MAX_AGE`, `SPEND_PCT`): user-defined helper-script variables in documentation examples, not product switches.
4. `--interactive`: secondary subcommand confirmation option; prior convention does not model it standalone.
5. `SIGTSTP`: POSIX process signal, not a Claude Code concept.
6. `ENABLE_ENHANCED_TELEMETRY_BETA`: possible alias of existing enhanced-trace beta gate node; attribution unverified on the row, retained here rather than folded blindly.
7. `DISABLE_BUG_COMMAND`, `DISABLE_GROWTHBOOK`/feature-flag gate, `ENABLE_PROMPT_CACHING_1H_BEDROCK` (deprecated), `IS_DEMO`: covered at existing boundary/aggregate level or evidence insufficient for a standalone mounted instance.
