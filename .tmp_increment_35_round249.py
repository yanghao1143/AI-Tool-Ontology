#!/usr/bin/env python3
"""Phase 35 round 249: add verified gateway documentation instances."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
SOURCE = "https://code.claude.com/docs/en/claude-apps-gateway.md"

with ONTOLOGY.open(encoding="utf-8") as f:
    data = json.load(f)

instances = {i["id"]: i for i in data["instances"]}
relations = {(r["source_id"], r["relation"], r["target_id"]): r for r in data["relations"]}

new_instances = [
    {
        "id": "doc_gateway_desktop_mdm_bootstrap_url",
        "class": "Surface",
        "label": "`bootstrapUrl` Desktop MDM 网关引导端点（`<listen.public_url>/user/bootstrap`）",
        "license_status": "official-public-docs-derived",
        "summary": "官方网关文档：Claude Desktop 经独立的 MDM 密钥连接同一网关；托管配置中的 `bootstrapUrl` 指向网关公开源地址的 `/user/bootstrap` 路径，并以 `desktop` 策略键让用户侧策略加入。连接后 Desktop 从网关而非 Anthropic 获取配置，每个已启用标签页的模型请求都经由网关；桌面端与 CLI 分别完成登录。",
        "sources": [SOURCE],
        "attributes": {
            "concept": "Claude apps gateway Desktop MDM bootstrap URL integration surface",
            "boundary": "记录公开 MDM 配置键、端点拼接与登录/策略分流边界；不收录私有桌面配置、内部会话实现或任何凭证值。",
        },
    },
    {
        "id": "doc_gateway_client_tls_fingerprint_pin",
        "class": "SecurityBoundary",
        "label": "CLI 网关 TLS 叶子证书指纹与主机名钉扎边界",
        "license_status": "official-public-docs-derived",
        "summary": "CLI 首次连接网关时读取 TLS 叶子证书指纹，并按主机名钉扎；登录、静默会话刷新和托管设置获取时会再次校验该钉扎，推理请求本身使用标准 TLS 校验而不使用该钉扎。经 HTTPS 代理路由的请求会跳过钉扎检查；官方建议把网关主机加入 `NO_PROXY` 以保持直连。管理员可在网关 URL 旁公布预期 SHA-256 指纹供开发者核对。",
        "sources": [SOURCE],
        "attributes": {
            "concept": "Gateway client TLS leaf-certificate fingerprint and hostname pin boundary",
            "boundary": "只记录证书指纹校验范围、代理例外与直连建议；不收录私钥、内部 TLS 栈、握手算法细节或未公开认证实现。",
        },
    },
    {
        "id": "doc_gateway_org_telemetry_content_nonstorage_boundary",
        "class": "SecurityBoundary",
        "label": "网关组织遥测：提示词与补全内容不落库边界",
        "license_status": "official-public-docs-derived",
        "summary": "网关使用遥测向组织采集器发送开发者身份、token 计数、模型与延迟；网关不记录或存储提示词或补全内容。更丰富的日志和追踪可能包含命令与文件路径，是否采集属于组织按目的地作出的选择。该边界挂到网关遥测目的地配置之后，区分聚合遥测与内容留存。",
        "sources": [SOURCE],
        "attributes": {
            "concept": "Gateway organization telemetry prompt and completion content non-storage boundary",
            "boundary": "记录公开遥测字段类别、内容不落库声明与目的地选择边界；不推断日志内部结构、保留策略实现或模型内部处理过程。",
        },
    },
    {
        "id": "doc_gateway_ci_unattended_no_service_token_boundary",
        "class": "SecurityBoundary",
        "label": "网关无人值守流水线：无服务令牌、浏览器设备流边界",
        "license_status": "official-public-docs-derived",
        "summary": "网关不为无人值守流水线提供服务令牌流程；网关登录始终运行浏览器设备流，因此没有开发者批准登录的 CI 作业无法通过网关认证。此类作业应直接面向模型提供商配置；`forceLoginMethod` 与 `forceLoginGatewayUrl` 部署到开发者机器，不要留在 CI Runner 上。",
        "sources": [SOURCE],
        "attributes": {
            "concept": "Gateway unattended CI pipeline has no service-token flow; browser device flow remains required",
            "boundary": "记录无人值守流水线认证限制与配置分流；不收录令牌格式、设备流内部步骤、密钥材料或绕过网关认证的方法。",
        },
    },
]

new_relations = [
    {
        "source_id": "doc_gateway_desktop_mdm_bootstrap_url",
        "relation": "integrates_with",
        "target_id": "cli_cmd_gateway",
        "channel_or_note": "官方 Claude apps gateway 文档：Desktop MDM 引导端点接入自托管网关。",
    },
    {
        "source_id": "doc_gateway_desktop_mdm_bootstrap_url",
        "relation": "integrates_with",
        "target_id": "doc_desktop_code_tab_surface",
        "channel_or_note": "官方 Desktop Code tab 接入面与网关引导配置对应。",
    },
    {
        "source_id": "doc_gateway_client_tls_fingerprint_pin",
        "relation": "integrates_with",
        "target_id": "cli_cmd_gateway",
        "channel_or_note": "官方网关文档：客户端证书指纹钉扎属于网关连接安全边界。",
    },
    {
        "source_id": "doc_gateway_client_tls_fingerprint_pin",
        "relation": "constrained_by",
        "target_id": "boundary_network",
        "channel_or_note": "证书钉扎与代理例外受网络和外部服务边界约束。",
    },
    {
        "source_id": "doc_gateway_org_telemetry_content_nonstorage_boundary",
        "relation": "integrates_with",
        "target_id": "doc_gateway_telemetry_forward_to_destination",
        "channel_or_note": "遥测内容不落库边界挂到网关 OTLP 目的地配置节点。",
    },
    {
        "source_id": "doc_gateway_org_telemetry_content_nonstorage_boundary",
        "relation": "integrates_with",
        "target_id": "cli_cmd_gateway",
        "channel_or_note": "边界适用于 Claude apps 网关服务与其组织遥测收集口径。",
    },
    {
        "source_id": "doc_gateway_ci_unattended_no_service_token_boundary",
        "relation": "integrates_with",
        "target_id": "cli_cmd_gateway",
        "channel_or_note": "官方网关文档：无人值守流水线认证限制作用于网关登录流程。",
    },
    {
        "source_id": "doc_gateway_ci_unattended_no_service_token_boundary",
        "relation": "constrained_by",
        "target_id": "claude_code_action",
        "channel_or_note": "GitHub Action / CI Runner 场景不得假定存在网关服务令牌认证。",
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
