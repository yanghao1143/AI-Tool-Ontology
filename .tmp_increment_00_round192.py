#!/usr/bin/env python3
"""Round 192: add uncovered official changelog tips/boundaries after disk dedup."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"
CHANGELOG = "https://code.claude.com/docs/en/changelog"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing_inst = {i["id"]: i for i in data["instances"]}
existing_rel = {
    (r["source_id"], r["relation"], r["target_id"]): r for r in data["relations"]
}

new_instances = [
    {
        "id": "entry_2_1_270_focus_view_spinner_tip",
        "class": "Capability",
        "label": "`/focus` 精简视图 spinner 提示",
        "license_status": "official-document-derived-entry",
        "permissions": "条目来自官方 changelog 公开记录；提示仅引导视图切换，不授予工具或审批权限。",
        "summary": "Spinner 轮换提示可建议 `/focus`，提供只显示当前提示、一行工作摘要与响应的精简视图；提示内容受 spinner 提示开关控制。",
        "sources": [CHANGELOG],
        "attributes": {
            "source_version": "2.1.270",
            "derivation": "changelog-added-tip",
            "channel": "official changelog",
            "boundary_note": "UI 提示条目；不记录未公开的界面渲染算法。",
        },
    },
    {
        "id": "entry_2_1_332_artifact_page_read_capabilities_database_rules",
        "class": "Capability",
        "label": "Artifact 页面读取说明制品服务能力与数据库规则",
        "license_status": "official-document-derived-entry",
        "permissions": "条目来自官方 changelog 公开记录；能力说明不代表发布者拥有数据库管理权限。",
        "summary": "Artifact 工具读取页面时，向可发布者说明制品服务对该页面持有的能力与数据库规则；该条目只记录公开提示口径，不收录内部数据库结构。",
        "sources": [CHANGELOG],
        "attributes": {
            "source_version": "2.1.332",
            "derivation": "changelog-improvement",
            "channel": "official changelog",
            "boundary_note": "公开能力与规则说明；内部表结构、查询实现与存储细节不入库。",
        },
    },
    {
        "id": "entry_2_1_332_cloud_github_error_cause_ip_allowlist_suspended_saml",
        "class": "Capability",
        "label": "云会话 GitHub 错误显示 IP 白名单、应用停用或 SAML 阻断原因",
        "license_status": "official-document-derived-entry",
        "permissions": "条目来自官方 changelog 公开记录；错误诊断提示不改变 GitHub App 安装权限。",
        "summary": "云会话 GitHub 集成在 IP 允许列表、应用安装被停用或 SAML 单点登录阻断时，错误信息展示具体原因，而非泛化的安装提示。",
        "sources": [CHANGELOG],
        "attributes": {
            "source_version": "2.1.332",
            "derivation": "changelog-improvement",
            "channel": "official changelog",
            "boundary_note": "诊断信息边界；不记录组织内部 SAML 断言、证书或凭据。",
        },
    },
    {
        "id": "entry_2_1_332_mcp_signin_expired_mid_session_reauth_hint",
        "class": "Capability",
        "label": "MCP 服务器登录中途过期提示 `/mcp` 重新认证",
        "license_status": "official-document-derived-entry",
        "permissions": "条目来自官方 changelog 公开记录；重新认证仍由用户在客户端完成，条目不保存令牌。",
        "summary": "MCP 服务器登录状态在会话中途过期时，错误提示说明如何重新认证，并指向 `/mcp`；不收录令牌、刷新密钥或内部认证流程。",
        "sources": [CHANGELOG],
        "attributes": {
            "source_version": "2.1.332",
            "derivation": "changelog-improvement",
            "channel": "official changelog",
            "boundary_note": "认证提示边界；OAuth 令牌与签名常量不入库。",
        },
    },
    {
        "id": "entry_2_1_332_committed_symlink_sensitive_write_target_person_approval",
        "class": "PermissionBoundary",
        "label": "经仓库已提交符号链接写入敏感或工作区外文件须标明落点并等待人工确认",
        "license_status": "official-document-derived-entry",
        "permissions": "条目来自官方 changelog 公开记录；该边界要求人工确认，不自动放行 shell 写入。",
        "summary": "Shell 写入若经由仓库已提交符号链接落到敏感文件或工作树之外，系统标明实际落点并等待人工确认；目标行含 `~` 路径时同样适用。",
        "sources": [CHANGELOG],
        "attributes": {
            "source_version": "2.1.332",
            "derivation": "changelog-permission-change",
            "channel": "official changelog",
            "boundary_note": "文件系统符号链接审批边界；不记录沙箱内部路径解析实现。",
        },
    },
    {
        "id": "entry_2_1_332_safeguard_flagged_message_notice_explain_edit_retry",
        "class": "PermissionBoundary",
        "label": "保障机制标记消息时说明原因并提供编辑与重试",
        "license_status": "official-document-derived-entry",
        "permissions": "条目来自官方 changelog 公开记录；提示口径不披露保障模型规则或内部分类阈值。",
        "summary": "当模型保障机制标记一条消息时，提示说明发生原因，并提供编辑后重试的路径；该边界只记录用户可见提示行为，不收录未公开分类规则、阈值或模型代号细节。",
        "sources": [CHANGELOG],
        "attributes": {
            "source_version": "2.1.332",
            "derivation": "changelog-permission-change",
            "channel": "official changelog",
            "boundary_note": "可见提示边界；内部保障策略、评分权重与模型实现不入库。",
        },
    },
]

relations = [
    ("entry_2_1_270_focus_view_spinner_tip", "integrates_with", "setting_spinner_tips_enabled", "提示挂接在 spinner 提示开关分组"),
    ("entry_2_1_270_focus_view_spinner_tip", "integrates_with", "set_key_view_mode", "提示指向 focus 视图模式分组"),
    ("entry_2_1_332_artifact_page_read_capabilities_database_rules", "integrates_with", "tool_artifact", "Artifact 工具页面读取行为"),
    ("entry_2_1_332_cloud_github_error_cause_ip_allowlist_suspended_saml", "integrates_with", "cmd_install_github_app", "GitHub App 安装与云会话诊断命令分组"),
    ("entry_2_1_332_mcp_signin_expired_mid_session_reauth_hint", "integrates_with", "mcp_oauth_signin", "MCP OAuth 登录流程分组"),
    ("entry_2_1_332_committed_symlink_sensitive_write_target_person_approval", "integrates_with", "perm_symlink_path_matching", "符号链接路径权限规则分组"),
    ("entry_2_1_332_safeguard_flagged_message_notice_explain_edit_retry", "integrates_with", "doc_auto_mode_classifier_server_eligibility", "服务端分类与保障提示分组"),
]

added_inst = 0
added_rel = 0
for inst in new_instances:
    if inst["id"] in existing_inst:
        continue
    data["instances"].append(inst)
    existing_inst[inst["id"]] = inst
    added_inst += 1

for source, relation, target, note in relations:
    key = (source, relation, target)
    if key in existing_rel:
        continue
    src_label = existing_inst[source]["label"]
    tgt_label = existing_inst[target]["label"]
    data["relations"].append(
        {
            "source_id": source,
            "source_label": src_label,
            "relation": relation,
            "relation_label": relation.replace("_", " "),
            "target_id": target,
            "target_label": tgt_label,
            "channel_or_note": note,
        }
    )
    existing_rel[key] = True
    added_rel += 1

# instance_of closure edges
for inst in new_instances:
    key = ("class:" + inst["class"], "instance_of", inst["id"])
    if key not in existing_rel and inst["id"] in existing_inst:
        data["relations"].append(
            {
                "source_id": "class:" + inst["class"],
                "source_label": "class:" + inst["class"],
                "relation": "instance_of",
                "relation_label": "instance_of",
                "target_id": inst["id"],
                "target_label": inst["label"],
                "channel_or_note": "",
            }
        )
        existing_rel[key] = True
        added_rel += 1

ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={added_inst} added_relations={added_rel}")
print(f"total_instances={len(data['instances'])} total_relations={len(data['relations'])}")
