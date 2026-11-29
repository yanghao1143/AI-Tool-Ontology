#!/usr/bin/env python3
"""10-minute phase round132: fetch official docs, find uncovered headings, report candidates."""
import json
import re
import pathlib
import requests

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "candidates" / "raw" / "this_round_10"
RAW.mkdir(parents=True, exist_ok=True)
HEADERS = {"Accept": "text/markdown", "User-Agent": "ontology-fetch/1.0"}

PAGES = [
    "claude-tag", "share-sessions", "desktop-scheduled-tasks", "desktop-ios-simulator",
    "approvals-policy", "approvals-classifiers", "ship-command", "artifacts",
    "cross-session-messaging", "agent-view", "deep-links", "scheduled-tasks", "goal",
    "errors", "debug-your-config", "prompt-library", "mobile", "web-quickstart",
    "features-overview", "claude-directory", "large-codebases", "plugins/loading",
    "plugins/manifest-reference", "plugins/marketplace-reference", "plugins/cli-reference",
    "plugins/install", "plugins/security", "plugins/create", "plugins/components",
    "plugins/dependencies", "plugins/publish", "plugins/measure", "plugins/org",
    "plugins/mods/reference", "plugins/mods/events", "plugins/mods/api",
]

def fetch(slug):
    url = f"https://code.claude.com/docs/en/{slug}.md"
    r = requests.get(url, headers=HEADERS, timeout=20)
    if r.status_code != 200:
        return slug, r.status_code, ""
    return slug, r.status_code, r.text

results = {}
for slug in PAGES:
    s, code, text = fetch(slug)
    results[s] = (code, text)
    safe = slug.replace("/", "_")
    (RAW / f"{safe}.md").write_text(text, encoding="utf-8")
    print(s, code, len(text))

ont = json.loads((ROOT / "claude_code_ontology.json").read_text(encoding="utf-8"))
labels = " \n".join(i.get("label", "") for i in ont["instances"]).lower()

def heading_keywords(text):
    out = []
    for line in text.splitlines():
        m = re.match(r"^(#{1,4})\s+(.*)", line)
        if m:
            title = re.sub(r"[`*_()\[\]|]", "", m.group(2)).strip()
            if title and len(title) > 3:
                out.append(title)
    return out

print("\n=== uncovered headings ===")
for slug, (code, text) in results.items():
    if code != 200:
        continue
    for h in heading_keywords(text):
        key = h.lower()
        # skip generic headings
        if key in {"overview", "usage", "setup", "prerequisites", "next steps", "configuration", "authentication", "installation", "examples", "reference"}:
            continue
        if key not in labels:
            # require a meaningful token overlap later in reviewer pass
            print(f"{slug}: {h}")
