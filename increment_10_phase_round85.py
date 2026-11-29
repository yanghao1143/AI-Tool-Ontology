#!/usr/bin/env python3
"""Round85 (10 phase): add deduplicated older changelog entries with wiring relations."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"
SRC = "https://code.claude.com/docs/en/changelog"

ont = json.loads(ONTO.read_text(encoding="utf-8"))
existing = {i["id"]: i for i in ont["instances"]}
labels = {i["label"] for i in ont["instances"]}

# (id, class, label, summary, anchor, relation, note)
entries = [
    # 2.1.332 — Fixed / Improved, not yet in ABox
    ("entry_2_1_332_dictation_10000_chars_not_lost", "Capability",
     "口述文本超过 10,000 字符不再丢失",
     "修复 tap-mode 语音口述中超过 10,000 字符的文本被丢弃的问题。",
     "cap_voice_dictation", "integrates_with", "dictation 10k character loss fix"),
    ("entry_2_1_332_plugin_cache_temp_folders_cleanup", "Plugin",
     "插件下载失败时 ~/.claude/plugins/cache 临时目录不再堆积",
     "修复下载插件无法复制到位时，temp_* 文件夹在插件缓存目录持续堆积的问题。",
     "tool_plugin_skill", "integrates_with", "plugin cache temp folder cleanup"),
    ("entry_2_1_332_code_mode_background_slow_command_empty_output", "Session",
     "Code Mode 慢命令转后台且脚本空输出、后台命令时限可见性",
     "修复 Code Mode 未告知慢命令已转后台及其脚本空输出；claude -p 与 Agent SDK 后台命令时限也纳入提示。",
     "cap_code_mode", "integrates_with", "Code Mode background slow command empty output"),
    ("entry_2_1_332_code_mode_inline_shell_after_background_output", "Capability",
     "Code Mode 后台脚本输出到达后，斜杠命令内联 Shell 不再跳过",
     "修复 Code Mode 中后台脚本输出到达后，输入的斜杠命令其内联 Shell 不再运行的问题。",
     "cap_code_mode", "integrates_with", "Code Mode inline shell after background output"),
    ("entry_2_1_332_ctrl_c_background_subagent_report_new_turn", "Capability",
     "停止含未读子代理报告的后台代理时 Ctrl+C 不再误开新回合",
     "修复后台代理被停止且存在未读子代理报告时，Ctrl+C 启动新回合、双击 Ctrl+C 无法退出的问题。",
     "tool_subagent_handback", "integrates_with", "Ctrl+C subagent report new turn"),
    ("entry_2_1_332_nonstreaming_retry_broken_response_api_error", "Capability",
     "非流式重试收到破损响应或中断时不再报原始 JSON Parse / aborted 错误",
     "修复非流式重试在响应破损或被中断时，暴露原始 JSON Parse error 与 operation aborted API 错误的问题。",
     "tool_web_fetch", "integrates_with", "non-streaming retry broken response error"),
    ("entry_2_1_332_mcp_transient_refresh_clears_slash_commands_resources", "Capability",
     "MCP 提示词/资源刷新的瞬时错误不再清空服务器斜杠命令与资源",
     "修复 MCP 服务器在提示词或资源刷新期间遇到瞬时错误时，其斜杠命令与资源被清空的问题。",
     "tool_mcp_resources", "integrates_with", "MCP transient refresh clears commands/resources"),
    ("entry_2_1_332_otel_log_events_outside_turn_async_context", "Capability",
     "回合异步上下文外发出的 OTel 日志事件补回交互 span 追踪上下文",
     "修复在回合异步上下文之外发出的 OTel 日志事件缺失交互 span trace 上下文的问题。",
     "feat_otel_assistant_response_event", "integrates_with", "OTel log events outside async context"),
    ("entry_2_1_332_memory_frontmatter_inline_hash_truncation", "MemoryFile",
     "记忆文件 frontmatter 值在内联 # 处不再被静默截断",
     "修复保存记忆文件时，frontmatter 值在内联 # 字符处被静默截断的问题。",
     "mem_auto_memory", "integrates_with", "memory frontmatter inline hash truncation"),
    ("entry_2_1_332_session_cost_token_telemetry_double_count", "Capability",
     "多条累计 message_delta 帧的会话成本与 token 遥测不再重复计数",
     "修复在发出多个累计 message_delta 帧的流上，会话成本与 token 遥测被重复计数的问题。",
     "feat_otel_assistant_response_event", "integrates_with", "telemetry double count message_delta"),
    ("entry_2_1_332_advisor_spurious_network_warning", "Capability",
     "advisor 思考期间不再误报 check your network 网络警告",
     "修复 advisor 处于思考状态时出现虚假 check your network 警告的问题。",
     "cli_advisor", "integrates_with", "advisor spurious network warning"),
    ("entry_2_1_332_hook_exit2_stdout_json_schema_validation", "HookEvent",
     "Hook stdout JSON 未过 schema 校验时 exit code 2 按文档阻塞",
     "修复 Hook 退出码 2 在其 stdout JSON 未通过 schema 校验时未按文档阻塞回合的问题。",
     "hook_lifecycle", "integrates_with", "hook exit 2 stdout JSON schema validation"),
    ("entry_2_1_332_ultrareview_no_merge_base_review_all_tracked", "CIIntegration",
     "无合并基准的仓库 UltraReview 改为评审全部已跟踪文件",
     "修复 /ultrareview 在仓库无 merge base 时拒绝运行；现在提供评审全部已跟踪文件的选项。",
     "cli_cmd_ultrareview", "integrates_with", "UltraReview no merge base fallback"),
    ("entry_2_1_332_doctor_update_hang_shell_config_path_directory", "Capability",
     "shell-config 路径为目录时 claude update / doctor 与 /status 诊断不再静默挂起",
     "修复 shell-config 路径是目录时，claude update、claude doctor 静默挂起且 /status 系统诊断分区空白的问题。",
     "cli_cmd_doctor", "integrates_with", "doctor/update hang on directory shell-config"),
    ("entry_2_1_332_feature_flags_stale_after_oauth_token_rotate", "Capability",
     "长会话 OAuth 令牌轮换后功能标志不再陈旧",
     "修复长运行会话在 OAuth 令牌轮换后功能标志保持陈旧的问题。",
     "session_resume", "integrates_with", "feature flags stale after token rotation"),
    ("entry_2_1_332_plugins_settings_cli_flag_not_loading", "Plugin",
     "--settings CLI 标志启用的插件不再加载失败（v2.1.181 回归）",
     "修复经 --settings CLI 标志启用的插件未加载的回归问题（自 v2.1.181 起）。",
     "tool_plugin_skill", "integrates_with", "plugins enabled via settings CLI flag"),
    ("entry_2_1_332_agent_view_settings_menu_blocked_background", "Surface",
     "agent-view 会话中 /install-github-app 与 /mcp 设置菜单仅在无终端后台会话被拒",
     "修复 /install-github-app 与 /mcp 设置菜单在 agent-view 会话被阻塞；现在仅在无终端附着的后台会话拒绝。",
     "surface_terminal", "integrates_with", "agent-view settings menu background-only refusal"),
    # Older changelog entries (2.1.212 era) still absent
    ("entry_2_1_212_powershell_51_utf16le_file_output", "Tool",
     "Windows PowerShell 5.1 的 > 与 >> 不再写出其他工具无法按 UTF-8 读取的 UTF-16LE 文件",
     "修复 PowerShell 工具在 Windows PowerShell 5.1 下用 >、>> 写出 UTF-16LE 文件、其他工具无法按 UTF-8 读取的问题。",
     "tool_power_shell", "integrates_with", "PowerShell 5.1 UTF-16LE output fix"),
    ("entry_2_1_212_background_daemon_control_socket_successor", "Session",
     "后台守护进程关闭时不再删除继任者的控制套接字",
     "修复被替换的后台守护进程在关闭时删除继任者控制套接字，导致下一个客户端杀掉健康替换进程的问题。",
     "bg_session", "integrates_with", "background daemon control socket successor"),
    ("entry_2_1_212_idle_parked_background_session_keeps_daemon_alive", "Session",
     "← 或 /background 停放且空闲的后台会话不再无限期保留守护进程与工作进程",
     "修复后台会话被停放为空闲后，后台守护进程与 worker 进程无限期存活的问题。",
     "bg_session", "integrates_with", "idle parked background session daemon"),
    ("entry_2_1_212_completed_background_session_remove_via_rm_or_view", "Session",
     "后台服务空闲后已完成后台会话可经 claude rm 或代理视图移除",
     "修复后台服务进入空闲后，已完成后台会话无法通过 claude rm 或代理视图删除的问题。",
     "bg_session", "integrates_with", "completed background session removal"),
    ("entry_2_1_212_non_git_folder_background_session_delete_view", "Session",
     "非 Git 文件夹派发的后台会话可从代理视图删除",
     "修复从非 Git 文件夹派发的后台会话无法在代理视图删除的问题。",
     "bg_session", "integrates_with", "non-git folder background session delete"),
    ("entry_2_1_212_stopped_background_session_unreadable_folder_restore", "Session",
     "会话存储存在不可读文件夹时，重开停止的后台会话不再丢失已保存对话",
     "修复会话存储中存在不可读文件夹时，重开已停止后台会话无法恢复已保存对话的问题。",
     "session_transcript_storage", "integrates_with", "unreadable folder session restore"),
    ("entry_2_1_212_remote_control_ready_push_notification_optin", "Channel",
     "未显式启用 Remote Control 的会话不再触发 session ready 推送通知",
     "修复 Remote Control 的 session ready 推送通知在未显式启用 Remote Control 的会话上触发的问题。",
     "chan_remote_control", "integrates_with", "Remote Control ready push opt-in"),
    ("entry_2_1_212_rc_workspace_trust_home_directory_message", "PermissionBoundary",
     "claude rc 在主目录的工作区信任错误说明信任从不保存并建议项目目录运行",
     "改进 claude rc 在主目录的工作区信任错误提示：说明主目录信任从不保存，并建议从项目目录运行。",
     "tool_shell", "constrained_by", "rc workspace trust home directory"),
    ("entry_2_1_212_hook_dir_double_star_condition_single_segment_match", "HookEvent",
     "单段 dir/** 的 hook if 条件只匹配 <cwd>/dir；任意深度用 **/dir/**",
     "单段 dir/** 的 hook if 条件改为只匹配 <cwd>/dir；需要任意深度匹配应写 **/dir/**。deny/ask 权限规则保持任意深度匹配。",
     "hook_session_start", "integrates_with", "hook dir/** condition segment match"),
    ("entry_2_1_212_file_magic_file_command_permission_required", "PermissionBoundary",
     "使用 -m/--magic-file 或 -f/--files-from 的 file 命令需权限而非自动按只读放行",
     "file 命令使用 -m/--magic-file 或 -f/--files-from 时改为需要权限，不再作为只读自动放行。",
     "tool_shell", "constrained_by", "magic file command permission required"),
    ("entry_2_1_212_keepalive_pool_disabled_after_stale_connection", "Capability",
     "陈旧连接错误后关闭保活连接池，重试打开全新套接字",
     "保活连接池在遇到陈旧连接错误后被禁用，使重试打开全新套接字，而不是复用失效连接。",
     "tool_web_fetch", "integrates_with", "keep-alive pool stale connection disable"),
    ("entry_2_1_212_sessionstart_hook_source_fork_not_resume", "HookEvent",
     "会话作为 fork 启动时 SessionStart hook 报告 source 为 fork 而非 resume",
     "SessionStart hooks 在会话作为 fork 开始时报告来源 \"fork\"，而不是 \"resume\"。",
     "hook_session_start", "integrates_with", "SessionStart hook source fork"),
]

new_entries = [e for e in entries if e[0] not in existing and e[2] not in labels]
missing_anchors = [e[4] for e in new_entries if e[4] not in existing]

instances = ont["instances"]
relations = ont["relations"]
rel_label_map = {r["id"]: r["label"] for r in ont["ontology"]["relation_types"]}

for eid, cls, label, summary, anchor, relation, note in new_entries:
    instances.append({
        "id": eid,
        "class": cls,
        "label": label,
        "license_status": "official-documentation-entry",
        "permissions": "概念与边界以官方公开 changelog 为准；不代表开放源码或服务条款授权。",
        "summary": summary,
        "sources": [SRC],
        "attributes": {"origin": "changelog", "changelog_version": eid.split("_")[2]},
    })
    relations.append({
        "source_id": eid,
        "source_label": label,
        "relation": relation,
        "relation_label": rel_label_map.get(relation, relation),
        "target_id": anchor,
        "target_label": existing[anchor]["label"],
        "channel_or_note": note,
    })

ont["instances"] = instances
ont["relations"] = relations

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added={len(new_entries)} relations={len(relations)} missing_anchors={sorted(set(missing_anchors))}")
