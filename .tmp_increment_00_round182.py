#!/usr/bin/env python3
"""Round182 00-phase increment: headless stream/structured-output/stdin boundaries."""
import json
import pathlib

p = pathlib.Path("claude_code_ontology.json")
o = json.loads(p.read_text(encoding="utf-8"))
inst = {i["id"]: i for i in o["instances"]}
rels = {(r["source_id"], r["relation"], r["target_id"]): r for r in o["relations"]}
src = "https://code.claude.com/docs/en/headless"

new = [
    {
        "id": "doc_headless_stream_output_drain_cap",
        "class": "Capability",
        "label": "Headless stream output drain cap: slow consumer waits for queued output before exit, capped at 30 seconds",
        "license_status": "official-public-docs-derived",
        "summary": "stream-json 输出消费者读取较慢时，claude -p 退出前等待排队输出排空；等待时长随排队规模伸缩，上限 30 秒。边界：只约束退出前的本地输出排空，不等待服务端 MCP 后台任务，也不改变后台命令/子代理/Workflow/Monitor/loop 唤醒的退出等待规则。",
        "sources": [src],
        "attributes": {"drain_cap_seconds": 30, "output_format": "stream-json"},
        "permissions": "非交互脚本运行；不涉及额外权限授予。",
    },
    {
        "id": "doc_headless_structured_output_field_presence_boundary",
        "class": "AgentSDK",
        "label": "Structured output response field: structured_output absent when no valid result (e.g. request declined); script must check field presence",
        "license_status": "official-public-docs-derived",
        "summary": "--output-format json 配合 --json-schema 返回结构化结果；若运行结束未产生有效结构化输出（例如请求被拒绝），响应不包含 structured_output 字段，脚本使用前必须先检查字段是否存在。边界：JSON Schema format 关键字仅作为标注接受，不做客户端强制校验；该规则描述响应载荷形态，不等同于服务端模型保证。",
        "sources": [src],
        "attributes": {"field": "structured_output", "check_before_use": True},
        "permissions": "脚本消费结构化响应；不授予文件或网络访问权限。",
    },
    {
        "id": "doc_headless_unreadable_stdin_fallback_warning",
        "class": "PermissionBoundary",
        "label": "Unreadable stdin: warning printed to stderr and run continues with the command-line prompt",
        "license_status": "official-public-docs-derived",
        "summary": "启动进程断开导致 stdin 不可读时，Claude Code 向 stderr 打印警告，并继续使用命令行提示运行。边界：与管道 stdin 10MB 容量上限是两条独立输入规则；该兜底行为不改变无人值守权限提示与后台任务等待规则。",
        "sources": [src],
        "attributes": {"fallback": "command-line prompt", "warning_stream": "stderr"},
        "permissions": "输入通道边界；不放宽文件系统或命令执行权限。",
    },
]

relmap = {
    "doc_headless_stream_output_drain_cap": [
        ("instance_of", "class:Capability", "instance_of", ""),
        ("integrates_with", "doc_headless_subagent_stream_parent_tool_use_id", "集成", "流消息归属上下文"),
        ("integrates_with", "session_script_json", "集成", "脚本 JSON / stream-json 会话接口"),
        ("constrained_by", "doc_headless_background_wait_exit", "受边界约束", "退出阶段后台工作等待边界"),
    ],
    "doc_headless_structured_output_field_presence_boundary": [
        ("instance_of", "class:AgentSDK", "instance_of", ""),
        ("integrates_with", "sdk_structured_output", "集成", "SDK 结构化输出接口"),
        ("integrates_with", "flag_json_schema", "集成", "--json-schema 结构化输出 Schema"),
        ("integrates_with", "session_script_json", "集成", "脚本 JSON / stream-json 会话接口"),
    ],
    "doc_headless_unreadable_stdin_fallback_warning": [
        ("instance_of", "class:PermissionBoundary", "instance_of", ""),
        ("constrained_by", "doc_headless_stdin_10mb_cap", "受边界约束", "管道 stdin 10MB 容量上限"),
        ("integrates_with", "doc_headless_background_work_after_stdin_close", "集成", "stdin 关闭后的后台工作等待"),
    ],
}

label = {i["id"]: i["label"] for i in o["instances"]}
added_i = 0
added_r = 0
for n in new:
    if n["id"] in inst:
        print("skip existing", n["id"])
        continue
    inst[n["id"]] = n
    label[n["id"]] = n["label"]
    added_i += 1

for sid, rs in relmap.items():
    for rel, tgt, rlabel, note in rs:
        key = (sid, rel, tgt)
        if key in rels:
            continue
        rels[key] = {
            "source_id": sid,
            "source_label": label[sid],
            "relation": rel,
            "relation_label": rlabel,
            "target_id": tgt,
            "target_label": label.get(tgt, tgt),
            "channel_or_note": note,
        }
        added_r += 1

o["instances"] = list(inst.values())
o["relations"] = list(rels.values())
p.write_text(json.dumps(o, ensure_ascii=False, indent=2), encoding="utf-8")
print("added instances", added_i, "relations", added_r, "total", len(o["instances"]), len(o["relations"]))
