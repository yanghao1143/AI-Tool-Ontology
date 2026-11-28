#!/usr/bin/env python3
"""45-minute phase round 2: add verified official changelog concepts not yet in the ontology."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
DOC = "https://code.claude.com/docs/en"
CHANGELOG = f"{DOC}/changelog"

NEW = [
    {
        "id": "entry_2_1_332_headless_claude_p_memory_use",
        "class": "Capability",
        "label": "claude -p / headless 运行内存占用改进",
        "summary": "官方 changelog 2.1.332：非交互 claude -p 运行的内存使用得到改进；条目只记录公开运行路径的内存口径，不推断内部缓存或进程实现。",
        "sources": [CHANGELOG],
        "anchor": "session_script_json",
        "relation": "integrates_with",
        "note": "无头 -p 内存改进挂到结构化脚本会话接口。",
    },
    {
        "id": "entry_2_1_332_mcp_tool_description_whole_in_tool_search",
        "class": "Capability",
        "label": "工具搜索中完整展示可容纳的长 MCP 工具描述",
        "summary": "官方 changelog 2.1.332：Code Mode 工具搜索在描述可完整容纳时展示长 MCP 工具描述；截断描述曾可能导致错误调用。边界：只记录展示规则，不改变 MCP 工具定义或权限。",
        "sources": [CHANGELOG],
        "anchor": "tool_mcp_resources",
        "relation": "integrates_with",
        "note": "MCP 工具描述展示规则挂到 MCP 资源与工具调用能力。",
    },
    {
        "id": "entry_2_1_332_proxy_gateway_long_conversation_size_limit_recovery",
        "class": "Session",
        "label": "代理/网关请求体积限制下长会话压缩恢复改进",
        "summary": "官方 changelog 2.1.332：代理或网关存在请求体积限制时，长对话在消息与 /compact 路径下的恢复得到改进；条目记录网络体积限制与会话压缩边界，不推断内部重试算法。",
        "sources": [CHANGELOG],
        "anchor": "entry_2_1_332_long_session_resume_memory_improvement",
        "relation": "integrates_with",
        "note": "体积限制恢复规则挂到长会话恢复改进锚点。",
    },
]


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    instances = {i["id"]: i for i in data["instances"]}
    relations = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    relation_labels = {x["id"]: x["label"] for x in data["ontology"]["relation_types"]}
    added_i = added_r = 0

    for e in NEW:
        if e["id"] in instances:
            continue
        if e["anchor"] not in instances:
            raise SystemExit(f"missing anchor {e['anchor']}")
        inst = {
            "id": e["id"],
            "class": e["class"],
            "label": e["label"],
            "license_status": "official-public-documentation-entry",
            "summary": e["summary"],
            "sources": e["sources"],
            "attributes": {"origin": "official-public-changelog", "topic": e["id"]},
        }
        instances[e["id"]] = inst
        added_i += 1
        key = (e["id"], e["relation"], e["anchor"])
        if key not in relations:
            data["relations"].append({
                "source_id": e["id"],
                "source_label": inst["label"],
                "relation": e["relation"],
                "relation_label": relation_labels[e["relation"]],
                "target_id": e["anchor"],
                "target_label": instances[e["anchor"]]["label"],
                "channel_or_note": e["note"],
            })
            relations.add(key)
            added_r += 1

    data["instances"] = list(instances.values())
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={added_i} relations={added_r}")
    print(f"totals instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")


if __name__ == "__main__":
    main()
