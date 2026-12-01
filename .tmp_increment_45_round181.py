#!/usr/bin/env python3
"""Phase 45 round 181: controlled ABox increment against the latest disk JSON."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

instance_id = "doc_plugin_hook_shell_form_option_env_mapping"
target_id = "plugin_bundle"

new_instance = {
    "id": instance_id,
    "class": "Plugin",
    "label": "Plugin Hook shell-form 选项环境变量映射（`CLAUDE_PLUGIN_OPTION_<KEY>`）",
    "license_status": "configuration-documentation",
    "permissions": "仅记录官方文档中的 Hook 选项传递约定；不记录选项密钥值或 Hook 内部授权判定",
    "summary": (
        "官方 Hooks 文档：shell-form 插件 Hook 命令引用 `${user_config.*}` 会报错而不做替换；"
        "应通过 `$CLAUDE_PLUGIN_OPTION_<KEY>` 读取选项值，例如 `webhook_url` 对应 "
        "`$CLAUDE_PLUGIN_OPTION_WEBHOOK_URL`，或把参数放入 `args` 切换为 exec form。"
        "边界：只记录选项传递约定与命令形态区分，不收录插件源码、密钥值或 Hook 内部授权判定；"
        "v2.1.207 之前旧客户端曾做 `${user_config.*}` 替换。"
    ),
    "sources": [
        "https://code.claude.com/docs/en/hooks",
    ],
    "attributes": {
        "option_env_prefix": "CLAUDE_PLUGIN_OPTION_",
        "command_forms": ["shell-form", "exec form"],
        "boundary_note": "公开配置约定；不包含插件内部源码、未公开算法、密钥常量或绕过步骤。",
    },
}

instance_of_relation = {
    "source_id": "class:Plugin",
    "source_label": "class:Plugin",
    "relation": "instance_of",
    "relation_label": "instance_of",
    "target_id": instance_id,
    "target_label": new_instance["label"],
    "channel_or_note": "",
}

business_relation = {
    "source_id": instance_id,
    "source_label": new_instance["label"],
    "relation": "integrates_with",
    "relation_label": "集成",
    "target_id": target_id,
    "target_label": "插件打包单元",
    "channel_or_note": "官方 Hooks 文档：插件 Hook shell-form 用户配置选项经 CLAUDE_PLUGIN_OPTION_<KEY> 环境变量传入",
}

def main() -> None:
    ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    instances = {item["id"]: item for item in ontology["instances"]}
    existing_relations = {
        (r["source_id"], r["relation"], r["target_id"]) for r in ontology["relations"]
    }

    added_instance = False
    added_relations: list[dict] = []

    if instance_id not in instances:
        instances[instance_id] = new_instance
        ontology["instances"].append(new_instance)
        added_instance = True
    else:
        print(f"duplicate instance skipped: {instance_id}")

    for relation in (instance_of_relation, business_relation):
        key = (relation["source_id"], relation["relation"], relation["target_id"])
        if key not in existing_relations:
            ontology["relations"].append(relation)
            existing_relations.add(key)
            added_relations.append(relation)
        else:
            print(f"duplicate relation skipped: {key}")

    ONTOLOGY.write_text(
        json.dumps(ontology, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(
        f"instances={len(instances)} relations={len(ontology['relations'])} "
        f"added_instance={added_instance} added_relations={len(added_relations)}"
    )

if __name__ == "__main__":
    main()
