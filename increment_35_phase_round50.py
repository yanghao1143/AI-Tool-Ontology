#!/usr/bin/env python3
"""35-minute phase round 50: merge verified official gateway configuration entries."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

DOC_GATEWAY_CONFIG = "https://code.claude.com/docs/en/claude-apps-gateway-config.md"
DOC_GATEWAY_DEPLOY = "https://code.claude.com/docs/en/claude-apps-gateway-deploy.md"

instances = [
    {
        "id": "doc_gateway_upstream_static_headers",
        "class": "Capability",
        "label": "上游 `headers:` 静态请求头：给单个网关上游发送固定、可模板化的自定义头",
        "license_status": "configuration-documentation",
        "permissions": "公开网关 YAML 配置边界；头值中的密钥通过环境变量或文件扩展注入，不在配置明文保存。",
        "summary": "官方网关配置：每个 upstream 可设置 `headers:`，向该上游或其前方代理发送固定请求头，用于代理路由、流量归因或身份透传。配置要求 Claude Code v2.1.277 或更高网关版本；头值为可打印 ASCII，两端无空格，数值与布尔须加引号。普通消息、count_tokens 与故障转移请求携带本上游自有头；放弃请求后的 Bedrock CountTokens 与 Workload Identity Federation token exchange 不携带。AWS SigV4 签名上游上这些头属于签名组成部分，代理必须原样透传。",
        "sources": [DOC_GATEWAY_CONFIG],
        "attributes": {
            "concept": "gateway upstream static headers configuration",
            "boundary": "只记录公开配置键、适用请求类别、签名约束与版本边界；不建模网关内部路由、鉴权头白名单或上游私有协议。",
        },
    },
    {
        "id": "doc_gateway_telemetry_forward_to_destination",
        "class": "Capability",
        "label": "`telemetry.forward_to` OTLP 目的地：URL、认证头与 metrics/logs/traces 独立开关",
        "license_status": "configuration-documentation",
        "permissions": "公开遥测导出配置边界；日志与追踪可能承载命令、工具输入和文件路径，只应授予具备访问控制与留存策略的目的地。",
        "summary": "官方网关配置：`telemetry.forward_to` 列出 OTLP 导出目的地，每项含 URL、`headers` 认证头，以及独立的 `metrics`、`logs`、`traces` 开关；默认仅 metrics。目的地 URL 必须使用 HTTPS，唯一例外是网关本机回环采集器，且回环导出受 SSRF 守卫与 `CLAUDE_GATEWAY_ALLOW_LOOPBACK=1` 约束。网关逐目的地转发 OTLP 信号，不缓冲、不重试或持久化遥测；日志和追踪的敏感度高于聚合指标。",
        "sources": [DOC_GATEWAY_CONFIG, DOC_GATEWAY_DEPLOY],
        "attributes": {
            "concept": "gateway telemetry forward_to OTLP destination configuration",
            "boundary": "记录公开目的地配置、信号开关、URL 与回环边界；不收录采集器内部模型、私有遥测字段、未公开导出算法或任何凭证值。",
        },
    },
]

relations = [
    {
        "source_id": "doc_gateway_required_upstreams_config",
        "source_label": "Gateway required upstreams block selects the inference destination",
        "relation": "exposes",
        "relation_label": "提供能力",
        "target_id": "doc_gateway_upstream_static_headers",
        "target_label": "上游 `headers:` 静态请求头：给单个网关上游发送固定、可模板化的自定义头",
        "channel_or_note": "upstreams 配置块挂载上游静态请求头条目。",
    },
    {
        "source_id": "doc_gateway_upstream_static_headers",
        "source_label": "上游 `headers:` 静态请求头：给单个网关上游发送固定、可模板化的自定义头",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_gateway_telemetry_forward_to_destination",
        "target_label": "`telemetry.forward_to` OTLP 目的地：URL、认证头与 metrics/logs/traces 独立开关",
        "channel_or_note": "上游请求头配置与遥测目的地认证头同属网关外部出口配置边界；二者独立挂载，不表示静态业务头进入遥测目的地。",
    },
    {
        "source_id": "doc_gateway_telemetry_forward_to_destination",
        "source_label": "`telemetry.forward_to` OTLP 目的地：URL、认证头与 metrics/logs/traces 独立开关",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "gateway_google_otlp_auth",
        "target_label": "网关遥测 Google Cloud OTLP 导出认证",
        "channel_or_note": "遥测目的地条目挂载既有 Google Cloud 凭证导出认证条目。",
    },
    {
        "source_id": "feat_otel_resource_attributes",
        "source_label": "telemetry.resource_attributes 固定标签（网关/Desktop/登录会话）",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_gateway_telemetry_forward_to_destination",
        "target_label": "`telemetry.forward_to` OTLP 目的地：URL、认证头与 metrics/logs/traces 独立开关",
        "channel_or_note": "既有 OTel 资源属性条目挂载网关遥测目的地配置条目。",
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
