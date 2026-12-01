#!/usr/bin/env python3
"""Phase 10 round184: add verified OTel event and usage-metric monitoring entries."""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
SOURCE = "https://code.claude.com/docs/en/monitoring-usage.md"

# Reload the disk-latest JSON immediately before merging.
ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = {i["id"]: i for i in ontology["instances"]}
relations = ontology["relations"]
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}
existing_text = "\n".join(
    (i["id"] + " " + i["label"] + " " + i.get("summary", "")) for i in ontology["instances"]
).lower()

ANCHOR_EVENT = "otel_assistant_response_event"
DASHBOARD = "doc_analytics_team_enterprise_dashboard"
METRIC_BOUNDARY = "doc_data_metrics_exclude_code_prompts_paths"
SUBAGENTS = "cap_subagents"

entries = [
    {
        "id": "doc_otel_hook_registered_event",
        "class": "HookEvent",
        "label": "claude_code.hook_registered: session-start inventory emitted once per configured hook",
        "summary": "官方 monitoring-usage 文档：会话启动时为每个已配置 Hook 记录一次，用于盘点车队中活跃 Hook；与每次执行的 hook_execution_start、hook_execution_complete 事件互补。",
        "relations": [
            ("integrates_with", ANCHOR_EVENT, "集成"),
        ],
    },
    {
        "id": "doc_otel_hook_execution_start_event",
        "class": "HookEvent",
        "label": "claude_code.hook_execution_start: logged when one or more hooks begin executing for a hook event",
        "summary": "官方 monitoring-usage 文档：一个或多个 Hook 针对某 Hook 事件开始执行时记录；与 hook_execution_complete 成对，描述 Hook 执行起点。",
        "relations": [
            ("integrates_with", ANCHOR_EVENT, "集成"),
        ],
    },
    {
        "id": "doc_otel_api_refusal_event",
        "class": "IntegrationArtifact",
        "label": "claude_code.api_refusal: stop_reason refusal on a successful response stream, not an api_error event",
        "summary": "官方 monitoring-usage 文档：API 请求返回 stop_reason: refusal 时记录；拒绝出现在成功响应流而非 HTTP 错误，因此不触发 api_error；可按 api_request/api_error 同组属性统计拒绝频率。",
        "relations": [
            ("integrates_with", ANCHOR_EVENT, "集成"),
        ],
    },
    {
        "id": "doc_otel_api_retries_exhausted_event",
        "class": "IntegrationArtifact",
        "label": "claude_code.api_retries_exhausted: emitted once after a failed multi-attempt API request, alongside the final api_error",
        "summary": "官方 monitoring-usage 文档：API 请求多次尝试后最终失败时只记录一次，并与最终 api_error 事件同时发出；中间重试尝试不单独形成事件。",
        "relations": [
            ("integrates_with", ANCHOR_EVENT, "集成"),
        ],
    },
    {
        "id": "doc_otel_subagent_completed_event",
        "class": "IntegrationArtifact",
        "label": "claude_code.subagent_completed: subagent returns its result; roll up tool use and runtime by agent_type",
        "summary": "官方 monitoring-usage 文档：子代理完成并把结果返回发起会话时记录；可按 agent_type 汇总工具使用与运行时长；token/成本汇总需使用 token/cost 计数器并过滤 query_source=subagent。",
        "relations": [
            ("integrates_with", ANCHOR_EVENT, "集成"),
            ("integrates_with", SUBAGENTS, "集成"),
        ],
    },
    {
        "id": "doc_otel_internal_error_event",
        "class": "IntegrationArtifact",
        "label": "claude_code.internal_error: unexpected internal error records only error class and errno-style code; message and stack trace are excluded",
        "summary": "官方 monitoring-usage 文档：捕获未预期内部错误时记录；仅保存错误类名与 errno 风格代码，错误消息与堆栈不进入事件；Bedrock、Google Cloud Agent Platform 与 Microsoft Foundry 不发出该事件。",
        "relations": [
            ("integrates_with", ANCHOR_EVENT, "集成"),
        ],
    },
    {
        "id": "doc_otel_permission_mode_changed_event",
        "class": "IntegrationArtifact",
        "label": "claude_code.permission_mode_changed: emitted on permission-mode change; correlate calls through permission_mode on tool_decision",
        "summary": "官方 monitoring-usage 文档：权限模式切换时记录，包括 Shift+Tab 循环、退出计划模式与自动模式门禁；工具调用可通过 tool_decision 事件上的 permission_mode 分组。",
        "relations": [
            ("integrates_with", ANCHOR_EVENT, "集成"),
        ],
    },
    {
        "id": "doc_usage_metric_alerting_segmentation",
        "class": "Capability",
        "label": "Usage metric alert signals and standard-attribute segmentation: cost spike, unusual token consumption, high per-user session volume",
        "summary": "官方 monitoring-usage 文档：常见告警信号为成本突增、异常 token 消耗、特定用户会话量偏高；所有指标可按标准属性分组，model 属性覆盖 token.usage、cost.usage 与 lines_of_code.count；提交按模型拆分只能近似，需在 session.id 上连接 token 或成本指标并过滤 query_source=main，避免辅助与子代理请求分摊提交归属。",
        "relations": [
            ("integrates_with", DASHBOARD, "集成"),
            ("constrained_by", METRIC_BOUNDARY, "受边界约束"),
        ],
    },
]

added_instances = 0
added_relations = 0

for entry in entries:
    if entry["id"] in instances:
        continue
    event_name = entry["label"].split(":")[0].lower()
    if event_name and event_name in existing_text:
        continue

    instances[entry["id"]] = {
        "id": entry["id"],
        "class": entry["class"],
        "label": entry["label"],
        "license_status": "official-public-docs-derived",
        "summary": entry["summary"],
        "sources": [SOURCE],
    }
    added_instances += 1

    instance_triple = (f"class:{entry['class']}", "instance_of", entry["id"])
    if instance_triple not in existing_triples:
        relations.append({
            "source_id": f"class:{entry['class']}",
            "source_label": f"class:{entry['class']}",
            "relation": "instance_of",
            "relation_label": "归类为",
            "target_id": entry["id"],
            "target_label": entry["label"],
            "channel_or_note": "",
        })
        existing_triples.add(instance_triple)
        added_relations += 1

    for relation, target_id, relation_label in entry["relations"]:
        triple = (entry["id"], relation, target_id)
        if triple in existing_triples:
            continue
        target = instances[target_id]
        relations.append({
            "source_id": entry["id"],
            "source_label": entry["label"],
            "relation": relation,
            "relation_label": relation_label,
            "target_id": target_id,
            "target_label": target["label"],
            "channel_or_note": "official monitoring-usage documentation",
        })
        existing_triples.add(triple)
        added_relations += 1

ontology["instances"] = list(instances.values())
ontology["relations"] = relations

shutil.copy2(ONTOLOGY, ROOT / "claude_code_ontology.json.bak-round184")
ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8")

print(f"added_instances={added_instances} added_relations={added_relations}")
print(f"instances={len(ontology['instances'])} relations={len(ontology['relations'])} boundaries={len(ontology['boundaries'])}")
