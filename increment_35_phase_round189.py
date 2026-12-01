#!/usr/bin/env python3
"""Phase 35 round 189: add streaming watchdog timer scope mechanisms from official network-config doc."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = data["instances"]
relations = data["relations"]

existing_ids = {i["id"] for i in instances}
existing_labels = {i["label"] for i in instances}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}
existing_targets = existing_ids

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
SOURCE = "https://code.claude.com/docs/en/network-config"

anchors = [
    "env_stream_first_byte_timeout_ms",
    "env_enable_stream_watchdog",
    "env_stream_idle_timeout_ms",
    "env_enable_byte_watchdog",
    "env_byte_stream_idle_timeout_ms",
    "env_api_force_idle_timeout",
    "boundary_network",
    "feat_fast_mode_remote",
    "doc_network_required_outbound_hosts_policy",
]
missing = [a for a in anchors if a not in existing_targets]
if missing:
    raise SystemExit(f"missing relation anchors: {missing}")

REL_LABELS = {
    "instance_of": "是实例",
    "integrates_with": "集成",
    "constrained_by": "受边界约束",
}

new_instances = [
    {
        "id": "doc_stream_first_byte_deadline_mechanism",
        "class": "Capability",
        "label": "首字节截止定时器：无响应头到达即中止，按提供商通道限定覆盖范围",
        "license_status": "official-doc-derived",
        "summary": "官方网络配置文档：first-byte deadline 在请求发出后未收到任何响应头时中止请求；覆盖直连 Anthropic API 与 Claude Platform on AWS（含经 HTTPS 代理），当 ANTHROPIC_BASE_URL 或 ANTHROPIC_AWS_BASE_URL 将路由交给网关时不运行；Bedrock 需显式开关，Google Cloud Agent Platform 与 Microsoft Foundry 不运行。该定时器触发时响应尚未开始，不保留部分输出。条目只记录公开覆盖矩阵与边界，不收录内部重试调度算法。",
        "sources": [SOURCE],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "network-config streaming idle watchdogs",
            "topic": "first-byte deadline watchdog provider coverage scope",
        },
    },
    {
        "id": "doc_stream_event_level_watchdog",
        "class": "Capability",
        "label": "事件级看门狗：无可解析响应事件即中止，所有提供商适用",
        "license_status": "official-doc-derived",
        "summary": "官方网络配置文档：event-level watchdog 在响应事件无法解析时中止流；适用于每一个提供商。非 Bedrock 通道上，到达字节（含 keep-alive ping）会在有限窗口内重置该看门狗：字节约每 10 秒到达时约 5 分钟，网关 15 秒 ping 下约 7.5 分钟；Bedrock 上到达字节不会重置事件级看门狗。条目只记录公开重置规则与适用范围，不收录流解析内部实现。",
        "sources": [SOURCE],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "network-config streaming idle watchdogs",
            "topic": "event-level watchdog provider coverage and byte reset rule",
        },
    },
    {
        "id": "doc_stream_byte_level_watchdog",
        "class": "Capability",
        "label": "字节级看门狗：线路无字节（含 SSE ping）即中止，Bedrock 上替换体空闲超时",
        "license_status": "official-doc-derived",
        "summary": "官方网络配置文档：byte-level watchdog 在线路上无任何字节到达（包括 SSE keep-alive ping）时中止流；覆盖直连 Anthropic API、Claude Platform on AWS 与网关连接（含自定义 ANTHROPIC_BASE_URL），Bedrock 需显式开关；Google Cloud Agent Platform 与 Microsoft Foundry 不运行。在 Bedrock 上字节级看门狗替换体空闲超时，而非与之并行运行。条目只记录公开覆盖与替换关系，不收录底层连接状态机细节。",
        "sources": [SOURCE],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "network-config streaming idle watchdogs",
            "topic": "byte-level watchdog coverage and Bedrock body-timeout replacement",
        },
    },
    {
        "id": "doc_stream_body_idle_timeout",
        "class": "Capability",
        "label": "响应体空闲超时：计入等待响应头，与看门狗阈值相互独立",
        "license_status": "official-doc-derived",
        "summary": "官方网络配置文档：body idle timeout 在无字节到达（含等待响应头期间）时触发；适用于直连 API、Platform 与 Bedrock 显式开关之外的提供商通道，除非 API_FORCE_IDLE_TIMEOUT 改变其行为。体空闲超时与各看门狗独立运行：要延长流停顿窗口，必须分别调高或关闭看门狗阈值，不能只调整其中一处。条目只记录公开超时归属与独立性边界。",
        "sources": [SOURCE],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "network-config streaming idle watchdogs",
            "topic": "body idle timeout provider scope and independence from watchdogs",
        },
    },
    {
        "id": "doc_fast_mode_availability_check_direct_egress",
        "class": "Capability",
        "label": "Fast mode 可用性检查直连 api.anthropic.com，经配置代理而非 LLM 网关",
        "license_status": "official-doc-derived",
        "summary": "官方网络配置文档：当会话经由 ANTHROPIC_BASE_URL 设置的 LLM 网关访问时，fast mode 可用性检查仍发往 api.anthropic.com，并走已配置的任意 HTTP 代理，不发往网关。组织代理/防火墙清单需为此保留该主机可达；条目只记录公开路由边界，不收录检查请求内部鉴权或灰度判定字段。",
        "sources": [SOURCE],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "network-config cloud provider and LLM gateway routing",
            "topic": "fast mode availability check direct egress bypasses gateway",
        },
    },
]

planned = [
    ("doc_stream_first_byte_deadline_mechanism", "instance_of", "class:Capability"),
    ("doc_stream_first_byte_deadline_mechanism", "integrates_with", "env_stream_first_byte_timeout_ms"),
    ("doc_stream_first_byte_deadline_mechanism", "constrained_by", "boundary_network"),
    ("doc_stream_event_level_watchdog", "instance_of", "class:Capability"),
    ("doc_stream_event_level_watchdog", "integrates_with", "env_enable_stream_watchdog"),
    ("doc_stream_event_level_watchdog", "integrates_with", "env_stream_idle_timeout_ms"),
    ("doc_stream_event_level_watchdog", "constrained_by", "boundary_network"),
    ("doc_stream_byte_level_watchdog", "instance_of", "class:Capability"),
    ("doc_stream_byte_level_watchdog", "integrates_with", "env_enable_byte_watchdog"),
    ("doc_stream_byte_level_watchdog", "integrates_with", "env_byte_stream_idle_timeout_ms"),
    ("doc_stream_byte_level_watchdog", "constrained_by", "boundary_network"),
    ("doc_stream_body_idle_timeout", "instance_of", "class:Capability"),
    ("doc_stream_body_idle_timeout", "integrates_with", "env_api_force_idle_timeout"),
    ("doc_stream_body_idle_timeout", "constrained_by", "boundary_network"),
    ("doc_fast_mode_availability_check_direct_egress", "instance_of", "class:Capability"),
    ("doc_fast_mode_availability_check_direct_egress", "integrates_with", "feat_fast_mode_remote"),
    ("doc_fast_mode_availability_check_direct_egress", "integrates_with", "doc_network_required_outbound_hosts_policy"),
    ("doc_fast_mode_availability_check_direct_egress", "constrained_by", "boundary_network"),
]

by_id = {i["id"]: i for i in instances}
added_inst = 0
for inst in new_instances:
    if inst["id"] in existing_ids or inst["label"] in existing_labels:
        continue
    instances.append(inst)
    by_id[inst["id"]] = inst
    added_inst += 1

added_rel = 0
for src, rel, tgt in planned:
    triple = (src, rel, tgt)
    if triple in existing_triples:
        continue
    if src not in by_id or (not tgt.startswith("class:") and tgt not in existing_targets):
        raise SystemExit(f"dangling endpoint in {triple}")
    relations.append({
        "source_id": src,
        "source_label": by_id[src]["label"],
        "relation": rel,
        "relation_label": REL_LABELS[rel],
        "target_id": tgt,
        "target_label": by_id[tgt]["label"] if tgt in by_id else tgt,
        "channel_or_note": "official network-config documentation",
    })
    added_rel += 1

ONTOLOGY.write_text(
    json.dumps({"ontology": data["ontology"], "instances": instances, "relations": relations, "boundaries": data["boundaries"]},
               ensure_ascii=False, indent=2),
    encoding="utf-8",
)
print(f"added instances={added_inst} relations={added_rel} total instances={len(instances)} relations={len(relations)}")
