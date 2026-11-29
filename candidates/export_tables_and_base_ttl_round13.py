#!/usr/bin/env python3
"""Regenerate relations/boundaries CSV and base Turtle from the current JSON.

Keeps TBox metadata in claude_code_ontology.json untouched; this exporter only
refreshes the derived tabular and base serialization artifacts.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "claude_code_ontology.json"
REL_CSV = ROOT / "claude_code_relations.csv"
BOUND_CSV = ROOT / "claude_code_boundaries.csv"
TTL = ROOT / "claude_code_ontology.ttl"

data = json.loads(DATA.read_text(encoding="utf-8"))
instances = data["instances"]
relations = data["relations"]
boundaries = data["boundaries"]

with REL_CSV.open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["source_id", "source_label", "relation", "relation_label", "target_id", "target_label", "channel_or_note"])
    for r in relations:
        writer.writerow([
            r["source_id"], r["source_label"], r["relation"], r["relation_label"],
            r["target_id"], r["target_label"], r["channel_or_note"],
        ])

if boundaries:
    with BOUND_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(boundaries[0].keys()))
        writer.writeheader()
        writer.writerows(boundaries)


def ttl_escape(value: object) -> str:
    text = str(value if value is not None else "")
    return text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")


metadata_classes = {c["id"]: c for c in data["ontology"].get("classes", [])}
lines = [
    "@prefix : <https://yanghao1143.github.io/ai-tool-ontology/ontology#> .",
    "@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .",
    "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .",
    "",
]
for cid, cls in metadata_classes.items():
    lines += [
        f":{cid} a rdfs:Class ;",
        f"    rdfs:label \"{ttl_escape(cls.get('label', cid))}\" ;",
        f"    rdfs:comment \"{ttl_escape(cls.get('definition', cls.get('comment', '')))}\" .",
        "",
    ]
for inst in instances:
    lines += [
        f":{inst['id']} a :{inst['class']} ;",
        f"    rdfs:label \"{ttl_escape(inst['label'])}\" ;",
        f"    rdfs:comment \"{ttl_escape(inst.get('summary', ''))}\" ;",
        f"    :licenseStatus \"{ttl_escape(inst.get('license_status', ''))}\" .",
        "",
    ]
for r in relations:
    lines += [
        f":{r['source_id']} :{r['relation']} :{r['target_id']} ;",
        f"    :relationNote \"{ttl_escape(r['channel_or_note'])}\" .",
        "",
    ]
TTL.write_text("\n".join(lines), encoding="utf-8")

print(f"csv relations={len(relations)} boundaries={len(boundaries)} instances={len(instances)} ttl={TTL.name}")
