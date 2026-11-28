#!/usr/bin/env python3
"""05-minute phase: add traceable changelog and official-doc concepts absent on disk."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
DOC = "https://code.claude.com/docs/en"
CHANGELOG = f"{DOC}/changelog"

NEW = [
    {
        "id": "entry_2_1_331_doctor_api_connectivity_section",
        "class": "Capability",
        "label": "doctor API connectivity section: reachability, HTTP status or error",
        "summary": "官方 changelog 2.1.331：claude doctor 增加 API 连通性分区；报告 API 是否可达，给出 HTTP 状态、错误原因，或说明为何未测试。条目只记录诊断可见性，不记录凭证或内部网络拓扑。",
        "sources": [CHANGELOG],
        "anchor": "cli_cmd_doctor",
        "relation": "integrates_with",
        "note": "连通性诊断属于 doctor 只读诊断能力。",
    },
    {
        "id": "entry_2_1_331_otel_usage_cache_tokens_span_fields",
        "class": "IntegrationArtifact",
        "label": "llm_request span: gen_ai usage, model, operation; input_tokens include prompt cache tokens",
        "summary": "官方 changelog 2.1.331：claude_code.llm_request 追踪 span 增加 gen_ai.usage.*、gen_ai.response.model 与 gen_ai.operation.name；gen_ai.usage.input_tokens 计入提示缓存 token。该条目只记录公开 OTel 字段口径。",
        "sources": [CHANGELOG],
        "anchor": "feat_otel_gen_ai_usage_model_operation_spans",
        "relation": "integrates_with",
        "note": "缓存 token 字段口径挂到既有 gen_ai OTel 事件锚点。",
    },
    {
        "id": "entry_2_1_331_permissiondenied_retry_only_requested_call",
        "class": "HookEvent",
        "label": "PermissionDenied retry:true resends only the originally requested call",
        "summary": "官方 changelog 2.1.331：PermissionDenied 钩子的 retry: true 语义被限定为：仅当调用方最初请求该被拒绝调用时才重试；它不授权自动重试其他派生或后续调用。",
        "sources": [CHANGELOG],
        "anchor": "hook_event_permission_denied",
        "relation": "integrates_with",
        "note": "重试边界属于 PermissionDenied 钩子决策语义。",
    },
    {
        "id": "entry_2_1_332_long_session_resume_memory_improvement",
        "class": "Session",
        "label": "Long conversation resume peak memory improvement",
        "summary": "官方 changelog 2.1.332：恢复长对话时的内存占用得到改进；条目记录会话恢复路径的内存口径，不推断具体内部缓存实现。",
        "sources": [CHANGELOG],
        "anchor": "session_resume_state",
        "relation": "integrates_with",
        "note": "长会话恢复内存改进挂到会话恢复状态锚点。",
    },
    {
        "id": "entry_2_1_332_startup_mcp_many_tools_memory_improvement",
        "class": "Capability",
        "label": "Startup memory improvement for MCP servers listing many tools",
        "summary": "官方 changelog 2.1.332：启动阶段面对列出大量工具的 MCP 服务器时内存占用得到改进；与首轮等待 MCP 就绪的配置分开建模。",
        "sources": [CHANGELOG],
        "anchor": "feat_mcp_startup_wait_ms",
        "relation": "integrates_with",
        "note": "MCP 工具清单规模相关启动内存改进挂到 MCP 启动行为锚点。",
    },
    {
        "id": "entry_2_1_332_hook_output_infinite_memory_freeze_fix",
        "class": "HookEvent",
        "label": "Hook unbounded output freeze and runaway memory fix",
        "summary": "官方 changelog 2.1.332：多数情况下修复钩子持续输出导致的冻结与内存失控；条目记录钩子输出边界风险，不收录钩子脚本内容或内部进程实现。",
        "sources": [CHANGELOG],
        "anchor": "hook_permission",
        "relation": "constrained_by",
        "note": "无界输出风险受钩子生命周期与资源边界约束。",
    },
    {
        "id": "entry_2_1_332_rewind_point_large_tracked_file_freeze_fix",
        "class": "Session",
        "label": "Rewind point freeze after large tracked file rewrite fix",
        "summary": "官方 changelog 2.1.332：大型被跟踪文件被重写后打开检查点回退点曾出现长时间冻结；修复后回退点打开路径与文件改写状态衔接。",
        "sources": [CHANGELOG],
        "anchor": "checkpoint_rewind_actions",
        "relation": "integrates_with",
        "note": "回退点冻结修复挂到 /rewind 菜单操作锚点。",
    },
    {
        "id": "entry_2_1_332_mcp_task_handle_id_1024_chars",
        "class": "Tool",
        "label": "MCP task handle ID supports up to 1024 characters",
        "summary": "官方 changelog 2.1.332：MCP 服务器任务 ID 超过 128 字符时曾报 malformed task handle；修复后最长 1024 字符的任务句柄 ID 可用。条目只记录公开长度边界。",
        "sources": [CHANGELOG],
        "anchor": "tool_mcp_resources",
        "relation": "integrates_with",
        "note": "任务句柄长度边界属于 MCP 工具调用协议行为。",
    },
    {
        "id": "entry_2_1_332_history_picker_shared_timestamp_stale_rows",
        "class": "Session",
        "label": "Fullscreen Ctrl+R history picker stale repeated rows on shared timestamp",
        "summary": "官方 changelog 2.1.332：提示共享时间戳时，全屏 Ctrl+R 历史选择器曾出现陈旧或重复行；修复后历史条目按时间戳与提示内容区分展示。",
        "sources": [CHANGELOG],
        "anchor": "session_picker",
        "relation": "integrates_with",
        "note": "历史选择器重复行修复挂到会话选择器锚点。",
    },
    {
        "id": "entry_2_1_332_code_mode_tool_input_list_typed_array_boundary",
        "class": "Tool",
        "label": "Code Mode tool input list >4096 items and large Typed Array refusal boundary",
        "summary": "官方 changelog 2.1.332：Code Mode 曾静默跳过输入列表超过 4096 项的工具调用；超大 Typed Array 会冻结，修复后该类输入被拒绝。条目记录公开输入规模边界。",
        "sources": [CHANGELOG],
        "anchor": "tool_task",
        "relation": "constrained_by",
        "note": "工具输入规模边界约束任务工具调用输入。",
    },
    {
        "id": "entry_2_1_332_grep_o_empty_match_multiline_nonutf8_fix",
        "class": "Tool",
        "label": "Grep -o empty match, multiline empty line, non-UTF-8 numbering and -A/-B with zero -C fix",
        "summary": "官方 changelog 2.1.332：Grep 修复 -o 在文件末尾无换行时漏掉空匹配；多行模式下 -o 增加空行或非 UTF-8 文件行号错位；零 -C 时 -A/-B 曾被忽略。",
        "sources": [CHANGELOG],
        "anchor": "tool_grep",
        "relation": "integrates_with",
        "note": "Grep 输出模式边界修复挂到 Grep 工具锚点。",
    },
]


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    instances = {i["id"]: i for i in data["instances"]}
    relations = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    relation_labels = {r["id"]: r["label"] for r in data["ontology"]["relation_types"]}

    added_i = added_r = 0
    for entry in NEW:
        if entry["id"] in instances:
            continue
        if entry["anchor"] not in instances:
            raise SystemExit(f"missing anchor: {entry['anchor']}")
        inst = {
            "id": entry["id"],
            "class": entry["class"],
            "label": entry["label"],
            "license_status": "changelog-derived",
            "summary": entry["summary"],
            "sources": entry["sources"],
            "attributes": {"origin": "official-changelog", "topic": entry["id"]},
        }
        instances[entry["id"]] = inst
        added_i += 1

        class_triple = ("class:" + entry["class"], "instance_of", entry["id"])
        if class_triple not in relations:
            data["relations"].append({
                "source_id": "class:" + entry["class"],
                "source_label": entry["class"],
                "relation": "instance_of",
                "relation_label": relation_labels.get("instance_of", "instance of"),
                "target_id": entry["id"],
                "target_label": inst["label"],
                "channel_or_note": "类到实例的层级归类关系。",
            })
            relations.add(class_triple)
            added_r += 1

        business = (entry["id"], entry["relation"], entry["anchor"])
        if business not in relations:
            data["relations"].append({
                "source_id": entry["id"],
                "source_label": inst["label"],
                "relation": entry["relation"],
                "relation_label": relation_labels[entry["relation"]],
                "target_id": entry["anchor"],
                "target_label": instances[entry["anchor"]]["label"],
                "channel_or_note": entry["note"],
            })
            relations.add(business)
            added_r += 1

    data["instances"] = list(instances.values())
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={added_i} relations={added_r}")
    print(f"totals instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")


if __name__ == "__main__":
    main()
