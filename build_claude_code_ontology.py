#!/usr/bin/env python3
"""Build an OWL/RDF-style ontology, relation tables, and a readable report for Claude Code ecosystem."""
from __future__ import annotations

import csv
import json
from pathlib import Path
from textwrap import dedent

BASE = Path(__file__).resolve().parent
ONTOLOGY_JSON = BASE / "claude_code_ontology.json"
RELATIONS_CSV = BASE / "claude_code_relations.csv"
BOUNDARIES_CSV = BASE / "claude_code_boundaries.csv"
ONTOLOGY_MD = BASE / "Claude-Code本体模型与关系图谱.md"
OWL_TTL = BASE / "claude_code_ontology.ttl"

# -----------------------------------------------------------------------------
# 1. Ontology schema: classes, instances, attributes, relation types
# -----------------------------------------------------------------------------

ontology = {
    "namespace": "https://yanghao1143.github.io/claude-code-ontology/ontology#",
    "title": "Claude Code Ecosystem Ontology",
    "version": "1.0.0",
    "generated_at": "2026-11-28",
    "classes": [
        {
            "id": "Product",
            "label": "产品/运行形态",
            "definition": "面向用户交付的 Claude Code 交互界面或执行载体。",
        },
        {
            "id": "AgentSDK",
            "label": "代理 SDK",
            "definition": "把 Claude Code 的代理循环、工具、权限、会话等能力嵌入应用的开发库。",
        },
        {
            "id": "ClientSDK",
            "label": "模型 Client SDK",
            "definition": "直接调用 Claude API 的开发库；不自带完整代理 harness。",
        },
        {
            "id": "Protocol",
            "label": "协议/标准",
            "definition": "客户端、服务端和外部工具之间交互的规范。",
        },
        {
            "id": "SDKImplementation",
            "label": "协议 SDK 实现",
            "definition": "按协议规范提供客户端或服务端能力的编程语言实现。",
        },
        {
            "id": "CIIntegration",
            "label": "CI/自动化集成",
            "definition": "在代码托管平台或流水线中触发 Claude Code 代理完成任务的集成组件。",
        },
        {
            "id": "Capability",
            "label": "核心能力",
            "definition": "Claude Code 可执行的功能模块或行为。",
        },
        {
            "id": "SecurityBoundary",
            "label": "安全与许可边界",
            "definition": "组件之间在权限、网络、文件系统、许可证和商标上的隔离或约束。",
        },
        {
            "id": "ModelService",
            "label": "模型与托管服务",
            "definition": "Claude 模型及由 Anthropic 或云厂商提供的模型调用通道。",
        },
        {
            "id": "RepositoryArtifact",
            "label": "仓库/分发制品",
            "definition": "公开仓库、npm/PyPI 包、二进制或示例配置等可追溯制品。",
        },
    ],
    "relation_types": [
        {"id": "implements", "label": "实现", "definition": "实例实现或遵循某个类、协议或规范。"},
        {"id": "depends_on", "label": "依赖", "definition": "运行或构建时需要另一个组件提供能力或制品。"},
        {"id": "integrates_with", "label": "集成", "definition": "组件与另一组件连接，交换上下文、工具结果或任务状态。"},
        {"id": "exposes", "label": "暴露能力", "definition": "产品或 SDK 对外提供某项能力。"},
        {"id": "delegates_to", "label": "委派", "definition": "主代理把专项子任务交给子代理或 SDK/Action 执行。"},
        {"id": "connects_via", "label": "经由协议连通", "definition": "两个组件通过明确协议、传输层或接口发生交互。"},
        {"id": "constrained_by", "label": "受边界约束", "definition": "组件受到许可证、权限、网络、文件系统或商标规则约束。"},
        {"id": "bundles", "label": "捆绑", "definition": "制品中包含或调用另一专有/开源组件。"},
        {"id": "communicates_with", "label": "通信", "definition": "运行时通过 API、CLI、stdout/stdin、MCP 或网络通道交换消息。"},
    ],
}

