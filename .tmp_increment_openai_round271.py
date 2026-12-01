#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = {item["id"]: item for item in data["instances"]}
existing_edges = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
relation_labels = {rt["id"]: rt["label"] for rt in data["ontology"]["relation_types"]}

new_instances: list[dict] = []
new_relations: list[dict] = []


def add_edge(source_id: str, target_id: str, relation: str, note: str) -> None:
    if (source_id, relation, target_id) in existing_edges:
        return
    if source_id.startswith("class:"):
        source_label = f"class:{source_id.removeprefix('class:')}"
    else:
        source_label = instances[source_id]["label"]
    target = instances[target_id]
    new_relations.append(
        {
            "source_id": source_id,
            "source_label": source_label,
            "relation": relation,
            "relation_label": relation_labels[relation],
            "target_id": target_id,
            "target_label": target["label"],
            "channel_or_note": note,
        }
    )
    existing_edges.add((source_id, relation, target_id))


def add_instance(item: dict) -> None:
    if item["id"] in instances:
        raise SystemExit(f"duplicate instance {item['id']}")
    new_instances.append(item)
    instances[item["id"]] = item


cursor_plugin = "plugin_openai_developers_cursor"
cursor_repo = "repo_openai_developers_cursor"
add_instance(
    {
        "id": cursor_plugin,
        "class": "Plugin",
        "label": "OpenAI Developers Plugin for Cursor（官方 Cursor 插件包）",
        "license_status": "apache-2.0-verify-repository-license",
        "permissions": "源码 Apache-2.0 以官方仓库 LICENSE 为准；内置 OpenAI Docs MCP 只检索公开文档；OPENAI_API_KEY 由本地环境配置，插件不创建、读取或保存密钥。ChatGPT 订阅、模型调用与 OpenAI 服务条款不在插件源码许可证覆盖范围内。",
        "summary": "openai/openai-developers-for-cursor 是 OpenAI 面向 Cursor 的官方插件包：插件清单声明 OpenAI Developers 扩展，mcp.json 配置公开 OpenAI Docs MCP 服务器；skills 覆盖 OpenAI 产品/API/模型/SDK 文档检索、本地 API Key 引导、API 故障排查、Agents SDK 规划与 ChatGPT Apps 项目实现。",
        "sources": [
            "https://github.com/openai/openai-developers-for-cursor",
            "https://raw.githubusercontent.com/openai/openai-developers-for-cursor/main/README.md",
            "https://raw.githubusercontent.com/openai/openai-developers-for-cursor/main/LICENSE",
            "https://github.com/openai/openai-developers-for-cursor/blob/main/.cursor-plugin/plugin.json",
            "https://github.com/openai/openai-developers-for-cursor/blob/main/mcp.json",
        ],
        "attributes": {
            "vendor": "OpenAI",
            "repository": "openai/openai-developers-for-cursor",
            "manifest": ".cursor-plugin/plugin.json",
            "runtime": "Node.js",
            "license": "Apache-2.0",
            "components": [
                "OpenAI Docs MCP server",
                "OpenAI documentation skill",
                "API Key setup skill",
                "API troubleshooting skill",
                "Agents SDK skill",
                "ChatGPT Apps skill",
            ],
            "boundary_note": "插件源码许可证不等同于 OpenAI API、ChatGPT 订阅或模型服务商业条款。",
        },
    }
)
add_instance(
    {
        "id": cursor_repo,
        "class": "RepositoryArtifact",
        "label": "openai/openai-developers-for-cursor 官方 Cursor 插件仓库",
        "license_status": "apache-2.0-verify-repository-license",
        "permissions": "仓库 README、LICENSE、插件清单与 MCP 配置以官方源码为准；仓库制品不替代 Cursor 市场策略、OpenAI API 条款或宿主权限策略。",
        "summary": "该官方仓库承载 OpenAI Developers Cursor 插件的源码、插件清单、MCP 配置、技能目录、测试与 Apache-2.0 LICENSE；README 记录团队市场导入、安装验证与公开文档 MCP 使用方式。",
        "sources": [
            "https://github.com/openai/openai-developers-for-cursor",
            "https://raw.githubusercontent.com/openai/openai-developers-for-cursor/main/README.md",
            "https://raw.githubusercontent.com/openai/openai-developers-for-cursor/main/LICENSE",
            "https://github.com/openai/openai-developers-for-cursor/blob/main/.cursor-plugin/plugin.json",
            "https://github.com/openai/openai-developers-for-cursor/blob/main/mcp.json",
        ],
        "attributes": {
            "organization": "openai",
            "repository": "openai-developers-for-cursor",
            "language": "JavaScript",
            "license": "Apache-2.0",
            "artifact_kind": "official-plugin-source-repository",
        },
    }
)

