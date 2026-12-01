import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parent
data = json.loads((root / "claude_code_ontology.json").read_text(encoding="utf-8"))
relations_meta = {r["id"]: r["label"] for r in data["ontology"]["relation_types"]}

with (root / "claude_code_relations.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["source_id", "source_label", "relation", "relation_label", "target_id", "target_label", "channel_or_note"])
    for r in data["relations"]:
        writer.writerow([
            r["source_id"], r["source_label"], r["relation"],
            relations_meta.get(r["relation"], r["relation"]),
            r["target_id"], r["target_label"], r["channel_or_note"],
        ])

boundary_fields = list(data["boundaries"][0].keys()) if data["boundaries"] else []
with (root / "claude_code_boundaries.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=boundary_fields)
    writer.writeheader()
    writer.writerows(data["boundaries"])


def escape(value):
    text = "" if value is None else str(value)
    return text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")

lines = [
    "@prefix : <https://yanghao1143.github.io/ai-tool-ontology/ontology#> .",
    "@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .",
    "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .",
    "",
]
for cls in data["ontology"]["classes"]:
    lines += [
        f":{cls['id']} a rdfs:Class ;",
        f"    rdfs:label \"{escape(cls['label'])}\" ;",
        f"    rdfs:comment \"{escape(cls['definition'])}\" .",
        "",
    ]
for inst in data["instances"]:
    lines += [
        f":{inst['id']} a :{inst['class']} ;",
        f"    rdfs:label \"{escape(inst['label'])}\" ;",
        f"    rdfs:comment \"{escape(inst.get('summary', ''))}\" ;",
        f"    :licenseStatus \"{escape(inst.get('license_status', ''))}\" .",
        "",
    ]
for rel in data["relations"]:
    lines += [
        f":{rel['source_id']} :{rel['relation']} :{rel['target_id']} ;",
        f"    :relationNote \"{escape(rel['channel_or_note'])}\" .",
        "",
    ]
(root / "claude_code_ontology.ttl").write_text("\n".join(lines), encoding="utf-8")
print(f"exported {len(data['relations'])} relations, {len(data['boundaries'])} boundaries, {len(data['instances'])} instances")