# -----------------------------------------------------------------------------
# 2. Instances: facts kept from verified documentation/search results
# -----------------------------------------------------------------------------

instances = [
    {
        "id": "claude_code_cli",
        "class": "Product",
        "label": "Claude Code CLI",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "本地终端运行；编辑、命令、网络调用受权限模式审批或分类系统约束",
        "summary": "官方命令行代理编码工具，读取代码库、编辑文件、执行命令并协作 Git 工作流。",
        "sources": [
            "https://code.claude.com/docs/en",
            "https://www.npmjs.com/package/@anthropic-ai/claude-code",
        ],
        "attributes": {
            "surfaces": "terminal",
            "runtime_platforms": ["macOS", "Linux", "Windows"],
            "binary_model": "包装层 + 平台编译二进制；CLI 源码非开放分发",
        },
    },
    {
        "id": "claude_code_ide_extensions",
        "class": "Product",
        "label": "Claude Code IDE / Desktop / Web Surfaces",
        "license_status": "proprietary-all-rights-reserved",
        "summary": "同一 Claude Code 引擎在 IDE、桌面应用、Web 和移动端呈现的交互界面。",
        "sources": ["https://code.claude.com/docs/en", "https://code.claude.com"],
        "attributes": {
            "surfaces": ["VS Code", "JetBrains", "Desktop", "Web", "Mobile"],
            "shared_config": ["CLAUDE.md", "settings", "MCP servers"],
        },
    },
    {
        "id": "agent_sdk_python",
        "class": "AgentSDK",
        "label": "Claude Agent SDK (Python wrapper)",
        "license_status": "mixed-source-verify-license",
        "summary": "Python 包装层可按 MIT 评估；仓库捆绑或调用的 Claude Code 二进制仍为专有。",
        "sources": ["https://code.claude.com/docs/en/agent-sdk"],
        "attributes": {
            "exposed_capabilities": ["tools", "hooks", "subagents", "MCP", "permissions", "sessions", "skills", "commands", "memory", "plugins"],
            "boundary_note": "MIT 不覆盖模型服务、CLI 二进制和 Anthropic 商标。",
        },
    },
    {
        "id": "agent_sdk_typescript",
        "class": "AgentSDK",
        "label": "Claude Agent SDK (TypeScript)",
        "license_status": "proprietary-all-rights-reserved",
        "summary": "TypeScript Agent SDK 受 Anthropic Commercial Terms 约束，保留权利。",
        "sources": ["https://code.claude.com/docs/en/agent-sdk"],
        "attributes": {
            "exposed_capabilities": ["tools", "hooks", "subagents", "MCP", "permissions", "sessions", "skills", "commands", "memory", "plugins"],
        },
    },
    {
        "id": "client_sdk_python_typescript",
        "class": "ClientSDK",
        "label": "Anthropic Client SDK (Python / TypeScript)",
        "license_status": "open-source-verify-license-file",
        "summary": "直接访问 Claude API 的客户端库；工具循环通常由调用方自行实现。",
        "sources": ["https://code.claude.com/docs/en/agent-sdk"],
        "attributes": {
            "boundary_note": "Client SDK ≠ Agent SDK；不自带 Claude Code 完整代理 harness。",
        },
    },
    {
        "id": "mcp_protocol",
        "class": "Protocol",
        "label": "Model Context Protocol (MCP)",
        "license_status": "open-standard-license-transition",
        "summary": "标准化 AI 客户端与外部资源、工具、提示模板之间连接的开放协议。",
        "sources": [
            "http://raw.githubusercontent.com/modelcontextprotocol/typescript-sdk/HEAD/LICENSE",
            "https://pypi.org/project/mcp/1.7.0/",
        ],
        "attributes": {
            "transport": ["stdio", "Streamable HTTP", "HTTP+SSE legacy"],
            "objects": ["Resources", "Tools", "Prompts", "Sampling", "Roots", "Tasks"],
            "license_note": "新代码/规范贡献按 Apache-2.0；未取得再许可同意的旧代码仍为 MIT；文档（规范除外）按 CC-BY-4.0 核对。",
        },
    },
    {
        "id": "mcp_typescript_sdk",
        "class": "SDKImplementation",
        "label": "MCP TypeScript SDK",
        "license_status": "mixed-mit-apache-transition",
        "summary": "构建 MCP Server / Client 的 TS 实现，支持 stdio 与 Streamable HTTP。",
        "sources": ["https://www.npmjs.com/package/@modelcontextprotocol/sdk"],
        "attributes": {
            "sdk_lines": "v1 维护；v2 拆分为 server/client 独立包",
        },
    },
    {
        "id": "mcp_python_sdk",
        "class": "SDKImplementation",
        "label": "MCP Python SDK",
        "license_status": "mit",
        "summary": "Python MCP Server / Client 实现，要求 Python ≥ 3.10。",
        "sources": ["https://pypi.org/project/mcp/1.7.0/"],
    },
    {
        "id": "claude_code_action",
        "class": "CIIntegration",
        "label": "anthropics/claude-code-action",
        "license_status": "mit-verify-repo-license",
        "summary": "GitHub Actions 集成：响应 @claude、Issue/PR 自动化、定时维护与代码审查辅助。",
        "sources": [
            "https://code.claude.com/docs/en/github-actions",
            "https://context7.com/anthropics/claude-code-action",
        ],
        "attributes": {
            "auth_modes": ["Anthropic API Key", "Claude OAuth Token", "Bedrock", "Vertex AI", "Microsoft Foundry", "OIDC federation"],
            "permissions": ["Contents read/write", "Issues read/write", "Pull Requests read/write"],
        },
    },
    {
        "id": "model_service_claude",
        "class": "ModelService",
        "label": "Claude Model / Managed Model Channel",
        "license_status": "proprietary-model-weights-not-published",
        "summary": "Claude 模型及 API / Bedrock / Vertex / Foundry 等模型调用通道；权重不公开。",
        "sources": ["https://www.anthropic.com/claude-code"],
    },
    {
        "id": "cap_codebase_understanding",
        "class": "Capability",
        "label": "代码库理解与搜索",
        "summary": "通过代理式搜索理解项目结构、依赖和跨文件关系。",
    },
    {
        "id": "cap_multi_file_editing",
        "class": "Capability",
        "label": "跨文件修改",
        "summary": "按任务在多个文件中协调编辑，并结合测试/构建命令验证。",
    },
    {
        "id": "cap_git_workflow",
        "class": "Capability",
        "label": "Git 分支、提交与 PR 协作",
        "summary": "支持分支、提交信息、Issue/PR 协作和流水线集成。",
    },
    {
        "id": "cap_subagents",
        "class": "Capability",
        "label": "子代理编排",
        "summary": "主代理拆分专项子任务，生成子代理并汇总结果。",
    },
    {
        "id": "cap_mcp_tools",
        "class": "Capability",
        "label": "MCP 外部工具与上下文接入",
        "summary": "通过 MCP 连接数据源、工单、聊天工具和自定义内部工具。",
    },
    {
        "id": "cap_skills_hooks_memory",
        "class": "Capability",
        "label": "Skills、Hooks、Memory 与插件",
        "summary": "项目指令、自动记忆、可复用命令、生命周期钩子和插件打包。",
    },
    {
        "id": "boundary_license",
        "class": "SecurityBoundary",
        "label": "许可证与商用条款边界",
        "summary": "区分 CLI 专有、SDK 包装层开源、模型服务专有；商用前核对 Commercial/Consumer Terms。",
    },
    {
        "id": "boundary_permission_sandbox",
        "class": "SecurityBoundary",
        "label": "权限与沙箱边界",
        "summary": "权限模式、审批闸门、Bash 沙箱、文件系统与网络隔离、工作目录边界。",
    },
    {
        "id": "boundary_network",
        "class": "SecurityBoundary",
        "label": "网络与外部服务边界",
        "summary": "模型 API、云厂商通道、MCP Server、CI Runner 之间的网络调用与身份授权。",
    },
    {
        "id": "boundary_trademark",
        "class": "SecurityBoundary",
        "label": "商标与品牌边界",
        "summary": "自有产品不得命名为 Claude Code；使用官方允许的 Powered by Claude 表述。",
    },
    {
        "id": "repo_claude_code",
        "class": "RepositoryArtifact",
        "label": "anthropics/claude-code public repository",
        "license_status": "public-repo-proprietary-license",
        "summary": "公开仓库承载 README、更新记录、插件/示例、脚本、devcontainer 和 Issue Tracker；不是完整 CLI 源码分发。",
        "sources": ["https://www.npmjs.com/package/@anthropic-ai/claude-code"],
    },
    {
        "id": "npm_claude_code",
        "class": "RepositoryArtifact",
        "label": "@anthropic-ai/claude-code npm package",
        "license_status": "proprietary-package-license-file",
        "summary": "官方 npm 分发包；许可证指向仓库 LICENSE，非 MIT/Apache/GPL。",
        "sources": ["https://www.npmjs.com/package/@anthropic-ai/claude-code"],
    },
]

