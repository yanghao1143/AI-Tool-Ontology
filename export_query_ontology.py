#!/usr/bin/env python3
"""Export the controlled ontology to the static query JSON consumed by the Wiki and client filters."""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
DERIVED = ROOT / "reasoner_derived_relations.json"
REPORT = ROOT / "reasoner_report.json"
QUERY = ROOT / "ontology-query.json"
SITE_ASSET = ROOT / "site" / "docs" / "assets" / "ontology-query.json"
WIKI_ASSET = ROOT / "wiki-site" / "assets" / "ontology-query.json"

ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
derived = json.loads(DERIVED.read_text(encoding="utf-8"))
report = json.loads(REPORT.read_text(encoding="utf-8"))

query = {
    "ontology": ontology["ontology"],
    "instances": ontology["instances"],
    "relations": ontology["relations"],
    "instance_relations": ontology["relations"],
    "derived_relations": derived["derived_relations"],
    "boundaries": ontology["boundaries"],
    "reasoner_counts": report["counts"],
    "reasoner_errors": len(report["errors"]),
    "reasoner_warning_count": len(report["warnings"]),
}

QUERY.write_text(json.dumps(query, ensure_ascii=False, indent=2), encoding="utf-8")
for asset in (SITE_ASSET, WIKI_ASSET):
    asset.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(QUERY, asset)
print(f"query instances={len(query['instances'])} relations={len(query['relations'])} derived={len(query['derived_relations'])}")
