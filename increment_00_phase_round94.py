#!/usr/bin/env python3
"""Phase-00 round 94: add uncovered official changelog entries (2.1.314, 310, 309,
307, 305, 304, 302, 301, 299) not already in the ontology.

Rules: dedupe by id/label/triple against disk-latest JSON; official changelog
source only; complete instance fields; relations close on existing anchors;
no internal source structure, unreleased codenames, community markers.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"
ont = json.loads(ONTO.read_text(encoding="utf-8"))

existing = {i["id"]: i for i in ont["instances"]}
rel_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

SRC = "https://code.claude.com/docs/en/changelog"
LIC = "official-public-docs-derived"

# id, class, label, summary, anchor_id, relation, note, attributes
NEW = [
    # ---- 2.1.314 ----
    (
        "entry_2_1_314_block_writes_outside_working_directories",
        "PermissionBoundary",
        "permissions.blockWritesOutsideWorkingDirectories: Write/Edit/NotebookEdit refuse paths outside working directories in every permission mode",
        "Official changelog addition: a permission setting that makes the Write, Edit and NotebookEdit tools refuse paths outside the working directories regardless of the active permission mode. Records the filesystem write-scope boundary; the exact setting name and mode precedence remain governed by official permissions documentation.",
        "doc_worktree_isolation_command_shape_check", "constrained_by", "changelog 2.1.314",
        {"version": "2.1.314", "area": "permission-write-scope"},
    ),
    (
        "entry_2_1_314_gateway_upstream_idp_group_filter",
        "ModelService",
        "Claude apps gateway upstream optional IdP groups list: only listed developers are routed to that upstream, including on failover",
        "Official changelog addition: gateway upstreams accept an optional groups list; developers outside the listed IdP groups are not sent to the upstream, and the same filter applies during failover. Records the gateway upstream routing boundary; group claims and IdP integration remain official-documentation scope.",
        "provider_mantle", "integrates_with", "changelog 2.1.314",
        {"version": "2.1.314", "area": "gateway-upstream-group-filter"},
    ),
    (
        "entry_2_1_314_gateway_bedrock_guardrail_trace_no_matched_text",
        "ModelService",
        "Gateway Bedrock upstream guardrail_trace logs which guardrail filter fired, without the matched text",
        "Official changelog addition: guardrail_trace on Claude apps gateway Bedrock upstreams records which Amazon Bedrock guardrail filter fired on a request; the matched prompt or text is not logged. Records the audit-trace boundary between filter identity and retained content.",
        "provider_mantle", "integrates_with", "changelog 2.1.314",
        {"version": "2.1.314", "area": "gateway-bedrock-guardrail-trace"},
    ),
    (
        "entry_2_1_314_idle_compaction_vscode_desktop_code_tab",
        "Session",
        "Idle compaction in VS Code and Claude Desktop Code tab: a 200K+ token idle conversation is summarized and the summary reused on the next message after cache expiry",
        "Official changelog addition: idle compaction runs in the VS Code and Claude Desktop Code tab; a conversation above roughly 200K tokens left idle is summarized, and the summary feeds the next message when the prompt cache has expired. Records the idle-compaction surface coverage; token threshold and cache timing follow official session/compaction documentation.",
        "session_compact", "integrates_with", "changelog 2.1.314",
        {"version": "2.1.314", "area": "idle-compaction", "surface": "vscode-desktop-code-tab"},
    ),
    (
        "entry_2_1_314_cloud_scheduled_tasks_include_completed_button",
        "Session",
        "Cloud sessions Scheduled tasks page: Include completed button shows finished one-off tasks when they are the only hidden rows",
        "Official changelog addition: a scheduled-tasks page control shows completed one-off cloud sessions directly, without opening the Sort menu. Records a cloud session task-list UI affordance; task retention and run lifecycle follow official cloud session documentation.",
        "glossary_cloud_session", "integrates_with", "changelog 2.1.314",
        {"version": "2.1.314", "area": "cloud-scheduled-tasks"},
    ),
    (
        "entry_2_1_314_subagent_result_memory_parent_session_turn",
        "Session",
        "Long headless/SDK turns with many subagents: parent session no longer retains each subagent's tool results until the turn ends",
        "Official changelog improvement: in long non-interactive and SDK turns that launch many subagents, the parent session no longer keeps every subagent tool result in memory until the turn completes. Records session memory-management behavior; subagent isolation and result availability remain governed by official subagent documentation.",
        "cap_subagents", "integrates_with", "changelog 2.1.314",
        {"version": "2.1.314", "area": "subagent-memory"},
    ),
    (
        "entry_2_1_314_resume_speed_memory_damaged_transcript",
        "Session",
        "--resume speed and memory use improved on damaged transcript files",
        "Official changelog improvement: resuming from a corrupted or damaged transcript loads faster and uses less memory. Records a transcript-resume reliability improvement; transcript file format and recovery limits stay official-documentation scope.",
        "session_resume", "integrates_with", "changelog 2.1.314",
        {"version": "2.1.314", "area": "transcript-resume"},
    ),
    (
        "entry_2_1_314_ultrareview_workspace_trust_before_git",
        "CIIntegration",
        "/ultrareview checks workspace trust before running git, matching the claude ultrareview CLI behavior",
        "Official changelog change: the /ultrareview command verifies workspace trust before invoking git, as the standalone ultrareview CLI already does. Records the trust-gated command boundary; CI unattended behavior and trust flags follow official permissions and Code Review documentation.",
        "ci_code_review_service", "constrained_by", "changelog 2.1.314",
        {"version": "2.1.314", "area": "ultrareview-workspace-trust"},
    ),
    (
        "entry_2_1_314_force_hyperlink_false_turns_hyperlinks_off",
        "Capability",
        "FORCE_HYPERLINK=false (also no/off) turns terminal hyperlinks off instead of on",
        "Official changelog change: the FORCE_HYPERLINK flag with false, no or off disables terminal hyperlinks; the prior opposite default behavior was corrected. Records a documented terminal rendering flag; supported values and surface follow official CLI settings documentation.",
        "surface_terminal", "exposes", "changelog 2.1.314",
        {"version": "2.1.314", "area": "terminal-hyperlink-flag"},
    ),
    # ---- 2.1.310 ----
    (
        "entry_2_1_310_monitor_plugin_monitors_bedrock_vertex_foundry",
        "Tool",
        "Monitor tool and plugin monitors run on Bedrock, Vertex and Foundry, and with telemetry/nonessential traffic disabled; long foreground sleeps blocked there too",
        "Official changelog addition: the Monitor tool and plugin monitors are available on Bedrock, Vertex and Foundry, and when telemetry or nonessential traffic is disabled; long foreground sleeps are blocked in those environments as well. Records Monitor availability and blocking scope; Monitor command deadlines and WebSocket rules remain official-documentation scope.",
        "tool_monitor", "integrates_with", "changelog 2.1.310",
        {"version": "2.1.310", "area": "monitor-platform-scope"},
    ),
    (
        "entry_2_1_310_cloud_remote_control_permissions_custom_roles",
        "PermissionBoundary",
        "Cloud sessions and Remote Control permissions added to Enterprise custom roles; Owners control per-role access",
        "Official changelog addition: Enterprise custom roles can carry Claude Code cloud session and Remote Control permissions, so Owners grant or revoke each feature by role. Records the role-based permission boundary; role assignment and membership remain official enterprise administration documentation.",
        "chan_remote_control", "constrained_by", "changelog 2.1.310",
        {"version": "2.1.310", "area": "enterprise-custom-role-permission"},
    ),
    (
        "entry_2_1_310_mcp_elicititation_timeout_noninteractive_no_repeat",
        "Protocol",
        "MCP tool call timing out in a non-interactive session with unanswered elicitation now tells Claude no answer came and not to repeat the call",
        "Official changelog change: when an MCP tool call times out in a non-interactive session while the server's elicitation request is unanswered, the error message now states that no answer arrived and instructs Claude not to repeat the call. Records the MCP elicitation timeout behavior; MCP protocol negotiation follows the official MCP specification.",
        "mcp_transport_http_sse_ws", "integrates_with", "changelog 2.1.310",
        {"version": "2.1.310", "area": "mcp-elicitation-timeout"},
    ),
    (
        "entry_2_1_310_compaction_memory_large_transcript_noninteractive_sdk",
        "Session",
        "Non-interactive sessions (-p, Agent SDK) use less memory during compaction when the transcript file is very large",
        "Official changelog improvement: compaction in -p and Agent SDK non-interactive sessions reduces memory use when the transcript file is very large. Records headless/SDK session compaction memory behavior; compaction window and limits remain official session documentation scope.",
        "session_compact", "integrates_with", "changelog 2.1.310",
        {"version": "2.1.310", "area": "headless-compaction-memory"},
    ),
    (
        "entry_2_1_310_sandbox_apparmor_user_namespace_warning_linux",
        "SecurityBoundary",
        "Linux /sandbox warning names Ubuntu AppArmor restriction on user namespaces and how to lift it when it blocks bubblewrap",
        "Official changelog improvement: the Linux /sandbox startup warning names the Ubuntu AppArmor restriction on user namespaces and describes how to lift it when the restriction keeps bubblewrap from starting the sandbox. Records a sandbox enforcement diagnostic boundary; OS-level enforcement details remain official sandbox documentation.",
        "setting_sandbox_allow_nested_user_namespaces", "constrained_by", "changelog 2.1.310",
        {"version": "2.1.310", "area": "linux-sandbox-apparmor"},
    ),
    # ---- 2.1.309 ----
    (
        "entry_2_1_309_ultrareview_trust_flag_claude_code_disable_env",
        "CIIntegration",
        "ultrareview requires workspace trust: terminal prompts or refuses; scripts pass --trust-workspace; CLAUDE_CODE_DISABLE_ULTRAREVIEW_TRUST_CHECK=1 opts out",
        "Official changelog change: claude ultrareview requires workspace trust; on a terminal it asks, otherwise refuses. Scripts pass the value-less --trust-workspace flag, or set CLAUDE_CODE_DISABLE_ULTRAREVIEW_TRUST_CHECK=1 to disable the check. Records the trust-gated review boundary; the env flag and flag semantics follow official CLI documentation.",
        "ci_code_review_service", "constrained_by", "changelog 2.1.309",
        {"version": "2.1.309", "area": "ultrareview-trust-flag"},
    ),
    (
        "entry_2_1_309_dangerous_rm_rmdir_bypass_mode_deny_instant",
        "PermissionBoundary",
        "Dangerous rm/rmdir prompt in bypass permissions mode on Desktop and VS Code denies the command at once with a rewrite hint so unattended sessions continue",
        "Official changelog change: in bypass permissions mode, the dangerous rm and rmdir prompt on the Desktop app and VS Code denies the command immediately with a rewrite hint, so unattended sessions keep running. Records the destructive-command denial boundary; command parsing and allow rules follow official permissions documentation.",
        "tool_bash", "constrained_by", "changelog 2.1.309",
        {"version": "2.1.309", "area": "destructive-command-bypass-deny"},
    ),
    (
        "entry_2_1_309_worktree_no_on_demand_git_fetch_partial_clone",
        "IntegrationArtifact",
        "Worktree creation and reuse no longer fetch git objects on demand, in ordinary clones and partial clones with a Bash sandbox configured",
        "Official changelog change: worktree creation and reuse stop fetching git objects on demand; ordinary clones and partial clones configured with a Bash sandbox fetch the required objects first. Records the worktree git-fetch ordering boundary; isolation rules remain official worktree documentation.",
        "glossary_worktree_isolation", "integrates_with", "changelog 2.1.309",
        {"version": "2.1.309", "area": "worktree-git-fetch"},
    ),
    (
        "entry_2_1_309_hooks_module_nested_too_deep_error_names_file",
        "HookEvent",
        "Hook module nested too deep to load now reports the file name instead of a bare stack-overflow message",
        "Official changelog improvement: when a hooks module is nested too deeply to load, the error names the offending file rather than showing a bare stack-overflow message. Records a hook loading diagnostic boundary; hook event order and module resolution follow official hooks documentation.",
        "hook_pre_tool_use", "integrates_with", "changelog 2.1.309",
        {"version": "2.1.309", "area": "hook-module-load-error"},
    ),
    (
        "entry_2_1_309_self_hosted_runner_interrupted_tool_call_outcome_unknown",
        "Product",
        "Self-hosted runner: sessions moved to a new runner expose the interrupted tool call marked outcome unknown",
        "Official changelog improvement: when a session moves to a new runner, Claude can see the interrupted tool call marked as outcome unknown. Records runner handoff state visibility; runner lifecycle and checkout hook limits follow official self-hosted runner documentation.",
        "doc_plugin_monitor_background_shell_lifecycle", "delegates_to", "changelog 2.1.309",
        {"version": "2.1.309", "area": "runner-handoff-unknown-outcome"},
    ),
    (
        "entry_2_1_309_mcp_config_file_editable_by_sandbox_command_fix",
        "Protocol",
        "Fixed sandboxed commands and auto-accepted edits modifying the MCP config file passed with --mcp-config",
        "Official changelog fix: previously sandboxed commands and auto-accepted edits could alter the MCP configuration file supplied via --mcp-config; the write path is now protected. Records the MCP config filesystem boundary; MCP server configuration remains official documentation scope.",
        "mcp_transport_http_sse_ws", "constrained_by", "changelog 2.1.309",
        {"version": "2.1.309", "area": "mcp-config-protected-path"},
    ),
    # ---- 2.1.307 ----
    (
        "entry_2_1_307_claude_api_api_version_2026_10_21",
        "Skill",
        "/claude-api api-version moves generated Claude API code to API version 2026-10-21",
        "Official changelog addition: the /claude-api skill exposes an api-version option that moves Claude API code to API version 2026-10-21. Records a bundled skill command surface; API versioning and compatibility remain official API documentation scope.",
        "skill_claude_api", "exposes", "changelog 2.1.307",
        {"version": "2.1.307", "area": "claude-api-skill-api-version"},
    ),
    (
        "entry_2_1_307_claude_code_safety_event_otel",
        "Capability",
        "claude_code.safety_event OpenTelemetry event emitted for each tool call stopped, prompted or sent back by a permission rule, auto mode, safety check, hook or sandbox",
        "Official changelog addition: an OpenTelemetry claude_code.safety_event is emitted for each tool call that a permission rule, auto mode, safety check, hook or the sandbox stopped, prompted or sent back. Records the telemetry safety-event boundary; retained attributes and export configuration follow official telemetry documentation.",
        "feat_auto_mode_default_start", "integrates_with", "changelog 2.1.307",
        {"version": "2.1.307", "area": "otel-safety-event"},
    ),
    (
        "entry_2_1_307_code_review_review_stop_off_pause_subscription",
        "CIIntegration",
        "Code Review @claude review stop (also off and pause) ends an always-on review subscription on a pull request without starting a new review",
        "Official changelog addition: @claude review stop, along with off and pause, ends an @claude review always-on subscription on a pull request without starting a new review run. Records the review subscription command boundary; review levels and triggers follow official Code Review documentation.",
        "ci_code_review_service", "exposes", "changelog 2.1.307",
        {"version": "2.1.307", "area": "review-subscription-stop"},
    ),
    (
        "entry_2_1_307_websearch_budget_exhausted_no_browser_or_computer_use",
        "Tool",
        "WebSearch budget exhausted notice also instructs Claude not to query search engines through a browser or computer use",
        "Official changelog change: when the WebSearch budget is used up, the notice additionally tells Claude not to query search engines in a browser or through computer use. Records the search-fallback restriction boundary; WebSearch tool scope and budget remain official tool documentation.",
        "tool_web_search", "constrained_by", "changelog 2.1.307",
        {"version": "2.1.307", "area": "websearch-budget-fallback"},
    ),
    (
        "entry_2_1_307_runner_checkout_hook_timeout_30_min_default",
        "Product",
        "Self-hosted runner: checkout hooks stop after 30 minutes by default and fail session setup; raise --checkout-hook-timeout-min or set it to 0 for longer",
        "Official changelog change: self-hosted runner checkout hooks are stopped after 30 minutes by default, failing the session's setup; a longer limit is set via --checkout-hook-timeout-min, and 0 disables the cutoff. Records runner checkout-hook timeout boundary; runner provisioning follows official runner documentation.",
        "doc_plugin_monitor_background_shell_lifecycle", "exposes", "changelog 2.1.307",
        {"version": "2.1.307", "area": "runner-checkout-hook-timeout"},
    ),
    (
        "entry_2_1_307_unparseable_tool_call_retry_up_to_twice",
        "Capability",
        "Recovery from unparseable tool calls: Claude Code retries the call up to twice before ending the turn with an error",
        "Official changelog improvement: when a tool call cannot be parsed, Claude Code retries the call up to twice before ending the turn with an error. Records the malformed-tool-call recovery boundary; turn termination and error reporting follow official session behavior documentation.",
        "tool_bash", "integrates_with", "changelog 2.1.307",
        {"version": "2.1.307", "area": "unparseable-tool-call-retry"},
    ),
    # ---- 2.1.305 ----
    (
        "entry_2_1_305_retry_watchdog_usage_limit_recheck_ms",
        "Capability",
        "CLAUDE_CODE_RETRY_WATCHDOG_USAGE_LIMIT_RECHECK_MS lets unattended retry mode notice a usage limit lifted before its reset",
        "Official changelog addition: CLAUDE_CODE_RETRY_WATCHDOG_USAGE_LIMIT_RECHECK_MS configures how unattended retry mode (CLAUDE_CODE_RETRY_WATCHDOG) notices that a usage limit was lifted before its reset time. Records a watchdog timing flag; retry mode and limits remain official settings documentation scope.",
        "feat_auto_mode_default_start", "exposes", "changelog 2.1.305",
        {"version": "2.1.305", "area": "retry-watchdog-usage-limit-recheck"},
    ),
    (
        "entry_2_1_305_startup_hooks_spinner_sessionstart_setup",
        "HookEvent",
        "VS Code startup-hooks spinner status with screen-reader announcement shown while SessionStart or Setup hooks run",
        "Official changelog addition: VS Code shows a running start-up hooks spinner status, with a screen-reader announcement, while SessionStart or Setup hooks execute. Records a hook startup UI accessibility surface; hook event semantics follow official hooks documentation.",
        "hook_pre_tool_use", "integrates_with", "changelog 2.1.305",
        {"version": "2.1.305", "area": "startup-hook-spinner"},
    ),
    (
        "entry_2_1_305_code_review_re_review_no_lgtm_open_blocking",
        "CIIntegration",
        "Code Review re-reviews no longer open with LGTM while earlier blocking findings are still open",
        "Official changelog change: Code Review re-reviews do not show LGTM while earlier blocking findings remain open. Records the review-status consistency boundary; review severity and gating follow official Code Review documentation.",
        "ci_code_review_service", "constrained_by", "changelog 2.1.305",
        {"version": "2.1.305", "area": "review-rereview-lgtm"},
    ),
    (
        "entry_2_1_305_mcp_consent_dialog_enter_not_taken_as_accept",
        "Protocol",
        "MCP consent dialogs improved so an Enter meant for the prompt is less likely to be taken as Accept",
        "Official changelog improvement: MCP consent dialogs reduce the chance that an Enter directed at the prompt field is interpreted as the Accept choice. Records the MCP permission consent UX boundary; MCP server approval rules follow official permissions and MCP documentation.",
        "mcp_transport_http_sse_ws", "constrained_by", "changelog 2.1.305",
        {"version": "2.1.305", "area": "mcp-consent-dialog-enter"},
    ),
    (
        "entry_2_1_305_remote_control_spawn_mode_saved_per_folder",
        "Channel",
        "Remote Control spawn-mode messages: pressing w reports the mode is saved for the folder; a later remote-control start notes where the saved mode came from",
        "Official changelog improvement: Remote Control spawn-mode messages clarify that pressing w saves the mode for the folder; a later claude remote-control start using the saved mode says where it came from. Records the per-folder saved spawn-mode boundary; Remote Control session routing follows official documentation.",
        "chan_remote_control", "integrates_with", "changelog 2.1.305",
        {"version": "2.1.305", "area": "remote-control-spawn-mode-persistence"},
    ),
    # ---- 2.1.304 ----
    (
        "entry_2_1_304_mod_tool_check_decider_person",
        "HookEvent",
        "Mod tool.check answer decider: \"person\" allows only the permission dialog or a host callback to approve; the ask is refused with the mod's reason when nobody can be asked",
        "Official changelog addition: a mod's tool.check answer can set decider to \"person\"; only the permission dialog or a host callback may approve the ask, and if nobody can be asked it is refused with the mod's reason. Records a mod permission-decision boundary; mod hook events and settings follow official plugin/mod documentation.",
        "hook_pre_tool_use", "exposes", "changelog 2.1.304",
        {"version": "2.1.304", "area": "mod-tool-check-decider-person"},
    ),
    (
        "entry_2_1_304_mod_tool_check_isreadonly_flag",
        "HookEvent",
        "Mod tool.check event exposes e.isReadOnly, set when the tool call is read-only",
        "Official changelog addition: a mod's tool.check event carries e.isReadOnly, set when the tool call is read-only. Records a read-only tool-call descriptor on the mod event; mod event contract and tool classification remain official documentation scope.",
        "hook_pre_tool_use", "exposes", "changelog 2.1.304",
        {"version": "2.1.304", "area": "mod-tool-check-isreadonly"},
    ),
    (
        "entry_2_1_304_auto_mode_setup_guided_environment_teaching",
        "Capability",
        "/auto-mode-setup guided setup reads the project and recent sessions to teach auto mode about the environment; also available on Bedrock, Vertex, Foundry, gateway and telemetry-disabled sessions",
        "Official changelog addition: /auto-mode-setup is a guided setup that reads the project and recent sessions to teach auto mode about the local environment; it also runs on Bedrock, Vertex, Foundry, Claude apps gateway and telemetry-disabled sessions. Records the auto-mode setup command surface; classifier behavior and training boundaries follow official auto-mode documentation.",
        "feat_auto_mode_default_start", "exposes", "changelog 2.1.304",
        {"version": "2.1.304", "area": "auto-mode-setup"},
    ),
    (
        "entry_2_1_304_claude_api_managed_agents_secure_compare",
        "Skill",
        "/claude-api managed-agents-secure compares a Managed Agents agent's settings with Anthropic's published security guide without changing anything",
        "Official changelog addition: the /claude-api managed-agents-secure option compares a Managed Agents agent's settings against Anthropic's published security guide, without modifying the agent. Records a read-only security review skill surface; the security guide itself remains official Managed Agents documentation.",
        "managed_agents", "integrates_with", "changelog 2.1.304",
        {"version": "2.1.304", "area": "managed-agents-secure-review"},
    ),
    (
        "entry_2_1_304_compaction_summary_names_earlier_tools",
        "Session",
        "Compaction summary in the transcript view (Ctrl+O) adds the names of tools called earlier",
        "Official changelog addition: the compaction summary shown in the transcript view (Ctrl+O) includes the names of tools called earlier in the session. Records a compaction summary content boundary; summary generation and context limits follow official session/compaction documentation.",
        "session_compact", "integrates_with", "changelog 2.1.304",
        {"version": "2.1.304", "area": "compaction-summary-tools"},
    ),
    (
        "entry_2_1_304_code_review_review_levels_quick_standard_deep",
        "CIIntegration",
        "Code Review review levels: Owners choose Quick, Standard (default) or Deep for the organization, and can set a level per repository",
        "Official changelog addition: Code Review offers review levels; Owners pick Quick, Standard (the default) or Deep for the organization and can assign an individual level to each repository. Records the review-tier configuration boundary; review depth and findings remain official Code Review documentation.",
        "ci_code_review_service", "exposes", "changelog 2.1.304",
        {"version": "2.1.304", "area": "review-levels"},
    ),
    (
        "entry_2_1_304_hooks_settings_read_layers_rewrite_merged",
        "HookEvent",
        "Mod settings.read hooks receive each settings layer and rewrite the merged settings, so a managed mod can make an organization setting a ceiling, including cleanupPeriodDays",
        "Official changelog change: mods' settings.read hooks receive each settings layer and rewrite the merged settings; a managed mod can thereby cap an organization setting, including the cleanupPeriodDays retention sweep value. Records the settings-layer hook boundary; precedence and managed-settings scope follow official plugin documentation.",
        "hook_pre_tool_use", "integrates_with", "changelog 2.1.304",
        {"version": "2.1.304", "area": "mod-settings-read-layers"},
    ),
    # ---- 2.1.302 ----
    (
        "entry_2_1_302_auto_mode_model_flag_client_classifier",
        "Capability",
        "CLAUDE_CODE_AUTO_MODE_MODEL chooses the model for the client-side auto mode classifier; it does not change the server-side auto mode model",
        "Official changelog addition: CLAUDE_CODE_AUTO_MODE_MODEL selects the model used by the client-side auto mode classifier; it does not affect the model used for server-side auto mode. Records a classifier model flag split between client and server auto mode; both remain official auto-mode documentation scope.",
        "feat_auto_mode_default_start", "exposes", "changelog 2.1.302",
        {"version": "2.1.302", "area": "auto-mode-model-flag"},
    ),
    (
        "entry_2_1_302_idle_compaction_config_row_and_notice",
        "Session",
        "/config Idle compaction row toggles idle compaction on or off; post-compaction notices explain how to turn it off",
        "Official changelog addition: /config exposes an Idle compaction row to disable or re-enable idle compaction; notices shown after an idle compaction explain how to turn the feature off. Records the idle-compaction configuration surface; threshold and cache timing follow official session documentation.",
        "session_compact", "exposes", "changelog 2.1.302",
        {"version": "2.1.302", "area": "idle-compaction-config"},
    ),
    (
        "entry_2_1_302_permission_mode_default_third_party_provider_sdk",
        "PermissionMode",
        "claude -p and Agent SDK sessions with no permission mode start in default mode on third-party providers, with telemetry off or on a fresh install; --permission-mode auto keeps auto",
        "Official changelog change: claude -p and Agent SDK sessions without an explicit permission mode start in default mode on third-party providers, with telemetry off or on a fresh install; --permission-mode auto retains auto mode. Records the default permission-mode selection boundary; mode semantics follow official permissions documentation.",
        "feat_auto_mode_default_start", "constrained_by", "changelog 2.1.302",
        {"version": "2.1.302", "area": "default-permission-mode-sdk"},
    ),
    (
        "entry_2_1_302_fork_subagents_default_on_headless_sdk_desktop_ide",
        "Session",
        "Fork subagents (subagent_type: fork) on by default in claude -p, Agent SDK, desktop app and VS Code; CLAUDE_CODE_FORK_SUBAGENT=0 turns them off; claude mcp serve never offers them",
        "Official changelog change: fork subagents are on by default in claude -p, the Agent SDK, the desktop app and VS Code, as they already are in the terminal; CLAUDE_CODE_FORK_SUBAGENT=0 disables them, and claude mcp serve never offers fork subagents. Records the fork-subagent default and opt-out boundary; subagent isolation follows official subagent documentation.",
        "cap_subagents", "integrates_with", "changelog 2.1.302",
        {"version": "2.1.302", "area": "fork-subagent-default"},
    ),
    (
        "entry_2_1_302_prompt_agent_hooks_max_twelve_concurrent",
        "HookEvent",
        "Prompt and agent hooks run at most 12 of one event concurrently; the rest wait their turn",
        "Official changelog change: prompt and agent hooks cap concurrent execution of a single event at 12; remaining hooks wait their turn. Records a hook concurrency queue boundary; hook event order and failures follow official hooks documentation.",
        "hook_pre_tool_use", "exposes", "changelog 2.1.302",
        {"version": "2.1.302", "area": "hook-concurrency-limit"},
    ),
    (
        "entry_2_1_302_claude_tag_admin_four_tabs_bundles_connectors_skills_channels",
        "Channel",
        "Claude Tag admin settings organize access into four tabs: Bundles, Connectors, Skills and plugins, and Channels",
        "Official changelog change: Claude Tag administrative settings group Claude's access into four tabs: Bundles, Connectors, Skills and plugins, and Channels. Records the Claude Tag administration navigation boundary; channel and bundle permissions remain official enterprise documentation scope.",
        "chan_remote_control", "exposes", "changelog 2.1.302",
        {"version": "2.1.302", "area": "claude-tag-admin-tabs"},
    ),
    # ---- 2.1.301 ----
    (
        "entry_2_1_301_retry_watchdog_max_usage_limit_wait_ms",
        "Capability",
        "CLAUDE_CODE_RETRY_WATCHDOG_MAX_USAGE_LIMIT_WAIT_MS ends an unattended retry request at a usage limit that resets too far away instead of waiting",
        "Official changelog addition: CLAUDE_CODE_RETRY_WATCHDOG_MAX_USAGE_LIMIT_WAIT_MS makes unattended retry mode (CLAUDE_CODE_RETRY_WATCHDOG) end a request when the usage-limit reset is too distant, instead of waiting indefinitely. Records a watchdog wait-time flag; retry mode semantics follow official settings documentation.",
        "feat_auto_mode_default_start", "exposes", "changelog 2.1.301",
        {"version": "2.1.301", "area": "retry-watchdog-max-wait"},
    ),
    (
        "entry_2_1_301_otel_tool_decision_classifier_verdict_permission_mode",
        "Capability",
        "OpenTelemetry tool_decision events add classifier_verdict and permission_mode so auto mode classifier decisions can be distinguished from permission rules",
        "Official changelog addition: OpenTelemetry tool_decision events carry classifier_verdict and permission_mode, letting auto mode classifier decisions be told apart from permission rules. Records the telemetry decision-attribution boundary; retained fields and export settings follow official telemetry documentation.",
        "feat_auto_mode_default_start", "integrates_with", "changelog 2.1.301",
        {"version": "2.1.301", "area": "otel-tool-decision-fields"},
    ),
    (
        "entry_2_1_301_mod_input_multiline_text_rows",
        "HookEvent",
        "Mod Input rows add a multiline terminal text field: Enter submits; Shift+Enter or a backslash before Enter starts a new line",
        "Official changelog addition: a mod's Input component gains rows for a multiline terminal text field; Enter submits, and Shift+Enter or a backslash before Enter inserts a new line. Records a mod UI input surface; mod component contract follows official plugin/mod documentation.",
        "hook_pre_tool_use", "exposes", "changelog 2.1.301",
        {"version": "2.1.301", "area": "mod-input-multiline"},
    ),
    (
        "entry_2_1_301_smaller_context_model_summary_by_previous_model",
        "ModelService",
        "Switching to a smaller-context model: a conversation too long for the new model is summarized by the previous model first",
        "Official changelog improvement: when switching to a model with a smaller context window, a conversation that does not fit the new model is summarized by the previous model first. Records the model-switch compaction boundary; model fallback and effort retention follow official model selection documentation.",
        "model_service_claude", "integrates_with", "changelog 2.1.301",
        {"version": "2.1.301", "area": "model-switch-context-summary"},
    ),
    (
        "entry_2_1_301_subagent_progress_trail_incremental_render",
        "Session",
        "Long-running subagent rendering: its progress trail updates incrementally instead of being reprocessed in full on every render",
        "Official changelog improvement: while a long-running subagent works, its progress trail updates incrementally rather than being fully reprocessed on each render. Records a subagent UI rendering performance boundary; subagent transcript and status follow official subagent documentation.",
        "cap_subagents", "integrates_with", "changelog 2.1.301",
        {"version": "2.1.301", "area": "subagent-progress-render"},
    ),
]

# Merge with disk-latest safety: reload relations keys already above; add records.
added_inst = 0
added_rel = 0
for (iid, klass, label, summary, anchor, rel, note, attrs) in NEW:
    if iid in existing:
        continue
    if label in {i["label"] for i in ont["instances"]}:
        continue
    inst = {
        "id": iid,
        "class": klass,
        "label": label,
        "license_status": LIC,
        "summary": summary,
        "sources": [SRC],
        "attributes": attrs,
    }
    ont["instances"].append(inst)
    existing[iid] = inst
    added_inst += 1
    rkey = (iid, rel, anchor)
    if rkey not in rel_keys:
        ont["relations"].append({
            "source_id": iid,
            "source_label": label,
            "relation": rel,
            "relation_label": next((rt["label"] for rt in ont["ontology"]["relation_types"] if rt["id"] == rel), rel),
            "target_id": anchor,
            "target_label": next((i["label"] for i in ont["instances"] if i["id"] == anchor), anchor),
            "channel_or_note": note,
        })
        rel_keys.add(rkey)
        added_rel += 1

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print("added instances:", added_inst, "added relations:", added_rel)
print("totals:", len(ont["instances"]), "instances;", len(ont["relations"]), "relations;", len(ont["boundaries"]), "boundaries")
