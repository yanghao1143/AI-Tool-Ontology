"""Phase 45 round99 controlled increment: built-in output styles + self-hosted Environment/secret/pool concepts.

Read-only disk recheck before write; merge then save. Sources: official public docs markdown.
"""
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
ONTO = os.path.join(ROOT, "claude_code_ontology.json")

with open(ONTO, encoding="utf-8") as f:
    ont = json.load(f)

existing_ids = {i["id"] for i in ont["instances"]}
existing_labels = {i["label"].lower() for i in ont["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

DOC_STYLES = "https://code.claude.com/docs/en/output-styles.md"
DOC_SELFHOST = "https://code.claude.com/docs/en/self-hosted-environments.md"

new_instances = [
    {
        "id": "style_builtin_proactive",
        "class": "Capability",
        "label": "Proactive built-in output style",
        "license_status": "official-document-derived-entry",
        "summary": "Claude starts implementing on task send, makes reasonable routine assumptions, and checks before deleting data or changing a shared/production system; switching style does not change permission mode.",
        "sources": [DOC_STYLES],
    },
    {
        "id": "style_builtin_concise",
        "class": "Capability",
        "label": "Concise built-in output style",
        "license_status": "official-document-derived-entry",
        "summary": "Response leads with the result; lead-in, narration and recap are removed; simple answers in one to three sentences; explicit detail requests and safety-critical content stay full length. Requires v2.1.237 or later.",
        "sources": [DOC_STYLES],
    },
    {
        "id": "style_builtin_explanatory",
        "class": "Capability",
        "label": "Explanatory built-in output style",
        "license_status": "official-document-derived-entry",
        "summary": "Keeps Default behavior and adds short Insight blocks that explain choices behind the code; each Insight carries two or three points about the codebase or the written code.",
        "sources": [DOC_STYLES],
    },
    {
        "id": "style_builtin_learning",
        "class": "Capability",
        "label": "Learning built-in output style",
        "license_status": "official-document-derived-entry",
        "summary": "Reuses Explanatory Insight blocks and leaves small code pieces for the user to write at genuine design decisions such as error handling, data structures, or multi-approach business logic.",
        "sources": [DOC_STYLES],
    },
    {
        "id": "selfhost_environment_group",
        "class": "Session",
        "label": "Self-hosted Environment: named runner group routed sessions",
        "license_status": "official-document-derived-entry",
        "summary": "Named group of runners managed in claude.ai admin settings; cloud sessions are routed to the Environment rather than to an individual runner.",
        "sources": [DOC_SELFHOST],
    },
    {
        "id": "selfhost_environment_secret",
        "class": "SecurityBoundary",
        "label": "Environment secret (environment key) shared runner credential",
        "license_status": "official-document-derived-entry",
        "summary": "Single shared credential runners use to authenticate and register with the Environment; shown once at Environment creation and labeled environment key in the admin UI. Boundary: credential itself is not recorded.",
        "sources": [DOC_SELFHOST],
    },
    {
        "id": "selfhost_environment_pool_alias",
        "class": "Session",
        "label": "Environment pool / pool_id API spelling alias",
        "license_status": "official-document-derived-entry",
        "summary": "In API fields, token claims and metric names the Environment appears as pool with ID pool_id; the reference maps the spelling, including deprecated pool flag names.",
        "sources": [DOC_SELFHOST],
    },
]

added_inst = []
for inst in new_instances:
    if inst["id"] in existing_ids or inst["label"].lower() in existing_labels:
        continue
    ont["instances"].append(inst)
    added_inst.append(inst["id"])

# Relations: anchor styles to the existing output-style overview and list command;
# anchor Environment concepts to the existing self-hosted runner command entry.
relations = [
    ("doc_output_style_role_tone_format", "bundles", "style_builtin_proactive", "风格条目挂接输出风格总体概念"),
    ("doc_output_style_role_tone_format", "bundles", "style_builtin_concise", "风格条目挂接输出风格总体概念"),
    ("doc_output_style_role_tone_format", "bundles", "style_builtin_explanatory", "风格条目挂接输出风格总体概念"),
    ("doc_output_style_role_tone_format", "bundles", "style_builtin_learning", "风格条目挂接输出风格总体概念"),
    ("cli_cmd_self_hosted_runner", "connects_via", "selfhost_environment_group", "Runner 注册并轮询所属 Environment 分组"),
    ("selfhost_environment_group", "constrained_by", "selfhost_environment_secret", "Environment 分组受共享环境密钥边界约束"),
    ("selfhost_environment_group", "integrates_with", "selfhost_environment_pool_alias", "Environment 在 API/指标中以 pool/pool_id 拼写出现"),
]

RELATION_LABELS = {
    "bundles": "捆绑",
    "connects_via": "经由通道连接",
    "constrained_by": "受边界约束",
    "integrates_with": "集成",
}
added_rel = []
for src, rel, tgt, note in relations:
    triple = (src, rel, tgt)
    if triple in existing_triples:
        continue
    if src not in existing_ids or tgt not in existing_ids:
        continue
    ont["relations"].append({
        "source_id": src,
        "source_label": next(i["label"] for i in ont["instances"] if i["id"] == src),
        "relation": rel,
        "relation_label": RELATION_LABELS[rel],
        "target_id": tgt,
        "target_label": next(i["label"] for i in ont["instances"] if i["id"] == tgt),
        "channel_or_note": note,
    })
    added_rel.append(triple)

with open(ONTO, "w", encoding="utf-8") as f:
    json.dump(ont, f, ensure_ascii=False, indent=2)

print("added instances:", added_inst)
print("added relations:", len(added_rel))
print("totals:", len(ont["instances"]), len(ont["relations"]), len(ont["boundaries"]))
