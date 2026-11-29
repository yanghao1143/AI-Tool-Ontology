#!/usr/bin/env python3
"""OpenAI parallel round 3: add Agents SDK Runner, hosted tools, state primitives, repos.

Controlled rules: TBox classes/relations only; dedupe by id/label/triple; sources official.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"
ont = json.loads(ONTO.read_text(encoding="utf-8"))

existing = {i["id"]: i for i in ont["instances"]}
rel_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

SRC_PY_DOC = "https://openai.github.io/openai-agents-python/"
SRC_PY_RUNNER = "https://openai.github.io/openai-agents-python/ref/run/"
SRC_PY_TOOLS = "https://openai.github.io/openai-agents-python/tools/"
SRC_PY_SESSIONS = "https://openai.github.io/openai-agents-python/sessions/"
SRC_PY_REPO = "https://github.com/openai/openai-agents-python"
SRC_JS_DOC = "https://openai.github.io/openai-agents-js/"
SRC_AGENTS_LAUNCH = "https://openai.com/index/new-tools-for-building-agents/"
SRC_ASSISTANTS_FAQ = "https://help.openai.com/en/articles/8550641-assistants-api-v2-faq"

new_instances = [
    {
        "id": "agent_sdk_openai_runner",
        "class": "Capability",
        "label": "Agents SDK · Runner（代理运行编排器）",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "Runner 的回合上限、钩子、错误处理、会话与 Responses 状态参数以 Agents SDK 官方文档为准。",
        "summary": "Runner 从起始 Agent 执行代理循环：调用输入、生成最终输出即终止；遇到交接则切换到新 Agent；否则执行工具调用并回到循环。支持上下文、max_turns、RunHooks、RunConfig、错误处理器、session、conversation_id 与 previous_response_id。",
        "sources": [SRC_PY_RUNNER, SRC_PY_DOC],
        "attributes": {"framework": "OpenAI Agents SDK", "runtime_loop": "agent -> final output / handoff / tool call"},
    },
    {
        "id": "tool_openai_web_search",
        "class": "Tool",
        "label": "OpenAI Web Search Tool（托管网页搜索）",
        "license_status": "official-hosted-api-tool",
        "permissions": "搜索范围、位置、内容类型与图像设置及配额以 OpenAI Responses API 与 Agents SDK 官方文档为准。",
        "summary": "WebSearchTool 是 Responses API / Agents SDK 的托管工具，让代理检索网页；支持过滤器、用户位置、搜索上下文大小、外部网页访问、文本/图像内容类型与图像结果设置。",
        "sources": [SRC_PY_TOOLS, SRC_AGENTS_LAUNCH],
        "attributes": {"hosted_by": "OpenAI Responses API", "tool_type": "web search"},
    },
    {
        "id": "tool_openai_file_search",
        "class": "Tool",
        "label": "OpenAI File Search Tool（向量库文件检索）",
        "license_status": "official-hosted-api-tool",
        "permissions": "向量库、分块、嵌入模型、结果数量与存储计费以 OpenAI 官方文档为准。",
        "summary": "FileSearchTool 从 OpenAI Vector Stores 检索相关文档片段；Assistants FAQ 记录默认 800 token 分块、400 token 重叠、text-embedding-3-large 256 维、最多 20 个片段进入上下文；支持过滤器、排序选项与结果数量上限。",
        "sources": [SRC_PY_TOOLS, SRC_ASSISTANTS_FAQ],
        "attributes": {"hosted_by": "OpenAI Responses API / Assistants API", "retrieval": "vector store RAG"},
    },
    {
        "id": "tool_openai_code_interpreter",
        "class": "Tool",
        "label": "OpenAI Code Interpreter Tool（沙箱代码执行）",
        "license_status": "official-hosted-api-tool",
        "permissions": "代码执行环境、会话计费与支持语言以 OpenAI 官方文档为准。",
        "summary": "CodeInterpreterTool 让模型在托管沙箱中生成并执行代码；Assistants API 下按会话计费，会话默认活跃一小时；第三方工具调用的执行不由 OpenAI 托管。",
        "sources": [SRC_PY_TOOLS, SRC_ASSISTANTS_FAQ],
        "attributes": {"hosted_by": "OpenAI Responses API / Assistants API", "execution": "sandboxed code session"},
    },
    {
        "id": "tool_openai_computer_use",
        "class": "Tool",
        "label": "OpenAI Computer Use Tool（计算机操作代理工具）",
        "license_status": "official-hosted-api-tool",
        "permissions": "预览模型可用性、屏幕捕获与动作执行环境以 OpenAI 官方文档为准。",
        "summary": "Computer use 工具在 Responses API 中由 CUA（Computer-Using Agent）模型驱动，把模型生成的鼠标与键盘动作转换为环境内可执行命令，用于自动化桌面与浏览器任务；属研究预览能力。",
        "sources": [SRC_AGENTS_LAUNCH],
        "attributes": {"hosted_by": "OpenAI Responses API", "capability": "screen capture, mouse and keyboard actions"},
    },
    {
        "id": "session_openai_conversation_id",
        "class": "Session",
        "label": "Responses API · conversationId（服务端对话资源）",
        "license_status": "proprietary-cloud-api-session-primitive",
        "permissions": "对话资源生命周期、跨服务共享与配额以 OpenAI Responses API 官方文档为准。",
        "summary": "conversationId 是 OpenAI 托管的服务端对话状态标识，可跨 worker 或服务共享；与 previousResponseId 互斥，适合需要命名对话资源、跨系统复用的场景；客户端管理历史时不应与 session 层重复叠加。",
        "sources": [SRC_PY_SESSIONS, SRC_PY_DOC],
        "attributes": {"state_owner": "OpenAI server-side", "exclusive_with": "previousResponseId"},
    },
    {
        "id": "session_openai_previous_response_id",
        "class": "Session",
        "label": "Responses API · previousResponseId（响应链续接原语）",
        "license_status": "proprietary-cloud-api-session-primitive",
        "permissions": "响应链 ID 有效期、上下文保留与模型可用性以 OpenAI Responses API 官方文档为准。",
        "summary": "previousResponseId 是 Responses API 最简的服务端续接原语：下一回合只传新用户输入与上一响应 ID，无需创建完整对话资源；与 conversationId 互斥。",
        "sources": [SRC_PY_SESSIONS, SRC_PY_DOC],
        "attributes": {"state_owner": "OpenAI server-side", "exclusive_with": "conversationId"},
    },
    {
        "id": "repo_openai_agents_python",
        "class": "RepositoryArtifact",
        "label": "openai/openai-agents-python 官方代码仓库",
        "license_status": "open-source-sdk-repository-verify-license",
        "permissions": "仓库源码许可证、依赖与 README 声明以 GitHub 官方仓库为准；所调用的托管模型服务条款另计。",
        "summary": "openai/openai-agents-python 是 Python Agents SDK 官方仓库，承载 Agent、Runner、工具、护栏、会话、追踪、沙箱与实时代理实现及示例；PyPI 包名 openai-agents。",
        "sources": [SRC_PY_REPO, SRC_PY_DOC],
        "attributes": {"package": "openai-agents", "language": "Python"},
    },
]

new_relations = [
    ("product_openai_agents_sdk", "exposes", "agent_sdk_openai_runner", "Agents SDK 暴露 Runner 作为代理运行编排器。"),
    ("product_openai_agents_sdk", "exposes", "tool_openai_web_search", "SDK 接入托管 Web Search 工具。"),
    ("product_openai_agents_sdk", "exposes", "tool_openai_file_search", "SDK 接入托管 File Search 工具。"),
    ("product_openai_agents_sdk", "exposes", "tool_openai_code_interpreter", "SDK 接入托管 Code Interpreter 工具。"),
    ("product_openai_agents_sdk", "exposes", "tool_openai_computer_use", "SDK 接入 Responses API Computer Use 工具。"),
    ("product_openai_agents_sdk", "integrates_with", "session_openai_conversation_id", "Runner 可挂接 conversationId 服务端对话状态。"),
    ("product_openai_agents_sdk", "integrates_with", "session_openai_previous_response_id", "Runner 可使用 previousResponseId 续接响应链。"),
    ("product_openai_agents_sdk", "documented_by", "repo_openai_agents_python", "Python Agents SDK 由官方 openai/openai-agents-python 仓库承载。"),
    ("tool_openai_web_search", "integrates_with", "proto_openai_responses", "Web Search 工具经 Responses API 调用。"),
    ("tool_openai_file_search", "integrates_with", "proto_openai_responses", "File Search 工具经 Responses API 调用。"),
    ("tool_openai_code_interpreter", "integrates_with", "proto_openai_responses", "Code Interpreter 工具经 Responses API 调用。"),
    ("tool_openai_computer_use", "integrates_with", "proto_openai_responses", "Computer Use 工具经 Responses API 调用。"),
]

added_inst, added_rel = 0, 0
for inst in new_instances:
    if inst["id"] in existing:
        continue
    ont["instances"].append(inst)
    existing[inst["id"]] = inst
    added_inst += 1

labels = {i["id"]: i["label"] for i in ont["instances"]}
rel_label_map = {r["id"]: r["label"] for r in ont["ontology"]["relation_types"]}
for src, rel, tgt, note in new_relations:
    key = (src, rel, tgt)
    if key in rel_keys:
        continue
    if src not in labels or tgt not in labels:
        raise SystemExit(f"dangling relation endpoint: {src} -> {rel} -> {tgt}")
    ont["relations"].append({
        "source_id": src,
        "source_label": labels[src],
        "relation": rel,
        "relation_label": rel_label_map.get(rel, rel.replace("_", " ")),
        "target_id": tgt,
        "target_label": labels[tgt],
        "channel_or_note": note,
    })
    rel_keys.add(key)
    added_rel += 1

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={added_inst} added_relations={added_rel}")
print(f"total_instances={len(ont['instances'])} total_relations={len(ont['relations'])}")
