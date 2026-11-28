#!/usr/bin/env python3
"""Half-hour ontology increment: official sessions and Hooks concepts not already recorded."""
import json
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
SESSIONS = "https://code.claude.com/docs/en/sessions"
HOOKS = "https://code.claude.com/docs/en/hooks"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = data["instances"]
relations = data["relations"]
existing_ids = {i["id"] for i in instances}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}
class_labels = {c["id"]: c.get("label", c["id"]) for c in data["ontology"]["classes"]}
rel_labels = {r["id"]: r["label"] for r in data["ontology"]["relation_types"]}

candidates = [
    {
        "id": "session_resume_active_goal_restore",
        "class": "Session",
        "label": "恢复会话时活跃目标（goal）及其状态基线还原",
        "license_status": "configuration-documentation",
        "summary": "官方 Sessions 文档：恢复会话会带入结束时仍活跃的 goal；其回合计数、计时器与 token 花费基线在恢复时重置。边界：只记录目标状态的恢复规则，不收录目标判定算法或内部提示构造。",
        "sources": [SESSIONS],
        "attributes": {"area": "session-resume", "doc_concept": "active-goal-restore"},
        "links": [
            ("integrates_with", "session_resume", "活跃目标随 --continue/--resume 恢复链路还原"),
            ("integrates_with", "bp_goal_condition", "恢复后的目标继续受 goal 条件检查机制约束"),
        ],
    },
    {
        "id": "session_resume_restorable_scheduled_tasks",
        "class": "Session",
        "label": "恢复时还原未到期会话定时任务；后台 Bash/Monitor 任务不还原",
        "license_status": "configuration-documentation",
        "summary": "官方 Sessions 文档：会话作用域、尚未到期的定时任务在恢复会话时还原；后台 Bash 命令与 Monitor 后台任务不在恢复范围内。边界：记录可恢复与不可恢复对象，不推断后台任务内部队列状态。",
        "sources": [SESSIONS],
        "attributes": {"area": "session-resume", "doc_concept": "scheduled-task-restore-scope"},
        "links": [
            ("integrates_with", "session_resume", "定时任务恢复属于会话恢复状态还原的一部分"),
            ("integrates_with", "sched_loop", "会话内 /loop 等会话级定时任务纳入可恢复范围"),
            ("integrates_with", "tool_monitor", "后台 Monitor 任务被明确列为恢复后不还原的对象"),
        ],
    },
    {
        "id": "session_resume_unrestored_launch_flags",
        "class": "Session",
        "label": "恢复会话时需重新传入的启动标志（MCP/插件/目录/设置/回退模型）",
        "license_status": "configuration-documentation",
        "summary": "官方 Sessions 文档：仍在运行的后台会话保留其启动标志；其余 --continue/--resume 路径不会自动还原 --mcp-config、--plugin-dir、--add-dir、--settings 与 --fallback-model，需要调用方再次传入。",
        "sources": [SESSIONS],
        "attributes": {"area": "session-resume", "doc_concept": "non-restored-launch-flags"},
        "links": [
            ("integrates_with", "session_resume", "未还原标志需要在恢复命令中显式补齐"),
            ("integrates_with", "flag_plugin_dir", "--plugin-dir 插件目录配置不随普通恢复路径自动还原"),
            ("integrates_with", "cli_add_dir", "--add-dir 附加工作目录需要重新授权传入"),
            ("integrates_with", "settings_cli_override", "--settings 会话级覆盖配置不会随历史会话自动恢复"),
            ("integrates_with", "set_fallback_model", "--fallback-model 回退模型链需要在恢复命令中重新指定"),
        ],
    },
    {
        "id": "session_picker_worktree_project_scope",
        "class": "Session",
        "label": "会话选择器工作树、全项目范围展开与分支过滤快捷键",
        "license_status": "configuration-documentation",
        "summary": "官方 Sessions 文档：会话选择器默认显示当前工作树（含后台会话）；Ctrl+W 展开到仓库全部工作树，Ctrl+A 展开到本机全部项目，Ctrl+B 按当前 Git 分支过滤。",
        "sources": [SESSIONS],
        "attributes": {"area": "session-picker", "doc_concept": "scope-shortcuts"},
        "links": [
            ("integrates_with", "session_picker", "范围展开与过滤作用于交互式会话选择器"),
            ("integrates_with", "session_branch", "分支会话作为独立条目出现在选择器分组中"),
            ("integrates_with", "session_transcript", "选择器范围依据本地 transcript 存储位置解析会话条目"),
        ],
    },
    {
        "id": "session_branch_state_inheritance",
        "class": "Session",
        "label": "会话分支继承：进程内授权随分支；独立进程不继承；后台任务与 Remote Control 跟随分支",
        "license_status": "configuration-documentation",
        "summary": "官方 Sessions 文档：/branch 复制对话历史；同一进程内的会话授权随分支保留，--fork-session 派生到独立进程则重新审批。后台子代理与 Bash 继续运行，输出进入新分支；已连接的 Remote Control 客户端跟随进入分支。",
        "sources": [SESSIONS],
        "attributes": {"area": "session-branch", "doc_concept": "branch-state-inheritance"},
        "links": [
            ("integrates_with", "session_branch", "分支继承规则描述 /branch 与 --fork-session 的状态差异"),
            ("integrates_with", "perm_approval_save_scope", "进程内会话授权与独立进程审批边界构成继承差异"),
            ("integrates_with", "chan_remote_control", "Remote Control 连接随分支切换到新会话"),
            ("integrates_with", "tool_monitor", "后台 Bash/Monitor 任务继续运行并把输出交给分支会话"),
        ],
    },
    {
        "id": "session_concurrent_resume_transcript_fork_guard",
        "class": "Session",
        "label": "同一会话并发恢复共写 transcript；需 --fork-session 保留两份对话",
        "license_status": "configuration-documentation",
        "summary": "官方 Sessions 文档：两个终端或两条 claude -p 命令同时恢复同一会话时都会写入同一 transcript；后续恢复可能丢失消息。为保留两份对话，每条命令都应添加 --fork-session。",
        "sources": [SESSIONS],
        "attributes": {"area": "session-resume", "doc_concept": "concurrent-resume-fork-guard"},
        "links": [
            ("integrates_with", "session_branch", "--fork-session 通过独立分支会话避免共写同一记录"),
            ("integrates_with", "session_transcript", "并发恢复风险直接体现为 transcript 消息缺失"),
            ("integrates_with", "session_resume", "防护规则适用于 --continue/--resume 的并发恢复场景"),
        ],
    },
    {
        "id": "session_project_dir_name_config",
        "class": "Capability",
        "label": "CLAUDE_CODE_PROJECT_DIR_NAME 配置目录内项目会话与记忆分目录名",
        "license_status": "configuration-documentation",
        "summary": "官方 Sessions 文档：在 CLAUDE_CONFIG_DIR 下命名项目目录；仅允许 1–64 个字母、数字、连字符或下划线，Windows 设备名等无效值被忽略。该变量由启动 shell 环境读取一次，设置文件 env 块不能设置它。",
        "sources": [SESSIONS],
        "attributes": {"area": "session-storage", "doc_concept": "project-dir-name"},
        "links": [
            ("integrates_with", "settings_config_dir", "项目目录名依附于自定义 CLAUDE_CONFIG_DIR 存储布局"),
            ("integrates_with", "settings_state_dotclaude", "分目录影响会话历史、记忆与客户端自持状态文件的落盘位置"),
        ],
    },
    {
        "id": "hook_notification_matcher_type_values",
        "class": "HookEvent",
        "label": "Notification 事件 matcher 通知类型枚举",
        "license_status": "configuration-documentation",
        "summary": "官方 Hooks 文档：Notification 的 matcher 按通知类型过滤，文档列出 permission_prompt、idle_prompt、auth_success、auth_storage_failure、elicitation_dialog/url_dialog/complete/response、agent_needs_input、agent_completed、quota_auto_resume_fired/stale/disabled 与 plugin_notification 等类型。边界：只记录公开 matcher 标签，不收录通知内部载荷。",
        "sources": [HOOKS],
        "attributes": {"area": "hook-matcher", "doc_concept": "notification-type-values"},
        "links": [
            ("integrates_with", "hook_notification", "类型枚举服务于 Notification 事件匹配"),
            ("integrates_with", "hook_matcher_field", "各事件 matcher 匹配字段规则适用于通知类型过滤"),
        ],
    },
    {
        "id": "hook_event_handler_type_support_matrix",
        "class": "HookEvent",
        "label": "Hook 事件与处理器类型支持矩阵（command/http/mcp_tool/prompt/agent）",
        "license_status": "configuration-documentation",
        "summary": "官方 Hooks 文档：PreToolUse、PostToolUse、PostToolUseFailure、PostToolBatch、Stop、SubagentStop、TaskCreated/Completed、TeammateIdle、UserPromptSubmit/Expansion、PermissionDenied 等支持命令、HTTP、MCP 工具、提示与代理处理器；PermissionRequest 不支持 agent；ConfigChange、CwdChanged、DirectoryAdded、Elicitation、FileChanged、InstructionsLoaded、MessageDisplay、Notification、压缩/模型切换、PreSkillShellCommand、SessionEnd、StopFailure、SubagentStart 与 Worktree 事件仅支持命令、HTTP 与 MCP 工具处理器。",
        "sources": [HOOKS],
        "attributes": {"area": "hook-handler", "doc_concept": "event-handler-support-matrix"},
        "links": [
            ("integrates_with", "hook_handler_types", "矩阵按已有命令/HTTP/MCP/prompt/代理处理器形态展开"),
            ("integrates_with", "hook_pre_tool_use", "工具调用前事件是支持五类处理器的代表事件"),
            ("integrates_with", "hook_session_start", "会话级事件与工具回合事件的处理器支持范围需要区分"),
        ],
    },
    {
        "id": "hook_setup_lifecycle_matcher",
        "class": "HookEvent",
        "label": "Setup 生命周期事件与 init/maintenance 启动标志匹配",
        "license_status": "configuration-documentation",
        "summary": "官方 Hooks 文档：Setup 在使用 --init-only，或以 -p 模式使用 --init/--maintenance 时触发；matcher 可区分 init 与 maintenance。该事件面向 CI 或脚本中的一次性准备动作。",
        "sources": [HOOKS],
        "attributes": {"area": "hook-lifecycle", "doc_concept": "setup-event-matcher"},
        "links": [
            ("integrates_with", "hook_session_start", "Setup 与会话启动类生命周期事件同属启动阶段钩子"),
            ("integrates_with", "flag_maintenance", "maintenance 启动标志参与 Setup 事件匹配"),
            ("integrates_with", "hook_config_change", "一次性准备动作与配置变更钩子职责分离"),
        ],
    },
    {
        "id": "hook_windows_path_separator_normalization",
        "class": "Capability",
        "label": "Hook 文件路径在 Windows 反斜杠与 POSIX 分隔符之间的归一化",
        "license_status": "configuration-documentation",
        "summary": "官方 Hooks 文档：Write、Edit、Read 的 tool_input.file_path 始终为绝对路径；Windows 下使用反斜杠分隔符。Hook 规则比较路径前必须归一化分隔符，否则正斜杠规则无法匹配，工具调用会在规则未命中的情况下继续执行。",
        "sources": [HOOKS],
        "attributes": {"area": "hook-permission", "doc_concept": "windows-path-normalization"},
        "links": [
            ("integrates_with", "hook_pre_tool_use", "路径归一化发生在工具调用前的 Hook 输入比较阶段"),
            ("constrained_by", "boundary_permission_sandbox", "路径匹配规则属于权限与沙箱边界的一部分"),
            ("integrates_with", "perm_symlink_path_matching", "符号链接解析路径同样要求避免分隔符写法造成误匹配"),
        ],
    },
    {
        "id": "hook_decision_output_format_compat",
        "class": "HookEvent",
        "label": "PreToolUse 旧版 decision/reason 字段与 hookSpecificOutput 决策格式兼容",
        "license_status": "configuration-documentation",
        "summary": "官方 Hooks 文档：PreToolUse 早期使用顶层 decision 与 reason 字段；现已弃用，应使用 hookSpecificOutput.permissionDecision 与 permissionDecisionReason；旧值 approve/block 映射为 allow/deny。PostToolUse、Stop 等其他事件继续使用顶层 decision/reason 格式。",
        "sources": [HOOKS],
        "attributes": {"area": "hook-decision", "doc_concept": "output-format-compatibility"},
        "links": [
            ("integrates_with", "hook_decision_precedence", "决策格式兼容不改变 deny/defer/ask/allow 的优先级顺序"),
            ("integrates_with", "hook_pre_tool_use", "旧版与新版字段过渡规则作用于 PreToolUse 事件"),
        ],
    },
    {
        "id": "subagent_stop_parent_scoped_task_arrays",
        "class": "HookEvent",
        "label": "SubagentStop 的 background_tasks 与 session_crons 按父会话作用域传入",
        "license_status": "configuration-documentation",
        "summary": "官方 Hooks 文档：SubagentStop 接收 background_tasks 与 session_crons 数组；两个数组都按父会话作用域组织，而不是子代理自身的后台任务或定时任务。",
        "sources": [HOOKS],
        "attributes": {"area": "hook-subagent", "doc_concept": "parent-scoped-task-arrays"},
        "links": [
            ("integrates_with", "hook_subagent_stop_input", "父会话任务数组是 SubagentStop 输入字段补充"),
            ("integrates_with", "hook_subagent_stop", "数组作用域规则约束子代理停止钩子读取的任务上下文"),
            ("integrates_with", "tool_task_list", "任务清单条目与 background_tasks 概念相关联"),
            ("integrates_with", "sched_loop", "session_crons 与会话内定时任务作用域一致"),
        ],
    },
    {
        "id": "builtin_web_fetch_subagent_hook_scope",
        "class": "HookEvent",
        "label": "内置 web-fetch 子代理 SubagentStop 钩子仅托管设置生效",
        "license_status": "configuration-documentation",
        "summary": "官方 Hooks 文档：对于内置 web-fetch 子代理，SubagentStop 钩子只运行托管设置中的配置；其他设置来源如需拦截该代理，应改为在 PostToolUse 中匹配 WebFetch。",
        "sources": [HOOKS],
        "attributes": {"area": "hook-subagent", "doc_concept": "builtin-web-fetch-hook-scope"},
        "links": [
            ("integrates_with", "hook_subagent_stop", "作用域规则限定内置 web-fetch 子代理停止钩子来源"),
            ("integrates_with", "tool_web_fetch", "替代观测路径为 PostToolUse 匹配 WebFetch 工具"),
            ("integrates_with", "setting_managed_source", "托管设置来源是该子代理 SubagentStop 钩子的唯一生效范围"),
        ],
    },
]

