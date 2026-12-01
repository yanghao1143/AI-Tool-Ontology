#!/usr/bin/env python3
import http.server, json, socketserver, threading
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT = Path("/home/user/Doubao/chats/38456989767971842/claude-code-resources")
WIKI = ROOT / "wiki-site"
OUT = ROOT / "screenshots" / "phase35_round218"
OUT.mkdir(parents=True, exist_ok=True)
import functools
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(WIKI))
httpd = socketserver.TCPServer(("127.0.0.1", 8766), handler)
threading.Thread(target=httpd.serve_forever, daemon=True).start()
pages = [
    ("home", "http://127.0.0.1:8766/"),
    ("relations-boundaries", "http://127.0.0.1:8766/relations-boundaries/"),
    ("ontology-html", "http://127.0.0.1:8766/ontology-html/ai-tool-ontology.html"),
]
status = {}
try:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, executable_path="/opt/vm/preinstall/ms-playwright/chromium_headless_shell-1169/chrome-linux/headless_shell")
        page = browser.new_page(viewport={"width": 1440, "height": 1200})
        for name, url in pages:
            resp = page.goto(url, wait_until="networkidle")
            status[name] = resp.status if resp else None
            page.screenshot(path=str(OUT / f"{name}.png"), full_page=False)
        browser.close()
finally:
    httpd.shutdown()
(OUT / "status.json").write_text(json.dumps(status, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(status, ensure_ascii=False))
