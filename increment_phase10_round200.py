#!/usr/bin/env python3
"""Phase 10 round 200: append verified plugin-marketplace boundaries.

Concepts sourced only from the official public Claude Code plugins overview;
duplicates are skipped by instance id, label and relation triple before write.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

PLUGINS_OVERVIEW = "https://code.claude.com/docs/en/plugins/overview"

new_instances = [
    {
        "id": "doc_plugin_marketplace_name_tier_classification",
        "class": "SecurityBoundary",
        "label": "Plugin marketplace tiers: official, community and third-party classified by marketplace name and anthropics repository source",
        "license_status": "official-public-docs-derived",
        "summary": "Official plugins overview: a marketplace name places it in one of three tiers. Official marketplaces carry Anthropic official marketplace names such as claude-plugins-official and claude-code-plugins; community marketplaces carry Anthropic community names such as claude-community. Claude Code accepts the official and community names only for marketplaces sourced from github.com/anthropics/ repositories; every other marketplace, including one published by a coworker or organization, is third-party. The tier records naming and source classification; it does not by itself grant installation trust, and an installed plugin still runs with the user's privileges and must be reviewed against plugin security guidance.",
        "sources": [PLUGINS_OVERVIEW],
        "attributes": {
            "topic": "plugin-marketplace-tier-name-classification",
            "tiers": ["official", "community", "third-party"],
            "source_rule": "Official and community names apply to github.com/anthropics/ sources; all other marketplaces are third-party.",
            "boundary": "Tier classification is a naming/source label only; it does not relax review, permissions or the user-privilege execution boundary.",
            "provenance_timestamp": "2026-11-30T00:12:42Z",
        },
    },
    {
        "id": "doc_claude_marketplace_website_vs_addable_catalog",
        "class": "SecurityBoundary",
        "label": "claude.com/marketplace browsing website is distinct from a plugin catalog added through /plugin marketplace add",
        "license_status": "official-public-docs-derived",
        "summary": "Official plugins overview: Claude Marketplace at claude.com/marketplace is the website where users browse plugins, connectors, partner products and service partners. It is not a plugin catalog that can be added with `/plugin marketplace add`. A Claude Code addable catalog is a repository or directory carrying `.claude-plugin/marketplace.json` that lists plugins and where to fetch each one; the website browse surface and the on-disk/registered catalog are separate surfaces. This entry records the surface distinction and does not model partner commercial terms, licensing or certification.",
        "sources": [PLUGINS_OVERVIEW],
        "attributes": {
            "topic": "marketplace-website-versus-addable-plugin-catalog",
            "website_url": "https://claude.com/marketplace",
            "catalog_manifest": ".claude-plugin/marketplace.json",
            "boundary": "The browse website cannot itself be registered as a marketplace; only a manifest-backed catalog source is added through the plugin marketplace command.",
            "provenance_timestamp": "2026-11-30T00:12:42Z",
        },
    },
]

relations = [
    (
        "plugin_marketplace",
        "constrained_by",
        "doc_plugin_marketplace_name_tier_classification",
        "Marketplace official/community/third-party classification follows the documented name and anthropics-source rule before plugin installation trust decisions.",
    ),
    (
        "doc_plugin_marketplace_name_tier_classification",
        "integrates_with",
        "plugin_marketplace",
        "Tier boundary is attached to the plugin marketplace catalog anchor.",
    ),
    (
        "plugin_marketplace",
        "constrained_by",
        "doc_claude_marketplace_website_vs_addable_catalog",
        "An addable catalog must be a manifest-backed source; the claude.com/marketplace browse website is a separate surface and cannot be added as a catalog.",
    ),
    (
        "doc_claude_marketplace_website_vs_addable_catalog",
        "integrates_with",
        "plugin_marketplace",
        "Website-versus-catalog surface boundary hangs off the plugin marketplace catalog anchor.",
    ),
]

relation_labels = {
    "constrained_by": "受边界约束",
    "integrates_with": "集成",
    "instance_of": "归类为实例",
}

ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing_ids = {i["id"] for i in ontology["instances"]}
existing_labels = {i["label"].lower() for i in ontology["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ontology["relations"]}

added_instances = []
for inst in new_instances:
    if inst["id"] in existing_ids or inst["label"].lower() in existing_labels:
        continue
    ontology["instances"].append(inst)
    existing_ids.add(inst["id"])
    existing_labels.add(inst["label"].lower())
    added_instances.append(inst["id"])

inst_by_id = {i["id"]: i for i in ontology["instances"]}
added_relations = []
for source, relation, target, note in relations:
    triple = (source, relation, target)
    if triple in existing_triples:
        continue
    if source not in inst_by_id or target not in inst_by_id:
        raise SystemExit(f"missing anchor for {triple}")
    ontology["relations"].append(
        {
            "source_id": source,
            "source_label": inst_by_id[source]["label"],
            "relation": relation,
            "relation_label": relation_labels[relation],
            "target_id": target,
            "target_label": inst_by_id[target]["label"],
            "channel_or_note": note,
        }
    )
    existing_triples.add(triple)
    added_relations.append(triple)

for inst_id in added_instances:
    class_id = inst_by_id[inst_id]["class"]
    triple = (f"class:{class_id}", "instance_of", inst_id)
    if triple in existing_triples:
        continue
    ontology["relations"].append(
        {
            "source_id": f"class:{class_id}",
            "source_label": f"class:{class_id}",
            "relation": "instance_of",
            "relation_label": relation_labels["instance_of"],
            "target_id": inst_id,
            "target_label": inst_by_id[inst_id]["label"],
            "channel_or_note": "",
        }
    )
    existing_triples.add(triple)
    added_relations.append(triple)

ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={len(added_instances)} added_relations={len(added_relations)}")
print("instances=", added_instances)
print("relations=", added_relations)
print(
    f"total_instances={len(ontology['instances'])} total_relations={len(ontology['relations'])} boundaries={len(ontology['boundaries'])}"
)
