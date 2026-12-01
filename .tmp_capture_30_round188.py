#!/usr/bin/env python3
"""Capture local wiki pages for phase 30 round 188."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "screenshots" / "phase30_round188"
OUT.mkdir(parents=True, exist_ok=True)

pages = {
    "home": "http://127.0.0.1:8765/",
    "relations": "http://127.0.0.1:8765/relations-boundaries/",
    "ontology": "http://127.0.0.1:8765/ontology-html/ai-tool-ontology.html",
}

report: dict[str, object] = {}
with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=True, executable_path="/usr/local/bin/chromium", args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 1440, "height": 1000})
    for name, url in pages.items():
        resp = page.goto(url, wait_until="networkidle", timeout=15000)
        status = resp.status if resp else 0
        try:
            page.screenshot(path=str(OUT / f"{name}.png"), full_page=True)
        except Exception:
            try:
                page.screenshot(path=str(OUT / f"{name}.png"), full_page=False)
            except Exception as exc:
                report[f"{name}_screenshot_error"] = str(exc)
        (OUT / f"{name}.html").write_text(page.content(), encoding="utf-8")
        report[name] = status
    browser.close()

ontology = json.loads((ROOT / "claude_code_ontology.json").read_text(encoding="utf-8"))
report["ontology_counts"] = {
    "instances": len(ontology["instances"]),
    "relations": len(ontology["relations"]),
    "boundaries": len(ontology["boundaries"]),
}
report["captured_at"] = datetime.now(timezone.utc).isoformat()
(OUT / "status.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(report, ensure_ascii=False, indent=2))
