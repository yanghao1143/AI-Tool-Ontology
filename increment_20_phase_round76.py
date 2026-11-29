#!/usr/bin/env python3
"""Phase 20 round76: add four verified 2.1.332 changelog fix entries with wiring."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"
SRC = "https://code.claude.com/docs/en/changelog?version=2.1.332"

o = json.loads(ONTO.read_text(encoding="utf-8"))
inst = {i["id"]: i for i in o["instances"]}
rels = {(r["source_id"], r["relation"], r["target_id"]): r for r in o["relations"]}

new_entries = [
    {
        "id": "fix_compaction_repeated_failure_prompt_too_long",
        "class": "Capability",
        "label": "重复自动压缩失败后上下文极限再压缩可续跑，避免 Prompt is too long 中断",
        "license_status": "official-changelog-verified",
        "permissions": "行为边界以官方 2.1.332 changelog 为准；不推断内部压缩算法实现。",
        "summary": "修复此前重复自动压缩失败后，回合在上下文极限处直接以 Prompt is too long 结束；现在再执行一次压缩即可让会话继续运行。",
        "sources": [SRC],
        "attributes": {"version": "2.1.332", "change_type": "Fixed"},
        "anchor": "doc_context_window_automatic_compaction_before_limit",
    },
    {
        "id": "fix_hook_unbounded_output_freeze_memory",
        "class": "Capability",
        "label": "Hook 持续无结束输出导致冻结与内存失控的修复",
        "license_status": "official-changelog-verified",
        "permissions": "仅记录官方修复现象与边界；不收录 Hook 内部实现或绕过步骤。",
        "summary": "修复多数情况下 Hook 打印无结束输出时出现的界面冻结与内存失控问题；属于 Hooks 生命周期稳定性修复。",
        "sources": [SRC],
        "attributes": {"version": "2.1.332", "change_type": "Fixed"},
        "anchor": "hook_lifecycle",
    },
    {
        "id": "fix_mcp_sse_event_stream_reconnect_hang",
        "class": "Capability",
        "label": "SSE MCP 服务器事件流断开后重连前挂起或拒绝工具调用的修复",
        "license_status": "official-changelog-verified",
        "permissions": "仅记录官方连接稳定性现象；不推断协议内部帧格式。",
        "summary": "修复 SSE 传输的 MCP 服务器在事件流被切断、换到新端点或未恢复时，挂起或拒绝全部工具调用，直到手动重连的问题。",
        "sources": [SRC],
        "attributes": {"version": "2.1.332", "change_type": "Fixed"},
        "anchor": "mcp_protocol",
    },
    {
        "id": "fix_fullscreen_footer_label_wrap_wrong_line_copy",
        "class": "Capability",
        "label": "全屏选中文本时页脚右侧标签换行错位导致复制错行的修复",
        "license_status": "official-changelog-verified",
        "permissions": "仅记录官方界面修复现象；不推断渲染内部实现。",
        "summary": "修复全屏模式下选中文本把页脚右侧标签挤到第二行、文本位置移到鼠标下方从而可能复制错误行的界面问题。",
        "sources": [SRC],
        "attributes": {"version": "2.1.332", "change_type": "Fixed"},
        "anchor": "fix_fullscreen_transcript_cursor_search_follow",
    },
]

added_inst = 0
added_rel = 0
for e in new_entries:
    anchor = e.pop("anchor")
    if e["id"] in inst:
        continue
    o["instances"].append(e)
    inst[e["id"]] = e
    added_inst += 1
    # instance_of class edge (source = class:ID, target = instance, matching existing shape)
    key = (f"class:{e['class']}", "instance_of", e["id"])
    if key not in rels:
        rels[key] = {
            "source_id": f"class:{e['class']}",
            "source_label": e["class"],
            "relation": "instance_of",
            "relation_label": "instance of",
            "target_id": e["id"],
            "target_label": e["label"],
            "channel_or_note": None,
        }
        added_rel += 1
    # business wiring edge
    key2 = (e["id"], "integrates_with", anchor)
    if key2 not in rels:
        rels[key2] = {
            "source_id": e["id"],
            "source_label": e["label"],
            "relation": "integrates_with",
            "relation_label": "integrates with",
            "target_id": anchor,
            "target_label": inst[anchor]["label"],
            "channel_or_note": "2.1.332 changelog fix wired to existing anchor",
        }
        added_rel += 1

o["relations"] = list(rels.values())
ONTO.write_text(json.dumps(o, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={added_inst} added_relations={added_rel}")
print(f"total_instances={len(o['instances'])} total_relations={len(o['relations'])}")
