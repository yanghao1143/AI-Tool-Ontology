#!/usr/bin/env python3
"""Phase 10 round125 increment: Projects (claude-projects) uncovered boundary,
session, capability and coordinator-model concepts. Official public docs only."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
J = BASE / "claude_code_ontology.json"
data = json.loads(J.read_text(encoding="utf-8"))

insts = {i["id"]: i for i in data["instances"]}
rels = {(r["source_id"], r["relation"], r["target_id"]): r for r in data["relations"] if isinstance(r, dict)}

SRC = "https://code.claude.com/docs/en/claude-projects"

new_instances = [
    {
        "id": "doc_project_enforced_thread_daily_cap",
        "class": "SecurityBoundary",
        "label": "Projects enforced daily thread cap: 500 new threads per day across projects; a conversational thread-count request is a preference, not a hard cap",
        "license_status": "official-doc-derived",
        "summary": "官方 Projects 文档：跨所有项目每天强制上限为 500 个新线程；在对话里要求的并发线程数只是偏好、不是硬上限。运行中的线程、项目对话读取线程报告所耗 token、以及监听 PR 的空闲线程在 CI 失败或收到评审评论被唤醒时，都会继续计入套餐用量；无运行线程、无监听 PR 且无新消息的项目与归档项目空闲时不消耗套餐。",
        "sources": [SRC],
        "attributes": {
            "enforced_cap": "500 new threads per day across projects",
            "conversation_thread_limit": "preference, not enforced",
        },
    },
    {
        "id": "doc_project_plan_surface_provider_boundary",
        "class": "SecurityBoundary",
        "label": "Projects plan, surface and provider boundary: Pro/Max/Ultra beta; claude.ai/code, desktop and mobile; unavailable in CLI, VS Code, JetBrains, Bedrock, Vertex and Foundry",
        "license_status": "official-doc-derived",
        "summary": "官方 Projects 文档：公开 beta 面向 Pro、Max、Ultra 计划，尚未提供 Team/Enterprise；可用表面为 claude.ai/code、桌面应用 Code 标签页与移动应用，终端 CLI、VS Code 扩展与 JetBrains 插件不提供；线程通常为云会话，需要本机资源时经 Remote Control 在本机运行，两种情形模型提供方均为 Anthropic；不支持 Amazon Bedrock、Google Cloud Agent Platform（Vertex）与 Microsoft Foundry。",
        "sources": [SRC],
        "attributes": {
            "plans": "Pro, Max, Ultra public beta; Team and Enterprise not yet",
            "surfaces": "claude.ai/code, desktop app, Claude mobile app; not terminal CLI, VS Code extension, JetBrains plugin",
            "excluded_providers": "Amazon Bedrock, Google Agent Platform / Vertex, Microsoft Foundry",
        },
    },
    {
        "id": "doc_project_single_user_thread_ownership_boundary",
        "class": "SecurityBoundary",
        "label": "Projects single-user ownership: project cannot be shared; thread fixed to its origin project; projects cannot merge; local started session cannot be added directly",
        "license_status": "official-doc-derived",
        "summary": "官方 Projects 文档：项目归属单一用户，beta 期没有组织级管控，不能与他人共享；线程只能属于创建它的那个项目，不能在项目间移动或复制，也不能迁出成为独立会话；两个项目不能合并。本机自行启动的会话不能直接加入项目，只能把其工作带入项目；项目触达本机的方式是经 Remote Control 在本机运行线程。",
        "sources": [SRC],
        "attributes": {
            "ownership": "single user; no sharing; no org controls during beta",
            "thread_ownership": "fixed to origin project; cannot move, copy or stand alone",
            "merge": "projects cannot be merged",
        },
    },
    {
        "id": "doc_project_sandbox_pause_resume_fresh_clone",
        "class": "Session",
        "label": "Project cloud thread sandbox: pauses between turns; on resume failure it continues from a fresh clone and uncommitted changes may be lost",
        "license_status": "official-doc-derived",
        "summary": "官方 Projects 文档：云线程沙箱在回合之间暂停、线程继续时恢复；若沙箱无法恢复，线程从全新克隆继续，未提交改动可能丢失；长任务应及时提交并推送进行中的工作。该边界仅限云线程本地文件状态；数据库、外部 API 与部署等远程动作不在文件检查点覆盖范围内，仍由权限模式与权限规则约束。",
        "sources": [SRC],
        "attributes": {
            "sandbox_lifecycle": "pauses between turns; resumes when thread continues",
            "resume_failure": "fresh clone; uncommitted changes may be lost",
            "scope": "local file state only; remote systems are not checkpointed",
        },
    },
    {
        "id": "doc_project_usage_limit_auto_continue_setting",
        "class": "Capability",
        "label": "Project usage-limit auto-continue: thread or conversation resumes on quota reset by default; the project-wide General setting can disable it",
        "license_status": "official-doc-derived",
        "summary": "官方 Projects 文档：线程或项目对话触及五小时或周额度上限后等待，默认在额度重置后自动继续；Project settings > General 中的 Continue threads automatically when usage limits reset 可按整个项目关闭；关闭后需要在重置完成后向线程或对话发送消息才会继续。",
        "sources": [SRC],
        "attributes": {
            "default": "continue automatically when usage limit resets",
            "setting": "Project settings > General: Continue threads automatically when usage limits reset",
            "scope": "whole project; disabled continuation requires a manual message after reset",
        },
    },
    {
        "id": "doc_project_coordinator_model_separate",
        "class": "ModelService",
        "label": "Projects coordinator model: model for the project conversation, separate from per-thread model and effort settings",
        "license_status": "official-doc-derived",
        "summary": "官方 Projects 文档：Threads 设置决定新线程使用的模型与 effort；Coordinator 设置决定项目对话（统筹各线程的 Claude）所用模型。单个任务可在提示中要求使用其他模型，运行中的线程可通过其模型选择器切换；模型选择不授予仓库、网络或文件系统之外的额外权限。",
        "sources": [SRC],
        "attributes": {
            "threads_setting": "model and effort for new threads",
            "coordinator_setting": "model for the project coordinator conversation",
            "override": "per-task prompt request; running thread model picker",
        },
    },
]

anchors = {
    "product": "doc_project_when_to_use",
    "thread": "doc_project_thread_instruction_context_overview_status",
    "model": "doc_project_model_context_management",
    "claude_model": "model_service_claude",
}
for k, v in anchors.items():
    assert v in insts, v

new_relations = []
# class:X instance_of each new instance
for inst in new_instances:
    new_relations.append((
        f"class:{inst['class']}", f"class:{inst['class']}", "instance_of", "instance_of",
        inst["id"], inst["label"], "",
    ))

rel_specs = [
    ("doc_project_when_to_use", "constrained_by", "doc_project_enforced_thread_daily_cap"),
    ("doc_project_when_to_use", "constrained_by", "doc_project_plan_surface_provider_boundary"),
    ("doc_project_when_to_use", "constrained_by", "doc_project_single_user_thread_ownership_boundary"),
    ("doc_project_thread_instruction_context_overview_status", "constrained_by", "doc_project_sandbox_pause_resume_fresh_clone"),
    ("doc_project_thread_instruction_context_overview_status", "integrates_with", "doc_project_usage_limit_auto_continue_setting"),
    ("doc_project_model_context_management", "integrates_with", "doc_project_coordinator_model_separate"),
    ("doc_project_coordinator_model_separate", "depends_on", "model_service_claude"),
]

REL_LABELS = {
    "constrained_by": "受边界约束",
    "integrates_with": "集成",
    "depends_on": "依赖",
}

added_i, added_r = 0, 0
for inst in new_instances:
    if inst["id"] not in insts:
        data["instances"].append(inst)
        insts[inst["id"]] = inst
        added_i += 1

for src_id, rel, tgt_id in rel_specs:
    key = (src_id, rel, tgt_id)
    if key in rels:
        continue
    data["relations"].append({
        "source_id": src_id,
        "source_label": insts[src_id]["label"],
        "relation": rel,
        "relation_label": REL_LABELS[rel],
        "target_id": tgt_id,
        "target_label": insts[tgt_id]["label"],
        "channel_or_note": "official-public-docs",
    })
    rels[key] = True
    added_r += 1

J.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances: {added_i}; added relations: {added_r}")
print(f"total instances: {len(data['instances'])}; total relations: {len(data['relations'])}; boundaries: {len(data['boundaries'])}")
