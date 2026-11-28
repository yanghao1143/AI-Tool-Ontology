#!/usr/bin/env python3
"""45-minute phase: add verified official documentation concepts only after disk dedup."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
DOC = "https://code.claude.com/docs/en"
SRC_BY_PAGE = {
    "tools-reference": f"{DOC}/tools-reference",
    "subagents": f"{DOC}/subagents",
    "mcp": f"{DOC}/mcp",
}

NEW = [
    {
        "id": "doc_ask_user_question_timeout",
        "class": "Tool",
        "label": "AskUserQuestion auto-continue timeout (`askUserQuestionTimeout`)",
        "summary": "未回答的 AskUserQuestion 问题可按 askUserQuestionTimeout（60s/5m/10m）自动关闭，让 Claude 继续；超时不会代替用户作答。来源：官方 tools-reference 文档。",
        "sources": [SRC_BY_PAGE["tools-reference"]],
        "anchor": "tool_ask_user_question",
        "relation": "integrates_with",
        "note": "超时设置挂在 AskUserQuestion 提问工具行为上。",
    },
    {
        "id": "doc_subagent_mcp_servers_field",
        "class": "Capability",
        "label": "Subagent `mcpServers` frontmatter field",
        "summary": "子代理 frontmatter 的 mcpServers 字段可引用已配置服务器或内联 MCP 定义；内联服务器在子代理启动时连接，最后一个使用代理结束后断开；插件子代理忽略该字段。边界：只记录配置作用域，不收录内部 MCP 实现。",
        "sources": [SRC_BY_PAGE["subagents"]],
        "anchor": "cap_subagents",
        "relation": "integrates_with",
        "note": "mcpServers 字段属于子代理编排配置面。",
    },
    {
        "id": "doc_subagent_memory_scope_field",
        "class": "MemoryFile",
        "label": "Subagent `memory` persistent scope field (`user` / `project` / `local`)",
        "summary": "子代理 memory 字段选择 user/project/local 持久记忆作用域并开启跨会话学习；该作用域与主会话 Auto Memory 目录分开建模。",
        "sources": [SRC_BY_PAGE["subagents"]],
        "anchor": "mem_subagent_memory",
        "relation": "integrates_with",
        "note": "记忆作用域字段挂载到子代理独立记忆目录。",
    },
    {
        "id": "doc_subagent_concurrent_limit",
        "class": "Capability",
        "label": "Concurrent subagent limit and `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`",
        "summary": "默认会话同时运行 20 个子代理；达到上限后新的 Agent 派生失败并报 Concurrent subagent limit reached，数量回落到阈值以下才可再派生；环境变量可设为正整数；ultracode 会话豁免该限制。",
        "sources": [SRC_BY_PAGE["subagents"]],
        "anchor": "cap_subagents",
        "relation": "integrates_with",
        "note": "并发上限规则属于子代理编排能力边界。",
    },
    {
        "id": "doc_mcp_remote_http_server",
        "class": "Protocol",
        "label": "MCP remote HTTP server installation option",
        "summary": "MCP 安装流程提供远程 HTTP 服务器选项；公开文档记录服务器 URL 与认证配置入口，不暴露或推断服务端内部实现。",
        "sources": [SRC_BY_PAGE["mcp"]],
        "anchor": "mcp_protocol",
        "relation": "connects_via",
        "note": "远程 HTTP 接入选项经由 MCP 协议通道注册。",
    },
    {
        "id": "doc_mcp_remote_sse_server",
        "class": "Protocol",
        "label": "MCP remote SSE server installation option",
        "summary": "远程 SSE 是 MCP 服务器的另一种长事件流接入选项；配置记录 URL 与认证头规则，不收录内部服务器算法、密钥或未公开实现。",
        "sources": [SRC_BY_PAGE["mcp"]],
        "anchor": "mcp_protocol",
        "relation": "connects_via",
        "note": "远程 SSE 接入选项经由 MCP 事件流通道注册。",
    },
]

def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    instances = {i["id"]: i for i in data["instances"]}
    relations = {(r["source_id"], r["relation"], r["target_id"]): r for r in data["relations"]}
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
            "attributes": {"origin": "official-public-docs", "topic": e["id"]},
        }
        instances[e["id"]] = inst
        added_i += 1
        key = (e["id"], e["relation"], e["anchor"])
        if key not in relations:
            relations[key] = {
                "source_id": e["id"],
                "source_label": inst["label"],
                "relation": e["relation"],
                "relation_label": e["relation"].replace("_", " "),
                "target_id": e["anchor"],
                "target_label": instances[e["anchor"]]["label"],
                "channel_or_note": e["note"],
            }
            added_r += 1
    data["instances"] = list(instances.values())
    data["relations"] = list(relations.values())
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={added_i} relations={added_r}")
    print(f"totals instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")

if __name__ == "__main__":
    main()