# -----------------------------------------------------------------------------
# 3. Relations: source -> relation -> target, with channel, boundary notes
# -----------------------------------------------------------------------------

relations = [
    # CLI and surfaces
    ("claude_code_cli", "integrates_with", "claude_code_ide_extensions", "同一引擎共享 CLAUDE.md、settings、MCP 配置"),
    ("claude_code_cli", "depends_on", "model_service_claude", "运行时调用 Claude 模型服务或云模型通道"),
    ("claude_code_cli", "connects_via", "mcp_protocol", "CLI 作为 MCP Client 连接外部工具/资源"),
    ("claude_code_cli", "exposes", "cap_codebase_understanding", "代码库结构与依赖理解"),
    ("claude_code_cli", "exposes", "cap_multi_file_editing", "跨文件协调编辑"),
    ("claude_code_cli", "exposes", "cap_git_workflow", "Git/Issue/PR 协作"),
    ("claude_code_cli", "exposes", "cap_subagents", "子代理拆分与汇总"),
    ("claude_code_cli", "exposes", "cap_mcp_tools", "外部上下文和工具接入"),
    ("claude_code_cli", "exposes", "cap_skills_hooks_memory", "Skills/Hooks/Memory/插件"),
    ("claude_code_cli", "constrained_by", "boundary_permission_sandbox", "权限审批、沙箱、目录与网络边界"),
    ("claude_code_cli", "constrained_by", "boundary_license", "专有 CLI，保留权利，受服务条款约束"),
    ("claude_code_cli", "constrained_by", "boundary_trademark", "产品命名与品牌限制"),
    ("claude_code_cli", "bundles", "repo_claude_code", "公开仓库作为文档/Issue/示例载体；不等同源码开放"),
    ("npm_claude_code", "bundles", "claude_code_cli", "npm 包包装 CLI 或平台二进制"),

    # Agent SDK
    ("agent_sdk_python", "implements", "claude_code_cli", "SDK 复用 CLI 的代理循环、工具、权限和会话能力"),
    ("agent_sdk_python", "bundles", "claude_code_cli", "Python 包装层调用或捆绑专有 CLI 二进制"),
    ("agent_sdk_python", "depends_on", "model_service_claude", "代理执行需要模型服务"),
    ("agent_sdk_python", "connects_via", "mcp_protocol", "SDK 代理可通过 MCP 接入外部工具"),
    ("agent_sdk_python", "constrained_by", "boundary_license", "MIT 仅限包装代码；二进制/模型/商标不在 MIT 范围内"),
    ("agent_sdk_typescript", "implements", "claude_code_cli", "TS SDK 提供同类代理编排能力"),
    ("agent_sdk_typescript", "bundles", "claude_code_cli", "TS SDK 运行依赖专有 CLI 能力/二进制"),
    ("agent_sdk_typescript", "depends_on", "model_service_claude", "代理执行需要模型服务"),
    ("agent_sdk_typescript", "connects_via", "mcp_protocol", "SDK 代理可通过 MCP 接入外部工具"),
    ("agent_sdk_typescript", "constrained_by", "boundary_license", "保留权利，受 Commercial Terms 约束"),

    # Client SDK
    ("client_sdk_python_typescript", "depends_on", "model_service_claude", "Client SDK 直接调用 Claude API"),
    ("client_sdk_python_typescript", "connects_via", "model_service_claude", "HTTP/API 调用模型端点"),
    ("client_sdk_python_typescript", "constrained_by", "boundary_license", "许可证以对应 Client SDK 仓库 LICENSE 为准"),

    # MCP protocol and SDKs
    ("mcp_typescript_sdk", "implements", "mcp_protocol", "TypeScript 协议实现"),
    ("mcp_python_sdk", "implements", "mcp_protocol", "Python 协议实现"),
    ("claude_code_cli", "integrates_with", "mcp_typescript_sdk", "TS 生态中通过 MCP SDK 对接工具服务"),
    ("claude_code_cli", "integrates_with", "mcp_python_sdk", "Python 生态中通过 MCP SDK 对接工具服务"),
    ("agent_sdk_python", "integrates_with", "mcp_python_sdk", "Python Agent SDK 与 Python MCP SDK 协同"),
    ("agent_sdk_typescript", "integrates_with", "mcp_typescript_sdk", "TS Agent SDK 与 TS MCP SDK 协同"),

    # CI action
    ("claude_code_action", "delegates_to", "claude_code_cli", "Action 在 Runner 上驱动 Claude Code CLI/代理执行任务"),
    ("claude_code_action", "depends_on", "model_service_claude", "流水线中调用 Anthropic 或云厂商模型通道"),
    ("claude_code_action", "connects_via", "mcp_protocol", "代理任务可通过 MCP 接入外部工具"),
    ("claude_code_action", "constrained_by", "boundary_permission_sandbox", "GitHub 仓库权限、触发用户身份、机器人限制"),
    ("claude_code_action", "constrained_by", "boundary_network", "Runner 到 API / 云厂商端点的网络与身份联邦"),
    ("claude_code_action", "integrates_with", "repo_claude_code", "官方仓库提供示例、文档和配置参考"),

    # Boundary relations
    ("boundary_license", "constrained_by", "boundary_trademark", "许可证边界与品牌边界共同约束产品集成方式"),
    ("boundary_permission_sandbox", "constrained_by", "boundary_network", "本地/CI 权限闸门限制网络访问范围"),
]

