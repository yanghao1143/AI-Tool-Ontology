#!/usr/bin/env python3
"""OpenAI parallel ontology increment — round 206.

Only official public OpenAI documentation and repository metadata are used.
TBox classes, relation signatures and existing boundaries are unchanged.
This temporary script is excluded from the formal commit.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

LIBRARIES_URL = "https://platform.openai.com/docs/libraries"
TIKTOKEN_REPO = "https://github.com/openai/tiktoken"

RELATION_LABELS = {
    "instance_of": "归类为",
}

NEW_INSTANCE = {
    "id": "repo_openai_tiktoken",
    "class": "RepositoryArtifact",
    "label": "openai/tiktoken 官方 BPE 分词器仓库",
    "license_status": "mit-verify-repository-license",
    "permissions": "源码许可证以官方仓库 LICENSE 与包元数据为准；本条只记录公开分词器库用途，不收录 API 密钥、私有模型常量或未发布模型代号。",
    "summary": "tiktoken 是 OpenAI 官方维护的快速 BPE tokenizer 仓库，用于 OpenAI 模型相关文本的 token 计数；它属于本地客户端辅助库，不等同于服务端模型服务、API 用量计费或模型权重分发。",
    "sources": [LIBRARIES_URL, TIKTOKEN_REPO],
    "attributes": {
        "region": "international",
        "language": "Python",
        "artifact_kind": "tokenizer-library",
        "license": "MIT",
        "belongs_to": "OpenAI official repositories",
    },
}


def main() -> None:
    data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    instances = data["instances"]
    relations = data["relations"]
    existing_ids = {item["id"] for item in instances}
    existing_triples = {
        (rel["source_id"], rel["relation"], rel["target_id"]) for rel in relations
    }

    added_instances = 0
    if NEW_INSTANCE["id"] not in existing_ids:
        instances.append(NEW_INSTANCE)
        existing_ids.add(NEW_INSTANCE["id"])
        added_instances += 1
        instance_triple = (
            f"class:{NEW_INSTANCE['class']}",
            "instance_of",
            NEW_INSTANCE["id"],
        )
        if instance_triple not in existing_triples:
            relations.append(
                {
                    "source_id": f"class:{NEW_INSTANCE['class']}",
                    "source_label": f"class:{NEW_INSTANCE['class']}",
                    "relation": "instance_of",
                    "relation_label": RELATION_LABELS["instance_of"],
                    "target_id": NEW_INSTANCE["id"],
                    "target_label": NEW_INSTANCE["label"],
                    "channel_or_note": "",
                }
            )
            existing_triples.add(instance_triple)

    ONTOLOGY.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"added_instances={added_instances}")
    print(f"instances={len(instances)} relations={len(relations)} boundaries={len(data['boundaries'])}")


if __name__ == "__main__":
    main()
