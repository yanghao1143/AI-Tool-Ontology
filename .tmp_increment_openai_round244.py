import json
from pathlib import Path

root = Path(__file__).resolve().parent
path = root / "claude_code_ontology.json"
ontology = json.loads(path.read_text(encoding="utf-8"))

existing_ids = {i["id"] for i in ontology["instances"]}
existing_rels = {
    (r["source_id"], r["relation"], r["target_id"]) for r in ontology["relations"]
}

new_instances = [
    {
        "id": "ci_openai_codex_action",
        "class": "CIIntegration",
        "label": "openai/codex-action GitHub Actions 流水线集成",
        "license_status": "apache-2.0-verify-repository-license",
        "permissions": "源码仓库 LICENSE 与 README 为准；GitHub Actions 密钥、模型调用和 Responses API 服务条款不在开源源码许可证覆盖范围内。",
        "summary": "OpenAI 官方 Codex GitHub Action：在 GitHub Actions 工作流中安装 Codex CLI，并配置通往 Responses API 的安全代理；提供权限配置、模型、推理强度与 runner 安全策略输入。OpenAI API 密钥必须由工作流通过 Actions secret 提供，节点不记录密钥值。",
        "sources": [
            "https://github.com/openai/codex-action",
            "https://github.com/openai/codex-action/blob/main/README.md",
        ],
        "attributes": {
            "action": "openai/codex-action",
            "runtime": "GitHub Actions",
            "license": "Apache-2.0",
        },
    },
    {
        "id": "repo_openai_codex_action",
        "class": "RepositoryArtifact",
        "label": "openai/codex-action 官方 GitHub Action 源码仓库",
        "license_status": "apache-2.0-verify-repository-license",
        "summary": "Codex Action 的官方源码仓库，README 记录工作流示例、输入项、权限剖面、安全策略和 runner 操作系统边界；仓库源码许可证为 Apache License 2.0。",
        "sources": [
            "https://github.com/openai/codex-action",
            "https://github.com/openai/codex-action/blob/main/README.md",
        ],
        "attributes": {
            "repository_license": "Apache-2.0",
            "artifact_kind": "github-action-source-repository",
        },
    },
    {
        "id": "product_openai_codex_security",
        "class": "Product",
        "label": "OpenAI Codex Security 漏洞扫描与修复产品（CLI / TypeScript SDK / 自动化工作流）",
        "license_status": "mixed-product-verify-official-terms",
        "permissions": "CLI/SDK 源码以官方仓库 LICENSE 为准；Codex Security Cloud、账号访问层级、 findings 存储与云端发布边界按 OpenAI 官方商业条款单独标注。",
        "summary": "Codex Security 用于发现、调查并修复代码漏洞：可在 Codex 会话中使用安全工作流，也可通过 @openai/codex-security CLI、TypeScript SDK 和自动化/GitHub Action 扫描仓库、选定路径或 Git 变更，校验候选发现、生成补丁并验证修复。",
        "sources": [
            "https://github.com/openai/codex-security",
            "https://github.com/openai/codex-security/blob/main/README.md",
        ],
        "attributes": {
            "surface": "cli-sdk-automation",
            "package": "@openai/codex-security",
            "license": "Apache-2.0 source; cloud service terms separate",
        },
    },
    {
        "id": "sdk_openai_codex_security_typescript",
        "class": "ClientSDK",
        "label": "Codex Security TypeScript SDK（`@openai/codex-security`）",
        "license_status": "apache-2.0-verify-repository-license",
        "summary": "Codex Security 的官方 TypeScript 自动化 SDK，导出 CodexSecurity 客户端，用于在自动化流程中发起扫描、读取云端发现并接入安全修复工作流；SDK 源码许可证与托管云服务条款分开。",
        "sources": [
            "https://github.com/openai/codex-security",
            "https://github.com/openai/codex-security/blob/main/README.md",
        ],
        "attributes": {
            "package": "@openai/codex-security",
            "runtime": "TypeScript / Node.js",
            "license": "Apache-2.0",
        },
    },
    {
        "id": "repo_openai_codex_security",
        "class": "RepositoryArtifact",
        "label": "openai/codex-security 官方 CLI、TypeScript SDK 与 Action 源码仓库",
        "license_status": "apache-2.0-verify-repository-license",
        "summary": "Codex Security 官方源码仓库，承载 CLI、TypeScript SDK、安全工作流文档、扫描/发现状态存储与 GitHub Action 自动化；仓库源码许可证为 Apache License 2.0。",
        "sources": [
            "https://github.com/openai/codex-security",
            "https://github.com/openai/codex-security/blob/main/README.md",
        ],
        "attributes": {
            "repository_license": "Apache-2.0",
            "artifact_kind": "cli-sdk-source-repository",
        },
    },
    {
        "id": "tool_openai_mcp_tunnel_client",
        "class": "Tool",
        "label": "OpenAI Secure MCP Tunnel 客户侧隧道客户端（CLI / Go SDK）",
        "license_status": "apache-2.0-verify-repository-license",
        "summary": "客户侧运行的 Secure MCP Tunnel 客户端，部署在私有或 localhost MCP 服务器旁边；经 OpenAI 托管的 MCP 隧道端点连接 ChatGPT、Codex、Responses API 与 AgentKit，使 MCP 服务器不暴露到公网。仓库同时提供可嵌入 Go 进程的 Go SDK。",
        "sources": [
            "https://github.com/openai/tunnel-client",
            "https://github.com/openai/tunnel-client/blob/main/README.md",
        ],
        "attributes": {
            "protocol": "Model Context Protocol",
            "runtime": "CLI / Go SDK",
            "license": "Apache-2.0",
        },
    },
    {
        "id": "repo_openai_mcp_tunnel_client",
        "class": "RepositoryArtifact",
        "label": "openai/tunnel-client 官方 Secure MCP Tunnel 客户端源码仓库",
        "license_status": "apache-2.0-verify-repository-license",
        "summary": "Secure MCP Tunnel 客户侧 CLI、Go SDK、队列协议与架构文档的官方源码仓库；仓库源码许可证为 Apache License 2.0，托管隧道端点与商业服务边界按官方条款单独标注。",
        "sources": [
            "https://github.com/openai/tunnel-client",
            "https://github.com/openai/tunnel-client/blob/main/README.md",
        ],
        "attributes": {
            "repository_license": "Apache-2.0",
            "artifact_kind": "mcp-tunnel-client-source-repository",
        },
    },
]

