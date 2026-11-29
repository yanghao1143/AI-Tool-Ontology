import json, os

ONTO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "claude_code_ontology.json")
DOC = "https://code.claude.com/docs/en/hooks"

with open(ONTO, encoding="utf-8") as f:
    ont = json.load(f)

existing_ids = {i["id"] for i in ont["instances"]}
existing_labels = {i["label"].lower() for i in ont["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

new_instances = [
    {
        "id": "doc_hook_once_field",
        "class": "Capability",
        "label": "Hook `once` 字段：首次成功运行后自动移除",
        "license_status": "official-public-docs-derived",
        "summary": "Hook 处理器公共字段 once：true 时 Claude Code 在首次成功运行后移除该 Hook；运行失败、退出码 2 阻塞或超时则保留，下一匹配事件再次运行。该字段仅在技能 frontmatter 声明的 Hook 上生效，settings 文件与代理 frontmatter 中被忽略。",
        "sources": [DOC],
        "attributes": {"area": "hooks", "field": "once", "origin": "official-doc"},
    },
    {
        "id": "doc_hook_status_message_field",
        "class": "Capability",
        "label": "Hook `statusMessage` 运行时自定义提示文案字段",
        "license_status": "official-public-docs-derived",
        "summary": "Hook 处理器公共字段 statusMessage：Hook 运行期间展示的自定义 spinner 提示消息，替代默认运行文案；属于展示层配置，不影响 Hook 决策结果。",
        "sources": [DOC],
        "attributes": {"area": "hooks", "field": "statusMessage", "origin": "official-doc"},
    },
    {
        "id": "doc_hook_fallback_working_dir",
        "class": "Capability",
        "label": "Hook 处理器工作目录回退链（会话目录 → 项目根 → 家目录 → 临时目录）",
        "license_status": "official-public-docs-derived",
        "summary": "Hook 处理器在当前目录运行并继承 Claude Code 环境；若当前目录已不存在（如被另一 shell 删除的 worktree 或临时目录），命令 Hook 按会话启动目录、项目根、家目录、系统临时目录的顺序取第一个仍存在的目录运行；回退目录名写入调试日志警告。",
        "sources": [DOC],
        "attributes": {"area": "hooks", "origin": "official-doc"},
    },
    {
        "id": "doc_hook_skill_hook_source_limit",
        "class": "Capability",
        "label": "技能 Hook 来源上限：单来源 1,024 个 Hook，matcher 合计 16,384 字符",
        "license_status": "official-public-docs-derived",
        "summary": "v2.1.304 起，每个技能来源（项目技能、个人技能目录、各插件）在单会话内独立计数；同一来源最多注册 1,024 个 Hook，其 matcher 字符合计最多 16,384 字符（同一 matcher 下多个 Hook 按每个 Hook 各计一次）。超限技能不再注册其 Hook；调试日志以 registers none of its hooks 指向超限技能。",
        "sources": [DOC],
        "attributes": {"area": "hooks", "limit_hooks": 1024, "limit_matcher_chars": 16384, "origin": "official-doc"},
    },
    {
        "id": "doc_hook_exec_shell_form",
        "class": "Capability",
        "label": "命令 Hook 的 exec 形式（args 直派）与 shell 形式（命令字符串经 shell 解析）",
        "license_status": "official-public-docs-derived",
        "summary": "命令 Hook 在设置 args 时为 exec 形式：command 解析为 PATH 可执行文件，args 作为参数向量直接派生，不经 shell；路径占位符逐元素原样替换，特殊字符透传。省略 args 时为 shell 形式：命令字符串经 sh -c（macOS/Linux）、Git Bash（Windows）或 PowerShell 运行，shell 负责分词、变量展开与管道、重定向、通配符。引用路径占位符时应设置 args。",
        "sources": [DOC],
        "attributes": {"area": "hooks", "handler_kind": "command", "origin": "official-doc"},
    },
    {
        "id": "doc_hook_async_background",
        "class": "Capability",
        "label": "async / asyncRewake 后台 Hook：不阻塞主流程，超时不被强制取消",
        "license_status": "official-public-docs-derived",
        "summary": "命令 Hook 的 async 为 true 时后台运行、不阻塞事件流程；asyncRewake 在后台运行并在退出码 2 时唤醒 Claude，其 stderr（stderr 为空时取 stdout）作为系统提醒展示。后台 Hook 不受普通超时取消约束；需要在失败时阻断动作的 Hook 不应使用 async。SessionStart/Setup 的 mcp_tool Hook 在 MCP 客户端上下文就绪前被跳过并记入调试日志。",
        "sources": [DOC],
        "attributes": {"area": "hooks", "fields": ["async", "asyncRewake"], "origin": "official-doc"},
    },
    {
        "id": "doc_hook_prompt_based",
        "class": "HookEvent",
        "label": "Prompt-based Hook（type: prompt）：单轮模型评估返回 JSON 决策",
        "license_status": "official-public-docs-derived",
        "summary": "Prompt Hook（type: prompt）把 Hook 输入提示发给 Claude 模型做单轮评估，模型以 JSON 返回决策；与 Agent Hook 并列于命令、HTTP、MCP 工具处理器之外。默认超时 30 秒；支持的事件集合与 Agent Hook 相同，PermissionRequest 除外。",
        "sources": [DOC],
        "attributes": {"area": "hooks", "handler_kind": "prompt", "origin": "official-doc"},
    },
    {
        "id": "doc_hook_agent_based",
        "class": "HookEvent",
        "label": "Agent-based Hook（type: agent）：派生子代理多轮核查后返回 ok 决策",
        "license_status": "official-public-docs-derived",
        "summary": "Agent Hook（type: agent）类似 Prompt Hook，但派生一个可使用 Read、Grep、Glob 等工具的子代理检查文件或测试输出；子代理最多 50 回合后返回结构化 { ok: true/false } 决策，ok:false 按 Prompt Hook 的 continueOnBlock 阻塞处理。Agent Hook 默认超时 60 秒，无 continueOnBlock 字段，不支持 impossible 字段；行为实验性，生产流程优先命令 Hook。",
        "sources": [DOC],
        "attributes": {"area": "hooks", "handler_kind": "agent", "max_agent_turns": 50, "origin": "official-doc"},
    },
    {
        "id": "doc_hook_debug_log",
        "class": "Capability",
        "label": "Hook 调试日志：--debug / --debug-file 记录运行状态、耗时与匹配细节",
        "license_status": "official-public-docs-derived",
        "summary": "Hook 执行细节写入调试日志；claude --debug 记录到 ~/.claude/debug/<session-id>.txt，--debug-file 指定已知路径，--debug 不向终端打印。命令 Hook 结束后留下事件名、匹配工具、命令、来源插件、运行结果与耗时行；CLAUDE_CODE_DEBUG_LOG_LEVEL=verbose 可查看 matcher 计数与查询匹配等额外日志行。",
        "sources": [DOC],
        "attributes": {"area": "hooks", "origin": "official-doc"},
    },
    {
        "id": "doc_hook_powershell_handler",
        "class": "Capability",
        "label": "PowerShell Hook 处理器：shell 字段与 matcher 的 Bash|PowerShell 覆盖规则",
        "license_status": "official-public-docs-derived",
        "summary": "Hook 的 shell 字段接受 bash 或 powershell；Windows 未装 Git Bash 时默认 powershell，Hook 直接派生 PowerShell，不依赖 CLAUDE_CODE_USE_POWERSHELL_TOOL；设置 args 时忽略 shell 字段。matcher Bash|PowerShell 同时覆盖 Bash 与 PowerShell 工具；单个 if 规则只命名一个工具，Bash 与 PowerShell 命令需各自一个处理器。无 Git Bash 时 shell 形式 Hook 可能失败，onFailure 与 shell:powershell 可固定阻断行为。",
        "sources": [DOC],
        "attributes": {"area": "hooks", "shell": ["bash", "powershell"], "origin": "official-doc"},
    },
]

added_inst = []
for inst in new_instances:
    if inst["id"] in existing_ids or inst["label"].lower() in existing_labels:
        continue
    ont["instances"].append(inst)
    added_inst.append(inst["id"])

RELATION_LABELS = {
    "integrates_with": "集成",
    "constrained_by": "受边界约束",
    "exposes": "暴露",
}

relations = [
    ("doc_hook_once_field", "integrates_with", "doc_hook_common_handler_fields", "once 公共字段挂到 Hook 处理器公共字段锚点"),
    ("doc_hook_status_message_field", "integrates_with", "doc_hook_common_handler_fields", "statusMessage 公共字段挂到 Hook 处理器公共字段锚点"),
    ("doc_hook_fallback_working_dir", "integrates_with", "hook_lifecycle", "Hook 工作目录回退链挂到 Hook 生命周期锚点"),
    ("doc_hook_skill_hook_source_limit", "constrained_by", "doc_hook_locations_settings_project_plugin_and_skill_scope", "技能 Hook 来源上限受 Hook 配置位置与来源划分边界约束"),
    ("doc_hook_exec_shell_form", "integrates_with", "hook_handler_types", "命令 Hook exec/shell 形式挂到 Hook 处理器类型锚点"),
    ("doc_hook_async_background", "integrates_with", "hook_handler_types", "后台 async Hook 形态挂到 Hook 处理器类型锚点"),
    ("doc_hook_prompt_based", "exposes", "hook_handler_types", "Prompt Hook 处理器类型挂到处理器类型锚点"),
    ("doc_hook_agent_based", "exposes", "hook_handler_types", "Agent Hook 处理器类型挂到处理器类型锚点"),
    ("doc_hook_agent_based", "integrates_with", "doc_hook_prompt_agent_handler_fields", "Agent Hook 与 Prompt Hook 共用处理器字段描述"),
    ("doc_hook_debug_log", "integrates_with", "hook_lifecycle", "Hook 调试日志挂到 Hook 生命周期锚点"),
    ("doc_hook_powershell_handler", "integrates_with", "hook_handler_types", "PowerShell 处理器形态挂到 Hook 处理器类型锚点"),
]

added_rel = []
for src, rel, tgt, note in relations:
    triple = (src, rel, tgt)
    if triple in existing_triples:
        continue
    if tgt not in existing_ids:
        raise SystemExit(f"missing anchor target: {src} -> {tgt}")
    ont["relations"].append({
        "source_id": src,
        "source_label": next(i["label"] for i in ont["instances"] if i["id"] == src),
        "relation": rel,
        "relation_label": RELATION_LABELS[rel],
        "target_id": tgt,
        "target_label": next(i["label"] for i in ont["instances"] if i["id"] == tgt),
        "channel_or_note": note,
    })
    added_rel.append(triple)

with open(ONTO, "w", encoding="utf-8") as f:
    json.dump(ont, f, ensure_ascii=False, indent=2)

print("added instances:", added_inst)
print("added relations:", len(added_rel))
print("totals:", len(ont["instances"]), len(ont["relations"]), len(ont["boundaries"]))