boundaries = [
    {
        "boundary_id": "B01",
        "name": "CLI 源码与二进制边界",
        "left": "anthropics/claude-code 公开仓库、npm 包装层",
        "right": "Claude Code CLI 编译二进制 / 专有运行逻辑",
        "rule": "公开仓库可读、可提 Issue；不能假定获得 Fork、修改、再分发权利。",
        "risk": "把公开仓库误判为开源源码；复制历史泄露片段到自有项目。",
    },
    {
        "boundary_id": "B02",
        "name": "Agent SDK 包装层与专有二进制边界",
        "left": "Python/TypeScript Agent SDK 仓库包装代码",
        "right": "Claude Code CLI 二进制、模型服务、Anthropic 商标",
        "rule": "SDK 包装层许可证不得自动扩展到捆绑二进制、模型服务和品牌元素。",
        "risk": "将 MIT 包装层许可误认为整个 Agent 栈可自由商用和再分发。",
    },
    {
        "boundary_id": "B03",
        "name": "Agent SDK 与 Client SDK 边界",
        "left": "Agent SDK：代理循环、工具、权限、会话、子代理、MCP",
        "right": "Client SDK：直接 Claude API 访问；工具循环由调用方实现",
        "rule": "选择架构时不能用 Client SDK 替代完整 Agent harness。",
        "risk": "低估代理编排、上下文管理和权限闸门的自研成本。",
    },
    {
        "boundary_id": "B04",
        "name": "MCP 客户端与外部工具边界",
        "left": "Claude Code / Agent SDK 作为 MCP Client",
        "right": "MCP Server、外部数据源、内部工单或自定义工具",
        "rule": "通过 Resources/Tools/Prompts 等标准对象交换上下文与动作；权限和敏感数据由双方策略控制。",
        "risk": "过度授权 MCP Server 访问仓库密钥、用户隐私或生产系统。",
    },
    {
        "boundary_id": "B05",
        "name": "CI Runner 与模型服务边界",
        "left": "GitHub Runner / 自托管 Runner、仓库权限、触发用户身份",
        "right": "Anthropic API、Bedrock、Vertex AI、Foundry 模型端点",
        "rule": "按最小权限授予仓库读写；API Key/OAuth/身份联邦按所选认证方式保管；限制机器人触发循环。",
        "risk": "泄漏静态密钥；机器人循环触发；CI 任务越权改代码或评论。",
    },
    {
        "boundary_id": "B06",
        "name": "模型权重与可自托管边界",
        "left": "Claude Code CLI、SDK、Action、MCP 等应用层组件",
        "right": "Claude 模型权重与托管模型服务",
        "rule": "模型权重未公开；Claude Code 不能脱离模型 API 或合规模型通道完全自托管。",
        "risk": "规划纯本地离线部署时忽略模型授权和网络依赖。",
    },
    {
        "boundary_id": "B07",
        "name": "许可证过渡边界（MCP）",
        "left": "历史 MIT 代码与旧 SDK 版本",
        "right": "新 Apache-2.0 代码、规范贡献、CC-BY-4.0 文档",
        "rule": "未取得再许可同意的旧代码仍保留 MIT；新增贡献按项目 LICENSE 过渡规则处理。",
        "risk": "混用许可证导致依赖审计错误或再分发不合规。",
    },
]

