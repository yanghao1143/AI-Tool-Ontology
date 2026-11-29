#!/usr/bin/env python3
"""Phase-30 (half-hour) round 88: add uncovered official changelog 2.1.332/331/330
fixes and feature entries with anchor relations; dedupe by id/label/triple.

Controlled rules: TBox classes/relations only; official changelog source;
no internal source structure, no unreleased codenames; community markers not used.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"
ont = json.loads(ONTO.read_text(encoding="utf-8"))

existing = {i["id"]: i for i in ont["instances"]}
rel_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

SRC = "https://code.claude.com/docs/en/changelog"

# (id, class, label, summary, permissions, anchor_id, relation, note, attributes)
NEW = [
    # ---- 2.1.332 ----
    (
        "entry_2_1_332_compact_repeated_failure_prompt_too_long",
        "Session",
        "Repeated auto-compaction failure no longer ends turn on Prompt-is-too-long (2.1.332)",
        "Fix: turns that repeatedly failed auto-compaction ended with 'Prompt is too long'; now one further compaction at the context limit can keep the session going.",
        "压缩触发与上下文上限以官方会话/压缩文档为准；本条目仅记录 changelog 修复行为。",
        "session_compact", "integrates_with", "changelog 2.1.332",
        {"version": "2.1.332", "channel": "session-compact"},
    ),
    (
        "entry_2_1_332_sse_mcp_event_stream_reconnect_hang",
        "Protocol",
        "SSE MCP servers recover after event stream cut; no manual reconnect hang (2.1.332)",
        "Fix: SSE MCP servers hung or refused every tool call after the event stream was cut and returned on a new endpoint (or not at all); they no longer require a manual reconnect to recover.",
        "MCP 传输与重连边界以官方 MCP 文档为准；本条目记录协议连接修复行为。",
        "mcp_transport_http_sse_ws", "integrates_with", "changelog 2.1.332",
        {"version": "2.1.332", "protocol": "MCP SSE"},
    ),
    (
        "entry_2_1_332_fullscreen_footer_label_wrap_selection",
        "Surface",
        "Fullscreen footer right-hand label no longer wraps and shifts selected text (2.1.332)",
        "Fix: selecting text in fullscreen pushed the footer's right-hand label onto a second row, moving text under the mouse so the wrong line could be copied; layout wrap corrected.",
        "终端/界面布局行为以官方客户端版本为准。",
        "surface_terminal", "integrates_with", "changelog 2.1.332",
        {"version": "2.1.332", "surface": "terminal-fullscreen"},
    ),
    (
        "entry_2_1_332_at_mention_file_over_2000_lines_size_hint",
        "Tool",
        "@-mentioned file over 2,000 lines reports size and read guidance instead of being dropped (2.1.332)",
        "Fix: an @-mentioned text file with an extension was silently dropped when even its first 2,000 lines exceeded the read limit; Claude is now told its size and how to read it.",
        "文件读取受 Read 工具行数与 Trusted Folders 边界约束。",
        "tool_read", "integrates_with", "changelog 2.1.332",
        {"version": "2.1.332", "tool": "Read / @-mention"},
    ),
    (
        "entry_2_1_332_grep_o_empty_match_multiline_non_utf8_fixes",
        "Tool",
        "Grep -o empty-match, multiline empty line and non-UTF-8 line-number fixes (2.1.332)",
        "Fix: Grep -o missed an empty match at the end of a file with no trailing newline; -o with multiline added an empty line or misnumbered lines in non-UTF-8 files; -A context handling corrected alongside.",
        "Grep 搜索范围与忽略规则以官方工具文档为准。",
        "tool_grep", "integrates_with", "changelog 2.1.332",
        {"version": "2.1.332", "tool": "Grep"},
    ),
    (
        "entry_2_1_332_pasted_image_link_enter_swallow_fix",
        "Surface",
        "Pasted image-name links/relative paths no longer appear late and swallow Enter (2.1.332)",
        "Fix: pasted links and relative paths ending in an image file name appeared late and swallowed an Enter pressed right after; prompt submission timing corrected.",
        "链接与附件投递行为以官方客户端版本为准。",
        "surface_terminal", "integrates_with", "changelog 2.1.332",
        {"version": "2.1.332", "surface": "terminal-prompt"},
    ),
    (
        "entry_2_1_332_vscode_rewind_checking_code_changes_hang",
        "Session",
        "VS Code /rewind no longer stuck on Checking code changes when process hung at start (2.1.332)",
        "Fix: in VS Code, Rewind stayed on 'Checking code changes…' while Claude's process hung at its start; checkpoint/rewind startup path corrected.",
        "Checkpointing 与 /rewind 可回溯范围以官方会话文档为准。",
        "session_checkpoint", "integrates_with", "changelog 2.1.332",
        {"version": "2.1.332", "surface": "VS Code"},
    ),
    (
        "entry_2_1_332_vscode_web_fetch_error_redirect_success_dot",
        "Tool",
        "VS Code Web Fetch no longer shows success dot on error or unfollowed redirect (2.1.332)",
        "Fix: Web Fetch showed 'Fetched from' with a success dot when the site returned an error or a redirect that was not followed; status indicator now matches the real result.",
        "WebFetch 网络访问受权限模式与网络边界约束。",
        "tool_web_fetch", "integrates_with", "changelog 2.1.332",
        {"version": "2.1.332", "surface": "VS Code"},
    ),
    # ---- 2.1.331 ----
    (
        "entry_2_1_331_vscode_large_selection_prompt_too_long_notice",
        "Surface",
        "VS Code warns before sending very large selection/attachment; names oversized part (2.1.331)",
        "Added: a notice before sending a very large selection or attached text file; under 'Prompt is too long' it names the large part and the next step to take.",
        "上下文与附件大小限制以官方会话文档为准。",
        "surface_vscode", "integrates_with", "changelog 2.1.331",
        {"version": "2.1.331", "surface": "VS Code"},
    ),
    (
        "entry_2_1_331_vscode_notebook_add_cell_to_chat",
        "Tool",
        "VS Code 'Add Cell to Chat' attaches notebook cell with outputs or error (2.1.331)",
        "Added: 'Add Cell to Chat' on the notebook cell menu, which attaches a cell together with its outputs or error to the chat prompt.",
        "Notebook 单元格读取与编辑受 NotebookEdit 工具边界约束。",
        "tool_notebook_edit", "integrates_with", "changelog 2.1.331",
        {"version": "2.1.331", "surface": "VS Code", "tool": "NotebookEdit"},
    ),
    (
        "entry_2_1_331_vscode_fix_with_claude_code_quick_fix",
        "Skill",
        "VS Code 'Fix with Claude Code' quick fix for errors, warnings and failed tests (2.1.331)",
        "Added: 'Fix with Claude Code' as a quick fix for errors and warnings and for failed tests in the test peek and Test Results view; it puts the problem into the chat.",
        "Quick-fix 提交内容与审批仍受权限模式约束；技能触发范围以官方 IDE 扩展文档为准。",
        "tool_plugin_skill", "integrates_with", "changelog 2.1.331",
        {"version": "2.1.331", "surface": "VS Code"},
    ),
    (
        "entry_2_1_331_vscode_source_control_add_to_chat",
        "Surface",
        "VS Code 'Add to Chat' on Source Control changed-files right-click menu (2.1.331)",
        "Added: 'Add to Chat' on the right-click menu of changed files in the Source Control view, attaching the changed file context to the prompt.",
        "Git 变更文件读取受仓库信任与权限边界约束。",
        "surface_vscode", "integrates_with", "changelog 2.1.331",
        {"version": "2.1.331", "surface": "VS Code", "area": "Source Control"},
    ),
    (
        "entry_2_1_331_vscode_permission_card_managed_rules_only_yes_no",
        "PermissionBoundary",
        "Permission cards show only Yes/No under allowManagedPermissionRulesOnly (2.1.331)",
        "Changed: permission cards show only Yes and No when allowManagedPermissionRulesOnly is set and the card would otherwise offer an allow rule; key 2 behavior on those cards adjusted.",
        "受管权限规则优先于用户自建允许规则；边界以官方权限文档为准。",
        "hook_event_permission_denied", "constrained_by", "changelog 2.1.331",
        {"version": "2.1.331", "setting": "allowManagedPermissionRulesOnly"},
    ),
    (
        "entry_2_1_331_vscode_at_file_menu_open_tabs_mru_first",
        "Surface",
        "@ file menu lists open editor-tab files first, most recently used on top (2.1.331)",
        "Improved: the @ file menu lists the files of open editor tabs first, with the most recently used on top, before other workspace files.",
        "文件候选范围仍受打开编辑器与工作区信任边界约束。",
        "surface_vscode", "integrates_with", "changelog 2.1.331",
        {"version": "2.1.331", "surface": "VS Code"},
    ),
    (
        "entry_2_1_331_mcp_malformed_reply_tool_call_30min_hang",
        "Protocol",
        "MCP tool calls no longer hang up to 30 minutes on malformed local/WebSocket replies (2.1.331)",
        "Fix: MCP tool calls hung for up to 30 minutes on some malformed replies from a local or WebSocket server; malformed-response handling now fails promptly.",
        "MCP 服务器响应格式与超时以官方 MCP 协议文档为准。",
        "mcp_transport_http_sse_ws", "integrates_with", "changelog 2.1.331",
        {"version": "2.1.331", "protocol": "MCP"},
    ),
    (
        "entry_2_1_331_hold_to_talk_dictation_busy_loses_words",
        "Surface",
        "Hold-to-talk dictation no longer stops early or loses words while Code is busy (2.1.331)",
        "Fix: hold-to-talk dictation stopped early and lost words when Claude Code was busy; voice input capture timing corrected.",
        "语音听写为客户端输入能力；不涉及模型语音服务条款。",
        "surface_terminal", "integrates_with", "changelog 2.1.331",
        {"version": "2.1.331", "input": "voice-dictation"},
    ),
    (
        "entry_2_1_331_custom_endpoint_tool_call_missing_name_crash",
        "Protocol",
        "Custom API endpoint tool call without name fails cleanly; session continues (2.1.331)",
        "Fix: a crash occurred when a custom API endpoint returned a tool call with no tool name; the call now fails with an error and the session continues.",
        "自定义端点兼容边界以官方 SDK/接入文档为准；不记录内部错误码。",
        "feat_third_party_provider", "integrates_with", "changelog 2.1.331",
        {"version": "2.1.331", "area": "custom-api-endpoint"},
    ),
    (
        "entry_2_1_331_at_mention_line_range_attaches_whole_file",
        "Tool",
        "@file#10-12 line-range mention attaches selected lines, not the whole file (2.1.331)",
        "Fix: @-mentions written as @file#10-12 attached the whole file instead of those lines; line-range attachment now respects the requested range.",
        "行范围读取受 Read 工具文件边界约束。",
        "tool_read", "integrates_with", "changelog 2.1.331",
        {"version": "2.1.331", "tool": "Read / @-mention"},
    ),
    (
        "entry_2_1_331_sandbox_bash_full_temp_disk_start_failure",
        "SecurityBoundary",
        "Sandboxed Bash commands start correctly on a full temp disk (2.1.331)",
        "Fix: sandboxed Bash commands sometimes failed to start on a full temp disk for sandboxes whose file rules keep commands out of the temp directory; startup path corrected.",
        "沙箱文件规则与临时目录隔离以官方权限/沙箱文档为准。",
        "boundary_permission_sandbox", "constrained_by", "changelog 2.1.331",
        {"version": "2.1.331", "area": "sandbox-bash"},
    ),
    (
        "entry_2_1_331_vscode_fork_overwrites_original_plan_file",
        "Session",
        "Forked conversation no longer overwrites original plan file; uncopyable plan warns (2.1.331)",
        "Fix: a forked conversation overwrote the original conversation's plan file; a fork or rewind that cannot copy the plan now shows a warning instead.",
        "会话分支/回溯与计划文件归属以官方会话与计划模式文档为准。",
        "session_branch", "integrates_with", "changelog 2.1.331",
        {"version": "2.1.331", "surface": "VS Code"},
    ),
    # ---- 2.1.330 ----
    (
        "entry_2_1_330_vscode_workflows_agent_map_view",
        "Tool",
        "VS Code /workflows opens the agent map of running workflows (2.1.330)",
        "Added: /workflows opens the agent map showing currently running workflows in the VS Code surface.",
        "Workflow 执行与后台任务跟踪以官方工作流工具文档为准。",
        "tool_workflow", "integrates_with", "changelog 2.1.330",
        {"version": "2.1.330", "surface": "VS Code"},
    ),
    (
        "entry_2_1_330_vscode_escape_stops_claude_setting",
        "PermissionBoundary",
        "claudeCode.escapeStopsClaude setting disables Escape stopping Claude (2.1.330)",
        "Added: the claudeCode.escapeStopsClaude setting; turn it off so Escape does not stop Claude.",
        "快捷键中断行为为客户端设置；审批与停止语义以官方权限文档为准。",
        "surface_vscode", "constrained_by", "changelog 2.1.330",
        {"version": "2.1.330", "setting": "claudeCode.escapeStopsClaude"},
    ),
    (
        "entry_2_1_330_vscode_pin_prompt_setting",
        "Surface",
        "claudeCode.pinPrompt setting lets message scroll away instead of staying pinned (2.1.330)",
        "Added: the claudeCode.pinPrompt setting to let your message scroll away instead of staying pinned in the VS Code prompt area.",
        "提示框布局为客户端展示设置，不改变会话上下文规则。",
        "surface_vscode", "integrates_with", "changelog 2.1.330",
        {"version": "2.1.330", "setting": "claudeCode.pinPrompt"},
    ),
    (
        "entry_2_1_330_vscode_context_usage_threshold_setting",
        "Surface",
        "claudeCode.contextUsageThreshold sets when context indicator shows (2.1.330)",
        "Added: the claudeCode.contextUsageThreshold setting controlling when the context usage indicator appears.",
        "上下文用量阈值为展示设置；压缩触发规则以官方会话文档为准。",
        "surface_vscode", "integrates_with", "changelog 2.1.330",
        {"version": "2.1.330", "setting": "claudeCode.contextUsageThreshold"},
    ),
    (
        "entry_2_1_330_denied_mcp_servers_name_url_scope",
        "PermissionBoundary",
        "deniedMcpServers name entry hides only the named connector; URL denies all at URL (2.1.330)",
        "Changed: deniedMcpServers name entries hide only the named claude.ai connector, not others at its URL; to block them all, deny its exact URL.",
        "MCP 允许/拒绝范围以官方权限与 MCP 配置文档为准。",
        "mcp_plugin_naming", "constrained_by", "changelog 2.1.330",
        {"version": "2.1.330", "setting": "deniedMcpServers"},
    ),
    (
        "entry_2_1_330_design_sync_storybook_project_only_fallback",
        "IntegrationArtifact",
        "/design-sync fallback reference Storybook build uses only project-installed Storybook (2.1.330)",
        "Changed: /design-sync's fallback build of the reference Storybook uses only a Storybook installed in the project, not a shared/global one.",
        "设计同步依赖以项目本地安装组件为准；不记录内部构建路径。",
        "fix_design_sync_renamed_uploaded_file_deletion", "integrates_with", "changelog 2.1.330",
        {"version": "2.1.330", "command": "/design-sync"},
    ),
    (
        "entry_2_1_330_ultrareview_cost_confirmation_monthly_spend_left",
        "Product",
        "UltraReview Team/Enterprise cost confirmation shows remaining monthly spend limit (2.1.330)",
        "Improved: /ultrareview cost confirmation on Team and Enterprise plans says how much of the monthly spend limit is left when that is less than a review usually costs.",
        "用量额度与计费口径以官方套餐与账单文档为准；本条目仅记录提示行为。",
        "doc_ultrareview_pricing_free_run_allocation", "integrates_with", "changelog 2.1.330",
        {"version": "2.1.330", "command": "/ultrareview"},
    ),
    (
        "entry_2_1_330_grep_line_break_no_multiline_rejected_pattern",
        "Tool",
        "Grep reports rejected pattern when line break used without multiline mode (2.1.330)",
        "Fix: Grep reported no matches when the pattern held a line break without multiline mode; it now reports the rejected pattern instead.",
        "Grep 正则模式与 multiline 开关以官方工具文档为准。",
        "tool_grep", "integrates_with", "changelog 2.1.330",
        {"version": "2.1.330", "tool": "Grep"},
    ),
    (
        "entry_2_1_330_notebook_bom_invalid_json_read_notebookedit",
        "Tool",
        "BOM-saved Jupyter notebooks no longer flagged invalid JSON by Read and NotebookEdit (2.1.330)",
        "Fix: Jupyter notebooks saved with a byte order mark were reported as invalid JSON by the Read and NotebookEdit tools; BOM handling corrected.",
        "Notebook 读取与编辑格式边界以官方工具文档为准。",
        "tool_notebook_edit", "integrates_with", "changelog 2.1.330",
        {"version": "2.1.330", "tool": "NotebookEdit/Read"},
    ),
    (
        "entry_2_1_330_monitor_keeps_earlier_conversation_in_memory",
        "Tool",
        "Running Monitors no longer retain the earlier conversation in memory until they end (2.1.330)",
        "Fix: running Monitors kept the earlier conversation in memory until they end; retained-context scope corrected for background monitor tasks.",
        "后台监控任务上下文与内存边界以官方 Monitor 工具文档为准。",
        "tool_monitor", "integrates_with", "changelog 2.1.330",
        {"version": "2.1.330", "tool": "Monitor"},
    ),
    (
        "entry_2_1_330_read_page_range_two_page_spread_split",
        "Tool",
        "Read page range no longer shows both halves of a scanned two-page spread on each page (2.1.330)",
        "Fix: Read with a page range showed both halves of a scanned two-page spread on each of its pages; scanned-page splitting corrected.",
        "文档/PDF 页面读取范围以 Read 工具官方文档为准。",
        "tool_read", "integrates_with", "changelog 2.1.330",
        {"version": "2.1.330", "tool": "Read"},
    ),
    (
        "entry_2_1_330_mermaid_line_break_stereotype_missing_html_artifact",
        "Tool",
        "Mermaid diagrams in HTML artifacts keep line breaks and class stereotypes (2.1.330)",
        "Fix: line breaks and class stereotypes were missing from Mermaid diagrams in HTML artifacts; artifact diagram rendering corrected.",
        "Artifact 发布与制品格式以官方 Artifact 工具文档为准。",
        "tool_artifact", "integrates_with", "changelog 2.1.330",
        {"version": "2.1.330", "artifact": "HTML"},
    ),
]

added_inst = 0
added_rel = 0
skipped = 0

for (iid, cls, label, summary, permissions, anchor, rel, note, attrs) in NEW:
    if iid in existing:
        skipped += 1
        continue
    label_norm = label.strip().lower()
    if any(i["label"].strip().lower() == label_norm for i in ont["instances"]):
        skipped += 1
        continue
    inst = {
        "id": iid,
        "class": cls,
        "label": label,
        "license_status": "official-documentation-changelog-entry",
        "permissions": permissions,
        "summary": summary,
        "sources": [SRC],
        "attributes": attrs,
    }
    ont["instances"].append(inst)
    existing[iid] = inst
    added_inst += 1

    rel_key = (iid, rel, anchor)
    if rel_key not in rel_keys:
        anchor_inst = existing.get(anchor)
        ont["relations"].append({
            "source_id": iid,
            "source_label": label,
            "relation": rel,
            "relation_label": rel,
            "target_id": anchor,
            "target_label": anchor_inst["label"] if anchor_inst else anchor,
            "channel_or_note": note,
        })
        rel_keys.add(rel_key)
        added_rel += 1

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_inst} added relations={added_rel} skipped={skipped}")
print(f"totals: instances={len(ont['instances'])} relations={len(ont['relations'])}")
