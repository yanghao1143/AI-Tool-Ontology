#!/usr/bin/env python3
"""Round115 (15 phase): add permissions symlink rule and hook command permission disclaimer, deduped by id/label/triple."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTO.read_text(encoding="utf-8"))
existing = {i["id"]: i for i in ont["instances"]}
labels = {i["label"] for i in ont["instances"]}
triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

# (id, class, label, summary, license, anchor, relation, source, note)
entries = [
    (
        "doc_perm_symlink_requested_and_resolved_paths_rule",
        "PermissionBoundary",
        "符号链接权限规则：请求路径与解析后路径同时纳入检查；allow 需两条路径匹配，deny 任一匹配即命中",
        "官方 permissions 文档 Symlinks 小节：Claude 请求的文件路径经过符号链接时，权限检查同时覆盖请求路径与解析后路径；适用于 macOS、Linux、Windows 符号链接及 Windows 目录 junction。Allow 规则仅当请求路径与解析后文件都匹配时生效（允许目录内指向目录外的符号链接不匹配规则）；Deny 规则在请求路径或解析后路径任一匹配时生效（指向被拒绝文件的符号链接本身被拒绝）。macOS/Linux 上经符号链接目录书写的 deny/ask 规则，在真实位置同样适用。",
        "official-public-documentation-entry",
        "perm_file_tool_asterisk_working_directory_scope",
        "constrained_by",
        "https://code.claude.com/docs/en/permissions",
        "symlink permission rule: requested and resolved paths; allow both-match, deny either-match",
    ),
    (
        "doc_hook_command_runs_full_user_permissions_disclaimer",
        "SecurityBoundary",
        "Command hook 以完整用户权限执行 shell 命令；可修改/删除/访问账号可访问的任何文件，添加前须审查并测试",
        "官方 hooks 文档安全提示：command 钩子以当前用户完整权限执行 shell 命令，能够修改、删除或访问用户账号可访问的任何文件；在把钩子命令加入配置之前必须审查并测试。该条目记录官方公开的执行权限边界与免责要求，不等同于钩子被沙箱隔离；钩子是否阻断工具调用另由退出码、onFailure 与事件类型决定。",
        "official-public-documentation-entry",
        "hook_lifecycle",
        "constrained_by",
        "https://code.claude.com/docs/en/hooks",
        "command hook full-user-permissions disclaimer; review and test before adding",
    ),
]

added = 0
for (sid, cls, label, summary, lic, anchor, rel, src, note) in entries:
    if sid in existing:
        continue
    if label in labels:
        continue
    triple = (sid, rel, anchor)
    if triple in triples:
        continue
    inst = {
        "id": sid,
        "class": cls,
        "label": label,
        "license_status": lic,
        "permissions": "仅记录官方公开文档描述的功能形态；具体工具授权、模型可用性与组织策略以官方文档与运行环境为准。",
        "summary": summary,
        "sources": [src],
        "attributes": {"area": "permissions-doc" if cls == "PermissionBoundary" else "hooks-doc", "note": note},
    }
    ont["instances"].append(inst)
    ont["relations"].append({
        "source_id": sid,
        "source_label": label,
        "relation": rel,
        "relation_label": next((r["relation_label"] for r in ont["relations"] if r["relation"] == rel), rel),
        "target_id": anchor,
        "target_label": next((i["label"] for i in ont["instances"] if i["id"] == anchor), anchor),
        "channel_or_note": note,
    })
    existing[sid] = inst
    labels.add(label)
    triples.add(triple)
    added += 1

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added} relations={added}")
print("total instances", len(ont["instances"]), "relations", len(ont["relations"]))
