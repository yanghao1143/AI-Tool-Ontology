#!/usr/bin/env python3
"""OpenAI Agents SDK parallel ontology increment for round 163.

Temporary helper; evidence-backed official Python SDK documentation only.
Not intended for a formal commit as a standalone script.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
TBOX = ROOT / "tbox_definition.json"

tbox = json.loads(TBOX.read_text(encoding="utf-8"))
ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
relation_label = {item["id"]: item["label"] for item in tbox["relation_types"]}

existing_ids = {item["id"] for item in ontology["instances"]}
existing_labels = {item.get("label", "").lower() for item in ontology["instances"]}
existing_triples = {
    (rel["source_id"], rel["relation"], rel["target_id"]) for rel in ontology["relations"]
}

new_instances = [
    {
        "id": "memctx_openai_agents_context",
        "class": "MemoryContext",
        "label": "Agents SDK · Context Management（本地运行上下文与模型可见上下文）",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "上下文对象、作用域与可用字段以 Agents SDK Python 官方文档为准；凭证、密钥与模型配额不记录在本体中。",
        "summary": "Context Management 区分两类上下文：代理代码在工具函数、移交回调与生命周期钩子中使用的本地运行上下文，以及模型生成响应时可见的上下文；本地代码上下文由 RunContextWrapper 的 context 属性承载。",
        "sources": ["https://openai.github.io/openai-agents-python/context/"],
        "attributes": {
            "framework": "OpenAI Agents SDK",
            "belongs_to": "OpenAI Agents SDK",
            "local_context_type": "RunContextWrapper.context",
        },
    },
    {
        "id": "cap_openai_agents_repl",
        "class": "Capability",
        "label": "Agents SDK · REPL 交互终端演示循环",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "REPL 工具函数名、交互行为与默认流式模式以 Agents SDK Python 官方文档为准。",
        "summary": "run_demo_loop 提供终端内快速、交互式的代理行为测试：循环读取用户输入并在轮次之间保留对话历史；默认采用流式模式展示代理输出。",
        "sources": ["https://openai.github.io/openai-agents-python/repl/"],
        "attributes": {
            "framework": "OpenAI Agents SDK",
            "belongs_to": "OpenAI Agents SDK",
            "entrypoint": "run_demo_loop",
        },
    },
    {
        "id": "cap_openai_agents_testing",
        "class": "Capability",
        "label": "Agents SDK · 与提供方无关的确定性测试工具集",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "测试覆盖范围、内存运行约束与禁用追踪行为以 Agents SDK Python 官方文档为准。",
        "summary": "SDK 提供确定性、提供方无关的测试工具，覆盖代理工作流、沙箱会话、Realtime 会话与语音管线；工具在内存中运行，不发起模型、沙箱提供方或 Realtime API 请求，并记录 SDK 自身管理的规范化交互。示例配方在单次运行中关闭追踪，避免测试活动上传到默认追踪处理器。",
        "sources": ["https://openai.github.io/openai-agents-python/testing/"],
        "attributes": {
            "framework": "OpenAI Agents SDK",
            "belongs_to": "OpenAI Agents SDK",
            "tested_workflows": ["Agent", "Sandbox", "Realtime", "Voice"],
            "network_requests": False,
        },
    },
    {
        "id": "cap_openai_agents_usage_metrics",
        "class": "Capability",
        "label": "Agents SDK · Token 用量与成本计量",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "用量字段、计量口径与限额用途以 Agents SDK Python 官方文档为准；具体费用由 OpenAI 官方控制台与计费文档规定。",
        "summary": "每次代理运行自动追踪 Token 用量，可从运行上下文读取，用于监控成本、强制限额或记录分析；记录包含 LLM API 调用次数、输入/输出/总 Token、逐请求用量条目，以及缓存命中与缓存写入 Token 等明细。",
        "sources": ["https://openai.github.io/openai-agents-python/usage/"],
        "attributes": {
            "framework": "OpenAI Agents SDK",
            "belongs_to": "OpenAI Agents SDK",
            "metrics": ["requests", "input_tokens", "output_tokens", "total_tokens", "cached_tokens", "cache_write_tokens"],
        },
    },
    {
        "id": "cap_openai_agents_configuration",
        "class": "Capability",
        "label": "Agents SDK · SDK 级默认配置",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "启动默认值、适用范围与代理/运行级配置边界以 Agents SDK Python 官方文档为准。",
        "summary": "Configuration 集中管理应用启动时通常一次性设置的 SDK 默认项，包括默认 OpenAI 密钥与客户端、默认 OpenAI API 形态、追踪导出默认值与日志行为；这些默认项也作用于沙箱工作流，但沙箱工作区、沙箱客户端与会话复用另行配置，代理或单次运行的专属配置与本层级分开。",
        "sources": ["https://openai.github.io/openai-agents-python/config/"],
        "attributes": {
            "framework": "OpenAI Agents SDK",
            "belongs_to": "OpenAI Agents SDK",
            "scope": "application-startup-sdk-defaults",
        },
    },
]

business_relations = [
    ("product_openai_agents_sdk", "exposes", "memctx_openai_agents_context", "Agents SDK 暴露本地运行上下文与模型可见上下文管理"),
    ("product_openai_agents_sdk", "exposes", "cap_openai_agents_repl", "Agents SDK 暴露 REPL 交互式演示循环"),
    ("product_openai_agents_sdk", "exposes", "cap_openai_agents_testing", "Agents SDK 暴露提供方无关的确定性测试工具集"),
    ("product_openai_agents_sdk", "exposes", "cap_openai_agents_usage_metrics", "Agents SDK 暴露 Token 用量与成本计量"),
    ("product_openai_agents_sdk", "exposes", "cap_openai_agents_configuration", "Agents SDK 暴露 SDK 级默认配置"),
]

added_instances = []
added_relations = []
skipped = []

for inst in new_instances:
    if inst["id"] in existing_ids:
        skipped.append(inst["id"])
        continue
    if inst["label"].lower() in existing_labels:
        skipped.append(inst["id"] + " (label duplicate)")
        continue
    ontology["instances"].append(inst)
    added_instances.append(inst)
    existing_ids.add(inst["id"])
    existing_labels.add(inst["label"].lower())

    triple = ("class:" + inst["class"], "instance_of", inst["id"])
    if triple not in existing_triples:
        ontology["relations"].append(
            {
                "source_id": triple[0],
                "source_label": inst["class"],
                "relation": "instance_of",
                "relation_label": relation_label["instance_of"],
                "target_id": inst["id"],
                "target_label": inst["label"],
                "channel_or_note": "",
            }
        )
        added_relations.append(triple)

for source, relation, target, note in business_relations:
    triple = (source, relation, target)
    if triple in existing_triples:
        skipped.append(source + " " + relation + " " + target)
        continue
    if source not in existing_ids or target not in existing_ids:
        raise SystemExit(f"missing endpoint: {source} -> {target}")
    source_inst = next(x for x in ontology["instances"] if x["id"] == source)
    target_inst = next(x for x in ontology["instances"] if x["id"] == target)
    ontology["relations"].append(
        {
            "source_id": source,
            "source_label": source_inst["label"],
            "relation": relation,
            "relation_label": relation_label[relation],
            "target_id": target,
            "target_label": target_inst["label"],
            "channel_or_note": note,
        }
    )
    added_relations.append(triple)
    existing_triples.add(triple)

shutil.copy2(ONTOLOGY, ROOT / "claude_code_ontology.json.bak-openai-round163")
ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8")

print(f"added_instances={len(added_instances)} added_relations={len(added_relations)} skipped={skipped}")