# -----------------------------------------------------------------------------
# 4. Derived relation chain / connectivity paths
# -----------------------------------------------------------------------------

def label(inst_id: str) -> str:
    for inst in instances:
        if inst["id"] == inst_id:
            return inst["label"]
    return inst_id

def rel_label(rel_id: str) -> str:
    for rel in ontology["relation_types"]:
        if rel["id"] == rel_id:
            return rel["label"]
    return rel_id

# Write JSON ontology (merge with any incremental instances/relations/boundaries already on disk)
import pathlib as _pl
_disk = _pl.Path("claude_code_ontology.json")
if _disk.exists():
    try:
        _prev = json.loads(_disk.read_text(encoding="utf-8"))
        _prev_inst = {i["id"]: i for i in _prev.get("instances", [])}
        _prev_rel = {(r["source_id"], r["relation"], r["target_id"]): r for r in _prev.get("relations", []) if isinstance(r, dict)}
        for _i in instances:
            if _i["id"] not in _prev_inst:
                _prev_inst[_i["id"]] = _i
        for _r in relations:
            _key = (_r[0], _r[1], _r[2])
            if _key not in _prev_rel:
                _prev_rel[_key] = {"source_id": _r[0], "relation": _r[1], "relation_label": _r[1].replace("_", " "), "target_id": _r[2], "target_label": label(_r[2]), "source_label": label(_r[0]), "channel_or_note": _r[3]}
        instances = list(_prev_inst.values())
        relations = list(_prev_rel.values())
        prev_boundaries = {b["boundary_id"] for b in _prev.get("boundaries", [])}
        boundaries = [b for b in boundaries if b["boundary_id"] not in prev_boundaries] + _prev.get("boundaries", [])
    except Exception:
        pass

