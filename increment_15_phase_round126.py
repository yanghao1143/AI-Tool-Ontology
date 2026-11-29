#!/usr/bin/env python3
"""Round126 (15 phase): JetBrains IDE doc uncovered transport/auth/security boundaries.
Deduped by instance id, label and relation triple against disk latest JSON."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTO.read_text(encoding="utf-8"))
existing = {i["id"]: i for i in ont["instances"]}
labels = {i["label"] for i in ont["instances"]}
triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

DOC_JB = "https://code.claude.com/docs/en/jetbrains"

# id, class, label, summary, license, anchors[(relation, target)], source, note
entries = [
    (
        "doc_jetbrains_plugin_external_cli_boundary",
        "PermissionBoundary",
        "JetBrains 插件不内置 CLI：依赖独立安装的 claude 命令与 PATH/自定义命令配置",
        "JetBrains 插件在 IDE 集成终端内运行 claude 命令并连接，不自带 CLI 副本；须先单独安装 Claude Code CLI，插件在 claude 不在 PATH 时给出 Cannot launch Claude Code 通知；可在插件 Claude command 设置填写完整路径或 npx 启动命令。",
        "official-doc-derived",
        [("integrates_with", "surface_jetbrains_plugin"), ("integrates_with", "claude_code_cli")],
        DOC_JB,
        "plugin runs external claude CLI; no bundled copy",
    ),
    (
        "doc_jetbrains_ide_mcp_server_transport_auth",
        "SecurityBoundary",
        "内置 IDE MCP 服务器（ide）：本地临时端口、ws 明文与锁文件随机令牌鉴权",
        "插件激活时本地运行名为 ide 的内置 MCP 服务器，对 /mcp 隐藏且无需配置；监听操作系统分配的临时、不可配置端口，传输为未加密 ws://；每次 IDE 启动生成随机鉴权令牌写入 ~/.claude/ide/<port>.lock（设置 CLAUDE_CONFIG_DIR 时改写至其 ide/ 子目录），CLI 以 X-Claude-Code-Ide-Authorization 请求头呈现；loopback 下本地攻击者可同时读取流量与锁文件，TLS 在该场景不额外提供防护。",
        "official-doc-derived",
        [("integrates_with", "surface_jetbrains_plugin"), ("integrates_with", "doc_jetbrains_ide_mcp_visible_tool_rpc_filter")],
        DOC_JB,
        "builtin ide MCP server transport, ephemeral port, lock-file token",
    ),
    (
        "doc_jetbrains_ide_mcp_visible_tool_rpc_filter",
        "Tool",
        "IDE MCP 服务器仅 getDiagnostics 对模型可见，其余内部 RPC 在工具列表前过滤",
        "服务器托管多个工具，但模型只可见只读的 mcp__ide__getDiagnostics（返回指定文件或活动编辑器的单文件 IDE 检查诊断）；打开 diff、读取选择等其余内部 RPC 仅供 CLI 自身 UI 使用，在进入模型工具列表前被过滤；JetBrains 插件不向模型暴露代码执行工具。",
        "official-doc-derived",
        [("integrates_with", "surface_jetbrains_plugin"), ("integrates_with", "doc_jetbrains_diagnostic_sharing_get_diagnostics")],
        DOC_JB,
        "only getDiagnostics visible; internal RPC filtered; no code-exec tool",
    ),
    (
        "doc_jetbrains_ide_server_network_interface_bind",
        "SecurityBoundary",
        "IDE MCP 端口监听网卡绑定：默认 loopback；开放所有网卡时会话流量与令牌经 ws 明文跨局域网",
        "服务器绑定网卡由插件 Networking（Advanced）的 Accept connections from all network interfaces 控制；关闭时仅监听 127.0.0.1，其他主机不可达；开启后端口可被局域网访问，连接仍需锁文件令牌，但因传输为明文 ws://，会话流量与令牌在网络上明文传输；仅在 loopback 不通（如 WSL2 NAT 或远程 IDE）时开启，WSL2 优先使用 mirrored networking 以保持 loopback。",
        "official-doc-derived",
        [("integrates_with", "surface_jetbrains_plugin"), ("constrained_by", "doc_jetbrains_ide_mcp_server_transport_auth")],
        DOC_JB,
        "bind interface loopback vs all-interfaces; cleartext LAN caveat",
    ),
    (
        "doc_jetbrains_remote_dev_plugin_host_install",
        "IntegrationArtifact",
        "JetBrains Remote Development：插件须安装在远程主机而非本地客户端",
        "使用 JetBrains Remote Development 时，插件须通过远程主机的 Settings → Plugin (Host) 安装，不能安装在本地客户端机器上。",
        "official-doc-derived",
        [("integrates_with", "surface_jetbrains_plugin")],
        DOC_JB,
        "remote dev plugin installed on remote host, not local client",
    ),
    (
        "doc_jetbrains_acceptedits_config_file_execution_risk",
        "PermissionBoundary",
        "acceptEdits 模式下 JetBrains 可修改被 IDE 自动执行的配置文件，存在权限提示绕过风险边界",
        "在 JetBrains IDE 中以 acceptEdits 权限模式运行时，Claude 可能修改可被 IDE 自动执行的配置文件；acceptEdits 与 auto 模式都会在工作目录内不经询问批准编辑（protected paths 除外），可能放大绕过 Bash 权限提示的风险；官方建议编辑使用 Manual 模式、仅配合可信提示并留意可修改文件范围。",
        "official-doc-derived",
        [("constrained_by", "perm_accept_edits"), ("integrates_with", "surface_jetbrains_plugin")],
        DOC_JB,
        "acceptEdits config-file auto-execution risk; prefer Manual mode",
    ),
]

# Validate anchors exist before writing; anchors listed in this batch are added together.
batch_ids = {e[0] for e in entries}
anchor_ids = {i["id"] for i in ont["instances"]}
missing = sorted(({t for _, _, _, _, _, anchors, _, _ in entries for _, t in anchors} - anchor_ids) - batch_ids)
if missing:
    raise SystemExit(f"missing anchors: {missing}")

added_inst = 0
added_rel = 0
for (iid, cls, label, summary, license_status, anchors, source, note) in entries:
    if iid in existing or label in labels:
        continue
    inst = {
        "id": iid,
        "class": cls,
        "label": label,
        "license_status": license_status,
        "summary": summary,
        "sources": [source],
        "attributes": {"concept": label, "area": "jetbrains-ide"},
    }
    ont["instances"].append(inst)
    existing[iid] = inst
    added_inst += 1
    for rel, target in anchors:
        triple = (iid, rel, target)
        if triple in triples:
            continue
        ont["relations"].append({
            "source_id": iid,
            "source_label": label,
            "relation": rel,
            "relation_label": rel,
            "target_id": target,
            "target_label": target,
            "channel_or_note": note,
        })
        triples.add(triple)
        added_rel += 1

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_inst} relations={added_rel}")
print(f"totals instances={len(ont['instances'])} relations={len(ont['relations'])} boundaries={len(ont.get('boundaries', []))}")
