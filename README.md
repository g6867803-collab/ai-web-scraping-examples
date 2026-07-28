# AI Web Scraping — Describe What You Want, Get JSON Back

Two ways to scrape **without writing selectors**: a schema-based extractor (you declare the output shape) and a natural-language agent (you describe the task in plain English). Sites redesign; prompts and schemas survive.

## 1. Schema extraction — declare the shape

```python
import requests

resp = requests.post(
    "https://app.quantumproxies.io/api/v1/scraper/extract",
    headers={"Authorization": "Bearer qp_live_YOUR_KEY"},
    json={
        "url": "https://news.ycombinator.com",
        "render": True,
        "extract": {
            "stories": [{"title": "string", "points": "number", "comments": "number"}]
        },
    },
    timeout=120,
)
print(resp.json()["data"])
```

No CSS selectors, no XPath — the extractor locates the fields semantically, so a markup change doesn't break the job.

## 2. AI agent — describe the task

```python
resp = requests.post(
    "https://app.quantumproxies.io/api/v1/scraper/ai",
    headers={"Authorization": "Bearer qp_live_YOUR_KEY"},
    json={
        "task": "Extract the page title, a one-sentence summary, and any product names with their prices as a list.",
        "url": "https://books.toscrape.com",
    },
    timeout=180,
)
print(resp.json()["content"])
```

The agent fetches, renders and reads the page itself, then answers in the format the task asks for.

## When to use which

| | schema `extract` | `ai` task |
| --- | --- | --- |
| Output | strict JSON, typed | free-form (markdown/JSON) |
| Cost/latency | lower | higher (LLM in the loop) |
| Best for | pipelines, monitoring | one-offs, messy pages, "figure it out" |

Both demos runnable in `ai_scrape.py`:

```
QP_API_KEY=qp_live_... python ai_scrape.py
```

Part of the [AI web scraping service](https://quantumproxies.io/ai-web-scraping-service/) by QuantumProxies — pay-per-request extraction on a residential network. Try it live (no signup) on the [Extract API playground](https://quantumproxies.io/extract-api).