ONTOLOGY_JSON.write_text(
    json.dumps(
        {"ontology": ontology, "instances": instances, "relations": relations, "boundaries": boundaries},
        ensure_ascii=False,
        indent=2,
    ),
    encoding="utf-8",
)

# Write relation CSV
with RELATIONS_CSV.open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["source_id", "source_label", "relation", "relation_label", "target_id", "target_label", "channel_or_note"])
    for r in relations:
        writer.writerow([r["source_id"], r["source_label"], r["relation"], rel_label(r["relation"]), r["target_id"], r["target_label"], r["channel_or_note"]])

# Write boundary CSV
with BOUNDARIES_CSV.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(boundaries[0].keys()))
    writer.writeheader()
    writer.writerows(boundaries)

# Write OTTL (simple RDF/Turtle serialization)
def ttl_escape(value):
    text = str(value if value is not None else "")
    return text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")

ttl_lines = [
    "@prefix : <https://yanghao1143.github.io/claude-code-ontology/ontology#> .",
    "@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .",
    "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .",
    "",
]
for cls in ontology["classes"]:
    ttl_lines += [
        f":{cls['id']} a rdfs:Class ;",
        f"    rdfs:label \"{ttl_escape(cls['label'])}\" ;",
        f"    rdfs:comment \"{ttl_escape(cls['definition'])}\" .",
        "",
    ]
