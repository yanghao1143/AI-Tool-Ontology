"""Cron 18334340136194 round 25: append verified official-doc agent-view, cross-session,
session-store, large-codebase, artifact, settings-reference and checkpoint boundaries."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

DOC_AGENT_VIEW = "https://code.claude.com/docs/en/agent-view"
DOC_CROSS_SESSION = "https://code.claude.com/docs/en/cross-session-messaging.md"
DOC_SESSION_STORAGE = "https://code.claude.com/docs/en/agent-sdk/session-storage.md"
DOC_LARGE_CODEBASES = "https://code.claude.com/docs/en/large-codebases.md"
DOC_ARTIFACTS = "https://code.claude.com/docs/en/artifacts.md"
DOC_SETTINGS = "https://code.claude.com/docs/en/settings-reference"
DOC_WORKFLOWS = "https://code.claude.com/docs/en/workflows"

NEW = [
    {
        "id": "doc_agent_view_fork_copy_independent_session",
        "class": "Session",
        "anchor": "doc_agent_view_background_work_carryover",
        "relation": "integrates_with",
        "note": "/fork copies the conversation; the two sessions remain independent after the fork.",
        "label": "Agent-view /fork copies the conversation; the original and copy stay independent",
        "summary": "Official agent-view documentation: /fork copies the current conversation into a new background session while the original keeps running. After the fork the two conversations are independent: work done by the copy does not enter the original on its own. Where cross-session messaging is enabled, either session's Claude may still explicitly message the other.",
        "sources": [DOC_AGENT_VIEW],
        "attributes": {"command": "/fork", "post_fork_independence": True},
    },
    {
        "id": "doc_agent_view_fork_unforkable_launch_flag_boundary",
        "class": "PermissionBoundary",
        "anchor": "doc_agent_view_dispatch_default_flags",
        "relation": "constrained_by",
        "note": "Sessions launched with flags the copy would not inherit cannot be forked; Claude Code refuses rather than making a partial copy.",
        "label": "Unforkable launch-flag sessions: replaced prompt or --tools allowlist prevents a partial copy",
        "summary": "Official agent-view documentation: a session started with launch flags the copy would not inherit cannot be forked. Examples named in the docs are a replaced system prompt and a --tools allowlist. Claude Code says so instead of producing a partial copy. A session dispatched from agent view forks normally with its same agent definition and appended instructions.",
        "sources": [DOC_AGENT_VIEW],
        "attributes": {"unforkable_examples": ["replaced system prompt", "--tools allowlist"]},
    },
    {
        "id": "doc_agent_view_state_icon_running_exited_sleeping_shape",
        "class": "Capability",
        "anchor": "doc_agent_view_state_storage_files",
        "relation": "integrates_with",
        "note": "Row icon shape distinguishes a running or waiting process, an exited process that can be restarted, and a sleeping /loop session.",
        "label": "Agent-view row icon shape: running process, exited restorable process, sleeping /loop session",
        "summary": "Official agent-view documentation: beside the state color and animation, the icon shape has its own meaning. The animated or spinning mark means the session process is running or needs input; a bullet means the process has exited, but the row can still be peeked and a reply or Enter restarts it from the saved conversation; a separate mark means a /loop session sleeping between iterations, with run count and countdown on the row.",
        "sources": [DOC_AGENT_VIEW],
        "attributes": {"shapes": ["running or needs input", "exited restorable", "sleeping /loop"]},
    },
    {
        "id": "doc_agent_view_notification_hook_agent_input_completed",
        "class": "HookEvent",
        "anchor": "hook_notification",
        "relation": "integrates_with",
        "note": "Agent-view local background sessions fire the Notification hook with agent_needs_input or agent_completed through the configured notification channel.",
        "label": "Agent-view Notification hook: agent_needs_input and agent_completed background-session types",
        "summary": "Official agent-view documentation: while agent view is open, a local background session needing input, finishing, or failing sends a notification through the configured terminal notification channel. The same Notification hook fires with the agent_needs_input or agent_completed type. Scheduled /loop sessions notify only when they need input. This entry records the documented hook type boundary, not an internal hook implementation.",
        "sources": [DOC_AGENT_VIEW],
        "attributes": {"notification_types": ["agent_needs_input", "agent_completed"]},
    },
    {
        "id": "doc_cross_session_container_wsl_host_unreachable",
        "class": "PermissionBoundary",
        "anchor": "doc_cross_session_inbound_controls",
        "relation": "constrained_by",
        "note": "A container session and its host cannot message each other; WSL 2 and native Windows sessions on the same computer also cannot reach each other.",
        "label": "Cross-session unreachable hosts: container versus host, and WSL 2 versus native Windows",
        "summary": "Official cross-session messaging documentation: a session inside a container and a session on the host cannot reach each other. Two sessions inside the same container can still message each other, including on a self-hosted runner. A WSL 2 Linux session and a native Windows session on the same computer likewise cannot reach each other. Same-container reachability does not extend across the container/host or WSL/Windows boundary.",
        "sources": [DOC_CROSS_SESSION],
        "attributes": {"unreachable_pairs": ["container and host", "WSL 2 and native Windows"]},
    },
    {
        "id": "doc_cross_session_cloud_machine_one_way_reply_boundary",
        "class": "Channel",
        "anchor": "doc_cross_session_machine_transport",
        "relation": "constrained_by",
        "note": "A cloud or other-machine session cannot use SendMessage to answer a message; the original cloud transcript is read at claude.ai/code, and other-machine replies need Remote Control connected before sending.",
        "label": "Cross-machine and cloud messages are one-way; cloud session replies cannot use SendMessage",
        "summary": "Official cross-session messaging documentation: a cloud session, including a self-hosted runner, cannot use SendMessage to answer a message from another machine even when the message carries a reply address; the message still arrives, and the cloud response is read in its transcript at claude.ai/code. To receive a reply from a session on another machine, the local session must be connected to Remote Control before Claude sends; otherwise the message carries no reply address and the receiving Claude cannot answer.",
        "sources": [DOC_CROSS_SESSION],
        "attributes": {"reply_boundary": "cloud and other-machine sessions cannot reply via SendMessage"},
    },
    {
        "id": "doc_sdk_summary_entry_data_opaque_mtime_clock_boundary",
        "class": "AgentSDK",
        "anchor": "doc_sdk_session_summary_entry",
        "relation": "constrained_by",
        "note": "Summary entry data is opaque SDK-owned state persisted verbatim; mtime must share a clock source with listSessions mtime values.",
        "label": "SessionSummaryEntry data is opaque SDK-owned state; mtime must share the listSessions clock source",
        "summary": "Official session-storage documentation: in a SessionSummaryEntry, mtime is the sidecar storage write time and must share a clock source with the mtime values listSessions returns. data is opaque SDK-owned state: persist it verbatim without interpreting it. The fold helper never sets mtime; it is stamped at persist time through the TypeScript options.mtime argument or by overwriting the field on the returned Python entry.",
        "sources": [DOC_SESSION_STORAGE],
        "attributes": {"data_treatment": "opaque, persist verbatim", "mtime_clock": "shared with listSessions"},
    },
    {
        "id": "doc_large_codebase_settings_not_inherited_from_parent",
        "class": "SecurityBoundary",
        "anchor": "doc_large_codebase_layered_claude_md",
        "relation": "constrained_by",
        "note": "Project .claude/settings.json is not inherited from parent directories the way ancestor CLAUDE.md files are loaded.",
        "label": "Monorepo project settings do not inherit from parent directories unlike CLAUDE.md loading",
        "summary": "Official large-codebase documentation: where Claude is launched determines which files it can read or edit without an extra grant, which CLAUDE.md files load at startup, and which project settings apply. Project settings in .claude/settings.json are not inherited from parent directories the way CLAUDE.md files are. Each package .claude/settings.json in the monorepo layout must therefore be self-contained rather than layered on a root file.",
        "sources": [DOC_LARGE_CODEBASES],
        "attributes": {"non_inherited_file": ".claude/settings.json", "contrasted_with": "ancestor CLAUDE.md loading"},
    },
    {
        "id": "doc_large_codebase_rules_versus_per_directory_claude_md",
        "class": "MemoryFile",
        "anchor": "mem_path_scoped_rules",
        "relation": "integrates_with",
        "note": "Paths-scoped .claude/rules files complement per-directory CLAUDE.md conventions; rules are scoped by matching file paths rather than directory memory inheritance.",
        "label": "Per-directory rules files versus layered CLAUDE.md: path-scoped rules complement directory conventions",
        "summary": "Official large-codebase and rules documentation: per-subdirectory CLAUDE.md files carry directory conventions on demand, while .claude/rules files with paths frontmatter scope a rule to matching source files. The rules directory memory anchor already records paths frontmatter; this entry records the large-codebase distinction that rules attach to file-match paths instead of inheriting across directories the way layered CLAUDE.md memory does.",
        "sources": [DOC_LARGE_CODEBASES],
        "attributes": {"rules_scope": "paths frontmatter file match", "memory_scope": "per-directory CLAUDE.md"},
    },
    {
        "id": "doc_artifact_static_page_no_backend_viewer_auth_boundary",
        "class": "Tool",
        "anchor": "doc_artifact_private_interactive_web_page",
        "relation": "constrained_by",
        "note": "An artifact is a static page with no backend; it cannot authenticate viewers itself. Hosted internal-tool backend needs belong on separate self-deployed infrastructure.",
        "label": "Artifact static page has no backend and cannot perform viewer authentication itself",
        "summary": "Official artifacts documentation: an artifact captures work as one self-contained page with no backend, so it cannot serve multiple routes. It is a static page and cannot authenticate viewers itself. For a hosted internal tool that needs a backend, Claude Code directs deployment to the user's own infrastructure rather than the artifact viewer.",
        "sources": [DOC_ARTIFACTS],
        "attributes": {"backend": False, "self_authenticates_viewers": False},
    },
    {
        "id": "doc_artifact_source_type_location_rendered_size_constraint",
        "class": "SecurityBoundary",
        "anchor": "tool_artifact",
        "relation": "constrained_by",
        "note": "Published source must be .html/.htm/.md with valid decoding; a network-host-named path is refused; rendered page must be 16 MiB or smaller.",
        "label": "Artifact source file type, source location and 16 MiB rendered-size publish constraints",
        "summary": "Official artifacts page constraints: the published source file must be .html, .htm, or .md and decode as UTF-8, or little-endian UTF-16 with its byte-order mark; a file containing the replacement character U+FFFD is refused with the line and column to fix. A source path naming a network host is refused without being read, with the mapped Windows drive exception documented separately. The rendered page must be 16 MiB or smaller; large embedded images are the usual size-cause on publish failure.",
        "sources": [DOC_ARTIFACTS],
        "attributes": {"source_types": [".html", ".htm", ".md"], "rendered_size_limit": "16 MiB", "network_host_path": "refused without reading"},
    },
    {
        "id": "doc_artifact_provider_organization_policy_availability_boundary",
        "class": "PermissionBoundary",
        "anchor": "tool_artifact",
        "relation": "constrained_by",
        "note": "Artifact publishing requires an Anthropic API provider, claude.ai-backed session, plan, organization policy and supported surface; API key, gateway token, cloud-provider credentials and excluded providers cannot publish.",
        "label": "Artifact availability: plan, claude.ai authentication, Anthropic provider, organization policy and supported surface",
        "summary": "Official artifacts availability section: artifacts are available on Pro, Max, Ultra, Team, and Enterprise plans and need a claude.ai-backed session signed in with /login; Claude Tag needs no sign-in step. Sessions using an API key, gateway token, or cloud-provider credential cannot publish. The model provider must be the Anthropic API; Amazon Bedrock, Google Cloud Agent Platform, and Microsoft Foundry are excluded. Organization policy must not enable CMEK, HIPAA, or Zero Data Retention; the supported surface is the Claude Code CLI, compatible desktop app, qualifying Claude Tag session, and qualifying self-started remote-control session, with the Agent SDK, GitHub Action, MCP-server, headless -p and nonessential-traffic-disabled contexts off by default.",
        "sources": [DOC_ARTIFACTS],
        "attributes": {"provider": "Anthropic API", "excluded_providers": ["Amazon Bedrock", "Google Cloud Agent Platform", "Microsoft Foundry"], "auth_session": "claude.ai-backed login"},
    },
    {
        "id": "setting_enable_workflows",
        "class": "Capability",
        "anchor": "doc_workflow_disable_scope",
        "relation": "integrates_with",
        "note": "enableWorkflows turns dynamic workflows on or off for the current user when the plan default differs; disableWorkflows controls the reachable managed-organization scope.",
        "label": "enableWorkflows: per-user dynamic workflow on/off setting versus managed disableWorkflows scope",
        "summary": "Official settings reference: enableWorkflows turns dynamic workflows on or off for yourself when your plan default is not what you want; the /config Dynamic workflows toggle writes this key to user settings and removes it when switching back to the plan default. To turn workflows off for everyone from managed settings, use disableWorkflows instead. CLAUDE_CODE_DISABLE_WORKFLOWS turns workflows off for one session; whichever key disables it first, the other cannot turn it back on.",
        "sources": [DOC_SETTINGS, DOC_WORKFLOWS],
        "attributes": {"setting_key": "enableWorkflows", "scope": "per-user", "counterpart": "disableWorkflows"},
    },
    {
        "id": "setting_disable_workflows",
        "class": "PermissionBoundary",
        "anchor": "doc_workflow_disable_scope",
        "relation": "constrained_by",
        "note": "disableWorkflows turns off dynamic workflows and bundled workflow commands for everyone the settings reach; managed settings deploy the organization-wide off switch.",
        "label": "disableWorkflows: organization-reachable managed off switch for dynamic workflows and bundled commands",
        "summary": "Official settings reference: disableWorkflows turns off dynamic workflows and bundled workflow commands for everyone the settings reach, such as an organization through managed settings. To turn workflows on or off just for yourself, use enableWorkflows instead. The per-session CLAUDE_CODE_DISABLE_WORKFLOWS override shares the same disable boundary: whichever of the two turns workflows off, the other cannot turn them back on.",
        "sources": [DOC_SETTINGS, DOC_WORKFLOWS],
        "attributes": {"setting_key": "disableWorkflows", "scope": "managed organization-reachable", "bundled_commands_off": True},
    },
    {
        "id": "setting_preferred_notif_channel",
        "class": "Capability",
        "anchor": "hook_notification",
        "relation": "integrates_with",
        "note": "preferredNotifChannel selects auto, terminal bell, iTerm2, Kitty, Ghostty, or disabled notification delivery for task completion and waiting permission prompts.",
        "label": "preferredNotifChannel: terminal bell, desktop app or disabled notification channel selection",
        "summary": "Official settings reference: preferredNotifChannel chooses how Claude Code notifies you when a task completes or a permission prompt is waiting; mod notifications use the same setting. Documented values are auto, terminal_bell, iterm2, iterm2_with_bell, kitty, ghostty, and notifications_disabled; the default is auto. The key also reads a value left in ~/.claude.json by older versions.",
        "sources": [DOC_SETTINGS],
        "attributes": {"setting_key": "preferredNotifChannel", "default": "auto", "channel_values": ["auto", "terminal_bell", "iterm2", "iterm2_with_bell", "kitty", "ghostty", "notifications_disabled"]},
    },
    {
        "id": "setting_auto_updates_channel",
        "class": "Capability",
        "anchor": "settings_managed_non_editable_source",
        "relation": "constrained_by",
        "note": "autoUpdatesChannel selects latest or stable release channel for background auto-updates and claude update; managed settings can enforce one channel across the organization.",
        "label": "autoUpdatesChannel: latest versus stable release channel for background auto-updates",
        "summary": "Official settings reference: autoUpdatesChannel chooses which release channel background auto-updates and claude update follow. latest follows the most recent release; stable follows a version typically about one week old that skips releases with major regressions, and the default is unset so Claude Code follows latest. The key can be set in managed settings to enforce one channel across an organization. Homebrew installs ignore the key; DISABLE_AUTOUPDATER in env turns auto-updates off entirely.",
        "sources": [DOC_SETTINGS],
        "attributes": {"setting_key": "autoUpdatesChannel", "channels": ["latest", "stable"], "default": "unset/latest"},
    },
    {
        "id": "setting_force_remote_settings_refresh",
        "class": "PermissionBoundary",
        "anchor": "settings_managed_non_editable_source",
        "relation": "constrained_by",
        "note": "forceRemoteSettingsRefresh blocks CLI startup until server-managed settings are freshly fetched; fetch failure exits rather than continuing on cached or absent settings.",
        "label": "forceRemoteSettingsRefresh: fail-closed startup block until server-managed settings are fetched",
        "summary": "Official settings reference: forceRemoteSettingsRefresh blocks CLI startup until Claude Code has freshly fetched server-managed settings; if the fetch fails, Claude Code exits instead of continuing with cached or no settings. It belongs in environments that cannot accept even a brief window running without managed policy. When unset, startup does not block on the fetch except the developer sign-in startup wait of up to five seconds; Anthropic-required settings still block a start without them. The check applies only to sessions that fetch server-managed settings, and claude auth subcommands are exempt so expired credentials can be refreshed.",
        "sources": [DOC_SETTINGS],
        "attributes": {"setting_key": "forceRemoteSettingsRefresh", "startup_mode": "fail-closed fetch"},
    },
    {
        "id": "setting_managed_sources_behavior",
        "class": "PermissionBoundary",
        "anchor": "settings_managed_non_editable_source",
        "relation": "constrained_by",
        "note": "managedSourcesBehavior chooses first-wins policy-key source application or merge across every admin source; merge requires lower-ranked sources to be admin-controlled.",
        "label": "managedSourcesBehavior: first-wins versus merge combination of admin-delivered managed settings sources",
        "summary": "Official settings reference: managedSourcesBehavior chooses whether Claude Code applies only the highest-priority managed source carrying a policy key, or combines every admin source it delivers. The default first-wins takes the highest-priority source that carries a policy key and ignores the rest; lower sources contribute only keys read from every admin source. With merge, every admin source contributes its keys to one combined policy; choose merge only where every source ranked below the highest one is under administrator control. Requires Claude Code v2.1.242 or later. Windows HKCU registry and parent settings from an embedding host do not take part in the merge.",
        "sources": [DOC_SETTINGS],
        "attributes": {"setting_key": "managedSourcesBehavior", "values": ["first-wins", "merge"], "default": "first-wins"},
    },
    {
        "id": "setting_parent_settings_behavior",
        "class": "PermissionBoundary",
        "anchor": "settings_managed_non_editable_source",
        "relation": "constrained_by",
        "note": "parentSettingsBehavior first-wins drops host-supplied managed settings under an admin tier; merge applies host restrictions under the admin tier through a restrictive-key filter.",
        "label": "parentSettingsBehavior: first-wins or filtered merge for embedding-host managed settings under an admin tier",
        "summary": "Official settings reference: parentSettingsBehavior chooses whether Claude Code applies managed settings supplied by an embedding host process, such as the Agent SDK or an IDE extension, when an admin-deployed managed tier is also present. first-wins drops the host-supplied settings; merge applies the host-supplied settings under the admin tier through a filter that keeps restrictive keys, unless allowManaged*Only locks restrict permission allow rules and sandbox allowlists too. With no admin-deployed managed tier, the host settings apply as the only managed tier and are still filtered.",
        "sources": [DOC_SETTINGS],
        "attributes": {"setting_key": "parentSettingsBehavior", "values": ["first-wins", "merge"], "default": "first-wins"},
    },
    {
        "id": "setting_policy_helper_timeout_ms",
        "class": "PermissionBoundary",
        "anchor": "setting_policy_helper_executable",
        "relation": "integrates_with",
        "note": "policyHelper.timeoutMs is the helper wait in milliseconds; a timed-out run fails like a non-zero exit and refuses startup.",
        "label": "policyHelper.timeoutMs: policy helper wait in milliseconds before failed-run startup refusal",
        "summary": "Official settings reference: policyHelper.timeoutMs sets how long Claude Code waits for the policy helper before treating the run as failed. A timed-out run fails the same way as a non-zero exit, so at startup Claude Code refuses to start. The integer is in milliseconds with a minimum of 1000 and a documented default of 10000; it is read from macOS plist, Windows HKLM registry, or the managed settings file wherever policyHelper is read.",
        "sources": [DOC_SETTINGS],
        "attributes": {"setting_key": "policyHelper.timeoutMs", "unit": "milliseconds", "minimum": 1000, "default": 10000},
    },
    {
        "id": "setting_policy_helper_refresh_interval_ms",
        "class": "PermissionBoundary",
        "anchor": "setting_policy_helper_executable",
        "relation": "integrates_with",
        "note": "policyHelper.refreshIntervalMs reruns the helper in the background on an interval; successful refresh replaces prior managed settings without restart, failures retain the existing policy.",
        "label": "policyHelper.refreshIntervalMs: background interval rerun replacing managed policy on successful refresh",
        "summary": "Official settings reference: policyHelper.refreshIntervalMs has Claude Code rerun the helper in the background on an interval so policy changes reach a running session. On a successful refresh the helper output replaces the previous managed settings without a restart; when a refresh fails, Claude Code keeps the policy it already has. The integer range is 0 to disable refresh, otherwise at least 60000 milliseconds; the default is unset, so the helper runs once at startup.",
        "sources": [DOC_SETTINGS],
        "attributes": {"setting_key": "policyHelper.refreshIntervalMs", "disable_value": 0, "minimum_enabled": 60000},
    },
    {
        "id": "setting_wsl_inherits_windows_settings",
        "class": "SecurityBoundary",
        "anchor": "settings_managed_non_editable_source",
        "relation": "constrained_by",
        "note": "wslInheritsWindowsSettings makes WSL read the Windows policy chain; HKLM and Windows managed settings take priority over /etc/claude-code and HKCU below it.",
        "label": "wslInheritsWindowsSettings: WSL reads Windows-managed policy chain above /etc/claude-code",
        "summary": "Official settings reference: wslInheritsWindowsSettings lets Claude Code on WSL read managed settings from the Windows policy chain, with HKLM and the Windows managed settings file taking priority over /etc/claude-code and HKCU below it. While the chain is on, /etc/claude-code is read only when no Windows admin document is present in the HKLM registry value or the C:\\Program Files\\ClaudeCode\\ folder. It extends an already-deployed Windows policy to WSL sessions on the same machine, and is honored only when set in the HKLM registry key or a managed settings file or drop-in under that Windows admin path.",
        "sources": [DOC_SETTINGS],
        "attributes": {"setting_key": "wslInheritsWindowsSettings", "default": False, "wsl_only_file_when_off": "/etc/claude-code"},
    },
    {
        "id": "setting_copy_full_response",
        "class": "Capability",
        "anchor": "surface_desktop",
        "relation": "integrates_with",
        "note": "copyFullResponse makes /copy copy the full response without showing the block/full-response picker; it is a global config key ignored in settings.json.",
        "label": "copyFullResponse: /copy skips the picker and copies the full response every time",
        "summary": "Official settings reference: copyFullResponse makes /copy copy the full response every time without showing the picker. Selecting Always copy full response in that picker sets the key to true; false shows the picker when the response contains code blocks or blockquotes. This is a global config key in ~/.claude.json, and Claude Code ignores the key in settings.json.",
        "sources": [DOC_SETTINGS],
        "attributes": {"setting_key": "copyFullResponse", "default": False, "config_scope": "global"},
    },
    {
        "id": "setting_copy_on_select",
        "class": "Capability",
        "anchor": "surface_desktop",
        "relation": "integrates_with",
        "note": "copyOnSelect copies selected text to the clipboard automatically after mouse selection in fullscreen rendering or agent view; default true.",
        "label": "copyOnSelect: automatic clipboard copy after mouse text selection in fullscreen and agent view",
        "summary": "Official settings reference: copyOnSelect copies text to the clipboard automatically when you finish selecting it with the mouse in fullscreen rendering or agent view. true copies on finishing selection; false leaves the clipboard unchanged, and the selection is copied with a keyboard shortcut instead. The default is true. The key is a global config setting and is ignored in settings.json.",
        "sources": [DOC_SETTINGS],
        "attributes": {"setting_key": "copyOnSelect", "default": True, "surfaces": ["fullscreen rendering", "agent view"]},
    },
    {
        "id": "setting_default_to_agents_view",
        "class": "Surface",
        "anchor": "doc_agent_view_default_open",
        "relation": "integrates_with",
        "note": "defaultToAgentsView opens agent view instead of a new conversation when claude runs with no arguments, unless agent view is disabled.",
        "label": "defaultToAgentsView: open agent view for bare claude unless agent view is disabled",
        "summary": "Official settings reference: defaultToAgentsView opens agent view instead of a new conversation when claude runs with no arguments. true opens agent view unless agent view has been turned off; false starts a new conversation for a bare claude invocation. This global config key complements the existing disableAgentView boundary; Claude Code ignores it in settings.json.",
        "sources": [DOC_SETTINGS],
        "attributes": {"setting_key": "defaultToAgentsView", "default": False, "complement_boundary": "disableAgentView"},
    },
    {
        "id": "setting_diff_tool",
        "class": "Capability",
        "anchor": "surface_desktop",
        "relation": "integrates_with",
        "note": "diffTool chooses the IDE diff viewer (auto) or terminal for Edit/Write proposed diffs when a VS Code or JetBrains IDE is connected.",
        "label": "diffTool: IDE diff viewer versus terminal display for proposed Edit or Write diffs",
        "summary": "Official settings reference: diffTool chooses where Claude Code shows the diff of an Edit or Write change it proposes when a VS Code or JetBrains IDE is connected. auto opens the IDE diff viewer when a supported IDE is connected; terminal keeps the diff in the terminal. The default is auto. It appears in /config as Diff tool only while Claude Code is connected to a VS Code or JetBrains IDE, and is a global config key ignored in settings.json.",
        "sources": [DOC_SETTINGS],
        "attributes": {"setting_key": "diffTool", "values": ["auto", "terminal"], "default": "auto"},
    },
    {
        "id": "setting_external_editor_context",
        "class": "Capability",
        "anchor": "surface_desktop",
        "relation": "integrates_with",
        "note": "externalEditorContext starts the Ctrl+G external-editor buffer with the previous response as stripped # comment lines; Claude Code keeps the last 50 response lines.",
        "label": "externalEditorContext: previous response as commented context in the Ctrl+G external editor buffer",
        "summary": "Official settings reference: with externalEditorContext on, Ctrl+G opens the prompt in the external editor and the buffer starts with Claude's previous response as # comment lines, which Claude Code strips when saving. false opens the external editor with only the prompt. The buffer keeps the last 50 lines of the response and marks the cut with the earlier-output-truncated comment. The key is a global config setting ignored in settings.json.",
        "sources": [DOC_SETTINGS],
        "attributes": {"setting_key": "externalEditorContext", "editor_shortcut": "Ctrl+G", "retained_response_lines": 50},
    },
    {
        "id": "setting_left_arrow_opens_agents",
        "class": "Capability",
        "anchor": "doc_agent_view_default_open",
        "relation": "integrates_with",
        "note": "leftArrowOpensAgents enables the empty-prompt ← shortcut to background a terminal session and open agent view; attached-session ← still detaches when off.",
        "label": "leftArrowOpensAgents: empty-prompt arrow shortcut backgrounds the session and opens agent view",
        "summary": "Official settings reference: leftArrowOpensAgents controls pressing ← on an empty prompt to background the session and open agent view. true backgrounds a terminal-started session and opens agent view; false turns the shortcut off. In a session attached from agent view, ← on an empty prompt still detaches even when the key is false. The default is true, and this global config key is ignored in settings.json.",
        "sources": [DOC_SETTINGS],
        "attributes": {"setting_key": "leftArrowOpensAgents", "default": True, "attached_session_detach_independent": True},
    },
    {
        "id": "setting_pr_status_footer_enabled",
        "class": "Capability",
        "anchor": "doc_agent_view_default_open",
        "relation": "integrates_with",
        "note": "prStatusFooterEnabled shows the current branch open PR/MR badge in the prompt footer; false skips the footer PR/MR check and badge.",
        "label": "prStatusFooterEnabled: prompt footer badge for open branch pull request or merge request status",
        "summary": "Official settings reference: prStatusFooterEnabled shows a badge in the prompt footer for the current branch's open pull request or merge request, with a colored underline reflecting status. true shows the badge under the documented PR review status conditions; false skips the footer's pull request and merge request check and does not show the badge. An agent-view attached session can still show a plain link to a pull request linked to it. The default is true, and the global key is ignored in settings.json.",
        "sources": [DOC_SETTINGS],
        "attributes": {"setting_key": "prStatusFooterEnabled", "default": True, "footer_targets": ["pull request", "merge request"]},
    },
    {
        "id": "setting_auto_compact_enabled",
        "class": "Session",
        "anchor": "doc_context_window_automatic_compaction_before_limit",
        "relation": "integrates_with",
        "note": "autoCompactEnabled toggles automatic conversation compaction near the context limit; disabling it also turns idle compaction off.",
        "label": "autoCompactEnabled: automatic near-limit conversation compaction on/off setting",
        "summary": "Official settings reference: autoCompactEnabled has Claude Code compact the conversation automatically when context approaches the limit. true compacts automatically near the limit; false does not compact automatically, while the manual /compact command keeps working. The default is true; DISABLE_AUTO_COMPACT turns auto-compact off for one session, and whichever of the two turns it off, the other cannot turn it back on. If auto-compact is off, idle compaction turns off too.",
        "sources": [DOC_SETTINGS],
        "attributes": {"setting_key": "autoCompactEnabled", "default": True, "linked_off_boundary": "idle compaction"},
    },
    {
        "id": "setting_file_checkpointing_enabled",
        "class": "Session",
        "anchor": "session_checkpoint",
        "relation": "integrates_with",
        "note": "fileCheckpointingEnabled snapshots files before each edit so /rewind can restore them; SDK/headless exception requires the documented managed false or SDK enable option.",
        "label": "fileCheckpointingEnabled: pre-edit file snapshots enabling /rewind restore",
        "summary": "Official settings reference: fileCheckpointingEnabled has Claude Code snapshot files before each edit so /rewind can restore them. true snapshots before edits; false does not snapshot, so /rewind cannot restore files. The default is true; CLAUDE_CODE_DISABLE_FILE_CHECKPOINTING turns checkpointing off for one session. In a -p run or Agent SDK session, Claude Code ignores this key unless managed settings set it to false, which keeps checkpointing off; without that false, enable it with the SDK enableFileCheckpointing option or the documented bare -p environment variable.",
        "sources": [DOC_SETTINGS],
        "attributes": {"setting_key": "fileCheckpointingEnabled", "default": True, "rewind_target": "file snapshots"},
    },
    {
        "id": "setting_idle_compaction",
        "class": "Session",
        "anchor": "doc_context_window_automatic_compaction_before_limit",
        "relation": "integrates_with",
        "note": "idleCompaction compacts a long conversation after leaving; next message sends a summary, subject to interactive session, auto-compact, prompt-cache TTL, token threshold and about-an-hour idle conditions.",
        "label": "idleCompaction: away-from-keyboard long-conversation compaction and summary-on-next-message",
        "summary": "Official settings reference: idle compaction compacts a long conversation you have stepped away from; the next message sends a summary instead of the whole conversation. After compaction the terminal, VS Code chat panel, or desktop app shows the documented idle-compacted notice. It is on by default only for an interactive terminal session, VS Code chat panel, or desktop Code tab on the machine or SSH; auto-compaction must be on; the conversation uses the one-hour prompt cache TTL; context reaches the token threshold, changeable from the default 200,000; and about an hour has passed since the last request with the computer awake until then. Set the key to false to turn idle compaction off.",
        "sources": [DOC_SETTINGS],
        "attributes": {"setting_key": "idleCompaction", "default_threshold_tokens": 200000, "idle_condition": "about one hour since last request"},
    },
    {
        "id": "setting_task_output_max_chars_removed",
        "class": "Tool",
        "anchor": "tool_task_output_removed",
        "relation": "integrates_with",
        "note": "taskOutputMaxChars was removed with the TaskOutput tool in v2.1.277; current versions read the background task output file with Read.",
        "label": "Removed taskOutputMaxChars: legacy TaskOutput inline output character limit replaced by Read output file",
        "summary": "Official settings reference: taskOutputMaxChars was removed in v2.1.277 together with the TaskOutput tool it sized; the setting has no effect on current versions. Through v2.1.276 it set the number of characters of a background task output Claude received inline when reading the task with TaskOutput. Current Claude reads a background task's output file with Read instead. This entry records the removed setting and its successor tool boundary; it does not retain a live TaskOutput configuration.",
        "sources": [DOC_SETTINGS],
        "attributes": {"setting_key": "taskOutputMaxChars", "removed_version": "2.1.277", "successor_read": "Read background task output file"},
    },
]


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    instances = {i["id"]: i for i in data["instances"]}
    relations = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    relation_labels = {x["id"]: x["label"] for x in data["ontology"]["relation_types"]}
    added_i = added_r = 0

    for entry in NEW:
        if entry["id"] in instances:
            continue
        if entry["anchor"] not in instances:
            raise SystemExit(f"missing anchor: {entry['anchor']}")
        if entry["relation"] not in relation_labels:
            raise SystemExit(f"unknown relation: {entry['relation']}")

        inst = {
            "id": entry["id"],
            "class": entry["class"],
            "label": entry["label"],
            "license_status": "official-doc-derived",
            "summary": entry["summary"],
            "sources": entry["sources"],
            "attributes": entry.get("attributes", {}),
        }
        instances[entry["id"]] = inst
        added_i += 1

        type_key = (f"class:{entry['class']}", "instance_of", entry["id"])
        if type_key not in relations:
            data["relations"].append({
                "source_id": f"class:{entry['class']}",
                "source_label": entry["class"],
                "relation": "instance_of",
                "relation_label": "instance of",
                "target_id": entry["id"],
                "target_label": inst["label"],
                "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
            })
            relations.add(type_key)
            added_r += 1

        rel_key = (entry["id"], entry["relation"], entry["anchor"])
        if rel_key not in relations:
            data["relations"].append({
                "source_id": entry["id"],
                "source_label": inst["label"],
                "relation": entry["relation"],
                "relation_label": relation_labels[entry["relation"]],
                "target_id": entry["anchor"],
                "target_label": instances[entry["anchor"]]["label"],
                "channel_or_note": entry["note"],
            })
            relations.add(rel_key)
            added_r += 1

    data["instances"] = list(instances.values())
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={added_i} relations={added_r}")
    print(f"totals instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")


if __name__ == "__main__":
    main()
