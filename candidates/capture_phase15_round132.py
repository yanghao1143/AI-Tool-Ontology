#!/usr/bin/env python3
"""Capture round132 local Wiki screenshots for the 15-minute phase."""
from __future__ import annotations

import json
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "screenshots" / "phase15_round132"
OUT.mkdir(parents=True, exist_ok=True)

PAGES = [
    ("home", "http://127.0.0.1:8765/"),
    ("relations-boundaries", "http://127.0.0.1:8765/relations-boundaries/"),
    ("ontology-html", "http://127.0.0.1:8765/ontology-html/ai-tool-ontology.html"),
]

report: dict[str, object] = {"pages": []}
with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=True, executable_path="/usr/local/bin/chromium", args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 1440, "height": 1100})
    for name, url in PAGES:
        resp = page.goto(url, wait_until="networkidle")
        page.screenshot(path=str(OUT / f"{name}.png"), full_page=False)
        report["pages"].append({"name": name, "url": url, "status": resp.status if resp else None})
    browser.close()

(OUT / "status.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(report, ensure_ascii=False, indent=2))