for inst in instances:
    ttl_lines += [
        f":{inst['id']} a :{inst['class']} ;",
        f"    rdfs:label \"{ttl_escape(inst['label'])}\" ;",
        f"    rdfs:comment \"{ttl_escape(inst.get('summary', ''))}\" ;",
        f"    :licenseStatus \"{ttl_escape(inst.get('license_status', ''))}\" .",
        "",
    ]
for r in relations:
    ttl_lines += [
        f":{r['source_id']} :{r['relation']} :{r['target_id']} ;",
        f"    :relationNote \"{ttl_escape(r['channel_or_note'])}\" .",
        "",
    ]
OWL_TTL.write_text("\n".join(ttl_lines), encoding="utf-8")

# Markdown report
class_by_id = {c["id"]: c for c in ontology["classes"]}
# 兜底：实例中出现但静态清单未登记的类，补默认标签，避免 KeyError
for _inst in instances:
    class_by_id.setdefault(_inst["class"], {"id": _inst["class"], "label": _inst["class"], "definition": ""})
report = []
report.append("# Claude Code 本体模型、关系图谱与边界说明")
report.append("")
report.append("> 目的：把 Claude Code 官方产品、SDK、MCP 协议与 SDK、CI Action、模型服务和安全边界建模为可查询本体；明确“谁实现谁、谁依赖谁、通过什么协议连通、界限在哪里”。")
report.append("")
report.append("## 1. 本体顶层结构")
report.append("")
report.append("| 类 ID | 类名 | 定义 |")
report.append("| --- | --- | --- |")
for cls in ontology["classes"]:
    report.append(f"| {cls['id']} | {cls['label']} | {cls['definition']} |")
report.append("")
report.append("## 2. 实例清单（组件 / 制品 / 能力 / 边界）")
report.append("")
report.append("| ID | 类 | 名称 | 许可证状态 | 摘要 |")
report.append("| --- | --- | --- | --- | --- |")
for inst in instances:
    report.append(
        f"| {inst['id']} | {class_by_id[inst['class']]['label']} | {inst['label']} | {inst.get('license_status', '')} | {inst.get('summary', '').replace('|', '/')} |"
    )
report.append("")
report.append("## 3. 关系表：组件如何连通")
report.append("")
report.append("| 源组件 | 关系 | 目标组件 | 连通通道 / 说明 |")
report.append("| --- | --- | --- | --- |")
for r in relations:
    report.append(f"| {r['source_label']} | {rel_label(r['relation'])} | {r['target_label']} | {r['channel_or_note']} |")
