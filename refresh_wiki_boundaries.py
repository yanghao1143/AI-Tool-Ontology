#!/usr/bin/env python3
"""Refresh the MkDocs relations/boundaries source page from the latest ontology JSON."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
PAGE = ROOT / "site" / "docs" / "relations-boundaries.md"

SECTIONS = [
    ("Product", "产品/运行形态"),
    ("AgentSDK", "代理 SDK"),
    ("ClientSDK", "模型 Client SDK"),
    ("Protocol", "协议/标准"),
    ("SDKImplementation", "协议 SDK 实现"),
    ("CIIntegration", "CI/自动化集成"),
    ("Capability", "核心能力"),
    ("SecurityBoundary", "安全与许可边界"),
    ("PermissionBoundary", "权限与操作边界"),
    ("ModelService", "模型与托管服务"),
    ("RepositoryArtifact", "仓库/分发制品"),
    ("Channel", "Channel"),
    ("HookEvent", "HookEvent"),
    ("MemoryFile", "MemoryFile"),
    ("PermissionMode", "PermissionMode"),
    ("Plugin", "Plugin"),
    ("Session", "Session"),
    ("MemoryContext", "记忆上下文"),
    ("Skill", "Skill"),
    ("Surface", "Surface"),
    ("Tool", "Tool"),
]


def esc(value):
    return str(value).replace("|", "\\|").replace("\n", " ").strip()


data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
tbox = json.loads((ROOT / "tbox_definition.json").read_text(encoding="utf-8"))
instances = {item["id"]: item for item in data["instances"]}
classes = sorted({item["class"] for item in data["instances"]})

lines = [
    "# 实例、关系与边界",
    "",
    f"本体当前规模：TBox **{len(tbox['classes'])}** 个类（其中已实例化 **{len(classes)}** 个）、**{len(data['instances'])}** 个实例、**{len(data['relations'])}** 条关系、**{len(data['boundaries'])}** 条边界规则。",
    "",
    "> TBox：类层次、对象属性、数据属性与公理；ABox：实例类型、实例间关系与边界条目。关系可沿 source → relation → target 查询，instance_of 边用于从类检索全部实例。社区逆向来源条目以 unverified-community-source 标记，仅记主题与可信度，不收录内部实现细节。",
    "",
]

for class_id, title in SECTIONS:
    items = [item for item in data["instances"] if item["class"] == class_id]
    if not items:
        continue
    lines.extend([f"## {title}", "", "| ID | 名称 | 许可证状态 | 摘要 |", "| --- | --- | --- | --- |"])
    for item in items:
        lines.append(
            f"| {esc(item['id'])} | {esc(item['label'])} | {esc(item.get('license_status', 'unlicensed-documentation'))} | {esc(item['summary'])} |"
        )
    lines.append("")

lines.extend([
    "## 关系清单",
    "",
    "| 源实例 | 关系 | 目标实例 | 通道 / 说明 |",
    "| --- | --- | --- | --- |",
])
def label_for(rel, side):
    if rel.get(f"{side}_label"):
        return rel[f"{side}_label"]
    item = instances.get(rel.get(f"{side}_id"))
    if isinstance(item, dict):
        return item["label"]
    return rel.get(f"{side}_id", "")

relation_labels = {
    "instance_of": "归类为",
    "implements": "实现",
    "depends_on": "依赖",
    "integrates_with": "集成",
    "exposes": "暴露能力",
    "delegates_to": "委派",
    "connects_via": "经由协议连通",
    "constrained_by": "受边界约束",
    "bundles": "捆绑",
    "communicates_with": "通信",
    "offers": "提供",
    "serves_backend_for": "作为后端服务",
    "exposes_surface": "暴露接入面",
    "documented_by": "由公开文档说明",
}
for rel in data["relations"]:
    lines.append(
        f"| {esc(label_for(rel, 'source'))} | {esc(relation_labels.get(rel['relation'], rel['relation']))} | {esc(label_for(rel, 'target'))} | {esc(rel['channel_or_note'])} |"
    )

lines.extend([
    "",
    "## 边界规则",
    "",
    "| 边界 ID | 名称 | 左侧 | 右侧 | 规则 | 风险 |",
    "| --- | --- | --- | --- | --- | --- |",
])
for boundary in data["boundaries"]:
    lines.append(
        f"| {esc(boundary['boundary_id'])} | {esc(boundary['name'])} | {esc(boundary['left'])} | {esc(boundary['right'])} | {esc(boundary['rule'])} | {esc(boundary['risk'])} |"
    )

PAGE.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"refreshed {PAGE}: {len(data['instances'])} instances, {len(data['relations'])} relations, {len(data['boundaries'])} boundaries")
