#!/usr/bin/env python3
"""BBGTALK learning pipeline v1: pull public RSS → score → queue CSV.

Does NOT store article bodies. Reviewers approve rows then write technique notes
into the skill by hand.

Usage:
  python learn_candidates.py --feeds feeds.example.txt --out /tmp/bbgtalk-learn-queue.csv
  python learn_candidates.py --feeds feeds.example.txt --min-score 3 --limit 40
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date
from email.utils import parsedate_to_datetime
from typing import Iterable

USER_AGENT = (
    "Mozilla/5.0 (compatible; bbgtalk-learn-candidates/0.2; +local writing-skill; metadata only)"
)

# Default relevance lexicon (override with --keywords-file one term per line)
DEFAULT_KEYWORDS = [
    "动画",
    "动漫",
    "国创",
    "漫画",
    "游戏",
    "网文",
    "短剧",
    "微短剧",
    "漫剧",
    "AIGC",
    "AI",
    "二次元",
    "IP",
    "版号",
    "bilibili",
    "番剧",
    "Steam",
    "独立游戏",
    "主机",
    "anime",
    "manga",
    "game",
    "gaming",
    "otaku",
    "donghua",
    "netflix anime",
    "gacha",
]

WIRE_HINTS = ("reuters", "apnews", "bloomberg", "wsj", "forbes", "ign.com")


def load_lines(path: str) -> list[str]:
    out: list[str] = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            out.append(line)
    return out


def fetch(url: str, timeout: int = 25) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def local(tag: str) -> str:
    if "}" in tag:
        return tag.rsplit("}", 1)[-1]
    return tag


def parse_rss(xml_bytes: bytes, feed_url: str) -> list[dict]:
    root = ET.fromstring(xml_bytes)
    items: list[dict] = []

    # RSS 2.0
    for item in root.iter():
        if local(item.tag) != "item":
            continue
        title = link = pub = summary = ""
        for child in list(item):
            name = local(child.tag)
            text = (child.text or "").strip()
            if name == "title":
                title = text
            elif name == "link":
                link = text
            elif name == "pubDate":
                pub = text
            elif name in ("description", "summary"):
                summary = re.sub(r"<[^>]+>", " ", text)
        if title or link:
            items.append(
                {
                    "title": title,
                    "url": link,
                    "published": pub,
                    "summary": summary[:280],
                    "feed": feed_url,
                }
            )

    if items:
        return items

    # Atom
    for entry in root.iter():
        if local(entry.tag) != "entry":
            continue
        title = link = pub = summary = ""
        for child in list(entry):
            name = local(child.tag)
            if name == "title":
                title = (child.text or "").strip()
            elif name == "link":
                href = child.attrib.get("href") or (child.text or "").strip()
                if href and (
                    child.attrib.get("rel") in (None, "alternate") or "href" in child.attrib
                ):
                    link = href
            elif name in ("updated", "published"):
                pub = (child.text or "").strip()
            elif name in ("summary", "content"):
                summary = re.sub(r"<[^>]+>", " ", (child.text or ""))[:280]
        if title or link:
            items.append(
                {
                    "title": title,
                    "url": link,
                    "published": pub,
                    "summary": summary,
                    "feed": feed_url,
                }
            )
    return items


def _keyword_hit(text_lower: str, keyword: str) -> bool:
    """Substring for CJK; word-ish boundary for short ASCII (avoid AI⊂claim, IP⊂IPO)."""
    k = keyword.lower()
    if not k:
        return False
    if re.search(r"[\u4e00-\u9fff]", keyword):
        return k in text_lower
    if len(k) <= 3:
        return re.search(rf"(?<![a-z0-9]){re.escape(k)}(?![a-z0-9])", text_lower) is not None
    return k in text_lower


def score_item(title: str, summary: str, keywords: Iterable[str]) -> tuple[int, str, str]:
    text = f"{title} {summary}".lower()
    hits = [k for k in keywords if _keyword_hit(text, k)]
    rel_pts = 0
    if len(hits) >= 3:
        rel_pts = 2
    elif len(hits) == 2:
        rel_pts = 2
    elif len(hits) == 1:
        rel_pts = 1

    # Heuristic "learnability" / non-wire energy from title shape
    learn_pts = 0
    if any(x in title for x in ("？", "?", "为何", "怎么", "如何", "为什么")):
        learn_pts += 1
    if any(x in title for x in ("深度", "调查", "专访", "拆解", "复盘", "观察")):
        learn_pts += 1
    if len(title) >= 12:
        learn_pts += 1
    learn_pts = min(learn_pts, 2)

    # Thin wire titles get lower "increment" guess
    incr_pts = 1
    if re.match(r"^(BREAKING|独家快讯)", title, re.I):
        incr_pts = 0
    if any(x in title for x in ("融资", "发布", "上线", "定档", "财报", "收购")) and len(hits) >= 1:
        incr_pts = 1
    if any(x in title for x in ("背后", "真相", "困境", "撕", "战争", "格局")):
        incr_pts = 2

    trust_pts = 1
    blob = f"{title} {summary}"
    if any(h in blob.lower() for h in WIRE_HINTS):
        trust_pts = 2

    total = rel_pts + learn_pts + incr_pts + trust_pts
    relevance = "high" if rel_pts >= 2 else ("mid" if rel_pts == 1 else "low")
    hint = "相关:" + (",".join(hits[:5]) if hits else "弱")
    return total, relevance, hint


def dedupe_key(url: str, title: str) -> str:
    base = (url or title).strip().lower()
    return hashlib.sha1(base.encode("utf-8")).hexdigest()[:16]


def main() -> int:
    ap = argparse.ArgumentParser(description="BBGTALK learn candidates from RSS feeds")
    ap.add_argument("--feeds", required=True, help="Text file: one RSS/Atom URL per line")
    ap.add_argument("--out", default="bbgtalk-learn-queue.csv")
    ap.add_argument("--min-score", type=int, default=4)
    ap.add_argument("--limit", type=int, default=50)
    ap.add_argument("--keywords-file", default="", help="Optional extra keywords, one per line")
    args = ap.parse_args()

    keywords = list(DEFAULT_KEYWORDS)
    if args.keywords_file:
        keywords.extend(load_lines(args.keywords_file))

    feeds = load_lines(args.feeds)
    if not feeds:
        print("No feeds in file", file=sys.stderr)
        return 2

    seen: set[str] = set()
    rows: list[dict] = []

    for feed in feeds:
        try:
            raw = fetch(feed)
            items = parse_rss(raw, feed)
            print(f"OK {feed} -> {len(items)} items", file=sys.stderr)
        except Exception as exc:  # noqa: BLE001 — report per feed
            print(f"FAIL {feed} :: {exc}", file=sys.stderr)
            continue
        for it in items:
            key = dedupe_key(it.get("url") or "", it.get("title") or "")
            if key in seen:
                continue
            seen.add(key)
            total, relevance, hint = score_item(
                it.get("title") or "", it.get("summary") or "", keywords
            )
            if total < args.min_score:
                continue
            pub = it.get("published") or ""
            try:
                if pub:
                    pub = parsedate_to_datetime(pub).date().isoformat()
            except Exception:
                pub = pub[:32]
            rows.append(
                {
                    "id": key,
                    "date": pub or date.today().isoformat(),
                    "medium": "text",
                    "source_or_creator": it.get("feed") or "",
                    "title": it.get("title") or "",
                    "url": it.get("url") or "",
                    "score": total,
                    "relevance": relevance,
                    "learn_hint": hint,
                    "decision": "pending",
                    "notes": (it.get("summary") or "")[:120],
                }
            )

    rows.sort(key=lambda r: (-int(r["score"]), r["date"]), reverse=False)
    rows.sort(key=lambda r: int(r["score"]), reverse=True)
    rows = rows[: args.limit]

    fieldnames = [
        "id",
        "date",
        "medium",
        "source_or_creator",
        "title",
        "url",
        "score",
        "relevance",
        "learn_hint",
        "decision",
        "notes",
    ]
    with open(args.out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)

    print(f"Wrote {len(rows)} rows -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
