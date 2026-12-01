#!/usr/bin/env python3
"""Phase45 round315: incremental ABox entries from official changelog 2.1.333 + docs."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTO = BASE / "claude_code_ontology.json"

data = json.loads(ONTO.read_text(encoding="utf-8"))
instances = data["instances"]
relations = data["relations"]

existing_ids = {i["id"] for i in instances}
existing_labels = {i["label"] for i in instances}
existing_sources = set()
for i in instances:
    for s in i.get("sources", []):
        existing_sources.add(s)
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

tbox = json.loads((BASE / "tbox_definition.json").read_text(encoding="utf-8"))
class_label = {c["id"]: c["label"] for c in tbox["classes"]}
rel_label = {r["id"]: r["label"] for r in tbox["relation_types"]}

CHANGELOG = "https://code.claude.com/docs/en/changelog"
CLI_REF = "https://code.claude.com/docs/en/cli-reference"
MODS_REF = "https://code.claude.com/docs/en/plugins/mods/reference"
GW_DOC = "https://code.claude.com/docs/en/claude-apps-gateway-spend-limits"
SETTINGS_REF = "https://code.claude.com/docs/en/settings-reference"

new_instances = [
    {
        "id": "env_cc_disable_powershell_parser_overlap",
        "class": "Capability",
        "label": "CLAUDE_CODE_DISABLE_POWERSHELL_PARSER_OVERLAP 环境变量：停止重叠的慢速 PowerShell 解析器重试",
        "license_status": "official-public-changelog-entry",
        "summary": "置 1 后在慢速 PowerShell 解析器重试启动前将其停止，避免两个解析器并行运行；属本地 CLI 启动期配置开关，不改变模型能力或权限边界。",
        "sources": [CHANGELOG, CLI_REF],
        "attributes": {
            "kind": "environment_variable",
            "key": "CLAUDE_CODE_DISABLE_POWERSHELL_PARSER_OVERLAP",
            "version": "2.1.333",
            "scope": "本地 CLI 启动期 PowerShell 解析阶段",
        },
    },
    {
        "id": "feat_vscode_new_look_setting",
        "class": "Capability",
        "label": "claudeCode.newLook VS Code 设置：面板新外观预览（重载窗口后生效）",
        "license_status": "official-public-changelog-entry",
        "summary": "VS Code 扩展设置项，开启后面板采用新外观预览；修改后需重载窗口生效。仅界面外观预览，不涉及工具调用、权限或会话语义。",
        "sources": [CHANGELOG, SETTINGS_REF],
        "attributes": {
            "kind": "ide_setting",
            "setting_key": "claudeCode.newLook",
            "surface": "vscode",
            "version": "2.1.333",
        },
    },
    {
        "id": "api_gateway_spend_limit_reached_error_code",
        "class": "APISurface",
        "label": "网关 429 结构化错误码 spend_limit_reached（error.details.error_code）",
        "license_status": "official-public-changelog-entry",
        "summary": "用户触达花费上限时，网关在 429 响应的 error.details.error_code 中返回 spend_limit_reached，供客户端识别限额触达场景；该错误码本身不承载计费授权、额度配置或管理员操作能力。",
        "sources": [CHANGELOG, GW_DOC],
        "attributes": {
            "kind": "api_error_code",
            "http_status": 429,
            "error_code": "spend_limit_reached",
            "version": "2.1.333",
        },
    },
    {
        "id": "doc_mod_otel_plugin_event_record",
        "class": "Capability",
        "label": "Mod OTel 记录名 claude_code.plugin_event：插件向 OpenTelemetry 收集器上报自定义记录",
        "license_status": "official-public-changelog-entry",
        "summary": "任意 mod 可通过该记录名把自身记录发送到已配置的 OpenTelemetry 收集器；属插件侧可观测性出口，记录范围受遥测开关与内容日志边界约束，不暴露内部源码结构或未公开算法。",
        "sources": [CHANGELOG, MODS_REF],
        "attributes": {
            "kind": "otel_event",
            "event_name": "claude_code.plugin_event",
            "origin": "mod",
            "version": "2.1.333",
        },
    },
]

anchor = {
    "env_cc_disable_powershell_parser_overlap": "surface_terminal_cli",
    "feat_vscode_new_look_setting": "claude_code_ide_extensions",
    "api_gateway_spend_limit_reached_error_code": "doc_gateway_spend_limit_admin_api",
    "doc_mod_otel_plugin_event_record": "feat_mods",
}
anchor_note = {
    "env_cc_disable_powershell_parser_overlap": "本地终端 CLI 启动解析阶段配置",
    "feat_vscode_new_look_setting": "IDE 表面内的扩展设置项",
    "api_gateway_spend_limit_reached_error_code": "网关花费限额管理面下的响应错误细节",
    "doc_mod_otel_plugin_event_record": "Mods 机制内的插件遥测记录出口",
}

anchor_label = {i["id"]: i["label"] for i in instances}
added_inst, added_rel = [], []

for inst in new_instances:
    if inst["id"] in existing_ids or inst["label"] in existing_labels:
        print("SKIP duplicate instance:", inst["id"])
        continue
    if any(s in existing_sources for s in inst["sources"]):
        # source URL shared with other entries is allowed; only skip if id/label dup.
        pass
    instances.append(inst)
    added_inst.append(inst["id"])

    cls = inst["class"]
    tri = (inst["id"], "instance_of", cls)
    if tri not in existing_triples:
        relations.append({
            "source_id": inst["id"],
            "source_label": inst["label"],
            "relation": "instance_of",
            "relation_label": rel_label["instance_of"],
            "target_id": cls,
            "target_label": class_label[cls],
            "channel_or_note": "TBox 标准类归属",
        })
        existing_triples.add(tri)
        added_rel.append(tri)

    tgt = anchor[inst["id"]]
    tri2 = (inst["id"], "integrates_with", tgt)
    if tri2 not in existing_triples:
        relations.append({
            "source_id": inst["id"],
            "source_label": inst["label"],
            "relation": "integrates_with",
            "relation_label": rel_label["integrates_with"],
            "target_id": tgt,
            "target_label": anchor_label[tgt],
            "channel_or_note": anchor_note[inst["id"]],
        })
        existing_triples.add(tri2)
        added_rel.append(tri2)

ONTO.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print("instances:", len(instances), "relations:", len(relations))
print("added instances:", added_inst)
print("added relations:", len(added_rel))
