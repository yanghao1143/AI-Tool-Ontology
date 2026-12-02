#!/usr/bin/env python3
"""Capture local wiki page screenshots and write status.json for phase45 round384."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
SHOT = ROOT / "screenshots" / "phase35_round485"
SHOT.mkdir(parents=True, exist_ok=True)

pages = [
    ("home", "http://127.0.0.1:8765/"),
    ("relations", "http://127.0.0.1:8765/relations-boundaries/"),
    ("ontology", "http://127.0.0.1:8765/ontology-model/"),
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
            entry["shot"] = shot.name
        except Exception as exc:
            entry["error"] = str(exc)
            try:
                page.screenshot(path=str(shot), full_page=False)
                entry["shot"] = shot.name
                entry["viewport_only"] = True
            except Exception as exc2:
                entry["error"] = str(exc2)
        status[key] = entry
    browser.close()

(SHOT / "status.json").write_text(json.dumps(status, indent=2, ensure_ascii=False))
print(json.dumps(status, indent=2, ensure_ascii=False))
