#!/usr/bin/env python3
"""Phase 15 round 201: server-managed approval memory, client-side control boundary, and ConfigChange hook boundary."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = data["instances"]
relations = data["relations"]

existing_ids = {i["id"] for i in instances}
existing_labels = {i["label"] for i in instances}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
SERVER_DOC = "https://code.claude.com/docs/en/server-managed-settings.md"
MANAGED_DOC = "https://code.claude.com/docs/en/managed-settings.md"

anchors = [
    "settings_managed",
    "doc_managed_settings_fetch_cache_expiry_and_withheld_env",
    "doc_managed_settings_owner_access_control",
    "feat_third_party_provider",
    "hook_config_change",
]
by_id = {i["id"]: i for i in instances}
missing = [a for a in anchors if a not in by_id]
if missing:
    raise SystemExit(f"missing relation anchors: {missing}")

REL_LABELS = {
    "instance_of": "是实例",
    "integrates_with": "集成",
    "constrained_by": "受边界约束",
}

new_instances = [
    {
        "id": "doc_server_managed_settings_approval_memory",
        "class": "SecurityBoundary",
        "label": "Server-managed settings approval memory persists by credential type; non-interactive runs apply approval-needed settings only for that run",
        "license_status": "official-public-document",
        "summary": "官方服务端托管设置文档：审批记录保存在配置目录，并按获取设置所用凭证类型区分——claude.ai 登录为每个组织记录一次审批且由最近批准账号持有；网关登录为每个网关记录一次；其他凭证（API key、OAuth token 等）把审批与缓存设置副本一起保存。设置变更、登出、切换网关或不同账号会再次触发对话框。非交互运行（claude -p、Agent SDK、IDE 或桌面面板）无法显示对话框：需要审批的下发设置仅在本次运行生效，不记为已批准，也不写入本地缓存；下一次可交互会话重新提示。sandbox.credentials 或 sandbox.network.tlsTerminate 的审批同时覆盖同一批下发设置中的 sandbox.network.allowedDomains 条目。条目只记录审批持久化范围与运行边界，不记录凭证值或内部批准队列。",
        "sources": [SERVER_DOC],
        "attributes": {
            "origin": "official-public-docs",
            "topic": "server-managed-settings-approval-memory",
            "provenance_timestamp": now,
        },
    },
    {
        "id": "doc_server_managed_policy_client_side_control_boundary",
        "class": "SecurityBoundary",
        "label": "Server-managed settings are centralized client-side policy, not a hardware/OS security boundary; unmanaged device, modified binary or third-party provider can bypass",
        "license_status": "official-public-document",
        "summary": "官方服务端托管设置安全说明：集中下发的策略属于客户端控制，不是硬件或操作系统级安全边界。在未受管设备上，用户无需管理员或 sudo 权限即可绕过；运行被修改的客户端二进制可绕过任何客户端控制；早于该功能的旧版本不会获取或应用服务端策略。API 不可用时未过期缓存按例外规则生效；外部托管组织之外的账号不接收设置。切换到第三方模型提供商（Bedrock、Mantle、Vertex、Foundry、Anthropic AWS 或非默认 ANTHROPIC_BASE_URL）会绕过服务端托管设置；网络流量被拦截或重定向也可能改变客户端收到的策略载荷。更强保证需要 MDM 注册设备上的端点托管设置。条目记录可公开支持的绕过条件与加固建议，不收录内部策略校验算法或凭证常量。",
        "sources": [SERVER_DOC, MANAGED_DOC],
        "attributes": {
            "origin": "official-public-docs",
            "topic": "server-managed-client-side-control-boundary",
            "provenance_timestamp": now,
        },
    },
    {
        "id": "doc_server_managed_configchange_hook_nonblocking_boundary",
        "class": "SecurityBoundary",
        "label": "ConfigChange hooks log local settings edits only; they do not fire on server-managed refresh, MDM profile or registry policy changes, and cannot block a policy_settings change",
        "license_status": "official-public-document",
        "summary": "官方托管设置安全说明：ConfigChange 钩子用于记录本地设置文件（含 managed-settings.json）的编辑。服务端托管设置到达或刷新、MDM 配置描述文件或注册表策略变化时，Claude Code 不运行这些钩子；钩子也不能阻断 policy_settings 变更。条目记录钩子触发来源与非阻断边界；policy_settings 的 exit 2 阻止例外已由既有 ConfigChange 事件边界覆盖。",
        "sources": [SERVER_DOC],
        "attributes": {
            "origin": "official-public-docs",
            "topic": "configchange-hook-managed-refresh-nonblocking",
            "provenance_timestamp": now,
        },
    },
]

planned = [
    ("class:SecurityBoundary", "instance_of", "doc_server_managed_settings_approval_memory"),
    ("doc_server_managed_settings_approval_memory", "constrained_by", "settings_managed"),
    ("doc_server_managed_settings_approval_memory", "integrates_with", "doc_managed_settings_fetch_cache_expiry_and_withheld_env"),
    ("doc_server_managed_settings_approval_memory", "integrates_with", "doc_managed_settings_owner_access_control"),

    ("class:SecurityBoundary", "instance_of", "doc_server_managed_policy_client_side_control_boundary"),
    ("doc_server_managed_policy_client_side_control_boundary", "constrained_by", "settings_managed"),
    ("doc_server_managed_policy_client_side_control_boundary", "integrates_with", "doc_managed_settings_fetch_cache_expiry_and_withheld_env"),
    ("doc_server_managed_policy_client_side_control_boundary", "integrates_with", "feat_third_party_provider"),

    ("class:SecurityBoundary", "instance_of", "doc_server_managed_configchange_hook_nonblocking_boundary"),
    ("doc_server_managed_configchange_hook_nonblocking_boundary", "constrained_by", "settings_managed"),
    ("doc_server_managed_configchange_hook_nonblocking_boundary", "integrates_with", "hook_config_change"),
]

added_inst = 0
for inst in new_instances:
    if inst["id"] in existing_ids or inst["label"] in existing_labels:
        continue
    instances.append(inst)
    by_id[inst["id"]] = inst
    added_inst += 1

added_rel = 0
for src, rel, tgt in planned:
    triple = (src, rel, tgt)
    if triple in existing_triples:
        continue
    if not src.startswith("class:") and src not in by_id:
        raise SystemExit(f"dangling source endpoint in {triple}")
    if tgt not in by_id:
        raise SystemExit(f"dangling target endpoint in {triple}")
    relations.append(
        {
            "source_id": src,
            "source_label": src if src.startswith("class:") else by_id[src]["label"],
            "relation": rel,
            "relation_label": REL_LABELS[rel],
            "target_id": tgt,
            "target_label": by_id[tgt]["label"],
            "channel_or_note": "official Claude Code server-managed settings and managed-settings public documentation",
        }
    )
    added_rel += 1

ONTOLOGY.write_text(
    json.dumps(
        {
            "ontology": data["ontology"],
            "instances": instances,
            "relations": relations,
            "boundaries": data["boundaries"],
        },
        ensure_ascii=False,
        indent=2,
    ),
    encoding="utf-8",
)
print(f"added instances={added_inst} relations={added_rel} total instances={len(instances)} relations={len(relations)}")
