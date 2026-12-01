#!/usr/bin/env python3
"""Capture local wiki page screenshots and write status.json for phase05 round378."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
SHOT = ROOT / "screenshots" / "phase15_round380"
SHOT.mkdir(parents=True, exist_ok=True)

pages = [
    ("home", "http://127.0.0.1:8765/"),
    ("relations", "http://127.0.0.1:8765/relations-boundaries/"),
    ("ontology-model", "http://127.0.0.1:8765/ontology-model/"),
    ("ontology-html", "http://127.0.0.1:8765/ontology-html/"),
]
status = {}

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=True,
        executable_path="/usr/local/bin/chromium",
        args=["--no-sandbox"],
    )
    page = browser.new_page(viewport={"width": 1440, "height": 1000})
    for key, url in pages:
        resp = page.goto(url, wait_until="networkidle")
        entry = {"http": resp.status if resp else None}
        shot = SHOT / f"{key}.png"
        try:
            page.screenshot(path=str(shot), full_page=True)
            entry["shot"] = str(shot.relative_to(ROOT))
        except Exception as e:  # noqa: BLE001
            entry["error"] = f"Page.screenshot: {e}"
        status[key] = entry
    browser.close()

(SHOT / "status.json").write_text(json.dumps(status, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(status, ensure_ascii=False, indent=2))
