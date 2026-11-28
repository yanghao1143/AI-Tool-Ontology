#!/usr/bin/env python3
"""05-minute phase: add verified official documentation concepts not yet on disk."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
DOC = "https://code.claude.com/docs/en"

NEW = [
    {
        "id": "doc_hook_session_start_reload_skills",
        "class": "Capability",
        "label": "SessionStart Hook 返回 reloadSkills 后重扫技能目录",
        "summary": "SessionStart 钩子可返回 reloadSkills，使同一会话内安装到 ~/.claude/skills/ 或 .claude/skills/ 的技能在首轮提示前被重新扫描；普通技能发现先于 SessionStart 钩子完成，缺少该返回会导致钩子写入的技能暂不可见。",
        "sources": [f"{DOC}/hooks"],
        "anchor": "cap_skills_hooks_memory",
        "relation": "integrates_with",
        "note": "技能重扫机制属于 Skills、Hooks 与插件协同能力。",
        "attributes": {"area": "sessionstart-hook", "hook_output_field": "reloadSkills"},
    },
    {
        "id": "doc_hook_session_start_persist_env_file",
        "class": "Capability",
        "label": "SessionStart Hook 通过 CLAUDE_ENV_FILE 持久化会话环境变量",
        "summary": "SessionStart 钩子可访问 CLAUDE_ENV_FILE 文件路径，把后续会话 shell 命令所需环境变量写入 export 语句；应使用追加方式保留其他钩子设置的变量。该条目只记录公开环境文件边界，不推断内部进程实现。",
        "sources": [f"{DOC}/hooks"],
        "anchor": "cap_skills_hooks_memory",
        "relation": "integrates_with",
        "note": "环境变量持久化属于 SessionStart Hook 输出与会话运行环境协同。",
        "attributes": {"area": "sessionstart-hook", "env_file": "CLAUDE_ENV_FILE", "write_mode": "append"},
    },
    {
        "id": "doc_settings_list_merge_ordered_special_keys",
        "class": "PermissionMode",
        "label": "列表型设置合并规则与 fallbackModel/modelPicker 等特殊有序键例外",
        "summary": "同一列表键（如 permissions.allow）在多个设置文件中会合并而非择一；fallbackModel 作为有序链路取最高优先级文件整体值，modelPicker 携带 replace 标志且不合并行。条目记录公开设置优先级与合并口径。",
        "sources": [f"{DOC}/settings"],
        "anchor": "doc_settings_list_keys_merge_not_override",
        "relation": "integrates_with",
        "note": "特殊有序模型键是普通列表合并规则的例外边界。",
        "attributes": {"area": "settings-precedence", "ordered_exception_keys": ["fallbackModel", "modelPicker"]},
    },
    {
        "id": "doc_memory_import_at_path_recursive_depth",
        "class": "MemoryFile",
        "label": "CLAUDE.md @path 导入支持递归路径与四跳深度",
        "summary": "CLAUDE.md 使用 @path/to/import 语法导入文件；相对路径相对当前导入文件解析，导入文件可递归继续导入，最大深度为四跳；含空格路径需反斜杠转义，引号包裹的路径不会被导入。",
        "sources": [f"{DOC}/memory"],
        "anchor": "mem_memory_md_index",
        "relation": "integrates_with",
        "note": "导入路径规则挂到 CLAUDE.md/记忆文件索引。",
        "attributes": {"area": "memory-import", "max_import_depth_hops": 4, "relative_to": "importing-file"},
    },
    {
        "id": "doc_memory_project_instructions_file_selector",
        "class": "MemoryFile",
        "label": "Project instructions 配置选择 CLAUDE.md、AGENTS.md 或二者共同加载",
        "summary": "会话内 /config 的 Project instructions 可选择只读 CLAUDE.md、CLAUDE.md 与 AGENTS.md 共同加载、仅 AGENTS.md 或托管受限模式；默认在缺少 CLAUDE.md 及 CLAUDE.local.md 时读取 AGENTS.md。重复加载的 AGENTS.md 会被跳过。",
        "sources": [f"{DOC}/memory"],
        "anchor": "mem_auto_memory",
        "relation": "integrates_with",
        "note": "指令文件选择器边界挂到自动记忆与项目指令配置。",
        "attributes": {"area": "instruction-file-selection", "command": "/config"},
    },
    {
        "id": "doc_memory_agents_md_hook_import_add_dir_difference",
        "class": "MemoryFile",
        "label": "设置读取的 AGENTS.md 与 CLAUDE.md 在 Hook、附加目录和外部导入审批上的差异",
        "summary": "通过 Project instructions 读取的 AGENTS.md 不触发 InstructionsLoaded Hook；--add-dir 附加目录下其 AGENTS.md 不随 CLAUDE.md 加载；工作目录外 @path 导入需要项目已批准外部导入。CLAUDE.md 导入或符号链接到的 AGENTS.md 仍按普通导入规则触发对应行为。",
        "sources": [f"{DOC}/memory"],
        "anchor": "doc_context_agents_md_loads_in_place_of_claude_md",
        "relation": "integrates_with",
        "note": "AGENTS.md 差异边界挂靠既有等位替代关系条目。",
        "attributes": {"area": "agents-md-difference"},
    },
    {
        "id": "doc_memory_shared_file_cross_tool_migration",
        "class": "MemoryFile",
        "label": "跨编码工具共享 AGENTS.md 与 /init、/import 指令迁移边界",
        "summary": "项目同时存在 CLAUDE.md 或项目指令设为 claude-md 时，可用 CLAUDE.md 内 @AGENTS.md 导入保持共享；符号链接也是可选方式。/init 读取 Cursor、Copilot 等规则并生成 CLAUDE.md，启用新版初始化标志后可纳入 AGENTS.md、Devin、Windsurf、Cline 规则；/import 复制指令并携带 MCP server、命令、子代理与技能。",
        "sources": [f"{DOC}/memory"],
        "anchor": "mem_memory_md_index",
        "relation": "integrates_with",
        "note": "跨工具指令共享与迁移挂到记忆文件索引。",
        "attributes": {"area": "instruction-migration", "commands": ["/init", "/import"]},
    },
    {
        "id": "doc_memory_memory_command_file_view_edit",
        "class": "MemoryFile",
        "label": "/memory 命令列出用户与项目记忆文件并支持打开新建和切换自动记忆",
        "summary": "/memory 列出 CLAUDE.md、CLAUDE.local.md 及其他用户/项目作用域记忆文件，包含尚未创建的文件；可切换自动记忆、打开自动记忆目录，选择不存在的文件先创建；GUI 编辑器可与会话并行使用，终端编辑器会接管终端直到退出。",
        "sources": [f"{DOC}/memory"],
        "anchor": "mem_auto_memory",
        "relation": "integrates_with",
        "note": "记忆文件查看编辑命令挂靠自动记忆能力。",
        "attributes": {"area": "memory-management", "command": "/memory"},
    },
    {
        "id": "doc_team_subagent_definition_reuse_scope",
        "class": "CodingAgent",
        "label": "队友可复用项目、用户、托管或插件作用域的子代理定义",
        "summary": "派生队友时可引用项目、用户、托管或插件作用域中的子代理类型，把安全评审、测试运行等角色一次定义后同时用于委派子代理和团队队友；工具等依赖队友显示模式的部分按对应规则应用。",
        "sources": [f"{DOC}/agent-teams"],
        "anchor": "team_roles_reuse",
        "relation": "integrates_with",
        "note": "子代理定义作用域补充既有队友角色复用锚点。",
        "attributes": {"area": "teammate-definition", "definition_scopes": ["project", "user", "managed", "plugin"]},
    },
    {
        "id": "doc_team_task_size_unit_deliverable",
        "class": "Capability",
        "label": "团队任务粒度：自包含交付单元、每名队友约五到六个任务",
        "summary": "团队任务过大导致队友长时间无检查点、浪费成本；过小则协调开销超过收益。合适任务是产生函数、测试文件或评审等清晰交付物的自包含单元；Lead 拆出足够任务时，每名队友保留五到六个任务，便于卡住后重新分派。",
        "sources": [f"{DOC}/agent-teams"],
        "anchor": "team_task_list",
        "relation": "integrates_with",
        "note": "任务粒度规则挂到共享任务清单流程。",
        "attributes": {"area": "task-sizing", "tasks_per_teammate_target": "5-6"},
    },
    {
        "id": "doc_tool_notebook_replace_cell_clears_outputs",
        "class": "Tool",
        "label": "NotebookEdit 替换代码单元格会清除执行计数与已保存输出",
        "summary": "NotebookEdit 替换代码单元格时，该单元格执行计数和文件内已保存输出会被清除；要恢复输出需重新运行该单元格及依赖其函数、变量的下游单元格。",
        "sources": [f"{DOC}/tools-reference"],
        "anchor": "tool_notebook_edit",
        "relation": "integrates_with",
        "note": "单元格输出清除边界挂靠 NotebookEdit 工具。",
        "attributes": {"area": "jupyter-cell-edit"},
    },
    {
        "id": "doc_tool_web_fetch_subagent_model_and_disable",
        "class": "CodingAgent",
        "label": "内置 web-fetch 子代理的调用模型、关闭条件与替代直连 WebFetch",
        "summary": "web-fetch 内置子代理接收 URL 与页面问题，调用 WebFetch 读后回答；登录 claude.ai 账户且版本满足要求时可用。网关连接、功能标志未启用或用户关闭子代理等情形下，Claude 改为直接调用 WebFetch，由后台任务所用模型读取页面。",
        "sources": [f"{DOC}/tools-reference"],
        "anchor": "tool_web_fetch",
        "relation": "integrates_with",
        "note": "WebFetch 子代理模型与关闭边界挂靠 WebFetch 工具。",
        "attributes": {"area": "web-fetch-subagent", "subagent_name": "web-fetch"},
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
