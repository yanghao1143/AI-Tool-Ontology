# Phase 20 round305 — retained candidates (not promoted to ABox)

Round: 20-minute phase, 2026-12-01. Source of truth: official public docs
https://code.claude.com/docs/en/self-hosted-environments-reference and
https://code.claude.com/docs/en/self-hosted-environments-configuration; changelog latest remains 2.1.332.

## Promoted this round (5 instances, 5 integrates_with relations)

- env_runner_client_label — SELF_HOSTED_RUNNER_CLIENT_LABEL / --client-label
- env_runner_fetch_server_progress_cap_ms — CLAUDE_RUNNER_FETCH_SERVER_PROGRESS_CAP_MS
- env_runner_checkout_path — CLAUDE_RUNNER_CHECKOUT_PATH
- env_runner_skip_git_verify — CLAUDE_RUNNER_SKIP_GIT_VERIFY
- env_runner_base_dir — SELF_HOSTED_RUNNER_BASE_DIR / --base-dir

All mount to anchor cli_cmd_self_hosted_runner via integrates_with; class Capability;
license_status configuration-documentation.

## Retained in candidate layer (not written to formal ABox)

### Secret / token-bearing runner configuration (excluded by trust boundary)
- SELF_HOSTED_RUNNER_POOL_SECRET
- SELF_HOSTED_RUNNER_ENVIRONMENT_SECRET
- SELF_HOSTED_RUNNER_DEBUG_TOKEN_DIR (debug-only live token material)

### Hook/session runtime pass-through identity and ordering variables
- CLAUDE_RUNNER_ACCOUNT_EMAIL, CLAUDE_RUNNER_ACCOUNT_ID
- CLAUDE_RUNNER_ATTEMPT, CLAUDE_RUNNER_ORDER_SERVER_TIME
- CLAUDE_RUNNER_PRIMARY_REPO_REVISION, CLAUDE_RUNNER_PRIMARY_REPO_URL, CLAUDE_RUNNER_REPO_SOURCES
- CLAUDE_RUNNER_WORKSPACE_PATHS, CLAUDE_RUNNER_WORK_ORDER_FILE
- CLAUDE_SESSION_INGRESS_TOKEN_FILE, CLAUDE_RUNNER_CLIENT_PLATFORM
- CLAUDE_RUNNER_ALIVE_EVERY_MS, CLAUDE_RUNNER_DEBUG_LOG_PATH
- CLAUDE_RUNNER_DISABLE_RENEWAL_WARNING

These are injected into checkout/post-session hook environments or session runtime rather than
independent operator-facing configuration concepts; they remain covered by the existing runner
session and hook lifecycle anchors and are not given parallel ABox nodes.

### Runner lifecycle flags already represented as feature/flag instances
Drain marker, session-state removal, push-outcome-on-release, startup timeout, repository folder,
start dir, idle release policy and similar rows are already modeled at the feature/flag level.
Their env twins are not duplicated to avoid a parallel concept under rule 8.

## Changelog / docs dedupe note
- llms.txt English document pages all resolve to existing source instances; the only unmatched
  links are multilingual index files (_llms/<lang>.txt), which are not ontology concepts.
- Changelog 2.1.332 bullets: identifiers matched existing nodes; unmatched phrases are UI wording,
  navigation titles, CSS theme tokens, placeholders or regression summaries, not standalone concepts.
- No community/reverse-source material was promoted; unverified-community-source entries remain
  outside the formal ABox.
