# Reuters

Lets an agent list the latest Reuters articles across every section. One script: `lib/reuters/reuters_feed.py`. Design: [`lib/reuters/SPEC.md`](../lib/reuters/SPEC.md).

```bash
lib/.venv/bin/python lib/reuters/reuters_feed.py                    # every article, newest first
lib/.venv/bin/python lib/reuters/reuters_feed.py --start 1 --count 10
```

`--start N` is the position to begin at (1 is the newest) and `--count M` is how many to print. Both must be 1 or more.

```json
{"order": "newest first", "start": 1, "next_start": 11, "total": 100, "count": 10,
 "articles": [{"title": "...", "url": "...", "published": "2026-12-01T22:21+08:00"}]}
```

Reuters closed its public RSS feeds and blocks scripts on its own site, so the script reads Google News' RSS search for `site:reuters.com`. That returns about 100 recent stories from every section, not only business. Each `url` is a news.google.com link that redirects to the Reuters article. The script writes `/tmp/reuters-articles.json` on every run, and errors go to stdout as `{"error": "..."}`.
