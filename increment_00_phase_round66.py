#!/usr/bin/env python3
"""Cron 17623624891394 round66: append verified official documentation concepts.

Rules:
- Re-read latest JSON before writing; dedupe by ID, label and relation triple.
- Only official public documentation sources; no community reverse-engineering detail.
- Each new instance attaches to an existing anchor; no orphaned ABox record.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

MODEL_CONFIG = "https://code.claude.com/docs/en/model-config.md"
ENV_VARS = "https://code.claude.com/docs/en/env-vars.md"
TODO_TRACKING = "https://code.claude.com/docs/en/agent-sdk/todo-tracking.md"
ROUTINES = "https://code.claude.com/docs/en/routines.md"
NETWORK_CONFIG = "https://code.claude.com/docs/en/network-config.md"
WEB_QUICKSTART = "https://code.claude.com/docs/en/web-quickstart.md"
THIRD_PARTY = "https://code.claude.com/docs/en/third-party-integrations.md"

NEW = [
    {
        "id": "env_anthropic_model",
        "class": "Capability",
        "label": "ANTHROPIC_MODEL：本次启动会话的模型别名或完整模型名",
        "license_status": "configuration-documentation",
        "summary": "官方模型配置文档：ANTHROPIC_MODEL=<alias|name> 与 --model 标志一样只作用于本次启动的会话；后续 /model 保存的选择在再次启动时优先于该变量。该变量与 model 设置键、组织默认模型共同参与模型选择优先级解析；本条只记录公开配置入口，不推断模型权重或内部路由。",
        "sources": [MODEL_CONFIG, ENV_VARS],
        "attributes": {"variable": "ANTHROPIC_MODEL", "scope": "single launched session", "precedence_inputs": ["--model flag", "ANTHROPIC_MODEL", "model setting", "organization default model"]},
        "anchor": "model_service_claude",
        "relation": "integrates_with",
        "note": "会话模型环境变量挂载到 Claude 模型服务通道锚点。",
    },
    {
        "id": "env_anthropic_default_model",
        "class": "Capability",
        "label": "ANTHROPIC_DEFAULT_MODEL：新会话默认起始模型（v2.1.236+）",
        "license_status": "configuration-documentation",
        "summary": "官方模型配置文档：ANTHROPIC_DEFAULT_MODEL=<alias|name> 选择新会话默认起始模型，要求 Claude Code v2.1.236 或更高版本；仅当 --model 标志、ANTHROPIC_MODEL、各设置文件中的 model 值以及组织默认模型都未选定模型时，变量模型才生效。/model 保存的选择在后续启动时优先于该变量。",
        "sources": [MODEL_CONFIG],
        "attributes": {"variable": "ANTHROPIC_DEFAULT_MODEL", "min_version": "2.1.236", "effective_when": "no flag, ANTHROPIC_MODEL, setting model or organization default selects a model"},
        "anchor": "model_service_claude",
        "relation": "integrates_with",
        "note": "新会话默认模型变量挂载到模型服务通道锚点；与单次会话的 ANTHROPIC_MODEL 区分。",
    },
    {
        "id": "doc_model_opusplan_setting",
        "class": "ModelService",
        "label": "opusplan 模型别名：计划模式用 Opus，执行阶段切 Sonnet",
        "license_status": "official-doc-derived",
        "summary": "官方模型配置文档：opusplan 别名提供自动化混合策略——计划模式用 opus 做复杂推理与架构决策，执行模式自动切换到 sonnet 生成代码与实现；可用 opusplan[1m] 请求 1M 上下文窗口（/model 设置需 v2.1.265+，更早版本用 --model 标志或 model 设置）。availableModels 排除最新 Opus 但允许旧版本时，opusplan 用最新被允许的 Opus 做计划；所有 Opus 被排除时才停留在 Sonnet。",
        "sources": [MODEL_CONFIG],
        "attributes": {"alias": "opusplan", "plan_model": "opus", "execution_model": "sonnet", "context_variant": "opusplan[1m]", "picker_min_version": "2.1.265"},
        "anchor": "model_service_claude",
        "relation": "integrates_with",
        "note": "opusplan 混合模型策略挂载到模型服务通道锚点。",
    },
    {
        "id": "env_claude_code_max_context_tokens",
        "class": "Capability",
        "label": "CLAUDE_CODE_MAX_CONTEXT_TOKENS：覆盖当前模型假定的上下文窗口大小",
        "license_status": "configuration-documentation",
        "summary": "官方环境变量文档：CLAUDE_CODE_MAX_CONTEXT_TOKENS 覆盖 Claude Code 为当前模型假定的上下文窗口大小；自 v2.1.193 起其适用方式取决于模型 ID 的解析结果，用于经 ANTHROPIC_BASE_URL 路由到上下文窗口与内置名称大小不一致的模型。未知模型 ID 的窗口假定由该变量纠正；区别于关闭未知模型窗口强制压缩的开关变量。",
        "sources": [ENV_VARS, MODEL_CONFIG],
        "attributes": {"variable": "CLAUDE_CODE_MAX_CONTEXT_TOKENS", "corrects": "assumed context window for active model", "routing_case": "ANTHROPIC_BASE_URL routed model whose window differs from built-in size"},
        "anchor": "ctx_compact_clear",
        "relation": "integrates_with",
        "note": "上下文窗口覆盖变量挂载到既有压缩与上下文窗口管理锚点。",
    },
    {
        "id": "env_claude_code_auto_compact_window",
        "class": "Capability",
        "label": "CLAUDE_CODE_AUTO_COMPACT_WINDOW：自动压缩触发窗口（≥100000 tokens）",
        "license_status": "configuration-documentation",
        "summary": "官方环境变量文档：CLAUDE_CODE_AUTO_COMPACT_WINDOW 设置自动压缩窗口，即上下文填充到何种程度触发压缩，取值为 100000 或更多 token；200k 这类带后缀的值要求 v2.1.304 或更高版本。窗口优先级与状态栏 used_percentage 效果见模型配置文档的自动压缩窗口章节；网关在 200K 以上拒绝请求时可按该边界设置对应窗口。",
        "sources": [ENV_VARS, MODEL_CONFIG],
        "attributes": {"variable": "CLAUDE_CODE_AUTO_COMPACT_WINDOW", "floor_tokens": 100000, "suffixed_value_min_version": "2.1.304"},
        "anchor": "ctx_compact_clear",
        "relation": "integrates_with",
        "note": "自动压缩窗口变量挂载到既有压缩管理锚点；与空闲压缩触发阈值变量区分。",
    },
    {
        "id": "doc_todo_tracker_class",
        "class": "AgentSDK",
        "label": "TaskTracker 类：按任务 ID 维护待办映射并重渲染进度摘要",
        "license_status": "official-doc-derived",
        "summary": "官方 todo-tracking 参考：应用监视流出的 TaskCreate 与 TaskUpdate tool_use 块，在示例 TaskTracker 类中按任务 ID 维护任务映射与待处理创建映射，每次变更重渲染进度摘要；摘要统计已完成与进行中任务，活动项显示 activeForm 而非 subject。该形状用于应用维护进度展示而非逐条记录事件；本条记录公开示例类结构边界，不收录内部实现算法细节。",
        "sources": [TODO_TRACKING],
        "attributes": {"concept": "TaskTracker class", "key": "task ID", "tracked_fields": ["subject", "activeForm", "status"], "purpose": "progress display instead of logging each event"},
        "anchor": "doc_sdk_todo_lifecycle_and_progress_watch",
        "relation": "integrates_with",
        "note": "SDK 待办跟踪示例类挂载到既有待办生命周期与进度观察锚点。",
    },
    {
        "id": "doc_todo_create_output",
        "class": "AgentSDK",
        "label": "TaskCreateOutput：TaskCreate 结构化输出类型（TypeScript；Python 为同形 dict）",
        "license_status": "official-doc-derived",
        "summary": "官方 todo-tracking 参考：分配的任务 ID 不在 TaskCreate 输入中；Claude Code 把每个工具的结构化输出放在携带 tool_result 块的用户消息 tool_use_result 字段。TaskCreate 的该对象在 TypeScript 工具输出类型下记为 TaskCreateOutput，Python 侧为同形状的普通 dict；跟踪器按 tool_use_id 配对 tool_result 块与 tool_use 调用，再从配对消息的 tool_use_result 读取 task.id。",
        "sources": [TODO_TRACKING],
        "attributes": {"type_name": "TaskCreateOutput", "typescript_field": "tool_use_result", "python_shape": "plain dict of same shape", "correlation_key": "tool_use_id", "created_id_field": "task.id"},
        "anchor": "doc_sdk_todo_lifecycle_and_progress_watch",
        "relation": "integrates_with",
        "note": "TaskCreateOutput 输出类型挂载到待办生命周期锚点；与已有 tool_use_result 关联条目互为补充，不重复描述配对流程。",
    },
    {
        "id": "doc_routine_github_pull_request_events",
        "class": "CIIntegration",
        "label": "定时任务 GitHub 触发器：Pull request 事件类别与 PR 过滤字段",
        "license_status": "official-doc-derived",
        "summary": "官方 routines 文档：GitHub 触发器可在 Pull request、Release、Issue 事件类别内选择具体动作（如 pull_request.opened）或响应类别全部动作；PR 过滤字段包括作者、标题、正文、基础分支、头部分支、标签与是否草稿，所有过滤条件须同时匹配任务才触发。事件选择与过滤条件区别于 schedule 周期触发与 API 调用触发。",
        "sources": [ROUTINES],
        "attributes": {"event_categories": ["Pull request", "Release", "Issue"], "pr_filters": ["Author", "Title", "Body", "Base branch", "Head branch", "Labels", "Is draft"], "match_rule": "all filter conditions must match"},
        "anchor": "doc_routine_github_trigger",
        "relation": "integrates_with",
        "note": "GitHub PR 事件类别与过滤字段挂载到既有定时任务 GitHub 触发条目。",
    },
    {
        "id": "doc_network_https_proxy_variable",
        "class": "Channel",
        "label": "HTTPS_PROXY 环境变量：标准出站代理配置与小写回退顺序",
        "license_status": "configuration-documentation",
        "summary": "官方企业网络配置文档：Claude Code 遵循标准代理环境变量；HTTPS_PROXY（及 HTTP_PROXY、NO_PROXY）在启动前于 shell 或 settings.json 配置。小写变体同样有效，Claude Code 按 https_proxy、HTTPS_PROXY、http_proxy、HTTP_PROXY 的顺序取第一个已设置项。loopback（localhost、::1、127.0.0.0/8）的 WebSocket 连接不经代理；桌面应用托管提供商连接的会话中代理变量只从托管设置与 ~/.claude/settings.json 读取。",
        "sources": [NETWORK_CONFIG],
        "attributes": {"variable": "HTTPS_PROXY", "fallback_order": ["https_proxy", "HTTPS_PROXY", "http_proxy", "HTTP_PROXY"], "loopback_proxy_excluded": True, "managed_connection_scope": "managed settings and ~/.claude/settings.json only"},
        "anchor": "boundary_network",
        "relation": "constrained_by",
        "note": "出站代理变量受网络与外部服务边界约束；挂载到既有网络边界锚点。",
    },
    {
        "id": "doc_cloud_web_quickstart_session",
        "class": "Session",
        "label": "云端 Web 会话快速上手：浏览器/手机入口、隔离 VM 克隆与跨设备续接",
        "license_status": "official-public-documentation-entry",
        "summary": "官方 web-quickstart 文档：云会话运行在默认由 Anthropic 托管的云基础设施上，可从 claude.ai/code 浏览器入口、Claude 移动应用、桌面应用或 claude --cloud 启动；会话在隔离 VM 中克隆选定 GitHub 仓库、完成修改并推送分支供审阅。会话跨设备保留，任务离开本机后仍可继续；需要本地配置、工具或环境的工作更适合本地会话或 Remote Control。云端会话适用 Pro、Max、Ultra 以及 Team 套餐或 Enterprise premium/Chat + Claude Code 席位。",
        "sources": [WEB_QUICKSTART],
        "attributes": {"entry_points": ["claude.ai/code", "mobile app", "Desktop app", "claude --cloud"], "runtime": "isolated cloud VM, Anthropic-managed by default", "plan_eligibility": "Pro, Max, Ultra, Team plans; Enterprise premium seats or Chat + Claude Code seats", "local_config_available": False},
        "anchor": "glossary_cloud_session",
        "relation": "integrates_with",
        "note": "云端 Web 会话快速上手概念挂载到既有云会话术语锚点；并行任务与分支职责由既有云会话条目记录。",
    },
    {
        "id": "doc_enterprise_deployment_comparison",
        "class": "Product",
        "label": "企业部署选项比较矩阵：Teams/Enterprise、Console、Bedrock、AWS Platform、Agent Platform、Foundry",
        "license_status": "official-public-documentation-entry",
        "summary": "官方第三方集成（企业部署概览）文档：组织可经 Anthropic 直接或云提供商部署 Claude Code；比较表覆盖 Teams/Enterprise、Anthropic Console、Amazon Bedrock、Claude Platform on AWS、Google Cloud Agent Platform（原 Vertex AI）与 Microsoft Foundry，各自标注适用对象与计费方式。该条目记录部署选项比较矩阵的分组边界；各具体部署行与模型服务依赖由既有 Teams/Enterprise/Console/Bedrock/Vertex/Foundry 条目承载，不推断未公开的提供商内部映射。",
        "sources": [THIRD_PARTY],
        "attributes": {"comparison_rows": ["Claude for Teams/Enterprise", "Anthropic Console", "Amazon Bedrock", "Claude Platform on AWS", "Google Cloud Agent Platform (formerly Vertex AI)", "Microsoft Foundry"], "compared_dimensions": ["best for", "billing"], "matrix_scope": "where model inference runs; cloud sessions on org-operated compute covered by self-hosted environments docs"},
        "anchor": "doc_deployment_claude_for_teams",
        "relation": "integrates_with",
        "note": "部署比较矩阵分组挂载到既有 Teams 部署条目；不重复记录各部署行的模型服务依赖。",
    },
]


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    existing_instances = {i["id"]: i for i in data["instances"]}
    existing_labels = {i["label"].lower() for i in data["instances"]}
    existing_relations = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    anchor_ids = set(existing_instances)

    added_instances = []
    added_relations = []

    for item in NEW:
        if item["id"] in existing_instances:
            continue
        if item["label"].lower() in existing_labels:
            continue
        if item["anchor"] not in anchor_ids:
            raise SystemExit(f"Missing anchor: {item['anchor']}")

        instance = {
            "id": item["id"],
            "class": item["class"],
            "label": item["label"],
            "license_status": item["license_status"],
            "summary": item["summary"],
            "sources": item["sources"],
            "attributes": item["attributes"],
        }
        data["instances"].append(instance)
        existing_instances[item["id"]] = instance
        added_instances.append(instance)

        triple = (item["id"], item["relation"], item["anchor"])
        if triple not in existing_relations:
            anchor = next(i for i in data["instances"] if i["id"] == item["anchor"])
            relation = {
                "source_id": item["id"],
                "source_label": item["label"],
                "relation": item["relation"],
                "relation_label": item["relation"],
                "target_id": item["anchor"],
                "target_label": anchor["label"],
                "channel_or_note": item["note"],
            }
            data["relations"].append(relation)
            existing_relations.add(triple)
            added_relations.append(relation)

    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={len(added_instances)} relations={len(added_relations)}")
    print(f"total instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")


if __name__ == "__main__":
    main()
