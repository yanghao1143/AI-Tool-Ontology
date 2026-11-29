#!/usr/bin/env python3
"""Apply round132 desktop scheduled-task concepts to the formal ontology."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
ONTO = ROOT / "claude_code_ontology.json"
SOURCE = "https://code.claude.com/docs/en/desktop-scheduled-tasks.md"

ont = json.loads(ONTO.read_text(encoding="utf-8"))
instances = {i["id"]: i for i in ont["instances"]}
relations = ont["relations"]
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

new_instances = [
    {
        "id": "doc_desktop_scheduled_task_missed_catchup_run",
        "class": "Session",
        "label": "桌面本地定时任务漏跑补跑：七天内仅补最近一次",
        "license_status": "official-public-docs-derived",
        "summary": "应用启动或电脑唤醒时，Desktop 检查过去七天内错过的运行；只针对最近一次错过时间启动一次补跑，更早的错过记录丢弃。每日任务错过六天，唤醒后只运行一次；补跑启动时显示通知。",
        "sources": [SOURCE],
        "attributes": {"note": "补跑语义属于本地 Desktop 任务；云端任务的触发与重试口径见 cloud scheduled tasks。"},
    },
    {
        "id": "perm_desktop_scheduled_task_permission_mode",
        "class": "PermissionBoundary",
        "label": "桌面定时任务独立权限模式与会话允许规则边界",
        "license_status": "official-public-docs-derived",
        "summary": "每个本地定时任务有自己的权限模式；~/.claude/settings.json 中的允许规则同样作用于任务会话。任务卡在权限提示时需在对应运行会话中处理；标记 requiresUserInteraction 的 MCP 工具每次调用都提示，不提供始终允许，因此这类运行会反复停滞。",
        "sources": [SOURCE],
        "attributes": {"note": "权限模式与任务会话边界；不等同于云端定时任务的 Auto Mode 默认口径。"},
    },
    {
        "id": "doc_desktop_scheduled_task_schedule_presets",
        "class": "Capability",
        "label": "桌面本地定时任务调度预设：Hourly/Daily/Weekdays/Weekly/Manual/Custom",
        "license_status": "official-public-docs-derived",
        "summary": "本地任务预设包含 Hourly、Daily、Weekdays、Weekly、Manual 与 Custom；Custom 为本地时间 cron 表达式，周日记为 0 而非 7，表单拒绝快于每小时一次的表达式。Manual 不排期，仅通过 Run now 触发；会话中 Claude 可设置未来单次运行或更短间隔。",
        "sources": [SOURCE],
        "attributes": {"note": "调度预设与最小间隔边界；云端任务和会话内 /loop 的调度口径分开建模。"},
    },
]

anchor = "sched_desktop"
relation_label = {r["id"]: r["label"] for r in ont["ontology"]["relation_types"]}

for inst in new_instances:
    if inst["id"] in instances:
        raise SystemExit(f"duplicate instance id: {inst['id']}")
    instances[inst["id"]] = inst
    # instance_of classification edge
    triple = (f"class:{inst['class']}", "instance_of", inst["id"])
    if triple not in existing_triples:
        relations.append({
            "source_id": triple[0],
            "source_label": f"class:{inst['class']}",
            "relation": "instance_of",
            "relation_label": relation_label["instance_of"],
            "target_id": inst["id"],
            "target_label": inst["label"],
            "channel_or_note": "",
        })
        existing_triples.add(triple)
    # business edge to existing Desktop scheduled task anchor
    triple = (inst["id"], "integrates_with", anchor)
    if triple not in existing_triples:
        anchor_label = instances[anchor]["label"]
        relations.append({
            "source_id": inst["id"],
            "source_label": inst["label"],
            "relation": "integrates_with",
            "relation_label": relation_label["integrates_with"],
            "target_id": anchor,
            "target_label": anchor_label,
            "channel_or_note": "官方 desktop-scheduled-tasks 文档挂载到既有桌面定时任务锚点",
        })
        existing_triples.add(triple)

ont["instances"] = list(instances.values())
ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added {len(new_instances)} instances; total {len(ont['instances'])} instances, {len(relations)} relations")
