#!/usr/bin/env python3
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent
OUT=ROOT/"screenshots"/"phase45_round330"
OUT.mkdir(parents=True,exist_ok=True)
pages=[("home","http://127.0.0.1:8765/"),
 ("relations-boundaries","http://127.0.0.1:8765/relations-boundaries/"),
 ("ontology-html","http://127.0.0.1:8765/ontology-html/ai-tool-ontology.html")]
status={}
with sync_playwright() as p:
    b=p.chromium.launch(headless=True,executable_path="/opt/vm/preinstall/ms-playwright/chromium_headless_shell-1169/chrome-linux/headless_shell")
    pg=b.new_page(viewport={"width":1440,"height":1200})
    for n,u in pages:
        r=pg.goto(u,wait_until="networkidle")
        status[n]=r.status if r else None
        pg.screenshot(path=str(OUT/f"{n}.png"),full_page=False)
    b.close()
(OUT/"status.json").write_text(json.dumps(status,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps(status,ensure_ascii=False))
