# Rock Paper Shotgun

Lets an agent show the latest Rock Paper Shotgun articles and read one in full. Two scripts, used in that order: `lib/rps/rps_feed.py` lists articles, `lib/rps/rps_article.py` reads one. Design: [`lib/rps/SPEC.md`](../lib/rps/SPEC.md).

## Article feed

```bash
lib/.venv/bin/python lib/rps/rps_feed.py                    # every article, newest first
lib/.venv/bin/python lib/rps/rps_feed.py --start 1 --count 10
lib/.venv/bin/python lib/rps/rps_feed.py --start 11 --count 10
```

`--start N` is the position to begin at (1 is the newest) and `--count M` is how many to print. Without `--count`, it prints everything from `--start` on. Both must be 1 or more.

```json
{"order": "newest first", "start": 1, "next_start": 11, "total": 20, "count": 10,
 "articles": [{"title": "...", "url": "...", "comments_url": "..."}]}
```

`total` is how many articles the feed holds. `next_start` is the `--start` for the next batch; when it is past `total`, there are no more. `comments_url` is the article URL with `?view=comments`. The feed also writes `/tmp/rps-articles.json` on every run, and errors go to stdout as `{"error": "..."}`.

## One article

```bash
lib/.venv/bin/python lib/rps/rps_article.py "https://www.rockpapershotgun.com/..."
```

Only rockpapershotgun.com article URLs are accepted, and the query string is dropped. It prints:

```json
{"title": "...", "author": "...", "published": "2026-11-08T19:00", "url": "...",
 "tags": ["pc"], "body": "...", "body_file": "/tmp/rps-article-body.md"}
```

- `body` is the article as Markdown, with ads, polls, embeds and related links left out. It is also written to `/tmp/rps-article-body.md`.
- `published` is in GMT+8. `author` and `published` are `null` when the page does not carry them.

## From Python

```python
import sys
sys.path.insert(0, "lib/rps")
import rps_feed, rps_article

articles = rps_feed.parse_articles(rps_feed.fetch_feed())
```

## Over MCP

`rps_feed` (with `start` and `count`) and `rps_article`. The feed tool returns each title with its Article and Comments links on their own lines. See [mcp](mcp.md).