claude_plugin = "plugin_openai_developers_claude"
claude_repo = "repo_openai_developers_claude"
add_instance(
    {
        "id": claude_plugin,
        "class": "Plugin",
        "label": "OpenAI Developers Plugin for Claude Code（官方 Claude Code 插件包）",
        "license_status": "apache-2.0-verify-repository-license",
        "permissions": "源码 Apache-2.0 以官方仓库 LICENSE 为准；内置 OpenAI Docs MCP 只检索公开文档；OPENAI_API_KEY 由本地环境配置，插件不创建、读取或保存密钥。ChatGPT 订阅、模型调用与 OpenAI 服务条款不在插件源码许可证覆盖范围内。",
        "summary": "openai/openai-developers-for-claude 是 OpenAI 面向 Claude Code 的官方插件包：marketplace 与 plugin 清单声明 OpenAI Developers 扩展，.mcp.json 捆绑公开 OpenAI Docs MCP 服务器；skills 覆盖产品、API、模型、SDK、提示词与模型升级咨询，以及 API Key 引导、故障排查、Agents SDK 规划和 ChatGPT Apps 项目实现/提交指引。",
        "sources": [
            "https://github.com/openai/openai-developers-for-claude",
            "https://raw.githubusercontent.com/openai/openai-developers-for-claude/main/README.md",
            "https://raw.githubusercontent.com/openai/openai-developers-for-claude/main/LICENSE",
            "https://github.com/openai/openai-developers-for-claude/blob/main/plugins/openai-developers/.claude-plugin/plugin.json",
            "https://github.com/openai/openai-developers-for-claude/blob/main/plugins/openai-developers/.mcp.json",
        ],
        "attributes": {
            "vendor": "OpenAI",
            "repository": "openai/openai-developers-for-claude",
            "manifest": "plugins/openai-developers/.claude-plugin/plugin.json",
            "runtime": "Node.js",
            "license": "Apache-2.0",
            "components": [
                "OpenAI Docs MCP server",
                "OpenAI documentation skill",
                "API Key setup skill",
                "API troubleshooting skill",
                "Agents SDK skill",
                "ChatGPT Apps skill",
            ],
            "boundary_note": "插件源码许可证不等同于 Claude Code 权限策略、OpenAI API 或 ChatGPT 订阅商业条款。",
        },
    }
)
add_instance(
    {
        "id": claude_repo,
        "class": "RepositoryArtifact",
        "label": "openai/openai-developers-for-claude 官方 Claude Code 插件仓库",
        "license_status": "apache-2.0-verify-repository-license",
        "permissions": "仓库 README、LICENSE、插件市场清单、plugin.json 与 MCP 配置以官方源码为准；仓库制品不替代 Claude Code 权限策略、OpenAI API 条款或宿主安装策略。",
        "summary": "该官方仓库承载 OpenAI Developers Claude Code 插件的市场清单、plugin 元数据、MCP 配置、技能目录、测试与 Apache-2.0 LICENSE；README 记录 marketplace 添加、仓库安装、命令行安装与文档 MCP 使用方式。",
        "sources": [
            "https://github.com/openai/openai-developers-for-claude",
            "https://raw.githubusercontent.com/openai/openai-developers-for-claude/main/README.md",
            "https://raw.githubusercontent.com/openai/openai-developers-for-claude/main/LICENSE",
            "https://github.com/openai/openai-developers-for-claude/blob/main/plugins/openai-developers/.claude-plugin/plugin.json",
            "https://github.com/openai/openai-developers-for-claude/blob/main/plugins/openai-developers/.mcp.json",
        ],
        "attributes": {
            "organization": "openai",
            "repository": "openai-developers-for-claude",
            "language": "JavaScript",
            "license": "Apache-2.0",
            "artifact_kind": "official-plugin-source-repository",
        },
    }
)

