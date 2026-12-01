#!/usr/bin/env python3
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "screenshots" / "phase05_round302"
OUT.mkdir(parents=True, exist_ok=True)

pages = [
    ("home", "http://127.0.0.1:8765/wiki-site/index.html"),
    ("relations-boundaries", "http://127.0.0.1:8765/wiki-site/relations-boundaries/index.html"),
    ("ontology-html", "http://127.0.0.1:8765/wiki-site/ontology-html/ai-tool-ontology.html"),
]
status = {}

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=True,
        executable_path="/opt/vm/preinstall/ms-playwright/chromium_headless_shell-1169/chrome-linux/headless_shell",
    )
    page = browser.new_page(viewport={"width": 1440, "height": 1200})
    for name, url in pages:
        resp = page.goto(url, wait_until="networkidle")
        status[name] = resp.status if resp else None
        page.screenshot(path=str(OUT / f"{name}.png"), full_page=False)
    browser.close()

(OUT / "status.json").write_text(json.dumps(status, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(status, ensure_ascii=False))
