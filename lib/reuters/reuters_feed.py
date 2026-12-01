#!/usr/bin/env python3
"""
Fetch the latest Reuters articles, every section, and print them as JSON.

Reuters closed its public RSS feeds and blocks scripts on its own site, so this
reads Google News' RSS search for site:reuters.com, which lists Reuters stories
across all sections (world, business, markets, tech, sports, ...), newest first.

Output is one JSON object:

    {"order": "newest first", "start": 1, "next_start": 11, "total": 100,
     "count": 10, "articles": [
      {"title": "...", "url": "...", "published": "2026-12-01T22:21+08:00"}, ...]}

Each url is a news.google.com link that redirects to the Reuters article.

Usage: reuters_feed.py [--start N] [--count M]   (default: every article)

--start N is the position to begin at, where 1 is the newest article. --count M
is how many to print. next_start is the --start for the next batch; when it is
past total, there are no more articles.

Uses the requests library to fetch the feed.
"""

import json
import sys
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

import requests

FEED_URL = "https://news.google.com/rss/search?q=site:reuters.com&hl=en-US&gl=US&ceid=US:en"
OUT_FILE = "/tmp/reuters-articles.json"
TIMEOUT = 30
SUFFIX = " - Reuters"


def fail(message, status=1):
    """Print an error as JSON on stdout, where the agent reads, and exit."""
    print(json.dumps({"error": message}, ensure_ascii=False))
    sys.exit(status)


def fetch_feed():
    """Fetch the feed XML as bytes; on failure, report it and exit."""
    try:
        response = requests.get(
            FEED_URL, timeout=TIMEOUT, headers={"User-Agent": "Mozilla/5.0"}
        )
    except requests.RequestException as error:
        fail(f"Error fetching Reuters: {error}")
    if not response.ok:
        fail(f"Error fetching Reuters: HTTP {response.status_code}")
    return response.content


def parse_articles(xml_bytes):
    """Parse the feed and extract article information."""
    articles = []
    for item in ET.fromstring(xml_bytes).iter("item"):
        title = (item.findtext("title") or "").strip()
        if title.endswith(SUFFIX):
            title = title[: -len(SUFFIX)].rstrip()
        link = (item.findtext("link") or "").strip()
        if not title or not link:
            continue
        try:
            published = parsedate_to_datetime(item.findtext("pubDate")).astimezone()
        except (TypeError, ValueError):
            continue
        articles.append({"title": title, "link": link, "published": published})
    return articles


def format_output(articles, start, total):
    """Format the articles as one JSON object."""
    return json.dumps(
        {
            "order": "newest first",
            "start": start,
            "next_start": start + len(articles),
            "total": total,
            "count": len(articles),
            "articles": [
                {
                    "title": article["title"],
                    "url": article["link"],
                    "published": article["published"].isoformat(timespec="minutes"),
                }
                for article in articles
            ],
        },
        ensure_ascii=False,
        indent=2,
    )


def parse_args(argv):
    """Return (start, count) from --start N and --count M."""
    usage = (
        "Usage: reuters_feed.py [--start N] [--count M], where N and M are 1 or more"
        " (1 is the newest article; without --count, every article is shown)."
    )
    values = {"--start": 1, "--count": None}
    seen = set()
    args = list(argv)
    while args:
        flag = args.pop(0)
        if flag not in values or flag in seen or not args or not args[0].isdigit() or int(args[0]) < 1:
            fail(usage, status=2)
        values[flag] = int(args.pop(0))
        seen.add(flag)
    return values["--start"], values["--count"]


def main():
    start, count = parse_args(sys.argv[1:])

    xml_bytes = fetch_feed()
    if not xml_bytes:
        fail("Could not fetch the feed for Reuters.")
    try:
        articles = parse_articles(xml_bytes)
    except ET.ParseError as error:
        fail(f"Error parsing the feed: {error}")
    if not articles:
        fail("No articles found or an error occurred while parsing.")

    articles = sorted(articles, key=lambda a: a["published"], reverse=True)
    total = len(articles)
    if start > total:
        fail(f"No articles at position {start}; the feed has {total}.")
    end = total if count is None else start - 1 + count
    text = format_output(articles[start - 1 : end], start, total)
    try:
        with open(OUT_FILE, "w") as handle:
            handle.write(text + "\n")
    except OSError:
        pass
    print(text)


if __name__ == "__main__":
    main()
