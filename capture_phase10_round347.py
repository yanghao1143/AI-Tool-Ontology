#!/usr/bin/env python3
"""Capture local wiki pages for phase 45 round 333."""
from __future__ import annotations

from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "screenshots" / "phase10_round347"
OUT.mkdir(parents=True, exist_ok=True)

pages = {
    "home": "http://127.0.0.1:8765/",
    "relations": "http://127.0.0.1:8765/relations-boundaries/",
    "ontology": "http://127.0.0.1:8765/ontology-html/ai-tool-ontology.html",
}

with sync_playwright() as pw:
    browser = pw.chromium.launch(
        headless=True, executable_path="/usr/local/bin/chromium", args=["--no-sandbox"]
    )
    page = browser.new_page(viewport={"width": 1440, "height": 1000})
    for name, url in pages.items():
        resp = page.goto(url, wait_until="networkidle", timeout=15000)
        status = resp.status if resp else 0
        try:
            page.screenshot(path=str(OUT / f"{name}.png"), full_page=True)
        except Exception:
            page.screenshot(path=str(OUT / f"{name}.png"), full_page=False)
        print(name, status, (OUT / f"{name}.png").stat().st_size)
    browser.close()