codex_plugin = "plugin_openai_codex_claude_code"
codex_repo = "repo_openai_codex_plugin_cc"
add_instance(
    {
        "id": codex_plugin,
        "class": "Plugin",
        "label": "OpenAI Codex Plugin for Claude Code（官方 Codex 委托插件包）",
        "license_status": "apache-2.0-verify-repository-license",
        "permissions": "插件使用本机已安装的 Codex CLI 登录状态、配置与检出仓库；不另存 OpenAI API Key 或 Codex 会话凭证。ChatGPT 订阅、API 限额、Codex 模型服务条款、本机文件/命令/网络权限以官方文档和宿主策略为准。",
        "summary": "openai/codex-plugin-cc 在 Claude Code 内提供 Codex 委托工作流：/codex:review 与 /codex:adversarial-review 执行只读代码审查；/codex:rescue、/codex:transfer、/codex:status、/codex:result 和 /codex:cancel 处理任务委托、会话迁移、后台任务与结果读取。插件包装本机 Codex CLI 与 Codex app server，不启动独立 Codex 运行时。",
        "sources": [
            "https://github.com/openai/codex-plugin-cc",
            "https://raw.githubusercontent.com/openai/codex-plugin-cc/main/README.md",
            "https://raw.githubusercontent.com/openai/codex-plugin-cc/main/LICENSE",
            "https://raw.githubusercontent.com/openai/codex-plugin-cc/main/package.json",
        ],
        "attributes": {
            "vendor": "OpenAI",
            "repository": "openai/codex-plugin-cc",
            "package": "@openai/codex-plugin-cc",
            "runtime": "Node.js >=18.18.0",
            "license": "Apache-2.0",
            "components": [
                "Codex review commands",
                "Adversarial review command",
                "Codex rescue subagent",
                "Session transfer command",
                "Background job status/result/cancel commands",
            ],
            "boundary_note": "插件通过本机 Codex CLI/app server 委托；审查命令只读且不直接修复代码，后台任务与会话续接遵循 Codex 官方边界。",
        },
    }
)
add_instance(
    {
        "id": codex_repo,
        "class": "RepositoryArtifact",
        "label": "openai/codex-plugin-cc 官方 Claude Code Codex 插件仓库",
        "license_status": "apache-2.0-verify-repository-license",
        "permissions": "仓库源码、package.json、README、测试与 LICENSE 以官方仓库为准；Codex CLI 认证、模型调用、订阅限额和本机沙箱权限不由插件源码许可证覆盖。",
        "summary": "该官方仓库承载 Codex for Claude Code 插件的 TypeScript/JavaScript 源码、Codex app server 类型生成、测试、命令/子代理/hook 配置与 Apache-2.0 LICENSE；README 记录安装、审查命令、委托救援、会话迁移、后台任务管理与本地 Codex 配置复用规则。",
        "sources": [
            "https://github.com/openai/codex-plugin-cc",
            "https://raw.githubusercontent.com/openai/codex-plugin-cc/main/README.md",
            "https://raw.githubusercontent.com/openai/codex-plugin-cc/main/LICENSE",
            "https://raw.githubusercontent.com/openai/codex-plugin-cc/main/package.json",
        ],
        "attributes": {
            "organization": "openai",
            "repository": "codex-plugin-cc",
            "package": "@openai/codex-plugin-cc",
            "language": "TypeScript/JavaScript",
            "license": "Apache-2.0",
            "artifact_kind": "official-plugin-source-repository",
        },
    }
)

bundles = [
    (cursor_plugin, cursor_repo, "product_cursor_agent", True),
    (claude_plugin, claude_repo, "claude_code_cli", True),
    (codex_plugin, codex_repo, "claude_code_cli", False),
]
for plugin, repo, harness, has_mcp in bundles:
    add_edge("class:Plugin", plugin, "instance_of", "TBox class:Plugin membership.")
    add_edge(plugin, repo, "documented_by", "插件包由其官方源码仓库 README、清单与 LICENSE 说明。")
    add_edge("vendor_openai", repo, "offers", "OpenAI 提供该官方插件源码仓库。")
    add_edge(harness, plugin, "integrates_with", "插件由对应宿主编程代理/CLI 加载并在其会话内生效。")
    if has_mcp:
        add_edge(plugin, "mcp_protocol", "connects_via", "插件捆绑公开 OpenAI Docs MCP 服务器；MCP 为宿主与文档工具之间的协议连通面。")

add_edge(codex_plugin, "product_openai_codex", "integrates_with", "插件委托本机 Codex CLI/app server 完成审查与救援任务。")

data["instances"].extend(new_instances)
data["relations"].extend(new_relations)
ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"added instances={len(new_instances)} relations={len(new_relations)}")
for item in new_instances:
    print(item["id"], item["class"])