report.append("")
report.append("## 4. 边界情况：隔离点、许可证与风险")
report.append("")
report.append("| 边界 ID | 边界名称 | 左侧 | 右侧 | 规则 | 风险 |")
report.append("| --- | --- | --- | --- | --- | --- |")
for b in boundaries:
    report.append(
        f"| {b['boundary_id']} | {b['name']} | {b['left']} | {b['right']} | {b['rule']} | {b['risk']} |"
    )
report.append("")
report.append("## 5. 核心连通链路（可读路径）")
report.append("")
chain_paths = [
    ("Claude Code CLI", "调用", "Claude 模型服务 / Bedrock / Vertex / Foundry"),
    ("CLI / Agent SDK", "经由", "MCP 协议", "连接 MCP Server、外部数据源和内部工具"),
    ("Agent SDK", "复用", "CLI 代理循环、工具、权限、会话、子代理、MCP、Skills/Hooks/Memory/插件"),
    ("GitHub Action", "在 Runner 上委派", "CLI 代理", "处理 Issue/PR 评论、定时维护、代码审查辅助"),
    ("Client SDK", "直接访问", "Claude API", "不自带完整 Agent harness，工具循环需自研"),
]
for item in chain_paths:
    report.append(f"- {' → '.join(item)}")
report.append("")
report.append("## 6. 许可证核查口径（必须逐项落到仓库 LICENSE）")
report.append("")
report.append("1. **Claude Code CLI / 客户端界面**：专有、保留全部权利；公开仓库不等于开源源码。")
report.append("2. **Agent SDK Python**：包装源码可按 MIT 评估；捆绑/调用的 CLI 二进制和模型服务仍专有。")
report.append("3. **Agent SDK TypeScript**：保留权利，受 Anthropic Commercial Terms 约束。")
report.append("4. **Client SDK**：直接访问 Claude API；许可证以各自官方仓库 LICENSE 为准，不要与 Agent SDK 混同。")
report.append("5. **MCP 协议与 SDK**：开放标准；许可证处于 MIT → Apache-2.0 过渡，旧代码、新代码、文档分别核对。")
report.append("6. **GitHub Action**：第三方索引标注 MIT；落地前必须打开仓库 LICENSE 复核，并检查 Action 捆绑的 CLI 条款。")
report.append("")
report.append("## 7. 导出文件")
report.append("")
report.append("| 文件 | 用途 |")
report.append("| --- | --- |")
report.append("| `claude_code_ontology.json` | 机器可读本体：类、实例、属性、关系、边界 |")
report.append("| `claude_code_relations.csv` | 组件关系表，可导入表格 / 图数据库 |")
report.append("| `claude_code_boundaries.csv` | 边界规则、左右两侧与风险清单 |")
report.append("| `claude_code_ontology.ttl` | Turtle/RDF 风格本体序列化，可供知识图谱工具读取 |")
report.append("")
report.append("## 8. 可继续扩展的本体维度")
report.append("")
report.append("- **版本维度**：CLI、Agent SDK、MCP SDK、Action 的版本号、发布日期、变更日志、兼容性。")
report.append("- **工具调用维度**：Read/Write/Edit/Bash/Web Search、Hooks、Subagent、MCP Tool、权限闸门。")
report.append("- **部署维度**：本地终端、IDE、桌面、Web、CI Runner、云模型通道；网络入站/出站与身份认证。")
report.append("- **Rust/TS/React 对标维度**：若用于自研平台，可增加“模型无关开源编码代理”对照类，与 Claude Code 专有边界分开建模。")

ONTOLOGY_MD.write_text("\n".join(report), encoding="utf-8")

print("Generated:")
for p in [ONTOLOGY_MD, ONTOLOGY_JSON, RELATIONS_CSV, BOUNDARIES_CSV, OWL_TTL]:
    print("-", p)
