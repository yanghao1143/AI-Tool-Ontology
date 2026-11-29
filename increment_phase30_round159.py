#!/usr/bin/env python3
"""Phase 30 round 159: add scheduled-loop runtime concepts missing from the ontology."""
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
existing_targets = {i["id"] for i in instances}

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
SOURCE = "https://code.claude.com/docs/en/scheduled-tasks"

new_instances = [
    {
        "id": "doc_scheduled_loop_detach_keeps_running",
        "class": "Capability",
        "label": "后台附着会话分离而不自停循环（detach without stopping a self-paced loop）",
        "license_status": "official-doc-derived",
        "summary": "官方定时任务文档：附着到后台会话且 Claude 空闲时，在空提示框按两次 Ctrl+C 分离会话；自节奏循环仍在等待下一次迭代并按计划触发。若希望停止循环，应在分离前按 Esc。固定间隔循环不随 Ctrl+C/Esc 停止，需显式取消。条目只记录公开的分离与停止边界，不收录后台进程调度、唤醒队列内部实现或凭证流程。",
        "sources": [SOURCE + "#detach-without-stopping-a-loop"],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "scheduled-tasks",
            "topic": "detach attached background session without stopping self-paced loop",
        },
    },
    {
        "id": "doc_scheduled_loop_cron_interval_conversion",
        "class": "Capability",
        "label": "会话内循环间隔到 cron 表达式的单位、取整与步进边界（interval to cron conversion）",
        "license_status": "official-doc-derived",
        "summary": "官方定时任务文档：提供间隔时，/loop 将提示词间隔转换为 cron 表达式、安排作业并确认节拍与作业 ID。支持单位 s、m、h、d；秒按 cron 一分钟粒度向上取整；无法对齐到干净 cron 步进的间隔（如 7m、90m）取整到最近的可用步进，Claude 会说明所选结果。条目只记录公开时间表达式转换规则，不收录调度器内部队列或后台作业持久化实现。",
        "sources": [SOURCE + "#cron-expression-reference"],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "scheduled-tasks",
            "topic": "loop interval units, cron rounding and clean-step conversion",
        },
    },
    {
        "id": "doc_scheduled_fire_prompts_plain_text_non_executed",
        "class": "PermissionBoundary",
        "label": "定时触发中以纯文本送达而不执行的提示类别（scheduled-fire prompts delivered as plain text）",
        "license_status": "official-doc-derived",
        "summary": "官方定时任务文档：一次定时触发只会运行 Claude 可自行调用的技能；下列内容以纯文本送达而不执行：内置命令（如 /permissions、/model、/clear）；标记 disable-model-invocation: true 的技能（含内置 /verify）；被 skillOverrides 设置或 Skill 拒绝规则抑制的技能；MCP 提示（如 /mcp__github__list_prs）。该边界只区分定时运行时的送达形态与执行权限，不把提示型技能与框架动作混为同一概念。",
        "sources": [SOURCE + "#how-session-scoped-scheduled-tasks-run"],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "scheduled-tasks",
            "topic": "scheduled fire plain-text non-executed command and skill categories",
        },
    },
]

new_relations = [
    {
        "source_id": "doc_scheduled_loop_detach_keeps_running",
        "relation": "integrates_with",
        "target_id": "sched_loop",
        "channel_or_note": "分离与停止行为挂载到 CLI 会话内 /loop 轮询",
    },
    {
        "source_id": "doc_scheduled_loop_detach_keeps_running",
        "relation": "integrates_with",
        "target_id": "tool_schedule_wakeup",
        "channel_or_note": "分离后待唤醒的自节奏迭代继续按计划触发；分离前 Esc 才停止循环",
    },
    {
        "source_id": "doc_scheduled_loop_cron_interval_conversion",
        "relation": "integrates_with",
        "target_id": "sched_loop",
        "channel_or_note": "间隔到 cron 的转换作用于会话内 /loop 调度",
    },
    {
        "source_id": "doc_scheduled_loop_cron_interval_conversion",
        "relation": "integrates_with",
        "target_id": "tool_schedule_wakeup",
        "channel_or_note": "转换后的节拍与 ScheduleWakeup 自节奏唤醒衔接",
    },
    {
        "source_id": "doc_scheduled_fire_prompts_plain_text_non_executed",
        "relation": "constrained_by",
        "target_id": "sched_loop",
        "channel_or_note": "纯文本送达边界受会话内 /loop 定时触发规则约束",
    },
    {
        "source_id": "doc_scheduled_fire_prompts_plain_text_non_executed",
        "relation": "integrates_with",
        "target_id": "skill_invocation_restriction_fields",
        "channel_or_note": "disable-model-invocation 等调用限制与定时触发送达类别相互对应",
    },
]

for inst in new_instances:
    if inst["id"] in existing_ids:
        raise SystemExit(f"duplicate instance id: {inst['id']}")
    if inst["label"] in existing_labels:
        raise SystemExit(f"duplicate instance label: {inst['label']}")
    missing = [t for t in [r["target_id"] for r in new_relations if r["source_id"] == inst["id"]] if t not in existing_targets]
    if missing:
        raise SystemExit(f"dangling target: {missing}")
    instances.append(inst)

anchor_label = {i["id"]: i["label"] for i in instances}
for rel in new_relations:
    triple = (rel["source_id"], rel["relation"], rel["target_id"])
    if triple in existing_triples:
        continue
    if rel["target_id"] not in existing_targets:
        raise SystemExit(f"dangling relation target: {rel['target_id']}")
    relations.append(
        {
            "source_id": rel["source_id"],
            "source_label": anchor_label[rel["source_id"]],
            "relation": rel["relation"],
            "relation_label": rel["relation"],
            "target_id": rel["target_id"],
            "target_label": anchor_label[rel["target_id"]],
            "channel_or_note": rel["channel_or_note"],
        }
    )

ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added {len(new_instances)} instances, {len(new_relations)} relations; total {len(instances)} instances, {len(relations)} relations")
