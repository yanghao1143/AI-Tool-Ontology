#!/usr/bin/env python3
"""2.1.289 changelog-derived incremental entries for the 15-minute phase task."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
SRC = "https://code.claude.com/docs/en/changelog"

data = json.loads(DATA.read_text(encoding="utf-8"))
instances = data["instances"]
relations = data["relations"]
existing_ids = {item["id"] for item in instances}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}
class_labels = {c["id"]: c["label"] for c in data["ontology"]["classes"]}
relation_labels = {r["id"]: r["label"] for r in data["ontology"]["relation_types"]}

new = [
    {
        "id": "fix_vscode_auth_status_signout_revert",
        "class": "Surface",
        "label": "VS Code auth status 改动导致频繁登出的回退修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：回退 2.1.288 中 VS Code 侧 claude auth status 的改动，避免该改动使会话更频繁地触发登出。边界：仅恢复认证状态展示行为，不改变登录授权、令牌有效期或权限模式。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "surface": "VS Code", "area": "auth-status"},
    },
    {
        "id": "fix_plugin_background_task_stale_row",
        "class": "Plugin",
        "label": "后台任务对话框全屏时插件提示行陈旧副本修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：Background tasks 对话框处于全屏状态时，插件在提示行上方显示的行不再保留陈旧副本。边界：属于插件界面刷新问题，不改变后台任务生命周期、通知或审批顺序。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "plugin-ui-refresh"},
    },
    {
        "id": "fix_plugin_box_border_style_launch_crash",
        "class": "Plugin",
        "label": "插件 Box 使用终端未知边框样式导致启动冻结或强退修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：插件绘制 Box 且边框样式不被终端识别时，不再在启动阶段冻结或强制退出。边界：处理终端渲染兼容，不扩展插件可调用的安全权限或外部工具范围。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "plugin-terminal-render"},
    },
    {
        "id": "fix_plugin_text_control_row_overdraw",
        "class": "Plugin",
        "label": "制表符、转义与 C1 控制字符文本覆盖下方行修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：含制表符、孤立转义序列、C1 控制字符，或短文本同时含制表符与 CRLF 行尾时，不再绘制覆盖相邻行。边界：修正终端文本布局，不改变插件内容语义或权限规则。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "plugin-text-layout"},
    },
    {
        "id": "fix_plugin_right_aligned_pane_close_mark",
        "class": "Plugin",
        "label": "Mod 面板或带区右对齐内容与关闭标记重叠修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：Mod pane 或 band 中的右对齐内容不再绘制到关闭标记或 [-] 下方；关闭标记与终端边缘保留一列间距。边界：仅调整界面边距，不改变 Mod 加载、卸载或工具授权。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "plugin-pane-layout"},
    },
    {
        "id": "fix_mod_band_failure_reason_layout",
        "class": "Plugin",
        "label": "Mod 带区绘制失败原因提示与相邻卡片避让修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：Mod band 绘制失败时，作者可见的失败行命名对应 Mod 且说明未绘制内容；失败带区不再短暂要求下方卡片避让。边界：失败隔离与诊断提示，不代表插件功能获得额外授权。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "plugin-fault-reporting"},
    },
    {
        "id": "fix_oauth_revoked_login_401_message",
        "class": "SecurityBoundary",
        "label": "已撤销 claude.ai 登录返回 OAuth 令牌撤销而非通用 401 提示",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：被撤销的 claude.ai 登录不再显示通用 API Error: 401；非交互 -p 模式错误以 Failed to authenticate 开头并指明 OAuth token revoked。边界：改善认证失败诊断，不绕过令牌校验或恢复已撤销会话。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "authentication-error"},
    },
    {
        "id": "fix_cloud_compaction_restart_history_loss",
        "class": "Session",
        "label": "压缩过程中重启的云会话丢失早期对话修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：云会话在压缩进行中重启时，不再丢失此前对话历史。边界：恢复会话记录衔接，不改变压缩策略、上下文窗口大小或模型选择。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "cloud-session-compaction"},
    },
    {
        "id": "fix_mcp_protocol_version_double_or_stale_call",
        "class": "Tool",
        "label": "MCP Server 协议版本切换导致工具重复调用或连接失败修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：MCP Server 改变所支持的 MCP 协议版本后，连接器工具调用不再偶发运行两次，也不再在重启前持续失败。边界：修正协议协商后的调用状态，不放宽 MCP Server 的工具、资源或权限边界。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "mcp-protocol-negotiation"},
    },
    {
        "id": "fix_synced_plugin_sessionstart_hook_cloud",
        "class": "HookEvent",
        "label": "同步插件的 SessionStart Hook 在新云会话未运行修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：来自已同步插件的 SessionStart hooks 不再在新建云会话中遗漏。边界：恢复 Hook 执行链路；Hook 处理器自身仍受托管策略、命令权限与敏感数据边界约束。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "hook": "SessionStart", "area": "cloud-plugin-hook"},
    },
    {
        "id": "fix_hook_summary_internal_callback_count",
        "class": "HookEvent",
        "label": "Hook 摘要与调试日志误计内部回调数量修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：transcript 的 N hooks ran 摘要与 verbose debug matched-hooks 计数不再纳入 Claude Code 内部回调，一个配置 Hook 不再显示为两个。边界：仅修正计数展示，不改变 Hook 匹配、阻塞或审批优先级。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "hook-counting"},
    },
    {
        "id": "fix_remote_file_upload_timeout_35s",
        "class": "Tool",
        "label": "云会话与 Remote Control 文件上传超时由 30 秒放宽到 35 秒",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：文件上传在 30 秒超时附近完成时不再失败；等待时间调整为 35 秒。边界：延长传输等待，不扩大可发送文件类型、大小限制或远端会话可访问目录。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "remote-file-transfer"},
    },
    {
        "id": "fix_mid_session_repo_skills_plugins_late_load",
        "class": "Session",
        "label": "会话中途添加仓库的技能、插件与 CLAUDE.md 延迟加载修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：云会话与 SDK 会话中途添加仓库后，其 skills、plugins 不再漏加载；CLAUDE.md 不再晚于 Claude 切换目录后才读取。边界：修正会话内仓库上下文装载顺序，不改变技能、插件或指令文件的授权来源。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "mid-session-repo-context"},
    },
    {
        "id": "fix_remote_oversize_image_scale_down",
        "class": "Tool",
        "label": "远端会话超 8000 像素图片发送失败改为缩放副本修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：PNG、JPEG、WebP 图片任一边超过 8000 像素时，远端会话不再发送失败，改为发送缩放后的副本。边界：只处理图片尺寸适配，不解除附件类型、大小或远端目录权限限制。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "remote-image-attachment"},
    },
    {
        "id": "fix_headless_mcp_refused_call_auth_state",
        "class": "Tool",
        "label": "无头会话 MCP Server 单次拒绝调用后误报需认证修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：无头会话中，MCP Server 一次调用被拒绝后，即使后续调用成功，也不再持续报告该服务器需要认证。边界：修正连接状态判定，不跳过 OAuth、作用域或服务器访问策略检查。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "headless-mcp-auth-state"},
    },
    {
        "id": "fix_windows_piped_raw_mode_exit",
        "class": "Surface",
        "label": "Windows 管道或重定向输入下交互式 Raw mode 挂起崩溃改为说明退出",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：Windows 上交互式 claude 在输入被管道或重定向时，不再因 Raw mode 不支持而挂起或崩溃；现在说明原因并退出，管道输入应使用 -p。边界：改善 CLI 启动失败诊断，不改变非交互模式的工具与权限语义。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "platform": "Windows", "area": "cli-pipe-mode"},
    },
    {
        "id": "improve_plugin_marketplace_error_clarity",
        "class": "Plugin",
        "label": "插件市场被忽略或拒绝原因与处理建议的清晰提示改进",
        "license_status": "changelog-derived",
        "summary": "2.1.289 改进：插件市场错误信息用直白语言说明市场为何被忽略或拒绝，以及下一步应如何处理。边界：错误提示改进，不自动放宽市场来源、依赖安装或托管策略限制。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "plugin-marketplace-error"},
    },
    {
        "id": "improve_plugin_dependency_install_retry",
        "class": "Plugin",
        "label": "插件依赖未安装状态标注与未完成安装重试改进",
        "license_status": "changelog-derived",
        "summary": "2.1.289 改进：插件列表标注哪些依赖尚未安装；更新插件时会重试此前未完成的安装。边界：依赖仍只按注册表包安装，不接受 git 仓库或本地文件夹作为 npm 依赖来源。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "plugin-dependency-install"},
    },
    {
        "id": "fix_gateway_bedrock_rejected_model_id_message",
        "class": "ModelService",
        "label": "网关拒绝 Bedrock 模型 ID 时错误信息命名不可用模型修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 改进：Amazon Bedrock 拒绝模型 ID 时，开发者可见哪个模型不可用；网关日志同时记录实际发送的模型 ID。边界：改善模型选择诊断，不改变 Bedrock 权限、区域可用性或模型授权。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "provider": "Bedrock", "area": "gateway-model-error"},
    },
    {
        "id": "improve_sdk_priority_now_background_fetch",
        "class": "AgentSDK",
        "label": "SDK 优先消息不再取消运行中的 WebFetch 或 WebSearch",
        "license_status": "changelog-derived",
        "summary": "2.1.289 改进：SDK 会话中以 now 优先级发送的消息不再取消正在运行的网页抓取或搜索；原任务继续在后台加载。边界：调整消息排队与后台任务衔接，不改变 WebFetch/WebSearch 的网络访问审批。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "sdk-message-priority"},
    },
    {
        "id": "improve_permission_prompt_oldest_first",
        "class": "PermissionMode",
        "label": "等待中的权限提示按最早优先展示，倒计时提示仍置顶",
        "license_status": "changelog-derived",
        "summary": "2.1.289 改进：等待中的权限提示按最早请求优先排列，新提示不再覆盖正在阅读的旧提示；带倒计时的提示仍保持打开在顶部。边界：仅调整提示队列展示顺序，不改变 allow/ask/deny 规则求值或审批结果。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "permission-prompt-order"},
    },
    {
        "id": "improve_model_switch_preserve_effort",
        "class": "ModelService",
        "label": "标记消息后的自动模型切换保留当前 effort 级别",
        "license_status": "changelog-derived",
        "summary": "2.1.289 改进：消息被标记后自动切换模型时，沿用当前 effort level，而不是采用新模型的默认档位。边界：保留推理强度偏好，不绕过模型可用性、托管模型锁定或用量限制。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "model-switch-effort"},
    },
]

links = [
    ("fix_vscode_auth_status_signout_revert", "integrates_with", "surface_vscode", "认证状态问题发生在 VS Code 扩展界面"),
    ("fix_vscode_auth_status_signout_revert", "integrates_with", "cli_cmd_auth_status", "回退对象为 claude auth status 行为"),
    ("fix_plugin_background_task_stale_row", "integrates_with", "plugin_bundle", "陈旧提示行属于插件界面刷新链路"),
    ("fix_plugin_background_task_stale_row", "integrates_with", "tool_task_output", "后台任务对话框对应后台任务输出视图"),
    ("fix_plugin_box_border_style_launch_crash", "integrates_with", "plugin_bundle", "Box 边框兼容属于插件终端渲染"),
    ("fix_plugin_text_control_row_overdraw", "integrates_with", "surface_terminal", "文本控制字符布局发生在终端显示层"),
    ("fix_plugin_right_aligned_pane_close_mark", "integrates_with", "plugin_bundle", "Mod pane/band 布局属于插件界面组件"),
    ("fix_mod_band_failure_reason_layout", "integrates_with", "fix_mod_client_fault_isolation", "带区失败提示延续 Mod Client 故障隔离语义"),
    ("fix_oauth_revoked_login_401_message", "constrained_by", "boundary_network", "认证失败诊断受网络与身份校验边界约束"),
    ("fix_oauth_revoked_login_401_message", "integrates_with", "cli_cmd_auth_status", "错误状态与认证状态命令输出相关"),
    ("fix_cloud_compaction_restart_history_loss", "integrates_with", "session_compact", "历史丢失发生在压缩重启衔接过程"),
    ("fix_cloud_compaction_restart_history_loss", "integrates_with", "session_resume_state", "修复后恢复状态需要保留早期对话"),
    ("fix_mcp_protocol_version_double_or_stale_call", "integrates_with", "mcp_protocol_generation", "问题源于 MCP SDK/协议版本协商"),
    ("fix_mcp_protocol_version_double_or_stale_call", "integrates_with", "mcp_connection_status", "重复调用或失败后状态由 MCP 连接状态管理"),
    ("fix_synced_plugin_sessionstart_hook_cloud", "integrates_with", "hook_session_start", "遗漏事件为 SessionStart Hook"),
    ("fix_synced_plugin_sessionstart_hook_cloud", "integrates_with", "setting_sync_plugins", "Hook 来自同步到会话的插件"),
    ("fix_hook_summary_internal_callback_count", "integrates_with", "hook_cadence_session", "计数摘要属于会话级 Hook 统计"),
    ("fix_remote_file_upload_timeout_35s", "integrates_with", "tool_send_user_file", "超时对象为文件送达工具"),
    ("fix_remote_file_upload_timeout_35s", "integrates_with", "chan_remote_control", "传输场景覆盖 Remote Control 会话"),
    ("fix_mid_session_repo_skills_plugins_late_load", "integrates_with", "sdk_cap_skills_memory", "技能、插件与指令文件装载属于 SDK 会话上下文能力"),
    ("fix_mid_session_repo_skills_plugins_late_load", "integrates_with", "session_transcript", "仓库上下文在会话中途加入并进入 transcript 衔接"),
    ("fix_remote_oversize_image_scale_down", "integrates_with", "tool_send_user_file", "图片附件通过文件送达工具进入远端会话"),
    ("fix_headless_mcp_refused_call_auth_state", "integrates_with", "mcp_connection_status", "误报认证状态属于 MCP 连接状态分类"),
    ("fix_headless_mcp_refused_call_auth_state", "integrates_with", "mcp_server_scope", "服务器状态判定受注册作用域与配置约束"),
    ("fix_windows_piped_raw_mode_exit", "integrates_with", "surface_terminal", "Raw mode 与管道输入属于终端 CLI 形态"),
    ("fix_windows_piped_raw_mode_exit", "integrates_with", "wf_cli_pipe", "管道/重定向非交互用法对应 CLI 批处理工作流"),
    ("improve_plugin_marketplace_error_clarity", "integrates_with", "plugin_marketplace", "错误提示对象为插件市场目录仓库"),
    ("improve_plugin_dependency_install_retry", "integrates_with", "plugin_install_registry_only", "依赖安装仍受注册表来源限制规则约束"),
    ("improve_plugin_dependency_install_retry", "integrates_with", "plugin_marketplace", "依赖状态展示与插件市场安装流程衔接"),
    ("fix_gateway_bedrock_rejected_model_id_message", "integrates_with", "model_service_claude", "模型错误经托管模型服务网关返回"),
    ("fix_gateway_bedrock_rejected_model_id_message", "integrates_with", "provider_mantle", "Bedrock/Mantle 上游模型可用性诊断相关"),
    ("improve_sdk_priority_now_background_fetch", "integrates_with", "sdk_cap_sessions", "消息优先级与后台任务衔接属于 SDK 会话能力"),
    ("improve_sdk_priority_now_background_fetch", "integrates_with", "tool_web_fetch", "运行中的 WebFetch 保持后台加载"),
    ("improve_sdk_priority_now_background_fetch", "integrates_with", "tool_web_search", "运行中的 WebSearch 保持后台加载"),
    ("improve_permission_prompt_oldest_first", "integrates_with", "perm_rule_ask", "排队提示对应 ask 权限规则请求"),
    ("improve_model_switch_preserve_effort", "integrates_with", "set_model_settings", "effort 偏好由模型设置条目保存"),
    ("improve_model_switch_preserve_effort", "integrates_with", "feat_max_effort_level", "保留档位与 effort level 上限规则衔接"),
]

anchor_ids = {i["id"] for i in instances} | {r["source_id"] for r in relations} | {r["target_id"] for r in relations}
missing = [anchor for _, _, anchor, _ in links if anchor not in anchor_ids]
if missing:
    raise SystemExit(f"Missing anchor instances: {sorted(set(missing))}")

added_inst = 0
added_rel = 0
by_id = {i["id"]: i for i in instances}

for item in new:
    if item["id"] in existing_ids:
        continue
    instances.append(item)
    existing_ids.add(item["id"])
    by_id[item["id"]] = item
    added_inst += 1
    triple = ("class:" + item["class"], "instance_of", item["id"])
    if triple not in existing_triples:
        relations.append({
            "source_id": "class:" + item["class"],
            "relation": "instance_of",
            "relation_label": "instance of",
            "target_id": item["id"],
            "target_label": item["label"],
            "source_label": class_labels.get(item["class"], item["class"]),
            "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
        })
        existing_triples.add(triple)
        added_rel += 1

for source, relation, target, note in links:
    triple = (source, relation, target)
    if triple in existing_triples:
        continue
    source_item = by_id[source]
    target_item = by_id[target]
    relations.append({
        "source_id": source,
        "relation": relation,
        "relation_label": relation_labels[relation],
        "target_id": target,
        "target_label": target_item["label"],
        "source_label": source_item["label"],
        "channel_or_note": note,
    })
    existing_triples.add(triple)
    added_rel += 1

DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"added instances={added_inst} added relations={added_rel} total instances={len(instances)} relations={len(relations)} boundaries={len(data['boundaries'])}")
