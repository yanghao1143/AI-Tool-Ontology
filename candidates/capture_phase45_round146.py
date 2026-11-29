#!/usr/bin/env python3
"""Capture the three local wiki pages and record their HTTP status."""
from __future__ import annotations

import json
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "screenshots" / "phase45_round146"
OUT.mkdir(parents=True, exist_ok=True)

pages = [
    ("home", "http://127.0.0.1:8765/"),
    ("relations-boundaries", "http://127.0.0.1:8765/relations-boundaries/"),
    ("ontology-html", "http://127.0.0.1:8765/ontology-html/ai-tool-ontology.html"),
]

status = {"pages": []}
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, executable_path="/usr/local/bin/chromium")
    page = browser.new_page(viewport={"width": 1440, "height": 1100})
    for name, url in pages:
        response = page.goto(url, wait_until="networkidle", timeout=30000)
        status_code = response.status if response else 0
        file_name = f"{name}.png"
        page.screenshot(path=str(OUT / file_name), full_page=True)
        status["pages"].append({"name": name, "url": url, "status": status_code})
    browser.close()

(OUT / "status.json").write_text(json.dumps(status, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(status, ensure_ascii=False, indent=2))
