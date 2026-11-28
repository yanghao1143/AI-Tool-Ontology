#!/usr/bin/env python3
"""Fetch public documentation seeds into a provenance-preserving candidate cache.

This fetcher does not create TBox classes, relations or formal ontology facts.
Raw records stay under candidates/raw/. The controlled merge and validation
scripts remain the only path into the formal ABox. Every record carries a UTC
ISO-8601 timestamp, epoch seconds and an append-only source history entry.
"""
from __future__ import annotations

import hashlib
import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "fetchers" / "source_catalog.json"
RAW_DIR = ROOT / "candidates" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "ai-tool-ontology-crawler/1.0 (+controlled public-document ingestion)",
    "Accept": "text/html,application/xhtml+xml,text/plain;q=0.9,*/*;q=0.8",
}

SKILL_KEYWORDS = re.compile(r"\b(skill|skills|command|commands|plugin|plugins|hook|hooks|mcp|tool|tools)\b", re.I)


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def clean_text(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["script", "style", "nav", "footer", "aside"]):
        tag.decompose()
    lines = [line.strip() for line in soup.get_text("\n").splitlines()]
    return "\n".join(line for line in lines if line)


def host_of(url: str) -> str:
    return urlparse(url).netloc.lower()


def extract_skill_candidates(text: str, source_url: str) -> list[dict]:
    candidates: list[dict] = []
    seen: set[str] = set()
    for line in text.splitlines():
        if len(line) > 240 or not SKILL_KEYWORDS.search(line):
            continue
        slug = re.sub(r"[^a-z0-9]+", "-", line.lower()).strip("-")[:80]
        if not slug or slug in seen:
            continue
        seen.add(slug)
        candidates.append(
            {
                "candidate_kind": "Skill",
                "candidate_label": line[:120],
                "candidate_id_hint": f"skill_{slug}",
                "source_url": source_url,
                "extracted_at": utc_now().isoformat(),
            }
        )
    return candidates[:20]


def load_existing_history(seed_id: str) -> list[dict]:
    manifest = RAW_DIR / "source_fetch_manifest.json"
    if not manifest.exists():
        return []
    prior = json.loads(manifest.read_text(encoding="utf-8"))
    for record in prior.get("records", []):
        if record.get("seed_id") == seed_id:
            return record.get("source_history", [])
    return []


def fetch_seed(seed: dict, policy: dict) -> list[dict]:
    records: list[dict] = []
    delay = float(policy.get("request_delay_seconds", 1.0))
    max_pages = int(policy.get("max_pages_per_seed", 12))
    seen: set[str] = set()
    for url in seed.get("urls", []):
        if len(records) >= max_pages or url in seen:
            continue
        seen.add(url)
        now = utc_now()
        fetched_at = now.isoformat()
        history = load_existing_history(seed["id"])
        record: dict[str, object] = {
            "seed_id": seed["id"],
            "vendor_id": seed["vendor"],
            "source_kind": seed["source_kind"],
            "source_title": seed["title"],
            "url": url,
            "host": host_of(url),
            "fetched_at": fetched_at,
            "fetched_at_epoch": int(now.timestamp()),
            "content_hash": None,
            "provenance_policy": "Only public documentation metadata and excerpt are stored; no credentials or internal implementation facts.",
            "skill_candidates": [],
        }
        try:
            response = requests.get(url, headers=HEADERS, timeout=15)
            response.raise_for_status()
            text = clean_text(response.text)
            record["http_status"] = response.status_code
            record["content_type"] = response.headers.get("content-type", "")
            record["excerpt"] = text[:4000]
            record["content_hash"] = hashlib.sha256(text.encode("utf-8")).hexdigest()
            record["extracted_links"] = [
                link.get("href", "")
                for link in BeautifulSoup(response.text, "html.parser").find_all("a")
                if link.get("href")
            ][:20]
            if policy.get("record_skill_candidates", True):
                record["skill_candidates"] = extract_skill_candidates(text, url)
        except requests.RequestException as exc:
            record["fetch_error"] = type(exc).__name__
            record["error_message"] = str(exc)[:300]

        history.append(
            {
                "fetched_at": fetched_at,
                "fetched_at_epoch": int(now.timestamp()),
                "http_status": record.get("http_status"),
                "content_hash": record.get("content_hash"),
                "error": record.get("fetch_error"),
            }
        )
        record["source_history"] = history[-50:]
        records.append(record)
        time.sleep(delay)
    return records


def main() -> None:
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    policy = catalog["crawl_policy"]
    all_records: list[dict] = []
    for seed in catalog["seeds"]:
        all_records.extend(fetch_seed(seed, policy))
    output = RAW_DIR / "source_fetch_manifest.json"
    output.write_text(
        json.dumps(
            {
                "generated_at": utc_now().isoformat(),
                "generated_at_epoch": int(time.time()),
                "record_count": len(all_records),
                "records": all_records,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"records={len(all_records)} output={output.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
