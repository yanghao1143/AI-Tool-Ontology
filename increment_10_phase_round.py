#!/usr/bin/env python3
"""10-minute phase: controlled, deduplicated addition of official-document concepts.

Reads the latest ABox, rejects duplicate IDs and triples, attaches every new
instance to an existing anchor, and writes only the formal JSON. Build, reasoner,
formal RDF, Wiki and static-query regeneration are handled by the phase runner.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

MEMORY = "https://code.claude.com/docs/en/memory"
MCP = "https://code.claude.com/docs/en/mcp"
TOOLS = "https://code.claude.com/docs/en/tools-reference"

# id, class, label, license, summary, source, anchor, relation, note
NEW: list[tuple[str, str, str, str, str, list[str], str, str, str]] = [
    (
        "mem_managed_claude_md_content_key",
        "MemoryFile",
        "托管 CLAUDE.md：managed-settings.json 的 claudeMd 内容键",
        "configuration-documentation",
        "managed-settings.json 的 claudeMd 键可直接写入组织级指令，无需单独部署系统路径 CLAUDE.md；该内容只在托管/策略设置中生效，用户、项目或本地设置中的同名键无效。",
        [MEMORY],
        "mem_policy_scope_file",
        "integrates_with",
        "托管内容键与系统路径托管文件同属组织级指令作用域；不记录组织内部策略文本。",
    ),
    (
        "mem_claude_md_excludes_globs",
        "MemoryFile",
        "claudeMdExcludes：按绝对路径 glob 跳过祖先 CLAUDE.md",
        "official-document-derived-entry",
        "claudeMdExcludes 以路径或 glob 模式跳过大型 monorepo 中无关的祖先 CLAUDE.md；模式按绝对路径匹配，可在用户、项目、本地或托管层配置，数组跨层合并；不能排除托管 CLAUDE.md。",
        [MEMORY],
        "mem_claude_md",
        "constrained_by",
        "排除规则是指令加载边界；被排除文件本身仍属公开文档描述的项目指令机制。",
    ),
    (
        "mem_at_path_import_depth",
        "MemoryFile",
        "@path 导入语法：递归引用最多四跳",
        "official-document-derived-entry",
        "CLAUDE.md 用 @path/to/import 导入附加文件；相对路径按引用文件解析而非工作目录，导入文件可递归引用，最大深度为四跳；含空格路径需反斜杠转义，引号包裹路径不会被导入。",
        [MEMORY],
        "mem_symlink_import",
        "integrates_with",
        "导入深度与路径解析规则挂载到既有 CLAUDE.md/AGENTS.md 引用边界。",
    ),
    (
        "mcp_resource_uri_mention",
        "Capability",
        "MCP 资源 @ 提及格式：@server:protocol://resource/path",
        "mcp-integration-tool",
        "连接的 MCP Server 资源可在提示中用 @ 提及；具体资源格式为 @server:protocol://resource/path，例如 @github:issue://123；claude -p 运行时资源提及保持纯文本。",
        [MCP],
        "tool_mcp_resources",
        "integrates_with",
        "资源 URI 提及属于 MCP 资源接入能力，不把资源内容或第三方服务条款写入本体。",
    ),
    (
        "mcp_resource_multiple_references",
        "Capability",
        "单条提示引用多个 MCP 资源",
        "mcp-integration-tool",
        "一条提示可以同时引用多个 MCP 资源，例如比较 @postgres:schema://users 与 @docs:file://database/user-model；资源列表与读取仍由既有 MCP 资源工具处理。",
        [MCP],
        "mcp_resource_uri_mention",
        "integrates_with",
        "多资源引用挂载到资源 URI 提及格式；不推断资源之间的排名或兼容性。",
    ),
    (
        "mcp_prompt_command_entry",
        "Capability",
        "MCP Prompt 暴露为 /servername:promptname 命令",
        "mcp-integration-tool",
        "MCP Server 暴露的 Prompt 在命令列表中显示为 /servername:promptname (MCP)；也可输入 /mcp__servername__promptname 执行；保留服务器名 anthropic-skills 的 Prompt 不显示。",
        [MCP],
        "tool_skill_exec",
        "integrates_with",
        "MCP Prompt 命令与技能执行入口相关，但 Prompt 不等于 Skill；二者分别建模。",
    ),
    (
        "mcp_task_poll_ttl_status_fields",
        "IntegrationArtifact",
        "MCP Tasks：ttlMs、pollIntervalMs 与 statusMessage 任务字段",
        "configuration-documentation",
        "长任务 tools/call 结果携带 taskId、status、createdAt、lastUpdatedAt、ttlMs；pollIntervalMs 为 tasks/get 轮询间隔，statusMessage 展示最新任务状态；ttlMs 可为 null，Claude 不会仅因 ttlMs 过期丢弃任务。",
        [MCP],
        "doc_mcp_server_task_extension",
        "integrates_with",
        "任务字段挂载到既有 MCP Tasks 扩展；字段语义来自官方 MCP Tasks 文档与 Claude Code MCP 页面。",
    ),
    (
        "tool_notebook_edit_cell_modes",
        "Tool",
        "NotebookEdit：replace / insert / delete 与 cell_id 定位",
        "built-in-tool",
        "NotebookEdit 按 cell_id 逐单元格修改 Jupyter Notebook：replace 覆盖单元格源码（默认），insert 在目标后新增单元格且无 cell_id 时置于开头，delete 删除目标单元格；insert 需要 code 或 markdown 单元格类型。",
        [TOOLS],
        "tool_notebook_edit",
        "integrates_with",
        "编辑模式与定位字段属于 NotebookEdit 工具行为；不跨 Notebook 做普通字符串替换。",
    ),
    (
        "tool_lsp_navigation_actions",
        "Tool",
        "LSP 代码智能：定义、引用、类型、符号、实现与调用层级",
        "capability-derived",
        "LSP 工具除类型错误和警告外，可直接导航：跳转符号定义、查找全部引用、获取位置类型信息、列出文件符号、按名称搜索工作区符号、查找接口实现、追踪调用层级；云会话不启动插件语言服务器。",
        [TOOLS],
        "tool_lsp",
        "integrates_with",
        "导航动作挂载到既有 LSP 工具；语言服务器二进制由插件配置并由用户安装。",
    ),
    (
        "tool_monitor_ws_subprotocols",
        "Channel",
        "Monitor WebSocket：protocols 子协议握手字段",
        "capability-derived",
        "Monitor 的 WebSocket 源使用 ws 输入替代 command；protocols 字段列出握手期间提供的 WebSocket 子协议名，每项必须是合法子协议 token，且列表不得重复。",
        [TOOLS],
        "tool_monitor",
        "connects_via",
        "子协议字段经由 WebSocket 通道；凭证不得嵌入 ws/wss URL。",
    ),
    (
        "tool_monitor_ws_binary_frame_boundary",
        "SecurityBoundary",
        "Monitor WebSocket：二进制帧不透传，仅占位提示",
        "capability-derived",
        "WebSocket 文本消息逐行成为事件；二进制消息不透传，Claude 收到类似 [binary frame, 512 bytes] 的占位行；超过 1 MiB 的消息结束监控，socket 关闭时监控结束并收到关闭码。",
        [TOOLS],
        "tool_monitor_ws_subprotocols",
        "constrained_by",
        "二进制帧与大小限制属于监控通道边界；不记录帧载荷、密钥或内部协议实现。",
    ),
]


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    instances = {item["id"]: item for item in data["instances"]}
    relations = {
        (item["source_id"], item["relation"], item["target_id"]): item
        for item in data["relations"]
    }

    added_instances = 0
    added_relations = 0
    relation_labels = {item["id"]: item["label"] for item in data["ontology"]["relation_types"]}

    for instance_id, class_id, label, license_status, summary, sources, anchor, relation, note in NEW:
        if instance_id in instances:
            continue
        if anchor not in instances:
            raise SystemExit(f"missing anchor {anchor} for {instance_id}")

        instance = {
            "id": instance_id,
            "class": class_id,
            "label": label,
            "license_status": license_status,
            "summary": summary,
            "sources": sources,
            "attributes": {
                "origin": "official-public-docs",
                "topic": instance_id,
                "anchor": anchor,
            },
        }
        instances[instance_id] = instance
        added_instances += 1

        class_triple = ("class:" + class_id, "instance_of", instance_id)
        if class_triple not in relations:
            data["relations"].append(
                {
                    "source_id": "class:" + class_id,
                    "source_label": class_id,
                    "relation": "instance_of",
                    "relation_label": "instance of",
                    "target_id": instance_id,
                    "target_label": label,
                    "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
                }
            )
            relations[class_triple] = data["relations"][-1]
            added_relations += 1

        business_triple = (instance_id, relation, anchor)
        if business_triple in relations:
            continue
        anchor_instance = instances[anchor]
        data["relations"].append(
            {
                "source_id": instance_id,
                "source_label": label,
                "relation": relation,
                "relation_label": relation_labels.get(relation, relation),
                "target_id": anchor,
                "target_label": anchor_instance["label"],
                "channel_or_note": note,
            }
        )
        relations[business_triple] = data["relations"][-1]
        added_relations += 1

    data["instances"] = list(instances.values())
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"added instances={added_instances} relations={added_relations} "
        f"total instances={len(data['instances'])} relations={len(data['relations'])} "
        f"boundaries={len(data['boundaries'])}"
    )


if __name__ == "__main__":
    main()
