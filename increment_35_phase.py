#!/usr/bin/env python3
"""35-minute phase: append verified official-document concepts not already on disk."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

SUBAGENTS = "https://code.claude.com/docs/en/subagents"
TOOLS_REF = "https://code.claude.com/docs/en/tools-reference"

new_instances = [
    {
        "id": "sa_auto_compact_window_field",
        "class": "Capability",
        "label": "子代理 autoCompactWindow 前置字段（100k–1M tokens）",
        "license_status": "configuration-documentation",
        "summary": "官方子代理文档：autoCompactWindow 在子代理 frontmatter 中单独降低该代理的自动压缩窗口，取值范围为 100000 到 1000000 tokens；该字段要求 Claude Code v2.1.296 或更高版本。它只作用于子代理自身，不替代会话级 modelSettings.autoCompactWindow。",
        "sources": [SUBAGENTS],
        "attributes": {"area": "subagent-frontmatter", "doc_concept": "autoCompactWindow"},
    },
    {
        "id": "sa_initial_prompt_field",
        "class": "Capability",
        "label": "子代理 prompt / initialPrompt 定义输入字段",
        "license_status": "configuration-documentation",
        "summary": "官方子代理文档：Markdown 正文对应 CLI JSON 定义中的 prompt；frontmatter 字段清单另列 initialPrompt。CLI 临时定义的 prompt 可为空；空 prompt 且无 memory 的 --agent 主会话不改写系统提示。空 prompt 支持要求 v2.1.281 或更高版本。",
        "sources": [SUBAGENTS],
        "attributes": {"area": "subagent-definition", "doc_concept": "prompt-initialPrompt"},
    },
    {
        "id": "sa_description_startup_token_warning",
        "class": "Capability",
        "label": "子代理 description 合并超 15k tokens 启动警告",
        "license_status": "configuration-documentation",
        "summary": "官方子代理文档：除内置代理外，各子代理 description 合并超过 15,000 tokens 时，Claude Code 在启动时展示包含总 token 数的警告。处理方式是缩短 description，把细节移入仅在该子代理运行时加载的系统提示。",
        "sources": [SUBAGENTS],
        "attributes": {"area": "subagent-context", "doc_concept": "description-token-warning"},
    },
    {
        "id": "tool_web_fetch_content_negotiation_headers",
        "class": "Tool",
        "label": "WebFetch 请求头：Claude-User UA 与 Markdown Accept",
        "license_status": "configuration-documentation",
        "summary": "官方工具参考：WebFetch 发出的 User-Agent 头以 Claude-User 开头，Accept 头偏好 Markdown 而非 HTML；支持内容协商的服务端可直接返回 Markdown。该条目只记录公开请求头行为，不包含抓取内容、凭证或内部网络实现。",
        "sources": [TOOLS_REF],
        "attributes": {"area": "tool-webfetch", "doc_concept": "request-headers"},
    },
    {
        "id": "tool_web_search_domain_scope",
        "class": "Tool",
        "label": "WebSearch 单次八次检索与 allowed/blocked 域名范围",
        "license_status": "configuration-documentation",
        "summary": "官方工具参考：单次 WebSearch 最多向后端发起八次搜索；可用 allowed_domains 限定主机、blocked_domains 排除主机，两类清单不能在同一次调用中合并。搜索后端本身不可配置；要使用其他搜索提供商，需接入对应 MCP 服务器暴露的搜索工具。",
        "sources": [TOOLS_REF],
        "attributes": {"area": "tool-websearch", "doc_concept": "domain-scope-and-search-limit"},
    },
    {
        "id": "cli_agents_json_file_definition",
        "class": "Capability",
        "label": "--agents 非交互 JSON 文件路径与空 prompt 定义",
        "license_status": "configuration-documentation",
        "summary": "官方子代理文档：非交互模式 --agents 除内联 JSON 外还接受 JSON 文件路径，用于承载过大的代理定义；交互式会话拒绝文件路径，文件形式要求 v2.1.281 或更高版本。CLI 定义只存在于当前会话，不会写入磁盘。",
        "sources": [SUBAGENTS],
        "attributes": {"area": "cli-subagent", "doc_concept": "agents-json-file"},
    },
    {
        "id": "plugin_subagent_ignored_config_fields",
        "class": "Plugin",
        "label": "插件子代理忽略 hooks / mcpServers / permissionMode",
        "license_status": "configuration-documentation",
        "summary": "官方子代理文档：出于安全原因，插件子代理不支持 hooks、mcpServers 与 permissionMode，加载时这些字段被忽略。需要这些能力时，应把代理文件复制到 .claude/agents 或 ~/.claude/agents；插件级能力则应放入插件 hooks/hooks.json 与 .mcp.json。",
        "sources": [SUBAGENTS],
        "attributes": {"area": "plugin-subagent", "doc_concept": "restricted-fields"},
    },
]

new_relations = [
    ("sa_auto_compact_window_field", "integrates_with", "sa_agent_definition", "压缩窗口字段属于子代理定义前置配置"),
    ("sa_auto_compact_window_field", "integrates_with", "session_compact", "字段作用于子代理运行时自动压缩机制"),
    ("sa_initial_prompt_field", "integrates_with", "sa_agent_definition", "prompt/initialPrompt 是代理定义的输入字段"),
    ("sa_initial_prompt_field", "integrates_with", "cli_subprocess_mode", "CLI JSON 定义与空 prompt 语义用于非交互代理配置"),
    ("sa_description_startup_token_warning", "integrates_with", "sa_agent_definition", "警告依据子代理 description 字段计算"),
    ("sa_description_startup_token_warning", "integrates_with", "cap_subagents", "description 预算约束主代理拆分与子代理编排"),
    ("tool_web_fetch_content_negotiation_headers", "integrates_with", "tool_web_fetch", "请求头行为隶属于 WebFetch 工具"),
    ("tool_web_fetch_content_negotiation_headers", "constrained_by", "boundary_network", "外部 HTTP 请求边界只记录公开头语义，不记录内部凭证"),
    ("tool_web_search_domain_scope", "integrates_with", "tool_web_search", "域名清单与检索次数限制隶属于 WebSearch 工具"),
    ("tool_web_search_domain_scope", "integrates_with", "cap_mcp_tools", "更换搜索提供商的替代路径是外接 MCP 搜索工具"),
    ("cli_agents_json_file_definition", "integrates_with", "sa_scope", "CLI 临时定义对应不落盘的会话级子代理作用域"),
    ("cli_agents_json_file_definition", "integrates_with", "sa_agent_definition", "JSON 文件承载与内联定义相同的代理字段结构"),
    ("cli_agents_json_file_definition", "integrates_with", "cli_subprocess_mode", "文件路径形式仅在非交互 CLI 运行方式下接受"),
    ("plugin_subagent_ignored_config_fields", "integrates_with", "plugin_bundle", "受限字段规则属于插件打包与加载边界"),
    ("plugin_subagent_ignored_config_fields", "integrates_with", "sa_scope", "规则限定插件来源子代理与其他用户/项目代理作用域"),
    ("plugin_subagent_ignored_config_fields", "integrates_with", "sa_agent_definition", "被忽略字段与允许配置的代理定义字段形成边界"),
]

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing_instances = {item["id"]: item for item in data["instances"]}
existing_relations = {
    (rel["source_id"], rel["relation"], rel["target_id"]): rel for rel in data["relations"]
}

added_instances = []
for instance in new_instances:
    if instance["id"] in existing_instances:
        continue
    data["instances"].append(instance)
    existing_instances[instance["id"]] = instance
    added_instances.append(instance["id"])

label_cache = {item["id"]: item["label"] for item in data["instances"]}
added_relations = []
for source, relation, target, note in new_relations:
    key = (source, relation, target)
    if key in existing_relations:
        continue
    if source not in label_cache or target not in label_cache:
        raise ValueError(f"dangling relation endpoint: {key}")
    relation_label = relation.replace("_", " ")
    record = {
        "source_id": source,
        "relation": relation,
        "relation_label": relation_label,
        "target_id": target,
        "target_label": label_cache[target],
        "source_label": label_cache[source],
        "channel_or_note": note,
    }
    data["relations"].append(record)
    existing_relations[key] = record
    added_relations.append(key)

ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={len(added_instances)} {added_instances}")
print(f"added_relations={len(added_relations)}")
print(f"total instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")
