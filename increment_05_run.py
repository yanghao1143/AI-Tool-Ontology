#!/usr/bin/env python3
"""05-phase run: append verified, deduplicated changelog-derived concepts."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
CHANGELOG = "https://code.claude.com/docs/en/changelog"

NEW = [
    {
        "id": "fix_vscode_diff_notification_split_copy_stale",
        "class": "Capability",
        "label": "VS Code：关闭建议差异导致编辑未应用时补提示；已应答差异的分屏副本不再重复差异通知",
        "license_status": "changelog-derived",
        "summary": "官方 changelog 2.1.332：关闭建议 diff 留下未应用编辑时给出通知；已应答 diff 的分屏副本上停止重复 diff 通知。",
        "sources": [CHANGELOG],
        "attributes": {"area": "vscode-diff-notification", "version": "2.1.332"},
        "target": "claude_code_ide_extensions",
        "relation": "integrates_with",
        "note": "通知行为挂载到 IDE 交互界面分组。",
    },
    {
        "id": "improvement_computer_use_setup_screen_recording_resume",
        "class": "Capability",
        "label": "computer use 安装：屏幕录制权限提示可重启 Claude Code 并恢复对话",
        "license_status": "changelog-derived",
        "summary": "官方 changelog 2.1.332：computer use 设置流程中，屏幕录制权限提示可重启 Claude Code，并在重启后恢复聊天对话。",
        "sources": [CHANGELOG],
        "attributes": {"area": "computer-use-setup", "permission": "screen-recording", "resume": "chat-after-restart"},
        "target": "claude_code_ide_extensions",
        "relation": "integrates_with",
        "note": "安装权限流程挂载到客户端界面分组。",
    },
    {
        "id": "improvement_compressed_proxy_zlib_plain_error",
        "class": "Capability",
        "label": "代理/网关截断压缩响应时：回合以普通文案结束，不再暴露原始 ZlibError",
        "license_status": "changelog-derived",
        "summary": "官方 changelog 2.1.332：代理或网关切断、损坏压缩响应时，回合以普通文字错误结束，不再输出原始 “ZlibError fetching” 文本。",
        "sources": [CHANGELOG],
        "attributes": {"area": "proxy-gateway-error", "guard": "plain-text-error"},
        "target": "model_service_claude",
        "relation": "constrained_by",
        "note": "错误呈现受模型调用通道的网络代理边界约束。",
    },
    {
        "id": "improvement_hook_overflow_large_log_truncation",
        "class": "HookEvent",
        "label": "Hook 阻塞/失败或压缩后超大日志：约 50,000 字符以上文本截断，避免冻结与上下文溢出",
        "license_status": "changelog-derived",
        "summary": "官方 changelog 2.1.332：Hook 在回合中阻塞或失败，或在 /compact 后附带超大日志时，约 50,000 字符以上的文本被缩短，防止冻结和上下文溢出。",
        "sources": [CHANGELOG],
        "attributes": {"area": "hook-log", "threshold_chars": 50000, "trigger": ["hook-block", "hook-failure", "compact-large-log"]},
        "target": "hook_pre_tool_use",
        "relation": "integrates_with",
        "note": "日志截断边界挂载到 Hook 事件分组。",
    },
    {
        "id": "fix_local_mcp_server_stdout_freeze_ctrlc",
        "class": "Capability",
        "label": "本地 stdio MCP 服务器泛滥标准输出导致终端冻结：Ctrl+C 可忽略响应的冻结修复",
        "license_status": "changelog-derived",
        "summary": "官方 changelog 2.1.332：本地 MCP 服务器向标准输出大量刷屏时，终端冻结且忽略 Ctrl+C；该问题修复为不再出现此冻结。",
        "sources": [CHANGELOG],
        "attributes": {"area": "mcp-stdio", "channel": "standard-output", "symptom": "terminal-freeze"},
        "target": "mcp_protocol",
        "relation": "connects_via",
        "note": "stdout 刷屏问题经由 MCP stdio 传输通道。",
    },
    {
        "id": "fix_prompt_at_long_unbroken_string_hang",
        "class": "Capability",
        "label": "提示词或管道输入中 @ 后超长无分隔字符串（如内嵌字体的压缩 CSS）导致挂起修复",
        "license_status": "changelog-derived",
        "summary": "官方 changelog 2.1.332：提示词或管道输入中 @ 跟随超长无空白字符串（例如内嵌字体的 minified CSS）曾造成长时间挂起；该解析问题已修复。",
        "sources": [CHANGELOG],
        "attributes": {"area": "mention-parse", "input": "prompt-or-piped", "payload": "long-unbroken-string"},
        "target": "tool_read",
        "relation": "integrates_with",
        "note": "解析边界挂载到读取/提及工具分组。",
    },
    {
        "id": "fix_mcp_sse_stream_reconnect_tool_hang",
        "class": "Capability",
        "label": "SSE MCP 服务器事件流断开后重连端点异常：未手动重连前工具调用挂起或拒绝修复",
        "license_status": "changelog-derived",
        "summary": "官方 changelog 2.1.332：SSE MCP 服务器事件流被切断、换用新端点或未恢复后，曾挂起或拒绝所有工具调用，直到手动重连；该连接恢复问题已修复。",
        "sources": [CHANGELOG],
        "attributes": {"area": "mcp-sse-reconnect", "transport": "SSE", "symptom": "tool-call-hang-or-refused"},
        "target": "mcp_protocol",
        "relation": "connects_via",
        "note": "事件流恢复问题经由 MCP SSE 传输。",
    },
    {
        "id": "fix_remote_control_usage_limit_reset_report",
        "class": "Capability",
        "label": "Remote Control：用量限额重置后仍被报为已达上限的状态修复",
        "license_status": "changelog-derived",
        "summary": "官方 changelog 2.1.332：用量限额已经重置后，Remote Control、IDE 与 SDK 客户端仍可能报告达到上限；该状态同步问题已修复。",
        "sources": [CHANGELOG],
        "attributes": {"area": "remote-control-usage-limit", "clients": ["Remote Control", "IDE", "SDK"]},
        "target": "model_service_claude",
        "relation": "integrates_with",
        "note": "限额状态挂载到模型服务用量通道分组。",
    },
    {
        "id": "improvement_windows_company_pc_startup_stability",
        "class": "Capability",
        "label": "Windows 部分公司 PC：启动后无输出退出的稳定性修复",
        "license_status": "changelog-derived",
        "summary": "官方 changelog 2.1.332：在部分公司配发 Windows PC 上，Claude Code 启动后不久可能无输出退出；该稳定性问题已改善。",
        "sources": [CHANGELOG],
        "attributes": {"os": "Windows", "environment": "corporate-PC", "symptom": "silent-startup-exit"},
        "target": "claude_code_cli",
        "relation": "integrates_with",
        "note": "启动稳定性挂载到 CLI 运行形态分组。",
    },
    {
        "id": "improvement_computer_use_reduced_context_until_needed",
        "class": "Capability",
        "label": "computer use：在 Claude 使用前尽量少占上下文",
        "license_status": "changelog-derived",
        "summary": "官方 changelog 2.1.332：computer use 改进为在实际使用前减少上下文占用，避免早期视觉信息过度进入会话上下文。",
        "sources": [CHANGELOG],
        "attributes": {"area": "computer-use-context", "goal": "reduce-context-until-used"},
        "target": "session_compact",
        "relation": "integrates_with",
        "note": "上下文占用改进挂载到会话上下文分组。",
    },
]


def main() -> None:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    inst = d["instances"]
    rel = d["relations"]
    ids = {i["id"] for i in inst}
    triples = {(r["source_id"], r["relation"], r["target_id"]) for r in rel}

    added_instances = 0
    added_relations = 0
    for item in NEW:
        target = item.pop("target")
        relation = item.pop("relation")
        note = item.pop("note")
        if item["id"] in ids:
            continue
        inst.append(item)
        ids.add(item["id"])
        added_instances += 1
        triple = (item["id"], relation, target)
        if triple not in triples:
            rel.append({
                "source_id": item["id"],
                "source_label": item["label"],
                "relation": relation,
                "relation_label": relation,
                "target_id": target,
                "target_label": next((x["label"] for x in inst if x["id"] == target), target),
                "channel_or_note": note,
            })
            triples.add(triple)
            added_relations += 1

    DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added_instances={added_instances} added_relations={added_relations} total_instances={len(inst)} total_relations={len(rel)}")


if __name__ == "__main__":
    main()
