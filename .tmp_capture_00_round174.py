#!/usr/bin/env python3
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = Path("/home/user/Doubao/chats/38456989767971842/claude-code-resources")
OUT = BASE / "screenshots" / "phase00_round174"
OUT.mkdir(parents=True, exist_ok=True)

pages = [
    ("home", "http://127.0.0.1:8765/"),
    ("relations-boundaries", "http://127.0.0.1:8765/relations-boundaries/"),
    ("ontology-html", "http://127.0.0.1:8765/ontology-html/ai-tool-ontology.html"),
]

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, executable_path="/usr/local/bin/chromium")
    page = browser.new_page(viewport={"width": 1440, "height": 1000})
    for name, url in pages:
        page.goto(url, wait_until="networkidle")
        page.screenshot(path=str(OUT / f"{name}.png"), full_page=False)
    browser.close()

print("saved", [str(x) for x in OUT.iterdir()])