added_instances = 0
added_relations = 0
by_id = {i["id"]: i for i in instances}

for item in candidates:
    if item["id"] in existing_ids:
        continue
    links = item.pop("links")
    instances.append(item)
    existing_ids.add(item["id"])
    by_id[item["id"]] = item
    added_instances += 1

    class_triple = ("class:" + item["class"], "instance_of", item["id"])
    if class_triple not in existing_triples:
        relations.append({
            "source_id": "class:" + item["class"],
            "relation": "instance_of",
            "relation_label": "instance of",
            "target_id": item["id"],
            "target_label": item["label"],
            "source_label": class_labels.get(item["class"], item["class"]),
            "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
        })
        existing_triples.add(class_triple)
        added_relations += 1

    for relation, target_id, note in links:
        if target_id not in by_id:
            raise SystemExit(f"missing anchor instance: {target_id} for {item['id']}")
        triple = (item["id"], relation, target_id)
        if triple in existing_triples:
            continue
        relations.append({
            "source_id": item["id"],
            "relation": relation,
            "relation_label": rel_labels[relation],
            "target_id": target_id,
            "target_label": by_id[target_id]["label"],
            "source_label": item["label"],
            "channel_or_note": note,
        })
        existing_triples.add(triple)
        added_relations += 1

fd, tmp = tempfile.mkstemp(dir=ROOT, suffix=".json")
with open(fd, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
Path(tmp).replace(ONTOLOGY)

print(f"added instances={added_instances} added relations={added_relations}")
print(f"total instances={len(instances)} relations={len(relations)} boundaries={len(data['boundaries'])}")