new_relations = [
    ("vendor_openai", "offers", "product_openai_codex_security", "Codex Security 产品由 OpenAI 提供。"),
    ("product_openai_codex", "integrates_with", "ci_openai_codex_action", "Codex 编程代理通过官方 GitHub Action 接入 CI 流水线。"),
    ("ci_openai_codex_action", "bundles", "repo_openai_codex_action", "Codex Action 由官方源码仓库承载。"),
    ("repo_openai_codex_action", "implements", "ci_openai_codex_action", "官方仓库实现 Codex GitHub Action。"),
    ("ci_openai_codex_action", "documented_by", "repo_openai_codex_action", "Action 输入项、权限与安全策略由官方仓库 README 记录。"),
    ("product_openai_codex_security", "integrates_with", "sdk_openai_codex_security_typescript", "Codex Security 产品通过 TypeScript SDK 提供自动化接入。"),
    ("sdk_openai_codex_security_typescript", "documented_by", "repo_openai_codex_security", "TypeScript SDK 挂接官方源码仓库。"),
    ("repo_openai_codex_security", "implements", "sdk_openai_codex_security_typescript", "官方仓库实现 Codex Security TypeScript SDK。"),
    ("product_openai_codex_security", "documented_by", "repo_openai_codex_security", "Codex Security CLI、SDK 与工作流由官方仓库 README 记录。"),
    ("tool_openai_mcp_tunnel_client", "integrates_with", "mcp_protocol", "隧道客户端围绕 MCP 传输连接私有或本地 MCP 服务器。"),
    ("tool_openai_mcp_tunnel_client", "documented_by", "repo_openai_mcp_tunnel_client", "隧道 CLI、Go SDK 与协议队列由官方仓库 README 记录。"),
    ("repo_openai_mcp_tunnel_client", "implements", "tool_openai_mcp_tunnel_client", "官方仓库实现 Secure MCP Tunnel 客户侧工具。"),
]

for inst in new_instances:
    if inst["id"] in existing_ids:
        raise SystemExit(f"duplicate instance id: {inst['id']}")
    ontology["instances"].append(inst)

for source, rel, target, note in new_relations:
    key = (source, rel, target)
    if key in existing_rels:
        raise SystemExit(f"duplicate relation: {key}")
    source_inst = next(i for i in ontology["instances"] if i["id"] == source)
    target_inst = next(i for i in ontology["instances"] if i["id"] == target)
    ontology["relations"].append(
        {
            "source_id": source,
            "source_label": source_inst["label"],
            "relation": rel,
            "relation_label": rel,
            "target_id": target,
            "target_label": target_inst["label"],
            "channel_or_note": note,
        }
    )

path.write_text(json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added {len(new_instances)} instances, {len(new_relations)} relations")
