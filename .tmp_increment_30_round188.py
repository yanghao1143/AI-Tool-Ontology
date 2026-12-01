#!/usr/bin/env python3
"""Round188 30-phase increment: re-read disk JSON, dedupe, append closed triples."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTO = BASE / "claude_code_ontology.json"
o = json.loads(ONTO.read_text(encoding="utf-8"))

existing_inst = {i["id"] for i in o["instances"]}
existing_rel = {(r["source_id"], r["relation"], r["target_id"]) for r in o["relations"]}

SOURCE = "https://code.claude.com/docs/en/network-config"

new_instances = [
    {
        "id": "env_node_extra_ca_certs",
        "class": "Capability",
        "label": "NODE_EXTRA_CA_CERTS 自定义 CA 证书 PEM 路径环境变量",
        "license_status": "official-public-documentation-entry",
        "summary": "官方企业网络配置：NODE_EXTRA_CA_CERTS 指向自定义 CA 证书 PEM 文件，用于补充 TLS 信任链；它与 CLAUDE_CODE_CERT_STORE 分工不同，后者只选择系统证书库或内置 CA 的信任来源。边界：不绕过证书校验，不收录证书内部结构、私钥或签名材料。",
        "sources": [SOURCE],
        "attributes": {"environment_variable": "NODE_EXTRA_CA_CERTS", "scope": "custom CA certificate PEM path"},
    },
    {
        "id": "doc_network_proxy_exclusion_socks_basicauth_boundary",
        "class": "SecurityBoundary",
        "label": "代理排除清单格式、SOCKS 不支持与代理 URL 基本认证凭证边界",
        "license_status": "official-public-documentation-entry",
        "summary": "官方网络配置：NO_PROXY 以空格或逗号分隔主机条目，`*` 表示所有请求绕过代理；Claude Code 不支持 SOCKS 代理。代理要求基本认证时可把用户名和密码放入代理 URL，但官方警告不要在脚本中硬编码密码，应改用环境变量或安全凭证存储。边界：只记录配置口径与凭证保护要求，不提供密码、密钥或绕过认证的步骤。",
        "sources": [SOURCE],
        "attributes": {"area": "enterprise proxy configuration"},
    },
    {
        "id": "doc_network_required_outbound_hosts_policy",
        "class": "SecurityBoundary",
        "label": "企业出站主机允许清单：必需 API、认证、插件与桥接主机，及可选 Artifact 字体和前端 CDN",
        "license_status": "official-public-documentation-entry",
        "summary": "官方网络访问要求：受限网络应放行 api.anthropic.com、claude.ai、claude.com、platform.claude.com、sso.claude.com、mcp-proxy.anthropic.com、downloads.claude.ai、storage.googleapis.com、registry.npmjs.org、bridge.claudeusercontent.com、*.frame.claudeusercontent.com、GitHub 仓库主机与 raw.githubusercontent.com、*-review.googlesource.com，以及遥测/Datadog、Homebrew 更新与文档查找主机。Artifact 字体 fonts.googleapis.com、fonts.gstatic.com 与 JavaScript 库 CDN（cdnjs、jsDelivr、Tailwind、jQuery、unpkg）为可选；阻断 JS 库依赖没有回退，应快速拒绝而非静默丢弃。浏览器 MCP App 部件需放行 *.claudemcpcontent.com。bridge 主机须与 claude.ai、api.anthropic.com 走同一代理出口，或加入仅归属该组织的专属出口 IP；GitHub Enterprise Cloud 需为 GitHub App 启用 IP 允许列表继承并放行 Anthropic 出站 IP；GHES 主机对外可达性仅适用于 Anthropic 托管会话、托管前预置流程以及选择 Anthropic Git 代理的自托管运行器。",
        "sources": [SOURCE],
        "attributes": {"area": "network allowlist", "surface": "enterprise proxy and firewall"},
    },
]

new_relations = [
    ("env_node_extra_ca_certs", "integrates_with", "env_cert_store_trust", "自定义 CA PEM 与证书信任来源配置组合"),
    ("doc_network_proxy_exclusion_socks_basicauth_boundary", "constrained_by", "boundary_network", "代理排除、传输协议与凭证保护受网络边界约束"),
    ("doc_network_proxy_exclusion_socks_basicauth_boundary", "integrates_with", "doc_network_https_proxy_variable", "代理排除清单附着到既有代理环境变量条目"),
    ("doc_network_required_outbound_hosts_policy", "constrained_by", "boundary_network", "出站主机放行策略受网络与外部服务边界约束"),
    ("doc_network_required_outbound_hosts_policy", "integrates_with", "doc_network_https_proxy_variable", "必需主机清单与既有代理变量配置关联"),
]

added_inst, added_rel = 0, 0
for inst in new_instances:
    if inst["id"] in existing_inst:
        continue
    o["instances"].append(inst)
    existing_inst.add(inst["id"])
    rel = (f"class:{inst['class']}", "instance_of", inst["id"])
    if rel not in existing_rel:
        o["relations"].append({
            "source_id": f"class:{inst['class']}",
            "source_label": f"class:{inst['class']}",
            "relation": "instance_of",
            "relation_label": "instance_of",
            "target_id": inst["id"],
            "target_label": inst["label"],
            "channel_or_note": "",
        })
        existing_rel.add(rel)
        added_rel += 1
    added_inst += 1

for src, rel, tgt, note in new_relations:
    key = (src, rel, tgt)
    if key in existing_rel:
        continue
    s = next(i for i in o["instances"] if i["id"] == src)
    t = next(i for i in o["instances"] if i["id"] == tgt)
    o["relations"].append({
        "source_id": src,
        "source_label": s["label"],
        "relation": rel,
        "relation_label": rel.replace("_", " "),
        "target_id": tgt,
        "target_label": t["label"],
        "channel_or_note": note,
    })
    existing_rel.add(key)
    added_rel += 1

ONTO.write_text(json.dumps(o, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_inst} relations={added_rel}")
print(f"totals instances={len(o['instances'])} relations={len(o['relations'])} boundaries={len(o['boundaries'])}")
