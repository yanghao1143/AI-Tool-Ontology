#!/usr/bin/env python3
"""Round 158, 20-minute phase: add uncovered official desktop notification scope and
GitLab job-timeout versus agent turn-budget boundary. Deduped against disk latest JSON."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ONTO = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTO.read_text(encoding="utf-8"))
by_id = {i["id"]: i for i in ont["instances"]}
by_label = {i["label"]: i for i in ont["instances"]}
triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

DESKTOP = "https://code.claude.com/docs/en/desktop#get-notified-when-a-session-finishes"
GITLAB = "https://code.claude.com/docs/en/gitlab-ci-cd#advanced-configuration"

entries = [
    {
        "id": "doc_desktop_session_finish_notification_scope",
        "class": "Tool",
        "label": "Desktop 会话任务结束 OS 通知作用范围（session finish notification scope）",
        "summary": "桌面应用在 Code 会话完成当前任务、且用户当前未查看该会话时发送操作系统通知；属于某个项目的会话改为接收该项目的通知。条目只记录公开通知触发条件与作用范围，不收录设备令牌、推送通道内部投递或会话消息存储实现。",
        "source": DESKTOP,
        "section": "desktop",
        "topic": "session-finish notification scope",
        "relations": [
            ("integrates_with", "tool_push_notification", "通知范围挂载到既有 PushNotification 工具"),
            ("integrates_with", "doc_desktop_app_quickstart", "通知行为发生在桌面应用界面内"),
            ("integrates_with", "doc_project_when_to_use", "项目归属会话接收项目通知而非单会话通知"),
        ],
    },
    {
        "id": "doc_gitlab_job_timeout_vs_agent_turn_budget",
        "class": "CIIntegration",
        "label": "GitLab 作业超时关键字与代理回合预算边界（job timeout vs --max-turns）",
        "summary": "GitLab CI/CD 作业中，GitLab 作业级 timeout 关键字限制整个作业的执行时间；CLI --max-turns 限制代理前后往返迭代次数，二者是相互独立的限额。具体命令行参数可能随已安装的 @anthropic-ai/claude-code 版本变化，应在作业内用 claude --help 查看受支持选项。条目只记录公开配置边界，不收录 Runner 调度、内部排队或凭证流程。",
        "source": GITLAB,
        "section": "gitlab-ci-cd",
        "topic": "job timeout versus max-turns budget",
        "relations": [
            ("integrates_with", "ci_gitlab_pipeline", "超时与回合预算作用于 GitLab CI/CD 流水线作业"),
            ("integrates_with", "flag_max_turns", "作业级时间限额区别于既有 --max-turns 回合数上限"),
        ],
    },
]

batch_ids = {e["id"] for e in entries}
anchor_ids = {i["id"] for i in by_id.values()}
missing = sorted(
    {target for e in entries for _, target, _ in e["relations"]} - anchor_ids - batch_ids
)
if missing:
    raise SystemExit(f"missing relation anchors: {missing}")

added_inst = 0
added_rel = 0
now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

for e in entries:
    if e["id"] in by_id or e["label"] in by_label:
        continue
    inst = {
        "id": e["id"],
        "class": e["class"],
        "label": e["label"],
        "license_status": "official-doc-derived",
        "summary": e["summary"],
        "sources": [e["source"]],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": e["section"],
            "topic": e["topic"],
        },
    }
    ont["instances"].append(inst)
    by_id[e["id"]] = inst
    added_inst += 1

    cls_edge = (f"class:{e['class']}", "instance_of", e["id"])
    if cls_edge not in triples:
        ont["relations"].append({
            "source_id": f"class:{e['class']}",
            "source_label": f"class:{e['class']}",
            "relation": "instance_of",
            "relation_label": "instance_of",
            "target_id": e["id"],
            "target_label": e["label"],
            "channel_or_note": "",
        })
        triples.add(cls_edge)
        added_rel += 1

    for rel, target_id, note in e["relations"]:
        triple = (e["id"], rel, target_id)
        if triple in triples:
            continue
        target = by_id[target_id]
        ont["relations"].append({
            "source_id": e["id"],
            "source_label": e["label"],
            "relation": rel,
            "relation_label": rel,
            "target_id": target_id,
            "target_label": target["label"],
            "channel_or_note": note,
        })
        triples.add(triple)
        added_rel += 1

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_inst} relations={added_rel}")
print(f"totals instances={len(ont['instances'])} relations={len(ont['relations'])} boundaries={len(ont['boundaries'])}")
