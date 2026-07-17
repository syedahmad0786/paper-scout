"""arXiv API client — free, keyless, stdlib XML parsing."""

from __future__ import annotations

import time
import xml.etree.ElementTree as ET
from dataclasses import dataclass

import httpx

API = "http://export.arxiv.org/api/query"
NS = {"atom": "http://www.w3.org/2005/Atom"}


@dataclass
class Paper:
    arxiv_id: str
    title: str
    authors: list[str]
    summary: str
    published: str
    categories: list[str]
    url: str


def search(topic: str, max_results: int = 12) -> list[Paper]:
    """Search arXiv by topic, newest first."""
    params = {
        "search_query": f"all:{topic}",
        "sortBy": "submittedDate",
        "sortOrder": "descending",
        "max_results": max_results,
    }
    resp = None
    for attempt in range(4):
        resp = httpx.get(API, params=params, timeout=60, follow_redirects=True)
        if resp.status_code != 429:
            break
        time.sleep(5 * (attempt + 1))  # arXiv rate limit — back off politely
    resp.raise_for_status()
    time.sleep(0.5)  # be polite to the free API

    root = ET.fromstring(resp.text)
    papers: list[Paper] = []
    for entry in root.findall("atom:entry", NS):
        arxiv_id = entry.findtext("atom:id", "", NS).rsplit("/", 1)[-1]
        papers.append(
            Paper(
                arxiv_id=arxiv_id,
                title=" ".join(entry.findtext("atom:title", "", NS).split()),
                authors=[
                    a.findtext("atom:name", "", NS)
                    for a in entry.findall("atom:author", NS)
                ],
                summary=" ".join(entry.findtext("atom:summary", "", NS).split()),
                published=entry.findtext("atom:published", "", NS)[:10],
                categories=[
                    c.get("term", "") for c in entry.findall("atom:category", NS)
                ],
                url=f"https://arxiv.org/abs/{arxiv_id}",
            )
        )
    return papers
