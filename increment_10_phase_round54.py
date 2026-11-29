#!/usr/bin/env python3
"""10-minute phase round 54: merge verified official changelog 2.1.332 entries."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"
CHANGELOG = "https://code.claude.com/docs/en/changelog"

instances = [
    {
        "id": "entry_2_1_332_auth_login_unsaved_credentials_exit_1",
        "class": "SecurityBoundary",
        "label": "`claude auth login` exits 1 when a claude.ai login cannot be saved",
        "license_status": "configuration-documentation",
        "permissions": "公开认证命令退出状态边界；不得收录凭证内容、令牌格式或内部认证流程。",
        "summary": "登录命令曾在 claude.ai 凭据无法保存时误报 Login successful；修复后退出码为 1，并提示检查残留锁文件或磁盘已满。条目只记录公开认证命令退出状态与检查线索，不收录凭证内容或内部令牌格式。",
        "sources": [CHANGELOG],
        "attributes": {"concept": "auth login unsaved credential failure exit status", "boundary": "公开命令退出码与排查线索；不记录私有凭据、内部认证状态机或未公开错误码。"},
    },
    {
        "id": "entry_2_1_332_prompt_too_long_extra_compaction_retry",
        "class": "MemoryContext",
        "label": "One additional compaction attempt continues a turn after repeated auto-compaction failures",
        "license_status": "configuration-documentation",
        "permissions": "公开会话压缩重试边界；不推断私有摘要策略或上下文压缩算法。",
        "summary": "重复自动压缩失败后，上下文限制处再尝试一次压缩即可继续回合，不再直接以 Prompt is too long 结束。记录公开压缩重试行为边界，不推断模型摘要内部策略或上下文压缩算法。",
        "sources": [CHANGELOG],
        "attributes": {"concept": "auto compaction extra retry after repeated failures", "boundary": "记录重试行为与停止条件；不收录模型摘要提示词、私有缓存或压缩实现。"},
    },
    {
        "id": "entry_2_1_332_opus_gateway_refused_model_step_down",
        "class": "ModelService",
        "label": "`opus` steps down to an answering older model behind a gateway that refuses a model in its own words",
        "license_status": "configuration-documentation",
        "permissions": "公开模型回退边界；不建模网关私有错误策略、未发布模型代号或服务端路由。",
        "summary": "网关以自有措辞拒绝某模型时，`opus` 会回退到可应答的旧模型；条目记录模型家族回退边界，不建模网关私有错误策略、未发布模型或服务端路由实现。",
        "sources": [CHANGELOG],
        "attributes": {"concept": "opus gateway-refused model step-down", "boundary": "仅记录公开模型选择回退；不推断私有错误分类、模型别名内部映射或网关策略。"},
    },
    {
        "id": "entry_2_1_332_headless_cloud_foreground_fork_agent_status",
        "class": "AgentSDK",
        "label": "Headless and cloud sessions no longer report a foreground fork Agent call as finished when the fork starts",
        "license_status": "configuration-documentation",
        "permissions": "公开 SDK/会话状态时序边界；不收录进程调度内部结构。",
        "summary": "无头会话与云会话曾在前台 fork 的 Agent 调用刚启动时即报告完成；修复后状态延迟到调用真正结束。边界只记录 SDK/会话可见状态时序，不收录进程调度内部结构。",
        "sources": [CHANGELOG],
        "attributes": {"concept": "foreground fork Agent call finish status timing", "boundary": "记录可见状态转换；不建模子进程句柄、线程私有队列或 SDK 内部调度。"},
    },
    {
        "id": "entry_2_1_332_code_mode_unanswered_typed_message_esc_turn",
        "class": "Capability",
        "label": "Code Mode message typed during a command and left unanswered by Esc starts a new turn",
        "license_status": "configuration-documentation",
        "permissions": "公开 Code Mode 交互状态转换边界；不建模内部消息队列或任务调度源码。",
        "summary": "命令运行期间输入、随后按 Esc 未获答复的 Code Mode 消息会开启新回合；第二次 Esc 停止该回合。记录公开交互状态转换，不建模内部消息队列或任务调度源码。",
        "sources": [CHANGELOG],
        "attributes": {"concept": "Code Mode unanswered typed message Esc turn boundary", "boundary": "记录交互回合顺序；不收录消息队列、后台任务状态机或命令执行内部实现。"},
    },
    {
        "id": "entry_2_1_332_code_mode_resume_last_reply_script_stopped",
        "class": "AgentSDK",
        "label": "Code Mode Agent SDK and `claude -p` sessions keep Claude's last reply on resume after stopping while a script ran",
        "license_status": "configuration-documentation",
        "permissions": "公开会话恢复结果边界；不推断私有 transcript 字段或任务状态机。",
        "summary": "脚本运行期间停止后恢复时，Code Mode 的 Agent SDK 与 `claude -p` 会话曾丢失 Claude 最后回复；修复后保留该回复。条目只记录会话恢复结果边界。",
        "sources": [CHANGELOG],
        "attributes": {"concept": "Code Mode resume preserves last reply after script stop", "boundary": "记录恢复结果；不收录 transcript 私有字段、脚本子进程状态或 SDK 内部缓存。"},
    },
    {
        "id": "entry_2_1_332_vscode_web_fetch_error_redirect_success_dot",
        "class": "Surface",
        "label": "VS Code Web Fetch no longer shows a success dot and Fetched from for an error or an unfollowed redirect",
        "license_status": "configuration-documentation",
        "permissions": "公开网页抓取结果展示边界；不推断 HTTP 客户端内部缓存或错误分类实现。",
        "summary": "站点返回错误或未跟随的重定向时，VS Code Web Fetch 不再显示成功圆点与 Fetched from。记录公开网页抓取结果展示边界，不推断 HTTP 客户端内部缓存或错误分类实现。",
        "sources": [CHANGELOG],
        "attributes": {"concept": "VS Code Web Fetch error and redirect success indicator", "boundary": "记录 UI 状态与抓取结果关系；不收录网络栈内部缓存、重定向处理源码或私有错误映射。"},
    },
    {
        "id": "entry_2_1_332_code_mode_slow_background_command_notice",
        "class": "Capability",
        "label": "Code Mode tells Claude when a slow command moves to the background, its script output is empty, or a background time limit applies",
        "license_status": "configuration-documentation",
        "permissions": "公开命令状态通知边界；不收录后台进程私有排队或 shell 内部实现。",
        "summary": "Code Mode 会告知 Claude 慢速命令转入后台、脚本输出为空，以及后台命令时限；记录公开命令状态通知边界，不收录后台进程私有排队或 shell 内部实现。",
        "sources": [CHANGELOG],
        "attributes": {"concept": "Code Mode slow background command notice", "boundary": "记录命令状态提示与时限可见边界；不建模后台进程队列、shell 子进程私有字段或命令调度源码。"},
    },
    {
        "id": "entry_2_1_332_code_mode_inline_shell_after_background_output",
        "class": "Capability",
        "label": "Typed slash-command inline shell commands run in Code Mode after background script output arrives",
        "license_status": "configuration-documentation",
        "permissions": "公开命令执行顺序边界；不建模 shell 子进程、私有环境变量或未公开命令注册。",
        "summary": "后台脚本输出到达后，输入斜杠命令的内联 shell 命令在 Code Mode 中继续执行。该条目记录公开命令执行顺序边界；不建模 shell 子进程、私有环境变量或未公开命令注册。",
        "sources": [CHANGELOG],
        "attributes": {"concept": "Code Mode inline shell command after background output", "boundary": "记录输出到达与命令执行顺序；不收录 shell 进程句柄、私有环境或命令注册表内部结构。"},
    },
    {
        "id": "entry_2_1_332_remote_control_compaction_idle_status",
        "class": "Session",
        "label": "Remote Control sessions hosted by desktop app or VS Code no longer show idle while `/compact` runs",
        "license_status": "configuration-documentation",
        "permissions": "公开跨设备会话状态展示边界；不收录会话内部线程或事件队列结构。",
        "summary": "由桌面应用或 VS Code 托管的 Remote Control 会话在 `/compact` 运行期间不再显示为空闲。记录跨设备会话状态展示边界，不收录会话内部线程或事件队列结构。",
        "sources": [CHANGELOG],
        "attributes": {"concept": "Remote Control compaction idle session status", "boundary": "记录状态展示关系；不建模会话私有线程、事件队列或远端连接内部状态。"},
    },
    {
        "id": "entry_2_1_332_desktop_needs_input_background_report_status",
        "class": "Session",
        "label": "Claude Desktop session keeps its needs-input status after a background task report",
        "license_status": "configuration-documentation",
        "permissions": "公开桌面会话状态转换边界；不推断后台任务私有状态机。",
        "summary": "后台任务报告到达后，Claude Desktop 会话不再丢失 needs-input 状态。记录公开桌面会话状态转换边界，不推断后台任务私有状态机。",
        "sources": [CHANGELOG],
        "attributes": {"concept": "Desktop needs-input status after background task report", "boundary": "记录会话可见状态；不收录后台任务内部状态字段、报告队列或桌面客户端私有线程。"},
    },
    {
        "id": "entry_2_1_332_keybinding_unbind_meta_alt_remainder",
        "class": "Surface",
        "label": "Unbinding a chord in `keybindings.json` no longer leaves its first key waiting for a second when meta and alt are swapped",
        "license_status": "configuration-documentation",
        "permissions": "公开键位配置解析边界；不收录快捷键内部匹配算法。",
        "summary": "在 `keybindings.json` 解绑组合键时，若 `meta` 与 `alt` 写法互换，不再遗留第一个键等待第二个按键。记录公开键位配置解析边界，不收录快捷键内部匹配算法。",
        "sources": [CHANGELOG],
        "attributes": {"concept": "keybinding chord unbind meta alt parser boundary", "boundary": "记录配置项解析结果；不建模按键事件匹配算法、私有键位状态或快捷键注册表内部结构。"},
    },
    {
        "id": "entry_2_1_332_empty_session_background_transcript_load",
        "class": "Session",
        "label": "Moving an empty session to the background no longer fails with transcript load error",
        "license_status": "configuration-documentation",
        "permissions": "公开会话落盘与后台恢复边界；不建模 transcript 私有格式字段或磁盘缓存实现。",
        "summary": "空会话转入后台时不再出现 transcript 文件加载错误。条目记录会话落盘与后台恢复的公开边界，不建模 transcript 私有格式字段或磁盘缓存实现。",
        "sources": [CHANGELOG],
        "attributes": {"concept": "empty session background transcript load recovery", "boundary": "记录后台恢复错误修复；不收录 transcript 私有字段、磁盘缓存布局或文件锁定内部机制。"},
    },
    {
        "id": "entry_2_1_332_bash_esc_file_diff_large_slow_repo",
        "class": "Tool",
        "label": "Esc stops a Bash command waiting on its file diff in large or slow Git repositories",
        "license_status": "configuration-documentation",
        "permissions": "公开工具中断边界；不收录 Git 内部索引或 diff 计算源码。",
        "summary": "在大型或慢速 Git 仓库中，等待文件 diff 的 Bash 命令可由 Esc 停止，不再阻塞下一条消息。记录公开工具中断边界，不收录 Git 内部索引或 diff 计算源码。",
        "sources": [CHANGELOG],
        "attributes": {"concept": "Bash Esc interrupt pending file diff in slow repository", "boundary": "记录工具可中断行为；不建模 Git 对象数据库、diff 算法或 Bash 子进程内部句柄。"},
    },
    {
        "id": "entry_2_1_332_pasted_image_link_relative_path_enter",
        "class": "Tool",
        "label": "Pasted links and relative paths ending in an image filename appear promptly and do not swallow the following Enter",
        "license_status": "configuration-documentation",
        "permissions": "公开输入解析边界；不推断剪贴板内部格式或图片私有元数据。",
        "summary": "粘贴的链接与以图片文件名结尾的相对路径及时显示，且不会吞掉紧随其后的 Enter。记录公开输入解析边界；不推断剪贴板内部格式或图片私有元数据。",
        "sources": [CHANGELOG],
        "attributes": {"concept": "pasted image link relative path Enter parsing boundary", "boundary": "记录路径/链接解析与按键保留关系；不收录剪贴板格式、图片 EXIF 或输入框内部缓冲实现。"},
    },
    {
        "id": "entry_2_1_332_mcp_reconnect_disable_all_builtin_count",
        "class": "Protocol",
        "label": "`/mcp reconnect all` and `/mcp disable all` do not count an account-disabled built-in server",
        "license_status": "configuration-documentation",
        "permissions": "公开 MCP 命令计数边界；不收录服务器内部认证状态或私有配置。",
        "summary": "账号未启用的内置 MCP 服务器不计入 `/mcp reconnect all` 与 `/mcp disable all` 的批量操作。记录公开 MCP 命令计数边界，不收录服务器内部认证状态或私有配置。",
        "sources": [CHANGELOG],
        "attributes": {"concept": "MCP bulk reconnect disable excludes disabled built-in server", "boundary": "记录批量命令纳入范围；不建模 MCP 服务器私有启动状态、认证握手或内置配置内部结构。"},
    },
    {
        "id": "entry_2_1_332_web_search_empty_duplicate_domain_list",
        "class": "Tool",
        "label": "Web search succeeds when the allowed or blocked domain list is empty or has duplicates",
        "license_status": "configuration-documentation",
        "permissions": "公开域名范围配置边界；不推断搜索后端索引、过滤算法或服务器策略。",
        "summary": "允许或拦截域名列表为空或存在重复项时，网页搜索仍可成功执行。记录公开域名范围配置边界；不推断搜索后端索引、过滤算法或服务器策略。",
        "sources": [CHANGELOG],
        "attributes": {"concept": "Web Search domain allow block list empty duplicate tolerant", "boundary": "记录域名配置容错行为；不收录搜索索引、后端排名、私有过滤规则或远端服务器实现。"},
    },
    {
        "id": "entry_2_1_332_computer_use_reduced_context_until_needed",
        "class": "Capability",
        "label": "Computer use takes less context until Claude uses it",
        "license_status": "configuration-documentation",
        "permissions": "公开上下文预算边界；不收录屏幕图像内部编码、视觉模型参数或未公开采集策略。",
        "summary": "computer use 在 Claude 使用前尽量减少上下文占用。记录公开上下文预算边界，不收录屏幕图像内部编码、视觉模型参数或未公开采集策略。",
        "sources": [CHANGELOG],
        "attributes": {"concept": "computer use reduced context before use", "boundary": "记录上下文占用改善；不建模屏幕截图编码、视觉模型权重、隐私采集细节或内部提示词。"},
    },
    {
        "id": "entry_2_1_332_code_mode_tool_search_long_mcp_description",
        "class": "Tool",
        "label": "Code Mode tool search shows long MCP tool descriptions whole where they fit",
        "license_status": "configuration-documentation",
        "permissions": "公开工具检索展示边界；不收录描述缓存或相关性排序内部算法。",
        "summary": "Code Mode 工具检索在界面可容纳时完整展示较长 MCP 工具描述，避免截断描述导致错误调用。记录公开工具检索展示边界，不收录描述缓存或相关性排序内部算法。",
        "sources": [CHANGELOG],
        "attributes": {"concept": "Code Mode tool search long MCP description display", "boundary": "记录工具描述展示完整性；不建模描述缓存、检索排序算法、MCP schema 私有字段或客户端内部渲染状态。"},
    },
]

relations = [
    {"source_id": "cli_cmd_auth_login", "source_label": "claude auth login 登录命令（--email/--sso/--console）", "relation": "integrates_with", "relation_label": "集成", "target_id": "entry_2_1_332_auth_login_unsaved_credentials_exit_1", "target_label": "`claude auth login` exits 1 when a claude.ai login cannot be saved", "channel_or_note": "既有认证命令挂载同命令失败退出码修复条目；关系只连接公开命令与其可见退出状态边界。"},
    {"source_id": "entry_2_1_332_idle_compaction_skipped_weekly_subscriber", "source_label": "2.1.332 idle compaction no longer skipped for subscribers still under the weekly limit", "relation": "integrates_with", "relation_label": "集成", "target_id": "entry_2_1_332_prompt_too_long_extra_compaction_retry", "target_label": "One additional compaction attempt continues a turn after repeated auto-compaction failures", "channel_or_note": "既有压缩条目挂载压缩重试修复；二者同属会话上下文压缩边界，不表示内部摘要策略公开。"},
    {"source_id": "entry_2_1_332_cloud_default_model_refused_non_enforced_list", "source_label": "Cloud session failing when gateway refused default model and non-enforced availableModels named neither it nor an older model", "relation": "integrates_with", "relation_label": "集成", "target_id": "entry_2_1_332_opus_gateway_refused_model_step_down", "target_label": "`opus` steps down to an answering older model behind a gateway that refuses a model in its own words", "channel_or_note": "既有云模型拒绝/列表边界挂载 opus 家族回退修复；关系限定公开模型选择行为。"},
    {"source_id": "agent_sdk_typescript", "source_label": "Claude Agent SDK (TypeScript)", "relation": "exposes", "relation_label": "提供能力", "target_id": "entry_2_1_332_headless_cloud_foreground_fork_agent_status", "target_label": "Headless and cloud sessions no longer report a foreground fork Agent call as finished when the fork starts", "channel_or_note": "TypeScript SDK 宿主挂载 fork Agent 调用完成状态时序修复条目。"},
    {"source_id": "cap_code_mode", "source_label": "Code Mode 代码模式（实验特性，JS 批量工具调用）", "relation": "exposes", "relation_label": "提供能力", "target_id": "entry_2_1_332_code_mode_unanswered_typed_message_esc_turn", "target_label": "Code Mode message typed during a command and left unanswered by Esc starts a new turn", "channel_or_note": "Code Mode 分组挂载未答复输入消息的回合状态转换修复条目。"},
    {"source_id": "agent_sdk_typescript", "source_label": "Claude Agent SDK (TypeScript)", "relation": "exposes", "relation_label": "提供能力", "target_id": "entry_2_1_332_code_mode_resume_last_reply_script_stopped", "target_label": "Code Mode Agent SDK and `claude -p` sessions keep Claude's last reply on resume after stopping while a script ran", "channel_or_note": "SDK 宿主挂载脚本停止后恢复保留最后回复的会话边界条目。"},
    {"source_id": "surface_vscode", "source_label": "VS Code / Cursor 扩展", "relation": "exposes_surface", "relation_label": "暴露接入面", "target_id": "entry_2_1_332_vscode_web_fetch_error_redirect_success_dot", "target_label": "VS Code Web Fetch no longer shows a success dot and Fetched from for an error or an unfollowed redirect", "channel_or_note": "VS Code 接入面挂载 Web Fetch 错误与重定向成功指示器修复条目。"},
    {"source_id": "cap_code_mode", "source_label": "Code Mode 代码模式（实验特性，JS 批量工具调用）", "relation": "exposes", "relation_label": "提供能力", "target_id": "entry_2_1_332_code_mode_slow_background_command_notice", "target_label": "Code Mode tells Claude when a slow command moves to the background, its script output is empty, or a background time limit applies", "channel_or_note": "Code Mode 分组挂载慢速后台命令通知与时限可见边界条目。"},
    {"source_id": "cap_code_mode", "source_label": "Code Mode 代码模式（实验特性，JS 批量工具调用）", "relation": "exposes", "relation_label": "提供能力", "target_id": "entry_2_1_332_code_mode_inline_shell_after_background_output", "target_label": "Typed slash-command inline shell commands run in Code Mode after background script output arrives", "channel_or_note": "Code Mode 分组挂载后台输出到达后内联 shell 命令执行顺序条目。"},
    {"source_id": "chan_remote_control", "source_label": "Remote Control 跨设备会话遥控", "relation": "integrates_with", "relation_label": "集成", "target_id": "entry_2_1_332_remote_control_compaction_idle_status", "target_label": "Remote Control sessions hosted by desktop app or VS Code no longer show idle while `/compact` runs", "channel_or_note": "Remote Control 分组挂载压缩运行期间空闲状态展示修复条目。"},
    {"source_id": "doc_desktop_code_tab_surface", "source_label": "Claude Desktop Code tab 会话界面", "relation": "exposes_surface", "relation_label": "暴露接入面", "target_id": "entry_2_1_332_desktop_needs_input_background_report_status", "target_label": "Claude Desktop session keeps its needs-input status after a background task report", "channel_or_note": "桌面 Code 标签页挂载后台任务报告后 needs-input 状态保留条目。"},
    {"source_id": "doc_keybindings_bindings_array_context_actions", "source_label": "Keybindings configuration file bindings array maps per-context keystrokes to actions", "relation": "integrates_with", "relation_label": "集成", "target_id": "entry_2_1_332_keybinding_unbind_meta_alt_remainder", "target_label": "Unbinding a chord in `keybindings.json` no longer leaves its first key waiting for a second when meta and alt are swapped", "channel_or_note": "键位配置分组挂载 meta/alt 互换后的组合键解绑解析修复条目。"},
    {"source_id": "doc_session_plaintext_jsonl_transcript_disk_record", "source_label": "Conversation, tool use and results are written as a plaintext JSONL transcript file on disk during the session", "relation": "integrates_with", "relation_label": "集成", "target_id": "entry_2_1_332_empty_session_background_transcript_load", "target_label": "Moving an empty session to the background no longer fails with transcript load error", "channel_or_note": "Transcript 落盘条目挂载空会话后台恢复不再加载失败的会话边界条目。"},
    {"source_id": "doc_bash_command_runs_in_separate_process", "source_label": "Bash 工具每条命令在独立进程中运行", "relation": "integrates_with", "relation_label": "集成", "target_id": "entry_2_1_332_bash_esc_file_diff_large_slow_repo", "target_label": "Esc stops a Bash command waiting on its file diff in large or slow Git repositories", "channel_or_note": "Bash 进程边界条目挂载大型慢速仓库中 Esc 中断等待 diff 的工具条目。"},
    {"source_id": "tool_web_fetch", "source_label": "WebFetch 网页内容抓取工具", "relation": "integrates_with", "relation_label": "集成", "target_id": "entry_2_1_332_pasted_image_link_relative_path_enter", "target_label": "Pasted links and relative paths ending in an image filename appear promptly and do not swallow the following Enter", "channel_or_note": "网页抓取工具分组粘贴链接/图片路径输入解析边界条目；关系只连接输入行为公开规则。"},
    {"source_id": "mcp_protocol", "source_label": "Model Context Protocol (MCP)", "relation": "connects_via", "relation_label": "经由协议连通", "target_id": "entry_2_1_332_mcp_reconnect_disable_all_builtin_count", "target_label": "`/mcp reconnect all` and `/mcp disable all` do not count an account-disabled built-in server", "channel_or_note": "MCP 协议分组挂载批量重连/禁用命令排除未启用内置服务器的计数边界条目。"},
    {"source_id": "tool_web", "source_label": "WebFetch / WebSearch", "relation": "integrates_with", "relation_label": "集成", "target_id": "entry_2_1_332_web_search_empty_duplicate_domain_list", "target_label": "Web search succeeds when the allowed or blocked domain list is empty or has duplicates", "channel_or_note": "网页工具分组挂载允许/拦截域名列表为空或重复时仍可搜索的配置容错条目。"},
    {"source_id": "doc_computer_use_app_approval_session", "source_label": "Computer use 按会话审批应用（Approve apps per session）", "relation": "integrates_with", "relation_label": "集成", "target_id": "entry_2_1_332_computer_use_reduced_context_until_needed", "target_label": "Computer use takes less context until Claude uses it", "channel_or_note": "Computer use 会话审批分组挂载使用前减少上下文占用的能力边界条目。"},
    {"source_id": "doc_tool_search_registered_tool_scope_mcp_and_custom", "source_label": "Tool search applies to every registered tool, including remote MCP servers and custom SDK MCP servers", "relation": "integrates_with", "relation_label": "集成", "target_id": "entry_2_1_332_code_mode_tool_search_long_mcp_description", "target_label": "Code Mode tool search shows long MCP tool descriptions whole where they fit", "channel_or_note": "工具检索分组挂载 Code Mode 完整展示长 MCP 工具描述的 UI 边界条目。"},
]


def main() -> None:
    ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    existing_instances = {item["id"]: item for item in ontology.get("instances", [])}
    existing_relations = {(r["source_id"], r["relation"], r["target_id"]): r for r in ontology.get("relations", []) if isinstance(r, dict)}

    added_instances = 0
    for item in instances:
        if item["id"] not in existing_instances:
            existing_instances[item["id"]] = item
            added_instances += 1

    added_relations = 0
    for rel in relations:
        key = (rel["source_id"], rel["relation"], rel["target_id"])
        if key not in existing_relations:
            existing_relations[key] = rel
            added_relations += 1

    ontology["instances"] = list(existing_instances.values())
    ontology["relations"] = list(existing_relations.values())
    ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added_instances={added_instances} added_relations={added_relations}")


if __name__ == "__main__":
    main()
