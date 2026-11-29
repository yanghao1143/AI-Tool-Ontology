#!/usr/bin/env python3
"""Regenerate the formal RDF/OWL ontology and pyLODE source Turtle from JSON."""
import json
from pathlib import Path

from rdflib import Graph, Literal, Namespace, URIRef, RDF, RDFS, OWL, DCTERMS

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
FORMAL = ROOT / "claude_code_formal_ontology.ttl"
PYLODE = ROOT / "claude_code_ontology_pylode.ttl"

CC = Namespace("https://yanghao1143.github.io/ai-tool-ontology/ontology/")
ONT = URIRef(str(CC))
data = json.loads(DATA.read_text(encoding="utf-8"))
g = Graph()
g.bind("cc", CC)
g.bind("owl", OWL)
g.bind("rdfs", RDFS)
g.bind("dcterms", DCTERMS)

g.add((ONT, RDF.type, OWL.Ontology))
g.add((ONT, DCTERMS.title, Literal(data["ontology"].get("title", "AI Tool Ontology"))))
g.add((ONT, RDFS.comment, Literal("AI 工具与代理生态本体：受控 TBox 类/属性/公理 + ABox 实例/关系/边界")))
g.add((ONT, OWL.versionInfo, Literal("1.0.0")))

metadata_classes = {c["id"]: c["label"] for c in data["ontology"]["classes"]}
fallback_labels = {
    "Channel": "Channel",
    "HookEvent": "HookEvent",
    "MemoryFile": "MemoryFile",
    "PermissionMode": "PermissionMode",
    "Plugin": "Plugin",
    "Session": "Session",
    "Skill": "Skill",
    "Surface": "Surface",
    "Tool": "Tool",
}
class_ids = sorted(set(metadata_classes) | {i["class"] for i in data["instances"]})
for cid in class_ids:
    cls = CC[cid]
    g.add((cls, RDF.type, OWL.Class))
    g.add((cls, RDFS.label, Literal(metadata_classes.get(cid, fallback_labels.get(cid, cid)))))

instances = {item["id"]: item for item in data["instances"]}
for item in data["instances"]:
    subj = CC[item["id"]]
    g.add((subj, RDF.type, CC[item["class"]]))
    g.add((subj, RDFS.label, Literal(item["label"])))
    g.add((subj, RDFS.comment, Literal(item["summary"])))
    g.add((subj, CC.licenseStatus, Literal(item.get("license_status", "unlicensed-documentation"))))
    for source in item.get("sources", []):
        g.add((subj, CC.source, Literal(source)))
    for key, value in item.get("attributes", {}).items():
        g.add((subj, CC[f"attribute_{key}"], Literal(str(value))))
    g.add((CC[item["class"]], CC.rel_instance_of, subj))

for boundary in data["boundaries"]:
    subj = CC[boundary["boundary_id"]]
    g.add((subj, RDF.type, CC.SecurityBoundary))
    g.add((subj, RDFS.label, Literal(boundary["name"])))
    g.add((subj, RDFS.comment, Literal(boundary["rule"])))
    g.add((subj, CC.boundaryLeft, Literal(boundary["left"])))
    g.add((subj, CC.boundaryRight, Literal(boundary["right"])))
    g.add((subj, CC.boundaryRisk, Literal(boundary["risk"])))
    g.add((subj, CC.boundaryRule, Literal(boundary["rule"])))

for rel in data["relations"]:
    if rel["relation"] == "instance_of":
        continue
    source = CC[rel["source_id"]]
    target = CC[rel["target_id"]]
    predicate = CC[f"rel_{rel['relation']}"]
    g.add((source, predicate, target))
    g.add((source, CC[f"note_{rel['relation']}"], Literal(rel["channel_or_note"])))

g.serialize(FORMAL, format="turtle")
g.serialize(PYLODE, format="turtle")
print(f"formal {FORMAL.statement_count() if hasattr(FORMAL, 'statement_count') else len(g)} triples; instances={len(instances)} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")
