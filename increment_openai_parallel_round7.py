#!/usr/bin/env python3
"""Round 7 OpenAI parallel increment: official OpenAI REST API CLI and its repository."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTO.read_text(encoding="utf-8"))
existing = {i["id"]: i for i in ont["instances"]}
rel_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

SRC_REPO = "https://github.com/openai/openai-cli"
SRC_CLI_REF = "https://github.com/openai/openai-cli/blob/main/docs/cli-reference.md"
SRC_PLATFORM = "https://platform.openai.com/docs/introduction"

new_instances = [
    {
        "id": "product_openai_cli",
        "class": "Product",
        "label": "OpenAI CLI（官方 REST API 命令行工具，区别于 Codex 编程代理 CLI）",
        "license_status": "mixed-product-verify-official-terms",
        "summary": "OpenAI 官方命令行工具，面向 OpenAI REST API：支持发送 API 请求、生成图片并保存到本地、上传与取回文件、批量（Batch）运行请求，以及导出供脚本使用的 API 数据与 JSON 输出。该 CLI 是 API 接入终端，不是编程代理；README 明确说明编码代理场景应使用 Codex CLI。CLI 通过 OpenAI API 运行，模型调用与数据边界以 OpenAI 官方平台条款为准。",
        "sources": [SRC_REPO, SRC_CLI_REF, SRC_PLATFORM],
        "attributes": {
            "surface": "terminal-cli",
            "distinction": "OpenAI REST API CLI is separate from the Codex coding-agent CLI",
            "excludes": ["API keys", "credential constants", "billing amounts"],
        },
    },
    {
        "id": "repo_openai_cli",
        "class": "RepositoryArtifact",
        "label": "openai/openai-cli 官方 CLI 源码仓库（Apache-2.0）",
        "license_status": "apache-2.0-open-source-cli-repository-verify-license",
        "summary": "OpenAI 官方托管的 openai/openai-cli 源码仓库，提供 OpenAI REST API CLI 的发布二进制、安装方式（Homebrew、预编译二进制、Go 安装）、命令参考与开发指南；仓库 LICENSE 为 Apache License 2.0。开源代码许可与 CLI 调用 OpenAI 托管 API 的服务条款分开标注。",
        "sources": [SRC_REPO, SRC_CLI_REF],
        "attributes": {"repository_license": "Apache-2.0", "artifact_kind": "cli-source-repository"},
    },
]

new_relations = [
    ("vendor_openai", "offers", "product_openai_cli", "OpenAI 提供官方 REST API CLI 产品"),
    ("repo_openai_cli", "bundles", "product_openai_cli", "CLI 源码仓库承载对应命令行产品"),
    ("product_openai_cli", "documented_by", "repo_openai_cli", "CLI 产品由其官方源码仓库与命令参考文档说明"),
    ("product_openai_cli", "integrates_with", "product_openai_codex", "REST API CLI 与 Codex 编程代理 CLI 并存，README 按使用场景区分"),
    ("product_openai_cli", "integrates_with", "surface_terminal_cli", "CLI 运行于终端命令行形态"),
]

added_inst, added_rel = 0, 0
for inst in new_instances:
    if inst["id"] in existing:
        continue
    if any(i.get("label") == inst["label"] for i in ont["instances"]):
        continue
    ont["instances"].append(inst)
    existing[inst["id"]] = inst
    added_inst += 1

for src, rel, tgt, note in new_relations:
    if (src, rel, tgt) in rel_keys:
        continue
    if src not in existing or tgt not in existing:
        raise SystemExit(f"dangling relation endpoint: {src} / {rel} / {tgt}")
    ont["relations"].append({
        "source_id": src,
        "source_label": existing[src]["label"],
        "relation": rel,
        "relation_label": rel,
        "target_id": tgt,
        "target_label": existing[tgt]["label"],
        "channel_or_note": note,
    })
    rel_keys.add((src, rel, tgt))
    added_rel += 1

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_inst} relations={added_rel}")
print(f"baseline instances={len(ont['instances'])} relations={len(ont['relations'])} boundaries={len(ont['boundaries'])}")
