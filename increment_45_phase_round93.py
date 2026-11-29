#!/usr/bin/env python3
"""45-phase round 93: add verified official changelog concepts absent from disk.

Only changelog entries not already present (checked by instance id, label and
relation triple) are appended. Every new instance hangs off an existing anchor
through a whitelisted relation. Community sources are not used in this round.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"
CHANGELOG = "https://code.claude.com/docs/en/changelog"

# (id, class, label, anchor, relation, summary, area)
ENTRIES = [
    # ---- 2.1.332 ----
    (
        "entry_2_1_332_tool_calls_declined_counted_done_summary",
        "Capability",
        "Declined-but-not-run tool calls were counted as done in the claude.ai chat summary",
        "ctx_session_transcript",
        "integrates_with",
        "官方 changelog 2.1.332：被拒绝权限提示后未实际运行的工具调用，曾被计入 claude.ai 聊天摘要为已完成；修复后摘要只反映真正执行的调用。条目记录摘要口径边界，不涉及内部消息聚合实现。",
        "tool-call-summary-counting",
    ),
    (
        "entry_2_1_332_remote_control_idle_while_compact_runs",
        "Product",
        "Remote Control session shows idle while /compact runs in Desktop, VS Code or Agent SDK",
        "chan_remote_control",
        "integrates_with",
        "官方 changelog 2.1.332：Desktop、VS Code 与 Agent SDK 中运行 /compact 期间 Remote Control 会话状态显示为 idle；条目记录跨设备会话状态展示边界，不记录内部会话状态机。",
        "remote-control-compact-status",
    ),
    (
        "entry_2_1_332_web_search_allowed_blocked_domains_empty_duplicates",
        "Tool",
        "Web search API errors when allowed or blocked domain lists are empty or contain duplicates",
        "tool_web_search_domain_scope",
        "integrates_with",
        "官方 changelog 2.1.332：Web 搜索 API 在 allowed/blocked 域名清单为空或含重复条目时报错；条目记录域名清单校验边界，不记录搜索引擎内部策略。",
        "web-search-domain-list-validation",
    ),
    (
        "entry_2_1_332_vscode_idle_finished_command_notice_missing",
        "Surface",
        "Background command, agent, workflow or monitor finishing while Claude is idle shows no chat notice",
        "surface_vscode",
        "integrates_with",
        "官方 changelog 2.1.332：后台命令、代理、工作流或 monitor 在 Claude 空闲时完成，聊天缺少完成通知；条目记录 VS Code 会话通知展示边界。",
        "vscode-background-completion-notice",
    ),
    (
        "entry_2_1_332_vscode_chat_move_menu_banners_toolcall_count",
        "Surface",
        "Menu opened above banners shifts the chat; long-session tool-call count collapses to listed count",
        "surface_vscode",
        "integrates_with",
        "官方 changelog 2.1.332：菜单在 banner 上方打开时聊天视图移位；长会话工具调用计数被收缩，应展示已列出数量。条目记录扩展面板布局与计数展示边界。",
        "vscode-menu-banner-toolcall-count",
    ),
    # ---- 2.1.331 ----
    (
        "entry_2_1_331_windows_managed_registry_check_before_upgrade",
        "Product",
        "Windows checks registry managed settings before upgrade; HKLM policy outranks managed-settings.json",
        "doc_deployment_claude_for_enterprise",
        "integrates_with",
        "官方 changelog 2.1.331：Windows 启动时先检查注册表托管设置；HKLM 策略优先级高于 managed-settings.json，损坏值会阻止启动。条目记录托管设置读取顺序边界，不记录注册表内部结构。",
        "windows-managed-settings-registry-order",
    ),
    (
        "entry_2_1_331_vscode_diff_save_right_side_focus_notification",
        "Surface",
        "Proposed diff saves only after click or typed focus on the right side; refused save notifies",
        "surface_vscode",
        "integrates_with",
        "官方 changelog 2.1.331：保存提议 diff 仅在点击或键入右侧（提议）面板后接受；保存被拒绝、或关闭时带 Save 的操作不生效并给出通知。",
        "vscode-diff-save-focus",
    ),
    (
        "entry_2_1_331_vscode_find_box_lost_focus_enter_notice",
        "Surface",
        "Claude tab ignores Enter and shows a notice when its Find box has lost keyboard focus",
        "surface_vscode",
        "integrates_with",
        "官方 changelog 2.1.331：Claude 标签页 Find 框失去键盘焦点时忽略 Enter 并显示提示；条目记录扩展面板焦点行为边界。",
        "vscode-find-box-focus",
    ),
    (
        "entry_2_1_331_screen_reader_typing_speed_long_session",
        "Surface",
        "Screen reader mode typing speed improves, most of all in long sessions",
        "doc_vscode_extension_page",
        "integrates_with",
        "官方 changelog 2.1.331：屏幕阅读器模式下输入速度改善，长会话效果最明显；条目记录无障碍终端体验改善，不覆盖模式启用规则。",
        "screen-reader-typing-speed",
    ),
    (
        "entry_2_1_331_windows_first_bash_speed_no_custom_shell",
        "Tool",
        "First Bash command start-up speed improves on Windows machines with no custom shell start-up files",
        "tool_bash",
        "integrates_with",
        "官方 changelog 2.1.331：无自定义 shell 启动文件的 Windows 机器上首个 Bash 命令启动速度改善；条目记录命令启动性能边界。",
        "windows-first-bash-startup",
    ),
    (
        "entry_2_1_331_plugin_autoupdate_dependency_plugins_named_separately",
        "Plugin",
        "Plugin auto-update notice names newly installed dependency plugins separately from updated plugins",
        "plugin_marketplace",
        "integrates_with",
        "官方 changelog 2.1.331：插件自动更新提示把新安装为依赖的插件与被更新插件分别命名；条目记录市场更新通知展示边界。",
        "plugin-autoupdate-dependency-naming",
    ),
    (
        "entry_2_1_331_login_console_link_shorter",
        "Capability",
        "Console sign-in link shown by /login and claude auth login --console is much shorter",
        "cli_cmd_auth_login",
        "integrates_with",
        "官方 changelog 2.1.331：/login 与 claude auth login --console 显示的 Console 登录链接明显缩短；条目记录登录命令输出链接长度边界，不记录凭证内容。",
        "console-signin-link-length",
    ),
    (
        "entry_2_1_331_artifact_list_web_pages_marked_docs_connector",
        "Tool",
        "Artifact list marks web pages so Claude is less likely to open one with the Claude Docs connector",
        "tool_artifact",
        "integrates_with",
        "官方 changelog 2.1.331：制品列表标记网页类型，降低 Claude 误用 Claude Docs 连接器打开网页的概率；条目记录制品分类展示边界。",
        "artifact-web-page-marker",
    ),
    (
        "entry_2_1_331_install_github_app_repo_step_warning_esc_back",
        "CIIntegration",
        "install-github-app skips the repository step after setup warnings; Esc does not go back from workflow list and sign-in",
        "cmd_install_github_app",
        "integrates_with",
        "官方 changelog 2.1.331：/install-github-app 在未找到仓库时跳过仓库步骤；Esc 不能从工作流列表与登录步骤返回。条目记录 GitHub App 安装向导流程边界。",
        "github-app-install-repo-step-navigation",
    ),
    (
        "entry_2_1_331_tool_result_narrow_window_ellipsis_automode_star_hook_reason_twice",
        "Capability",
        "Narrow-window one-line tool result ellipsis, Auto mode Markdown stars, and forked-skill duplicated hook reason fixed",
        "ctx_session_transcript",
        "integrates_with",
        "官方 changelog 2.1.331：窄窗口单行工具结果无省略号截断、自动模式权限页 Markdown 星号、forked skill 的 hook 原因重复显示三处修复；条目记录会话记录与权限提示展示边界。",
        "tool-result-permission-hook-reason-fixes",
    ),
    (
        "entry_2_1_331_diff_key_hints_24_26_rows_git_add_n_no_commits",
        "Surface",
        "/diff hides key hints and misses git add -N files in 24 to 26-row windows with no commits",
        "surface_vscode",
        "integrates_with",
        "官方 changelog 2.1.331：24–26 行窗口中 /diff 隐藏按键提示且不选择文件；无提交仓库中 git add -N 加入的文件被遗漏。条目记录 diff 视图窗口尺寸边界。",
        "vscode-diff-hints-untracked-files",
    ),
    (
        "entry_2_1_331_firstrun_theme_list_short_window_usage_garbled",
        "Surface",
        "First-run theme list shows too few themes in short windows; tall screens such as /usage garble there",
        "surface_vscode",
        "integrates_with",
        "官方 changelog 2.1.331：短窗口首屏主题列表主题过少；/usage 等高屏幕在窄窗口显示乱码。条目记录扩展面板窄窗口布局边界。",
        "vscode-theme-list-short-window",
    ),
    (
        "entry_2_1_331_compact_summary_xml_tags_lost_part",
        "Session",
        "/compact and auto-compact sometimes lose part of the conversation summary when it quotes certain XML tags",
        "session_resume",
        "integrates_with",
        "官方 changelog 2.1.331：/compact 与自动压缩在摘要引用特定 XML 标签时偶发丢失部分对话摘要；条目记录压缩摘要完整性边界。",
        "compaction-summary-xml-tag-loss",
    ),
    (
        "entry_2_1_331_agent_permission_rule_dropped_queued_message_subagent_ended",
        "Capability",
        "Permission rule on the Agent tool drops its queued message to a subagent that had already ended",
        "sa_agent_definition",
        "integrates_with",
        "官方 changelog 2.1.331：Agent 工具上的权限规则在子代理已结束时丢弃其排队消息，Claude 未收到通知。条目记录子代理消息投递与权限规则交互边界。",
        "subagent-permission-queued-message-drop",
    ),
    (
        "entry_2_1_331_remote_control_message_above_finishing_reply",
        "Product",
        "Remote Control message sometimes shows above the reply that was finishing when it was sent",
        "chan_remote_control",
        "integrates_with",
        "官方 changelog 2.1.331：Remote Control 消息偶发显示在正在收尾的回复上方；条目记录跨设备消息排序展示边界。",
        "remote-control-message-order",
    ),
    (
        "entry_2_1_331_cloud_silent_reply_retry_think_timeout",
        "Session",
        "Cloud sessions retry once when a reply went silent while Claude was still thinking; long-reply timeouts elsewhere",
        "bg_session",
        "integrates_with",
        "官方 changelog 2.1.331：云端会话或其他长回复在 Claude 仍思考时静默失败；Claude Code 现在重试一次。条目记录后台会话请求重试边界，不记录模型超时内部实现。",
        "cloud-silent-reply-retry",
    ),
    (
        "entry_2_1_331_codemode_resume_permission_mode_losing_thinking_prompt_cache",
        "Capability",
        "Code Mode resumed with --resume or --continue in another permission mode loses thinking and prompt cache",
        "cap_code_mode",
        "integrates_with",
        "官方 changelog 2.1.331：Code Mode 会话经 --resume/--continue 在另一权限模式恢复时丢失 thinking 与提示缓存；要求模式保留脚本限制的会话维持该模式边界。",
        "code-mode-resume-permission-cache",
    ),
    (
        "entry_2_1_331_windows_desktop_old_installer_download_update",
        "Surface",
        "Windows /desktop downloads the older Claude Desktop installer; update still asked when an older install folder remains",
        "surface_vscode",
        "integrates_with",
        "官方 changelog 2.1.331：Windows /desktop 下载旧版 Claude Desktop 安装器；旧安装目录残留时仍提示更新。条目记录桌面安装入口版本边界。",
        "windows-desktop-old-installer",
    ),
    (
        "entry_2_1_331_plugin_install_marketplace_hang_managed_approval_unsolicitable",
        "Plugin",
        "plugin install and marketplace add hang with no output when managed settings need an approval that cannot be asked",
        "plugin_marketplace",
        "integrates_with",
        "官方 changelog 2.1.331：claude plugin install、marketplace add 等命令在托管设置需要无法询问的审批时挂起且无输出。条目记录市场命令审批等待边界，不记录内部审批通道。",
        "plugin-install-managed-approval-hang",
    ),
    (
        "entry_2_1_331_codemode_long_script_output_middle_lost_path",
        "Capability",
        "Code Mode loses the middle of a long script output; Claude now gets a path to the uncut text",
        "cap_code_mode",
        "integrates_with",
        "官方 changelog 2.1.331：Code Mode 丢失长脚本输出中段；Claude 现在获得未截断文本的路径。条目记录代码模式脚本输出保留边界。",
        "code-mode-long-script-output-path",
    ),
    (
        "entry_2_1_331_windows_almost_out_of_memory_crash",
        "Session",
        "Possible Windows crash fixed when the machine is almost out of memory",
        "bg_session",
        "integrates_with",
        "官方 changelog 2.1.331：机器内存接近耗尽时可能崩溃的 Windows 场景修复。条目记录会话资源压力稳定性边界，不记录内存管理内部结构。",
        "windows-low-memory-crash",
    ),
    (
        "entry_2_1_331_cli_freeze_reply_quoted_text_missing_duplicate",
        "Session",
        "CLI freezes on some replies; quoted text sometimes goes missing or shows twice",
        "session_resume",
        "integrates_with",
        "官方 changelog 2.1.331：CLI 在部分回复上冻结；引用文本偶发缺失或重复显示。条目记录会话回复渲染稳定性边界。",
        "cli-freeze-quoted-text",
    ),
    (
        "entry_2_1_331_remote_control_subagent_no_steps_windows",
        "Product",
        "Windows Remote Control clients show no steps for a new subagent",
        "chan_remote_control",
        "integrates_with",
        "官方 changelog 2.1.331：Windows 上 Remote Control 客户端对新子代理不显示步骤。条目记录跨设备子代理进度展示边界。",
        "remote-control-windows-subagent-steps",
    ),
    # ---- 2.1.330 ----
    (
        "entry_2_1_330_sleep_two_min_first_prompt_dead_connection_wait_three",
        "Session",
        "First prompt after a two-minute sleep waits three minutes on a dead connection on Linux and WSL",
        "bg_session",
        "integrates_with",
        "官方 changelog 2.1.330：Linux/WSL 上连接已死亡时，休眠两分钟以上后的首个提示曾等待三分钟；修复按失效连接快速处理。条目记录后台会话连接超时边界。",
        "dead-connection-first-prompt-wait",
    ),
    (
        "entry_2_1_330_linux_bash_slow_repo_ignored_folders_no_diff",
        "Tool",
        "Bash waits seconds and shows no file diff for the rest of the session in slow repos with large ignored folders",
        "tool_bash",
        "integrates_with",
        "官方 changelog 2.1.330：慢仓库中大型被忽略文件夹（如 node_modules）导致 Bash 命令等待数秒且会话后续不生成文件 diff。条目记录 Bash 性能与 diff 生成边界。",
        "linux-bash-slow-ignored-folders",
    ),
    (
        "entry_2_1_330_windows_bash_slow_after_gitbash_start_no_custom",
        "Tool",
        "Windows Bash stays slower for the session after Git Bash took 10 to 60 seconds to start with no custom files",
        "tool_bash",
        "integrates_with",
        "官方 changelog 2.1.330：Git Bash 启动耗时 10–60 秒、无自定义启动文件的机器上，后续 Bash 命令变慢。条目记录 Windows 命令外壳启动性能边界。",
        "windows-bash-gitbash-startup",
    ),
    (
        "entry_2_1_330_approve_prompt_text_images_dropped_command_failed",
        "HookEvent",
        "Text and images added when approving a permission prompt are dropped when the approved command or tool then fails",
        "hook_event_permission_denied",
        "integrates_with",
        "官方 changelog 2.1.330：审批权限提示时附加的文本与图片在获批命令或工具随后失败时被丢弃。条目记录权限提示附加输入留存边界。",
        "permission-prompt-attachment-drop-on-failure",
    ),
    (
        "entry_2_1_330_plan_fullscreen_rest_typing_lost",
        "Surface",
        "Rest of typed text is lost when a plan arrives in fullscreen mode",
        "surface_vscode",
        "integrates_with",
        "官方 changelog 2.1.330：全屏模式计划到达时丢失正在输入的剩余文本。条目记录计划审批界面输入留存边界。",
        "fullscreen-plan-typing-loss",
    ),
    (
        "entry_2_1_330_task_dependencies_metadata_lost_concurrent_updates",
        "Capability",
        "Task dependencies and metadata are lost when several task updates run at the same time",
        "tool_schedule_notify",
        "integrates_with",
        "官方 changelog 2.1.330：多个任务更新并发运行时，任务依赖与元数据丢失。条目记录定时任务元数据并发边界，不记录内部调度队列结构。",
        "task-dependency-metadata-concurrent-loss",
    ),
    (
        "entry_2_1_330_incomplete_backup_claude_json_disk_full_good_displaced",
        "Session",
        "Incomplete backups of ~/.claude.json are kept and displace good ones when the disk is full",
        "session_clear",
        "integrates_with",
        "官方 changelog 2.1.330：磁盘满时 ~/.claude.json 备份不完整，且挤占有效备份位置。条目记录配置备份完整性边界，不记录备份文件内部格式。",
        "claude-json-backup-disk-full",
    ),
    (
        "entry_2_1_330_codemode_mcp_tool_end_turn_script_auto_bypass",
        "Capability",
        "Code Mode ignores an MCP tool's request to end the turn from a script in auto and bypass permissions modes",
        "cap_code_mode",
        "integrates_with",
        "官方 changelog 2.1.330：Code Mode 忽略 MCP 工具脚本在自动与绕过权限模式下提出的结束回合请求。条目记录代码模式与 MCP 工具回合控制边界。",
        "code-mode-mcp-end-turn-script",
    ),
    (
        "entry_2_1_330_codemode_auto_thinking_dropped_prompt_cache_mod_note",
        "Capability",
        "Code Mode auto mode drops earlier thinking and rewrites the prompt cache when a mod adds a note after a skill loads",
        "cap_code_mode",
        "integrates_with",
        "官方 changelog 2.1.330：Code Mode 自动模式在 mod 于脚本加载技能后追加备注时丢弃早先 thinking 并重写提示缓存。条目记录代码模式思考与缓存留存边界。",
        "code-mode-thinking-cache-mod-note",
    ),
    (
        "entry_2_1_330_codemode_file_script_read_not_restored_esc_compact",
        "Capability",
        "Code Mode does not restore a file a script had read after Esc and /compact",
        "cap_code_mode",
        "integrates_with",
        "官方 changelog 2.1.330：Code Mode 经 Esc 与 /compact 后未恢复脚本读取过的文件。条目记录代码模式文件读取状态恢复边界。",
        "code-mode-script-read-restore",
    ),
    (
        "entry_2_1_330_context_undercount_system_tools_codemode_first_reply",
        "Capability",
        "/context undercounts system tools in Code Mode before Claude's first reply",
        "cap_code_mode",
        "integrates_with",
        "官方 changelog 2.1.330：Code Mode 首次回复前 /context 少算系统工具。条目记录上下文用量统计口径边界。",
        "code-mode-context-system-tool-count",
    ),
    (
        "entry_2_1_330_waiting_stopped_finished_background_agent_app_sdk",
        "Session",
        "Claude still waits for a background agent that was stopped just as it finished, in app or SDK sessions",
        "bg_session",
        "integrates_with",
        "官方 changelog 2.1.330：App 或 SDK 运行的会话中，Claude 仍等待刚结束即停止的后台代理。条目记录后台代理完成状态投递边界。",
        "background-agent-finished-stop-wait",
    ),
    (
        "entry_2_1_330_background_session_wake_permission_mode_after_plan",
        "Session",
        "Background sessions sometimes wake in their previous permission mode after approving a plan",
        "bg_session",
        "integrates_with",
        "官方 changelog 2.1.330：后台会话批准计划后偶发以先前权限模式唤醒。条目记录后台会话权限模式恢复边界。",
        "background-session-wake-permission-mode",
    ),
    (
        "entry_2_1_330_remote_control_stop_note_terminal_as_typed",
        "Product",
        "Note about background agents ended by a Stop from phone or web shows in the terminal as if typed by you",
        "chan_remote_control",
        "integrates_with",
        "官方 changelog 2.1.330：手机或网页 Stop 结束的后台代理提示，在终端中显示得如同用户手动键入。条目记录跨设备停止通知展示边界。",
        "remote-control-stop-note-terminal",
    ),
    (
        "entry_2_1_330_remote_control_mobile_diff_pr_buttons_hidden_stopped_working",
        "Product",
        "Mobile apps hide Diff and pull request buttons, or show a stopped session as working, after turning Remote Control on mid-conversation",
        "chan_remote_control",
        "integrates_with",
        "官方 changelog 2.1.330：移动端应用在会话中途开启 Remote Control 后隐藏 Diff 与 PR 按钮，或把已停止会话显示为工作中。条目记录移动端远程会话状态展示边界。",
        "remote-control-mobile-diff-pr-state",
    ),
    (
        "entry_2_1_330_sessionstart_env_vars_lost_p_continue",
        "HookEvent",
        "Environment variables written by a SessionStart hook are lost with claude -p --continue",
        "hook_session_start",
        "integrates_with",
        "官方 changelog 2.1.330：SessionStart hook 写入的环境变量在 claude -p --continue 时丢失。条目记录启动钩子环境变量传递边界。",
        "sessionstart-env-vars-continue",
    ),
    (
        "entry_2_1_330_p_full_disk_output_file_exit0_no_message",
        "Capability",
        "claude -p exits 0 with no message when its output goes to a file on a full disk; it now prints an error and exits 1",
        "cli_cmd_doctor",
        "integrates_with",
        "官方 changelog 2.1.330：输出写入文件且磁盘满时 claude -p 以退出码 0 且无消息退出；现在打印错误并退出 1（完整 NFS 导出可能仍未察觉）。条目记录无头命令磁盘错误退出边界。",
        "headless-p-full-disk-exit-code",
    ),
    (
        "entry_2_1_330_system_prompt_earlier_model_instructions_after_switch_context",
        "ModelService",
        "System prompt keeps the earlier model's instructions when the model changes after /context but before the first message",
        "model_service_claude",
        "integrates_with",
        "官方 changelog 2.1.330：模型在 /context 之后、首条消息之前切换时，系统提示保留前一模型指令。条目记录模型切换与系统提示衔接边界，不记录提示词内部内容。",
        "model-switch-system-prompt-instructions",
    ),
    (
        "entry_2_1_330_esc_not_end_lsp_tool_call_slow_language_server",
        "Tool",
        "Esc does not end an LSP tool call that is waiting for a slow or stuck language server",
        "tool_lsp",
        "integrates_with",
        "官方 changelog 2.1.330：Esc 未结束等待缓慢或卡住语言服务器的 LSP 工具调用。条目记录 LSP 工具中断交互边界。",
        "lsp-tool-call-escape-slow-server",
    ),
]


def main() -> None:
    ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    instances = {item["id"]: item for item in ontology["instances"]}
    existing_relations = {
        (r["source_id"], r["relation"], r["target_id"]) for r in ontology["relations"]
    }

    missing_endpoints = [
        (entry[0], entry[3]) for entry in ENTRIES if entry[3] not in instances
    ]
    if missing_endpoints:
        raise SystemExit(f"Missing anchor endpoint: {missing_endpoints[:3]}")

    rel_label_map = {r["relation"]: r["relation_label"] for r in ontology["relations"]}
    added_inst = 0
    added_rel = 0

    for entry_id, cls, label, anchor, relation, summary, area in ENTRIES:
        if entry_id in instances:
            continue
        instances[entry_id] = {
            "id": entry_id,
            "class": cls,
            "label": label,
            "license_status": "changelog-derived",
            "summary": summary,
            "sources": [CHANGELOG],
            "attributes": {
                "origin": "official-changelog",
                "topic": entry_id,
                "area": area,
            },
        }
        added_inst += 1

        key = (entry_id, relation, anchor)
        if key in existing_relations:
            continue
        ontology["relations"].append(
            {
                "source_id": entry_id,
                "source_label": label,
                "relation": relation,
                "relation_label": rel_label_map.get(relation, relation.replace("_", " ")),
                "target_id": anchor,
                "target_label": instances[anchor]["label"],
                "channel_or_note": "",
            }
        )
        existing_relations.add(key)
        added_rel += 1

    ontology["instances"] = list(instances.values())
    ONTOLOGY.write_text(
        json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"added_instances={added_inst} added_relations={added_rel}")
    print(
        f"instances={len(ontology['instances'])} relations={len(ontology['relations'])}"
    )


if __name__ == "__main__":
    main()
