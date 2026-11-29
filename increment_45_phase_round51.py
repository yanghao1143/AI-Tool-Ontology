#!/usr/bin/env python3
"""45-minute phase round 51: merge verified official environment-variable entries."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

DOC_ENV_VARS = "https://code.claude.com/docs/en/env-vars.md"

instances = [
    {
        "id": "doc_env_anthropic_betas_header",
        "class": "Capability",
        "label": "`ANTHROPIC_BETAS`：追加 anthropic-beta 请求头值的 API beta 开关",
        "license_status": "configuration-documentation",
        "permissions": "公开环境变量与请求头配置边界；变量不得写入私有 beta 名单或未公开模型能力。",
        "summary": "官方环境变量：`ANTHROPIC_BETAS` 接受逗号分隔的额外 `anthropic-beta` 头值，用于在 Claude Code 原生支持前选择 Anthropic API beta。Claude Code 已发送所需 beta 头；该变量与要求 API Key 认证的 `--betas` 标志不同，可配合 Claude.ai 订阅等其他认证方式使用。",
        "sources": [DOC_ENV_VARS],
        "attributes": {
            "concept": "ANTHROPIC_BETAS request beta header environment variable",
            "boundary": "只记录公开变量用途、认证方式差异与请求头边界；不收录 beta 内部参数、未发布模型或服务端策略。",
        },
    },
    {
        "id": "doc_env_claude_agent_sdk_disable_builtin_agents",
        "class": "AgentSDK",
        "label": "`CLAUDE_AGENT_SDK_DISABLE_BUILTIN_AGENTS`：非交互模式下关闭内置子代理类型",
        "license_status": "configuration-documentation",
        "permissions": "公开 SDK 宿主配置边界；关闭内置代理后省略 `subagent_type` 的 Agent 调用必须显式传入类型。",
        "summary": "官方 SDK 环境变量：设为 `1` 可禁用 Explore、Plan 等内置子代理类型；仅作用于非交互 `-p` 模式，供 SDK 用户获得空白代理起点。该变量同时移除 `general-purpose`，此时 Agent 工具调用若省略 `subagent_type` 会以 `subagent_type is required` 失败。",
        "sources": [DOC_ENV_VARS],
        "attributes": {
            "concept": "Agent SDK built-in subagent disable environment variable",
            "boundary": "记录公开 SDK 开关、适用模式与失败边界；不建模宿主内部代理调度、源码类型结构或私有注册流程。",
        },
    },
    {
        "id": "doc_env_claude_agent_sdk_mcp_no_prefix",
        "class": "AgentSDK",
        "label": "`CLAUDE_AGENT_SDK_MCP_NO_PREFIX`：SDK 创建 MCP 服务器工具名去掉 `mcp__<server>__` 前缀",
        "license_status": "configuration-documentation",
        "permissions": "公开 SDK 工具命名配置边界；只影响 SDK 已创建 MCP 服务器暴露的工具名。",
        "summary": "官方 SDK 环境变量：设为 `1` 时，SDK 创建的 MCP 服务器工具名跳过 `mcp__<server>__` 前缀，工具保留原始名称；该变量为 SDK 使用场景，不改变普通用户配置 MCP 服务器的工具命名规则。",
        "sources": [DOC_ENV_VARS],
        "attributes": {
            "concept": "Agent SDK MCP server tool name prefix environment variable",
            "boundary": "记录公开命名开关与适用范围；不收录 MCP 内部握手、私有服务器字段或未公开协议扩展。",
        },
    },
    {
        "id": "doc_env_auto_mode_classifier_model",
        "class": "Capability",
        "label": "`CLAUDE_CODE_AUTO_MODE_MODEL`：自动模式分类器请求使用的模型 ID",
        "license_status": "configuration-documentation",
        "permissions": "公开权限模式模型配置边界；分类器模型只服务 auto mode 请求选择，不等同主对话模型。",
        "summary": "官方环境变量：`CLAUDE_CODE_AUTO_MODE_MODEL` 设置自动模式分类器请求所使用的模型，需传完整模型 ID（如 `claude-sonnet-4-6`）。官方文档说明存在忽略该变量的情形，并列出选择分类器模型的对应规则；该变量要求 Claude Code v2.1.302 或更高版本。",
        "sources": [DOC_ENV_VARS],
        "attributes": {
            "concept": "auto mode classifier model environment variable",
            "boundary": "记录公开分类器模型配置、版本边界与忽略情形；不推断分类器内部评分、训练数据或未公开模型代号。",
        },
    },
    {
        "id": "doc_env_automount_roots_skip",
        "class": "Capability",
        "label": "`CLAUDE_CODE_AUTOMOUNT_ROOTS`：跳过上层目录查找的自动挂载根路径清单",
        "license_status": "configuration-documentation",
        "permissions": "公开文件查找路径配置边界；路径必须为绝对路径且不含符号链接。",
        "summary": "官方环境变量：`CLAUDE_CODE_AUTOMOUNT_ROOTS` 指定 Claude Code 在工作目录上层查找 `CLAUDE.md`、技能与 `.mcp.json` 时应跳过的自动挂载根目录。多个路径在 Unix 以 `:` 分隔、Windows 以 `;` 分隔；每个路径须为绝对路径且不含符号链接。该变量用于自动挂载器导致上层查找等待的场景，要求 Claude Code v2.1.323 或更高版本。",
        "sources": [DOC_ENV_VARS],
        "attributes": {
            "concept": "automount root skip path environment variable",
            "boundary": "记录公开路径清单分隔符、路径格式与版本边界；不收录宿主机挂载表、内部文件遍历实现或私有路径策略。",
        },
    },
    {
        "id": "doc_env_file_read_max_output_tokens",
        "class": "Tool",
        "label": "`CLAUDE_CODE_FILE_READ_MAX_OUTPUT_TOKENS`：文件读取默认 token 上限覆盖",
        "license_status": "configuration-documentation",
        "permissions": "公开工具输出限制配置边界；`allow_large` 参数在上下文窗口充足时可越过该上限。",
        "summary": "官方环境变量：`CLAUDE_CODE_FILE_READ_MAX_OUTPUT_TOKENS` 覆盖文件读取默认 25,000 token 上限，便于完整读取更大文件。当上下文窗口尚有空间时，带 `allow_large` 参数发起的读取可越过此限制；该变量只调整 Read 工具的输出预算，不改变文件访问权限审批规则。",
        "sources": [DOC_ENV_VARS],
        "attributes": {
            "concept": "file read max output tokens environment variable",
            "boundary": "记录公开 Read 工具 token 预算与参数边界；不建模文件系统内部索引、私有读取缓存或权限实现。",
        },
    },
    {
        "id": "doc_env_glob_hidden_dotfiles",
        "class": "Tool",
        "label": "`CLAUDE_CODE_GLOB_HIDDEN`：Glob 结果是否纳入点文件",
        "license_status": "configuration-documentation",
        "permissions": "公开文件匹配工具配置边界；不影响 `@` 文件自动补全、`ls`、Grep 或 Read。",
        "summary": "官方环境变量：`CLAUDE_CODE_GLOB_HIDDEN` 设为 `false` 可在 Glob 工具结果中排除点文件；默认点文件包含在内。该开关只作用于 Glob，不影响 `@` 文件自动补全、`ls`、Grep 或 Read 的独立行为。",
        "sources": [DOC_ENV_VARS],
        "attributes": {
            "concept": "Glob hidden dotfiles environment variable",
            "boundary": "记录公开匹配工具开关与不影响范围；不收录文件遍历索引、忽略规则源码或私有文件元数据。",
        },
    },
    {
        "id": "doc_env_glob_timeout_seconds",
        "class": "Tool",
        "label": "`CLAUDE_CODE_GLOB_TIMEOUT_SECONDS`：Glob 与 Grep 搜索超时秒数",
        "license_status": "configuration-documentation",
        "permissions": "公开工具超时配置边界；默认多数平台 20 秒，WSL 为 60 秒。",
        "summary": "官方环境变量：`CLAUDE_CODE_GLOB_TIMEOUT_SECONDS` 设置 Glob 与 Grep 工具搜索的超时秒数；多数平台默认 20 秒，WSL 默认 60 秒。超时只约束公开文件搜索工具等待窗口，不替代权限审批、沙箱隔离或文件访问边界。",
        "sources": [DOC_ENV_VARS],
        "attributes": {
            "concept": "Glob and Grep search timeout environment variable",
            "boundary": "记录公开超时数值、平台默认值与工具范围；不推断内部并发扫描线程、缓存容量或未公开性能算法。",
        },
    },
    {
        "id": "doc_env_mcp_remote_connection_batch_size",
        "class": "Protocol",
        "label": "`MCP_REMOTE_SERVER_CONNECTION_BATCH_SIZE`：启动时并行连接的远程 MCP 服务器数量上限",
        "license_status": "configuration-documentation",
        "permissions": "公开 MCP 启动并发配置边界；仅适用于 HTTP/SSE 远程服务器。",
        "summary": "官方环境变量：`MCP_REMOTE_SERVER_CONNECTION_BATCH_SIZE` 限制启动期间并行连接的远程 MCP 服务器（HTTP/SSE）数量；默认上限为 20。该批量尺寸只控制远程连接并发，不决定服务器认证、工具授权或 MCP 消息协议内容。",
        "sources": [DOC_ENV_VARS],
        "attributes": {
            "concept": "remote MCP server connection batch size environment variable",
            "boundary": "记录公开远程传输并发上限与默认值；不收录服务器内部排队、私有鉴权握手或未公开 MCP 扩展。",
        },
    },
    {
        "id": "doc_env_mcp_local_connection_batch_size",
        "class": "Protocol",
        "label": "`MCP_SERVER_CONNECTION_BATCH_SIZE`：启动时并行连接的本地 stdio MCP 服务器数量上限",
        "license_status": "configuration-documentation",
        "permissions": "公开 MCP 启动并发配置边界；仅适用于本地 stdio 服务器。",
        "summary": "官方环境变量：`MCP_SERVER_CONNECTION_BATCH_SIZE` 限制启动期间并行连接的本地 stdio MCP 服务器数量；默认上限为 3。该变量与远程 MCP 批量尺寸分开配置，只控制本地进程启动并发，不改变 stdio 传输格式、工具权限或服务器环境清理规则。",
        "sources": [DOC_ENV_VARS],
        "attributes": {
            "concept": "local stdio MCP server connection batch size environment variable",
            "boundary": "记录公开本地进程并发上限与默认值；不收录子进程内部句柄管理、私有进程状态或未公开启动协议。",
        },
    },
    {
        "id": "doc_env_subagent_default_model",
        "class": "Capability",
        "label": "`CLAUDE_CODE_SUBAGENT_MODEL`：子代理、队友与工作流代理的默认模型",
        "license_status": "configuration-documentation",
        "permissions": "公开代理模型配置边界；未通过其他方式指定模型的子代理、Agent Teams 队友与 Workflow 代理使用该默认值。",
        "summary": "官方环境变量：`CLAUDE_CODE_SUBAGENT_MODEL` 为未另行指定模型的子代理、Agent Teams 队友和 Workflow 代理设置默认模型，接受可用模型 ID。它与强制覆盖已有模型选择的 `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` 不同，只承担默认分配边界。",
        "sources": [DOC_ENV_VARS],
        "attributes": {
            "concept": "subagent default model environment variable",
            "boundary": "记录公开默认模型适用代理类别与区别于强制覆盖变量的边界；不推断模型调度优先级、私有路由或未公开代理类型。",
        },
    },
    {
        "id": "doc_env_subagent_default_effort",
        "class": "Capability",
        "label": "`CLAUDE_CODE_SUBAGENT_EFFORT`：子代理与工作流代理默认推理强度级别",
        "license_status": "configuration-documentation",
        "permissions": "公开代理推理强度配置边界；接受 `low`、`medium`、`high`、`xhigh`、`max`，不适用于 fork 分支。",
        "summary": "官方环境变量：`CLAUDE_CODE_SUBAGENT_EFFORT` 设置子代理与 Workflow 代理的默认 effort 级别，可选 `low`、`medium`、`high`、`xhigh`、`max`。官方文档标明该级别不应用于 fork 出来的分支；该变量控制代理请求的强度提示，不等同替换模型选择。",
        "sources": [DOC_ENV_VARS],
        "attributes": {
            "concept": "subagent default effort environment variable",
            "boundary": "记录公开 effort 枚举、适用代理与 fork 排除边界；不建模推理预算内部实现、模型私有参数或未公开强度档位。",
        },
    },
]

relations = [
    {
        "source_id": "env_custom_request_headers",
        "source_label": "ANTHROPIC_CUSTOM_HEADERS 自定义请求头",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_env_anthropic_betas_header",
        "target_label": "`ANTHROPIC_BETAS`：追加 anthropic-beta 请求头值的 API beta 开关",
        "channel_or_note": "既有自定义请求头条目挂载 beta 请求头变量条目；二者同为出口请求头配置，不表示 beta 头进入普通业务头清单。",
    },
    {
        "source_id": "agent_sdk_typescript",
        "source_label": "Claude Agent SDK (TypeScript)",
        "relation": "exposes",
        "relation_label": "提供能力",
        "target_id": "doc_env_claude_agent_sdk_disable_builtin_agents",
        "target_label": "`CLAUDE_AGENT_SDK_DISABLE_BUILTIN_AGENTS`：非交互模式下关闭内置子代理类型",
        "channel_or_note": "TypeScript SDK 宿主挂载内置子代理禁用环境变量条目。",
    },
    {
        "source_id": "agent_sdk_python",
        "source_label": "Claude Agent SDK (Python wrapper)",
        "relation": "exposes",
        "relation_label": "提供能力",
        "target_id": "doc_env_claude_agent_sdk_disable_builtin_agents",
        "target_label": "`CLAUDE_AGENT_SDK_DISABLE_BUILTIN_AGENTS`：非交互模式下关闭内置子代理类型",
        "channel_or_note": "Python SDK 宿主共享同一内置子代理禁用开关边界；关系挂载到两个既有 SDK 实现。",
    },
    {
        "source_id": "sdk_external_tools_mcp",
        "source_label": "SDK 外接 MCP 工具能力",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_env_claude_agent_sdk_mcp_no_prefix",
        "target_label": "`CLAUDE_AGENT_SDK_MCP_NO_PREFIX`：SDK 创建 MCP 服务器工具名去掉 `mcp__<server>__` 前缀",
        "channel_or_note": "既有 SDK 外接 MCP 工具能力挂载工具名前缀开关条目。",
    },
    {
        "source_id": "doc_subagent_concurrent_limit",
        "source_label": "Concurrent subagent limit and `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_env_auto_mode_classifier_model",
        "target_label": "`CLAUDE_CODE_AUTO_MODE_MODEL`：自动模式分类器请求使用的模型 ID",
        "channel_or_note": "子代理并发边界所在的代理配置分组挂载自动模式分类器模型变量条目。",
    },
    {
        "source_id": "mem_env_additional_dirs_claude_md",
        "source_label": "CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD 附加目录记忆加载",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_env_automount_roots_skip",
        "target_label": "`CLAUDE_CODE_AUTOMOUNT_ROOTS`：跳过上层目录查找的自动挂载根路径清单",
        "channel_or_note": "既有记忆目录查找条目挂载自动挂载根路径跳过变量条目；二者约束上层目录扫描，不改变记忆文件权限。",
    },
    {
        "source_id": "tool_glob",
        "source_label": "Glob 文件模式匹配工具",
        "relation": "exposes",
        "relation_label": "提供能力",
        "target_id": "doc_env_file_read_max_output_tokens",
        "target_label": "`CLAUDE_CODE_FILE_READ_MAX_OUTPUT_TOKENS`：文件读取默认 token 上限覆盖",
        "channel_or_note": "Glob 工具所在文件工具分组挂载 Read token 上限变量条目；该变量约束 Read，而非 Glob 匹配本身。",
    },
    {
        "source_id": "tool_glob",
        "source_label": "Glob 文件模式匹配工具",
        "relation": "exposes",
        "relation_label": "提供能力",
        "target_id": "doc_env_glob_hidden_dotfiles",
        "target_label": "`CLAUDE_CODE_GLOB_HIDDEN`：Glob 结果是否纳入点文件",
        "channel_or_note": "Glob 工具挂载点文件包含开关条目。",
    },
    {
        "source_id": "tool_glob",
        "source_label": "Glob 文件模式匹配工具",
        "relation": "exposes",
        "relation_label": "提供能力",
        "target_id": "doc_env_glob_timeout_seconds",
        "target_label": "`CLAUDE_CODE_GLOB_TIMEOUT_SECONDS`：Glob 与 Grep 搜索超时秒数",
        "channel_or_note": "Glob 工具挂载 Glob/Grep 共享超时变量条目。",
    },
    {
        "source_id": "mcp_protocol",
        "source_label": "Model Context Protocol (MCP)",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_env_mcp_remote_connection_batch_size",
        "target_label": "`MCP_REMOTE_SERVER_CONNECTION_BATCH_SIZE`：启动时并行连接的远程 MCP 服务器数量上限",
        "channel_or_note": "MCP 协议节点挂载远程服务器连接批量尺寸条目。",
    },
    {
        "source_id": "mcp_protocol",
        "source_label": "Model Context Protocol (MCP)",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_env_mcp_local_connection_batch_size",
        "target_label": "`MCP_SERVER_CONNECTION_BATCH_SIZE`：启动时并行连接的本地 stdio MCP 服务器数量上限",
        "channel_or_note": "MCP 协议节点挂载本地 stdio 服务器连接批量尺寸条目。",
    },
    {
        "source_id": "env_subagent_model_force",
        "source_label": "CLAUDE_CODE_SUBAGENT_MODEL_FORCE 强制统一子代理模型",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_env_subagent_default_model",
        "target_label": "`CLAUDE_CODE_SUBAGENT_MODEL`：子代理、队友与工作流代理的默认模型",
        "channel_or_note": "强制模型覆盖条目挂载默认模型变量条目；关系区分默认分配与强制覆盖两种边界。",
    },
    {
        "source_id": "env_subagent_max_spawn_depth",
        "source_label": "CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH: nested subagent layer limit below the main conversation",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_env_subagent_default_effort",
        "target_label": "`CLAUDE_CODE_SUBAGENT_EFFORT`：子代理与工作流代理默认推理强度级别",
        "channel_or_note": "子代理嵌套深度条目挂载子代理默认 effort 变量条目，归入既有代理配置分组。",
    },
]


def main() -> None:
    ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    existing_instances = {item["id"]: item for item in ontology["instances"]}
    existing_labels = {item["label"].lower(): item["id"] for item in ontology["instances"]}
    existing_relations = {
        (rel["source_id"], rel["relation"], rel["target_id"]): rel
        for rel in ontology["relations"]
    }

    added_instances = 0
    for item in instances:
        if item["id"] in existing_instances or item["label"].lower() in existing_labels:
            continue
        ontology["instances"].append(item)
        existing_instances[item["id"]] = item
        existing_labels[item["label"].lower()] = item["id"]
        added_instances += 1

    added_relations = 0
    for rel in relations:
        key = (rel["source_id"], rel["relation"], rel["target_id"])
        if key in existing_relations:
            continue
        source = existing_instances.get(rel["source_id"])
        target = existing_instances.get(rel["target_id"])
        if source is None or target is None:
            raise SystemExit(f"Relation endpoint missing: {key}")
        rel = dict(rel)
        rel.setdefault("source_label", source["label"])
        rel.setdefault("target_label", target["label"])
        ontology["relations"].append(rel)
        existing_relations[key] = rel
        added_relations += 1

    ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added_instances={added_instances} added_relations={added_relations}")
    print(f"total_instances={len(ontology['instances'])} total_relations={len(ontology['relations'])}")


if __name__ == "__main__":
    main()
