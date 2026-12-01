#!/usr/bin/env python3
"""Phase 35 round 252: add verified gateway deployment and configuration entries."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
CONFIG = "https://code.claude.com/docs/en/claude-apps-gateway-config.md"
DEPLOY = "https://code.claude.com/docs/en/claude-apps-gateway-deploy.md"
OVERVIEW = "https://code.claude.com/docs/en/claude-apps-gateway.md"

with ONTOLOGY.open(encoding="utf-8") as f:
    data = json.load(f)

instances = {i["id"]: i for i in data["instances"]}
relations = {(r["source_id"], r["relation"], r["target_id"]): r for r in data["relations"]}

new_instances = [
    {
        "id": "doc_gateway_admin_pooled_budget_order",
        "class": "Capability",
        "label": "网关管理员合并预算组的限额顺序与冲突规则",
        "license_status": "official-public-docs-derived",
        "summary": "官方网关配置：合并预算是整组共享的月度限额。开发者属于多个预算组时，请求先计入第一个尚未超限的预算；全部预算用尽后才拒绝。`pooled_conflict_rule` 可取 `default_order`（限额最大者优先，同限额按组名升序）或 `priority_list`（按 `pooled_priority_order` 列出的组顺序，其余组再按组名排列）。只列组而未声明 `priority_list` 时，网关忽略该列表并在启动时告警；旧版本网关遇到这两个键会拒绝启动，需先升级全部副本、回滚前移除键。",
        "sources": [CONFIG],
        "attributes": {
            "concept": "Gateway admin pooled budget selection order and conflict rule",
            "section": "admin",
            "boundary": "记录公开预算归属顺序、规则键与版本启动边界；不推断内部计费账本、支付结算或未公开限额算法。",
        },
    },
    {
        "id": "doc_gateway_models_catalog_upstream_mapping",
        "class": "Capability",
        "label": "网关 `models` 管理员模型目录与上游模型 ID 映射",
        "license_status": "official-public-docs-derived",
        "summary": "可选 `models` 块是管理员维护的模型目录，服务于 `/v1/models`，并按上游翻译模型 ID；非美国 Bedrock 区域、Bedrock provisioned-throughput ARN 与 Microsoft Foundry 部署场景需要该目录。`auto_include_builtin_models: false` 时只暴露目录下列出的模型。每个 `upstream_model` 键必须匹配已配置上游的名称；匹配不到上游的键会导致网关启动失败，未使用的提供商行应省略。",
        "sources": [CONFIG],
        "attributes": {
            "concept": "Gateway admin-curated model catalog and per-upstream model ID mapping",
            "section": "models",
            "boundary": "记录公开目录配置、上游匹配规则与启动校验边界；不收录未发布模型代号、私有部署模型清单或提供商内部路由策略。",
        },
    },
    {
        "id": "doc_gateway_upstream_concurrency_limit",
        "class": "IntegrationArtifact",
        "label": "网关单副本上游并发请求上限与排队边界",
        "license_status": "official-public-docs-derived",
        "summary": "默认每个网关副本最多同时向发送 256 个上游请求；流式响应在流结束前持续占用名额。达到上限后新请求在网关内等待空闲槽位，表现为启动缓慢或暂时挂起。可通过容器环境变量 `BUN_CONFIG_MAX_HTTP_REQUESTS` 设置 1 到 65535 的整数上限后重启；扩容副本或提高单副本上限是两条调整路径。CPU 自动扩容若只按 CPU 触发，请求排队可能不会触发扩缩容。",
        "sources": [DEPLOY],
        "attributes": {
            "concept": "Gateway replica upstream concurrent request cap and queueing boundary",
            "section": "Concurrent upstream requests",
            "boundary": "记录公开并发默认值、排队行为、环境变量范围与扩容注意事项；不推断内部 HTTP 框架实现、连接池细节或提供商配额。",
        },
    },
    {
        "id": "doc_gateway_jwt_secret_staged_rotation",
        "class": "SecurityBoundary",
        "label": "网关会话 JWT 签名密钥分阶段轮换边界",
        "license_status": "official-public-docs-derived",
        "summary": "会话签名密钥需分阶段轮换：先生成新密钥并前置到 `session.jwt_secret` 数组，再滚动部署；新令牌用新密钥签名，旧令牌仍可验证。超过 `ttl_hours` 加缓冲期后移除旧密钥并再次滚动部署。Bearer 令牌在本地按 JWT 密钥验证，没有逐会话撤销；这也是在令牌到期前强制会话退出的唯一途径。直接整体替换密钥而不在数组中保留旧密钥，会使旧会话失效。",
        "sources": [DEPLOY],
        "attributes": {
            "concept": "Gateway session JWT signing secret staged rotation and local validation boundary",
            "section": "JWT secret rotation",
            "boundary": "记录公开轮换步骤、本地验证与无逐会话撤销边界；不收录密钥材料、令牌内部声明格式细节或绕过本地验证的方法。",
        },
    },
    {
        "id": "doc_gateway_plugin_marketplace_client_direct_boundary",
        "class": "SecurityBoundary",
        "label": "插件市场由开发者机器直连、不经网关的网络边界",
        "license_status": "official-public-docs-derived",
        "summary": "Claude Code 从每台开发者机器直接拉取插件市场，不经过网关转发。首次启动交互式终端会话时会注册官方市场；目录先从 `downloads.claude.ai` 下载，失败再从 GitHub 克隆。关闭非必要流量不会阻止首次注册；可通过 `strictKnownMarketplaces` 白名单、`blockedMarketplaces` 阻断列表或托管环境变量关闭官方市场自动安装。首次注册可能发生在网关登录和策略到达之前，因此需要在客户端侧托管设置中预置该选择。",
        "sources": [OVERVIEW, DEPLOY],
        "attributes": {
            "concept": "Plugin marketplace requests reach developer machines directly rather than through the gateway",
            "section": "Plugin marketplace requests",
            "boundary": "记录直连拓扑、首次注册时机、托管拦截口径与前置配置边界；不收录市场内部文件结构、插件源码或网络凭证。",
        },
    },
]

new_relations = [
    {
        "source_id": "doc_gateway_admin_pooled_budget_order",
        "relation": "integrates_with",
        "target_id": "doc_gateway_optional_admin_api_keys_and_group_jwt_boundary",
        "channel_or_note": "合并预算顺序规则挂载到网关 Admin API 配置与认证边界节点。",
    },
    {
        "source_id": "doc_gateway_models_catalog_upstream_mapping",
        "relation": "integrates_with",
        "target_id": "cli_cmd_gateway",
        "channel_or_note": "模型目录与上游 ID 映射属于自托管网关配置能力。",
    },
    {
        "source_id": "doc_gateway_upstream_concurrency_limit",
        "relation": "integrates_with",
        "target_id": "cli_cmd_gateway",
        "channel_or_note": "单副本上游并发上限与排队行为作用于网关运行副本。",
    },
    {
        "source_id": "doc_gateway_jwt_secret_staged_rotation",
        "relation": "integrates_with",
        "target_id": "doc_gateway_required_session_config",
        "channel_or_note": "JWT 密钥轮换边界挂到网关会话签名与令牌生命周期配置。",
    },
    {
        "source_id": "doc_gateway_plugin_marketplace_client_direct_boundary",
        "relation": "integrates_with",
        "target_id": "cli_cmd_gateway",
        "channel_or_note": "插件市场直连边界说明网关不转发开发者机器的市场请求。",
    },
    {
        "source_id": "doc_gateway_plugin_marketplace_client_direct_boundary",
        "relation": "constrained_by",
        "target_id": "boundary_network",
        "channel_or_note": "市场直连请求受客户端网络访问控制与外部服务边界约束。",
    },
]

relation_labels = {r["id"]: r["label"] for r in json.loads((ROOT / "tbox_definition.json").read_text(encoding="utf-8"))["relation_types"]}
instance_labels = {i["id"]: i["label"] for i in new_instances}

added_instances = 0
for inst in new_instances:
    if inst["id"] in instances:
        raise SystemExit(f"Duplicate instance id: {inst['id']}")
    instances[inst["id"]] = inst
    added_instances += 1

added_relations = 0
for rel in new_relations:
    key = (rel["source_id"], rel["relation"], rel["target_id"])
    if key in relations:
        continue
    if rel["source_id"] not in instances or rel["target_id"] not in instances:
        raise SystemExit(f"Dangling relation: {key}")
    full = {
        "source_id": rel["source_id"],
        "source_label": instance_labels[rel["source_id"]],
        "relation": rel["relation"],
        "relation_label": relation_labels[rel["relation"]],
        "target_id": rel["target_id"],
        "target_label": instances[rel["target_id"]]["label"],
        "channel_or_note": rel["channel_or_note"],
    }
    relations[key] = full
    added_relations += 1

data["instances"] = list(instances.values())
data["relations"] = list(relations.values())

with ONTOLOGY.open("w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write("\n")

print(f"added_instances={added_instances} added_relations={added_relations}")
print(f"total_instances={len(data['instances'])} total_relations={len(data['relations'])}")
