#!/usr/bin/env python3
"""45-phase round 73: merge verified remaining 2.1.332 changelog entries.

Sources: official public Claude Code changelog fetched this round.
Only concepts not already present on disk are added; duplicates are skipped.
Every new instance hangs off an existing anchor through a whitelisted relation.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

CHANGELOG = "https://code.claude.com/docs/en/changelog"

instance_payloads = [
    {
        "id": "entry_2_1_332_gateway_mantle_upstream_provider",
        "class": "Capability",
        "label": "Claude apps gateway: mantle upstream provider added for the Amazon Bedrock Mantle endpoint",
        "license_status": "official-public-docs-derived",
        "permissions": "Public gateway provider boundary; upstream selection, credential and region rules remain governed by existing gateway/provider entries; this entry records only the added Mantle upstream name.",
        "summary": "Official changelog: the Claude apps gateway now accepts a mantle upstream provider for Amazon Bedrock's Mantle endpoint. The entry hangs off the existing gateway command anchor and records the new upstream provider; it does not model internal routing or undisclosed endpoint identifiers.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "gateway-upstream-provider", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_otel_tool_output_span_event",
        "class": "Capability",
        "label": "OpenTelemetry: MCP tool, WebFetch and WebSearch outputs attach to the tool.output span event when OTEL_LOG_TOOL_CONTENT=1",
        "license_status": "official-public-docs-derived",
        "permissions": "Public telemetry boundary: tool content capture is gated by the OTEL_LOG_TOOL_CONTENT opt-in; credential and redaction rules follow existing telemetry entries.",
        "summary": "Official changelog: MCP tool, WebFetch and WebSearch outputs are added to the tool.output OpenTelemetry span event when OTEL_LOG_TOOL_CONTENT=1. The entry hangs off the existing OTel resource-attributes anchor and records this optional content-event boundary only.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "otel-tool-output-event", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_stream_json_plugin_error_path",
        "class": "Capability",
        "label": "stream-json system/init plugin_errors: a path field names the directory that failed to load for --plugin-dir load failures",
        "license_status": "official-public-docs-derived",
        "permissions": "Public session-output boundary; the field reports a load-failure directory only, not plugin internals or source layout.",
        "summary": "Official changelog: the stream-json system/init plugin_errors entries now carry a path field naming the directory that did not load for a --plugin-dir load failure. The entry hangs off the existing script/session JSON anchor and records the diagnostic field boundary.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "stream-json-plugin-error-path", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_artifacts_filter_tabs",
        "class": "Surface",
        "label": "/artifacts filter tabs sit beside the title with one-word labels All, Mine, Shared, reusing the /config and /plugin tab bar",
        "license_status": "official-public-docs-derived",
        "permissions": "Public UI surface boundary; filter visibility still follows the existing artifact sharing and permission model.",
        "summary": "Official changelog: /artifacts shows its filter tabs beside the title using one-word labels All, Mine and Shared, on the same tab bar used by /config and /plugin. The entry hangs off the existing Artifact tool anchor and records the tab-surface change only.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "artifacts-filter-tabs", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_artifact_network_share_publish_boundary",
        "class": "PermissionBoundary",
        "label": "Artifact publish refuses network-share paths (\\\\host\\share or /net automount) unless on a mapped network drive added with --add-dir",
        "license_status": "official-public-docs-derived",
        "permissions": "Public publish boundary: the restriction concerns the source file location; it does not relax artifact sharing, approval or workspace permission rules.",
        "summary": "Official changelog: artifact publishing refuses a file on a network share, a \\\\host\\share path or a /net automount, unless it is on a mapped network drive added with --add-dir. The entry hangs off the existing Artifact tool anchor and records this path-location publish boundary.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "artifact-network-share-publish-boundary", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_agents_cli_json_file_prompt",
        "class": "Capability",
        "label": "--agents accepts a path to a JSON file (with -p) alongside inline JSON, and allows an empty prompt",
        "license_status": "official-public-docs-derived",
        "permissions": "Public CLI input boundary; the JSON file follows the existing agent configuration and permission model; an empty prompt does not relax approval or tool rules.",
        "summary": "Official changelog: the --agents flag accepts the path to a JSON file together with -p as well as inline JSON, and permits an empty prompt. The entry hangs off the existing non-interactive session anchor and records the CLI input flexibility.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "agents-json-file-input", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_claudemd_startup_notice_instruction_count",
        "class": "Capability",
        "label": "Large CLAUDE.md startup notice counts instruction files together, so many mid-sized files and @-imports are caught",
        "license_status": "official-public-docs-derived",
        "permissions": "Public context-loading boundary; the notice reports loaded instruction files and imports; it does not record file contents or secrets.",
        "summary": "Official changelog: the large CLAUDE.md startup notice now counts instruction files together, so many mid-sized instruction files and @-imports are also caught. The entry hangs off the existing automatic-memory/context anchor and records the counting improvement.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "claudemd-startup-notice-count", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_memory_invisible_markup_neutralized",
        "class": "SecurityBoundary",
        "label": "Auto-memory loading neutralizes invisible characters and tags imitating Claude Code markup in MEMORY.md and recalled notes before they reach the model",
        "license_status": "official-public-docs-derived",
        "permissions": "Public memory-injection boundary: markup imitation in recalled memory is neutralized before model input; stored memory contents remain subject to existing memory review rules.",
        "summary": "Official changelog: improved auto-memory loading neutralizes invisible characters and tags that imitate Claude Code's own markup in MEMORY.md and recalled memory notes before they reach the model. The entry hangs off the existing automatic-memory anchor and records this anti-impersonation boundary.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "memory-markup-neutralization", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_remote_control_trust_terminal_prompt",
        "class": "PermissionBoundary",
        "label": "claude remote-control asks for workspace trust on the terminal in an untrusted folder instead of exiting",
        "license_status": "official-public-docs-derived",
        "permissions": "Public trust boundary: an untrusted folder prompts for workspace trust on the terminal; existing remote-control credential and session boundaries still apply.",
        "summary": "Official changelog: in a folder the user has not trusted yet, claude remote-control now asks for workspace trust on the terminal instead of exiting. The entry hangs off the existing Remote Control channel anchor and records the trust-prompt fallback.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "remote-control-trust-prompt", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_artifact_design_plan_written_to_page",
        "class": "Capability",
        "label": "Artifact pages: Claude writes its design plan into the page instead of the reply, and reuses the existing item name as the page title",
        "license_status": "official-public-docs-derived",
        "permissions": "Public artifact authoring boundary; plan and title derive from the artifact context, subject to existing artifact content and approval rules.",
        "summary": "Official changelog: Claude writes the artifact design plan into the page rather than the reply, and uses the name already given to an item as the page title. The entry hangs off the existing Artifact tool anchor and records this authoring-layout change.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "artifact-design-plan-page", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_artifact_tool_feedback_link_clarify",
        "class": "Capability",
        "label": "Artifact tool asks for the right chat/project link, artifact link or content when given a claude.ai chat or project link, an artifact from a chat, or an artifact id",
        "license_status": "official-public-docs-derived",
        "permissions": "Public tool-input boundary: the clarification resolves which reference was supplied; it does not widen access to private artifact sessions.",
        "summary": "Official changelog: when Claude receives a claude.ai chat or project link, an artifact from a chat, or an artifact id on its own, the Artifact tool asks for the correct link or content instead of stopping. The entry hangs off the existing Artifact tool anchor and records the reference-resolution improvement.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "artifact-link-clarification", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_fast_noninteractive_managed_policy_report",
        "class": "PermissionBoundary",
        "label": "/fast on in a non-interactive session reports the organization disabled it under a managed fast-mode policy instead of turning it off after showing on",
        "license_status": "official-public-docs-derived",
        "permissions": "Public managed-policy boundary: the reported state reflects the organization policy; local fast-mode preference remains governed by existing settings.",
        "summary": "Official changelog: /fast on in a non-interactive session previously reported on and then turned off under an organization managed fast-mode policy; it now reports that the organization has disabled it. The entry hangs off the existing fast-mode anchor and records the policy-report correction.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "fast-managed-policy-report", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_desktop_error_hints_usage_credits",
        "class": "Capability",
        "label": "Claude Desktop session error hints suggest slash commands such as /usage-credits instead of CLI flags unavailable there",
        "license_status": "official-public-docs-derived",
        "permissions": "Public desktop surface boundary: hints point to in-app commands; quota and billing rules follow the existing usage-credits entry.",
        "summary": "Official changelog: error hints in Claude Desktop sessions now suggest slash commands such as /usage-credits rather than CLI flags that cannot be used there. The entry hangs off the existing feedback/usage anchor and records the surface-appropriate hint change.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "desktop-error-command-hints", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_artifact_approve_unread_latest_refused",
        "class": "PermissionBoundary",
        "label": "Artifact tool no longer asks to approve an update it would refuse because the session had not read the latest version",
        "license_status": "official-public-docs-derived",
        "permissions": "Public approval boundary: an unread-latest state blocks the update; existing artifact read/approval rules remain unchanged.",
        "summary": "Official changelog: the Artifact tool previously asked to approve an update that it then refused because the session had not read the latest version; that prompt is removed. The entry hangs off the existing Artifact tool anchor and records the approval-flow correction.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "artifact-approval-unread-latest", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_stop_prompt_hook_repeat_block_label",
        "class": "HookEvent",
        "label": "Stop prompt hooks no longer resend their whole prompt on every conversation block; repeat blocks name the condition with a 500-character label",
        "license_status": "official-public-docs-derived",
        "permissions": "Public hook boundary: repeated stop prompt blocks carry a condition label; hook registration, approval and denied-command rules follow existing hook entries.",
        "summary": "Official changelog: Stop prompt hooks previously re-sent their whole prompt on every block in a conversation; repeat blocks now name the condition with a 500-character label. The entry hangs off the existing stop-hook anchor and records this repetition reduction.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "stop-prompt-hook-repeat-label", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_bash_special_shell_variable_permission",
        "class": "PermissionBoundary",
        "label": "Bash permission checks cover commands that loop over or assign certain special shell variables; these commands now ask for permission",
        "license_status": "official-public-docs-derived",
        "permissions": "Public shell permission boundary: the check gates special-variable loop/assignment commands; it does not record shell internals or bypass instructions.",
        "summary": "Official changelog: Bash permission checks for commands that loop over or assign certain special shell variables now ask for permission. The entry hangs off the existing Bash/shell tool anchor and records the expanded permission check.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "bash-special-variable-permission", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_background_command_idle_memory_stop",
        "class": "Capability",
        "label": "Background commands under mild memory pressure are no longer stopped after 30 idle minutes; they stop only at critically low memory, with the reason in the debug log",
        "license_status": "official-public-docs-derived",
        "permissions": "Public background-runtime boundary: the stop condition tracks memory pressure; existing background task and shell approval rules still apply.",
        "summary": "Official changelog: background commands that were stopped after 30 idle minutes on machines under mild memory pressure now run until memory is critically low; the debug log records why. The entry hangs off the existing background-task anchor and records this memory-pressure threshold change.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "background-idle-memory-stop", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_input_format_stream_json_mcp_startup_wait",
        "class": "Session",
        "label": "stream-json startup: the first turn no longer waits up to 2s for MCP servers deferred by tool search; their tools arrive on a later turn",
        "license_status": "official-public-docs-derived",
        "permissions": "Public session startup boundary: deferred MCP tools arrive on a later turn; existing MCP connection and permission rules follow prior entries.",
        "summary": "Official changelog: in --input-format stream-json sessions, the first turn no longer waits up to two seconds for still-connecting MCP servers whose tools tool search defers; those tools arrive on a later turn. The entry hangs off the existing script/session JSON anchor and records the startup wait change.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "stream-json-deferred-mcp-startup", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_artifact_publish_older_version_merge",
        "class": "Capability",
        "label": "Artifact publishing stops a publish built on an older version before it is sent; the newer page is to be merged",
        "license_status": "official-public-docs-derived",
        "permissions": "Public publish boundary: version staleness blocks sending; artifact merge, sharing and approval rules follow existing entries.",
        "summary": "Official changelog: artifact publishing now stops a publish built on an older version before it is sent, with the newer page to merge. The entry hangs off the existing Artifact tool anchor and records this staleness guard.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "artifact-publish-stale-version", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_long_session_hook_subagent_reprocess",
        "class": "Capability",
        "label": "Long-session responsiveness: hook progress and sub-agent activity no longer re-process the whole conversation on every update",
        "license_status": "official-public-docs-derived",
        "permissions": "Public performance boundary; session transcript, hook and sub-agent data access remain governed by existing privacy and permission entries.",
        "summary": "Official changelog: in long sessions, hook progress and sub-agent activity no longer re-process the whole conversation on each update, improving responsiveness. The entry hangs off the existing large-transcript session anchor and records this processing improvement.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "long-session-hook-subagent-reprocess", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_redundant_builtin_model_validation_skipped",
        "class": "Capability",
        "label": "Startup skips a redundant validation of built-in model data on every launch",
        "license_status": "official-public-docs-derived",
        "permissions": "Public startup-performance boundary; built-in model availability and provider rules remain enforced by existing model/provider entries.",
        "summary": "Official changelog: startup time improves by skipping a redundant validation of built-in model data that previously ran on every launch. The entry hangs off the existing large-transcript/startup session anchor and records this startup simplification.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "startup-builtin-model-validation", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_external_editor_interface_redraw_fix",
        "class": "Surface",
        "label": "Interface no longer draws twice after returning from an external editor (Ctrl+G) outside fullscreen mode",
        "license_status": "official-public-docs-derived",
        "permissions": "Public UI rendering boundary; external editor invocation and file access follow the existing editor-context anchor.",
        "summary": "Official changelog: the interface was drawn twice after returning from an external editor with Ctrl+G outside fullscreen mode; this is fixed. The entry hangs off the existing external-editor context anchor and records the rendering fix.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "external-editor-redraw", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_diff_panel_renders_in_one_step",
        "class": "Surface",
        "label": "The /diff panel opens fully rendered in one step instead of first showing a loading state",
        "license_status": "official-public-docs-derived",
        "permissions": "Public UI surface boundary; diff content still follows existing file permission and workspace rules.",
        "summary": "Official changelog: the /diff panel now opens fully rendered in one step rather than showing a loading state first. The entry hangs off the existing diff/edit-diff anchor and records this panel-rendering improvement.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "diff-panel-loading", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_cjk_prompt_suggestion_filter",
        "class": "Capability",
        "label": "Prompt suggestion filtering keeps mixed-script and single-word Japanese, Chinese and Korean text; meta or evaluative text is dropped as for English",
        "license_status": "official-public-docs-derived",
        "permissions": "Public suggestion-quality boundary; suggestions derive from session prompt context and do not record stored conversation beyond existing telemetry rules.",
        "summary": "Official changelog: prompt suggestion filtering for Japanese, Chinese and Korean keeps mixed-script and single-word suggestions while dropping meta or evaluative text, as it already does for English. The entry hangs off the existing skill/command suggestion anchor and records the CJK filtering improvement.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "cjk-prompt-suggestion-filter", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_skill_unknown_full_plugin_name",
        "class": "Capability",
        "label": "Skill tool Unknown-skill error names the plugin skill's full name when a bare name matches exactly one plugin skill",
        "license_status": "official-public-docs-derived",
        "permissions": "Public skill-resolution boundary; the error names an available plugin skill; skill invocation still follows existing permission and loading rules.",
        "summary": "Official changelog: the Skill tool's Unknown-skill error now names the plugin skill's full name when a bare name matches exactly one plugin skill. The entry hangs off the existing skill anchor and records this name-resolution improvement.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "skill-unknown-full-name", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_ultrareview_post_direct_comment",
        "class": "CIIntegration",
        "label": "/ultrareview --post posts the PR comment directly when findings arrive and prints the comment link, instead of starting a second cloud session to post it",
        "license_status": "official-public-docs-derived",
        "permissions": "Public CI/PR boundary: direct posting follows existing PR permission and review-approval rules; the change concerns only how the comment is delivered.",
        "summary": "Official changelog: /ultrareview --post now posts the PR comment directly when findings arrive and prints the comment link, instead of starting a second cloud session to post it. The entry hangs off the existing UltraReview command anchor and records this delivery-flow change.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "ultrareview-direct-post", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_bug_feedback_native_cursor_fix",
        "class": "Capability",
        "label": "/bug and /feedback description field shows the cursor when the terminal's native cursor is enabled",
        "license_status": "official-public-docs-derived",
        "permissions": "Public feedback-surface boundary; feedback transcript and redaction rules follow the existing send-feedback anchor.",
        "summary": "Official changelog: the /bug and /feedback description field previously showed no cursor when the terminal's native cursor was enabled; this is fixed. The entry hangs off the existing send-feedback anchor and records the UI fix.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "bug-feedback-native-cursor", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_telemetry_off_alwaysload_mcp_next_turn",
        "class": "Capability",
        "label": "First-party sessions with telemetry disabled: an alwaysLoad MCP server that connects mid-conversation is usable next turn without a tool-search round trip",
        "license_status": "official-public-docs-derived",
        "permissions": "Public MCP/telemetry boundary: usability follows existing MCP permission and server rules; telemetry stays disabled as configured.",
        "summary": "Official changelog: in first-party sessions with telemetry disabled, an alwaysLoad MCP server that finishes connecting mid-conversation is usable on the next turn without a tool-search round trip. The entry hangs off the existing first-turn MCP anchor and records this mid-session availability improvement.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "telemetry-off-alwaysload-mcp", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_system_prompt_dynamic_boundary_cache",
        "class": "Capability",
        "label": "Prompt caching for a --system-prompt containing a __SYSTEM_PROMPT_DYNAMIC_BOUNDARY__ line: text above it caches globally, as the SDK array form already does",
        "license_status": "official-public-docs-derived",
        "permissions": "Public prompt-cache boundary; system prompt contents and user instructions remain governed by existing context and permission entries.",
        "summary": "Official changelog: prompt caching for a --system-prompt that contains a __SYSTEM_PROMPT_DYNAMIC_BOUNDARY__ line now caches the text above it globally, matching the SDK array form. The entry hangs off the existing prompt-cache anchor and records this boundary caching behavior.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "system-prompt-dynamic-boundary-cache", "version": "2.1.332"},
    },
    {
        "id": "entry_2_1_332_managed_force_login_credential_named",
        "class": "PermissionBoundary",
        "label": "Startup refusal names the configured credential, where it is set, and how to remove it when managed settings require sign-in alongside an API key, token or apiKeyHelper",
        "license_status": "official-public-docs-derived",
        "permissions": "Public managed-auth boundary: the message identifies the credential source for removal; it does not expose the credential value, token or secret.",
        "summary": "Official changelog: when managed settings require a sign-in (forceLoginMethod or forceLoginOrgUUID) and an API key, token or apiKeyHelper is configured, the startup refusal now names the credential in use, where it is set, and how to remove it. The entry hangs off the existing force-login setting anchor and records this diagnostic boundary; secret values are never recorded.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-public-docs", "concept": "managed-force-login-credential-diagnostic", "version": "2.1.332"},
    },
]

business_relations = [
    ("entry_2_1_332_gateway_mantle_upstream_provider", "integrates_with", "cli_cmd_gateway", "2.1.332 added mantle upstream for Bedrock Mantle endpoint"),
    ("entry_2_1_332_otel_tool_output_span_event", "exposes", "feat_otel_resource_attributes", "tool.output span event gated by OTEL_LOG_TOOL_CONTENT=1"),
    ("entry_2_1_332_stream_json_plugin_error_path", "exposes", "doc_goal_noninteractive_loop_boundary", "system/init plugin_errors path field for plugin-dir load failures"),
    ("entry_2_1_332_artifacts_filter_tabs", "exposes_surface", "tool_artifact", "All/Mine/Shared filter tabs reuse the /config and /plugin tab bar"),
    ("entry_2_1_332_artifact_network_share_publish_boundary", "constrained_by", "tool_artifact", "network-share and /net automount refused unless mapped via --add-dir"),
    ("entry_2_1_332_agents_cli_json_file_prompt", "exposes", "doc_goal_noninteractive_loop_boundary", "--agents accepts JSON file path with -p and empty prompt"),
    ("entry_2_1_332_claudemd_startup_notice_instruction_count", "integrates_with", "mem_auto_memory", "startup notice counts instruction files and @-imports together"),
    ("entry_2_1_332_memory_invisible_markup_neutralized", "constrained_by", "mem_auto_memory", "invisible markup imitation neutralized in MEMORY.md and recalled notes"),
    ("entry_2_1_332_remote_control_trust_terminal_prompt", "constrained_by", "chan_remote_control", "untrusted folder prompts for workspace trust on terminal instead of exit"),
    ("entry_2_1_332_artifact_design_plan_written_to_page", "exposes", "tool_artifact", "design plan written to page; existing item name reused as page title"),
    ("entry_2_1_332_artifact_tool_feedback_link_clarify", "exposes", "tool_artifact", "clarifies chat/project link, artifact link or content reference"),
    ("entry_2_1_332_fast_noninteractive_managed_policy_report", "constrained_by", "setting_force_login_method", "non-interactive fast-mode reports managed org policy disabled it"),
    ("entry_2_1_332_desktop_error_hints_usage_credits", "exposes", "tool_send_feedback", "Desktop hints use in-app /usage-credits commands, not CLI flags"),
    ("entry_2_1_332_artifact_approve_unread_latest_refused", "constrained_by", "tool_artifact", "approval prompt removed when latest version was not read"),
    ("entry_2_1_332_stop_prompt_hook_repeat_block_label", "integrates_with", "fix_resume_stop_hook_summary_without_hook_list_crash", "repeat stop prompt blocks carry a 500-character condition label"),
    ("entry_2_1_332_bash_special_shell_variable_permission", "constrained_by", "tool_shell", "special-variable loop/assignment Bash commands now ask permission"),
    ("entry_2_1_332_background_command_idle_memory_stop", "depends_on", "feat_cloud_session_first_turn_mcp", "background commands stop only at critically low memory, not 30 idle minutes"),
    ("entry_2_1_332_input_format_stream_json_mcp_startup_wait", "integrates_with", "doc_goal_noninteractive_loop_boundary", "deferred MCP tools arrive later; first turn skips the 2s startup wait"),
    ("entry_2_1_332_artifact_publish_older_version_merge", "constrained_by", "tool_artifact", "stale older-version publish stopped before send; newer page to merge"),
    ("entry_2_1_332_long_session_hook_subagent_reprocess", "exposes", "entry_2_1_332_stats_large_damaged_transcript_input_lag_freeze", "hook progress and sub-agent activity no longer reprocess the whole conversation"),
    ("entry_2_1_332_redundant_builtin_model_validation_skipped", "exposes", "entry_2_1_332_stats_large_damaged_transcript_input_lag_freeze", "redundant per-launch built-in model data validation skipped"),
    ("entry_2_1_332_external_editor_interface_redraw_fix", "exposes_surface", "setting_external_editor_context", "no double interface draw after Ctrl+G outside fullscreen"),
    ("entry_2_1_332_diff_panel_renders_in_one_step", "exposes_surface", "feat_bash_edit_diff", "/diff panel opens fully rendered without a loading state"),
    ("entry_2_1_332_cjk_prompt_suggestion_filter", "integrates_with", "tool_plugin_skill", "CJK mixed-script and single-word prompt suggestions retained"),
    ("entry_2_1_332_skill_unknown_full_plugin_name", "exposes", "tool_plugin_skill", "Unknown-skill error names the matching plugin skill's full name"),
    ("entry_2_1_332_ultrareview_post_direct_comment", "exposes", "cli_cmd_ultrareview", "--post sends PR comment directly and prints the link"),
    ("entry_2_1_332_bug_feedback_native_cursor_fix", "exposes", "tool_send_feedback", "/bug and /feedback description field restores native cursor"),
    ("entry_2_1_332_telemetry_off_alwaysload_mcp_next_turn", "integrates_with", "feat_cloud_session_first_turn_mcp", "telemetry-disabled first-party session uses alwaysLoad MCP next turn"),
    ("entry_2_1_332_system_prompt_dynamic_boundary_cache", "integrates_with", "doc_advisor_toggle_prompt_cache", "text above dynamic boundary line caches globally in --system-prompt"),
    ("entry_2_1_332_managed_force_login_credential_named", "constrained_by", "setting_force_login_method", "refusal names credential source and removal path; value never recorded"),
]


def main() -> None:
    ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    instances = {item["id"]: item for item in ontology["instances"]}
    instances_list = ontology["instances"]
    relations = {(r["source_id"], r["relation"], r["target_id"]) for r in ontology["relations"]}
    existing_relations = relations

    added_inst, added_rel = 0, 0
    for item in instance_payloads:
        if item["id"] not in instances:
            instances[item["id"]] = item
            added_inst += 1
    ontology["instances"] = list(instances.values())

    # Verify anchor endpoints exist before adding business relations (skip instance_of class edges).
    missing = [rel for rel in relations if rel[1] != "instance_of" and (rel[0] not in instances or rel[2] not in instances)]
    if missing:
        raise SystemExit(f"Missing relation endpoint: {missing[:3]}")

    rel_label_map = {r["id"]: r["label"] for r in ontology["ontology"]["relation_types"]}
    for source, relation, target, note in business_relations:
        key = (source, relation, target)
        if key in existing_relations:
            continue
        ontology["relations"].append({
            "source_id": source,
            "source_label": instances[source]["label"],
            "relation": relation,
            "relation_label": rel_label_map.get(relation, relation.replace("_", " ")),
            "target_id": target,
            "target_label": instances[target]["label"],
            "channel_or_note": note,
        })
        added_rel += 1

    ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added_instances={added_inst} added_relations={added_rel}")
    print(f"instances={len(ontology['instances'])} relations={len(ontology['relations'])}")


if __name__ == "__main__":
    main()
