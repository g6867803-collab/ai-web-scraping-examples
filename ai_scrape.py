"""AI web scraping: schema extraction vs natural-language tasks.

QP_API_KEY=qp_live_... python ai_scrape.py
"""
import json
import os

import requests

BASE = "https://app.quantumproxies.io/api/v1/scraper"
HEADERS = {"Authorization": f'Bearer {os.environ.get("QP_API_KEY", "qp_live_YOUR_KEY")}'}


def extract_with_schema() -> None:
    """Strict JSON out — best for pipelines and monitoring."""
    r = requests.post(
        f"{BASE}/extract",
        headers=HEADERS,
        json={
            "url": "https://news.ycombinator.com",
            "render": True,
            "extract": {
                "stories": [{"title": "string", "points": "number", "comments": "number"}]
            },
        },
        timeout=120,
    )
    r.raise_for_status()
    stories = r.json()["data"]["stories"][:5]
    print(json.dumps(stories, indent=2))


def ai_task() -> None:
    """Plain-English task — the agent reads the page and answers."""
    r = requests.post(
        f"{BASE}/ai",
        headers=HEADERS,
        json={
            "task": "List the 3 cheapest books on this page with their exact prices.",
            "url": "https://books.toscrape.com",
        },
        timeout=180,
    )
    r.raise_for_status()
    print(r.json()["content"])


if __name__ == "__main__":
    print("== schema extraction ==")
    extract_with_schema()
    print("\n== AI task ==")
    ai_task()
