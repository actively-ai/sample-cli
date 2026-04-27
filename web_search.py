"""Mock web_search backed by data/web_cache.json.

Behaves loosely like a SERP API: takes a query, returns ranked-ish results.
The fixture is small and intentionally lossy — candidates can call this
without API keys or network access, and queries that don't match well
return [].
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

CACHE = Path(__file__).parent / "data" / "web_cache.json"


@dataclass
class SearchResult:
    title: str
    snippet: str
    url: str
    published_at: str


def web_search(query: str, limit: int = 5) -> list[SearchResult]:
    with open(CACHE) as f:
        entries = json.load(f)

    tokens = [t for t in query.lower().split() if len(t) > 2]
    if not tokens:
        return []

    scored: list[tuple[int, SearchResult]] = []
    for entry in entries:
        haystack = " ".join([
            entry["title"].lower(),
            entry["snippet"].lower(),
            " ".join(tag.lower() for tag in entry.get("tags", [])),
        ])
        score = sum(1 for t in tokens if t in haystack)
        if score > 0:
            scored.append((score, SearchResult(
                title=entry["title"],
                snippet=entry["snippet"],
                url=entry["url"],
                published_at=entry["published_at"],
            )))

    scored.sort(key=lambda x: -x[0])
    return [r for _, r in scored[:limit]]
