---
id: reuters
type: module-design
title: Reuters agent tool
parent: webber-architecture
status: draft
---

## Responsibility

Lets an agent show the owner the latest Reuters articles from every section.
One script, [reuters_feed.py](reuters_feed.py). Nothing imports it.

## Source

Reuters has no public RSS feed any more (the old `feeds.reuters.com` host is
gone) and its own sitemap and feed URLs answer scripts with a bot check. The
script reads Google News' RSS search `q=site:reuters.com`, which is anonymous
and returns about 100 recent Reuters stories across all sections. A query by
section would narrow it; none is used, so the list is "all".

## reuters_feed.py

A feed lister in the style of `rps_feed.py`: `--start N` and `--count M`
window a newest-first list, `next_start` is the start of the next batch.

```json
{"order": "newest first", "start": 1, "next_start": 11, "total": 100, "count": 10,
 "articles": [{"title": "...", "url": "...", "published": "2026-12-01T22:21+08:00"}]}
```

- Departs from the feed-lister contract in `webber-architecture`: items carry
  `published` and no `comments_url`, because Reuters has no comments pages.
- `url` is a news.google.com redirect to the Reuters article, not a
  reuters.com link, since Google's feed gives no direct URL.
- The trailing " - Reuters" Google adds to each title is removed.
- `published` is in the local zone. The cache copy is `/tmp/reuters-articles.json`.
- Errors go to stdout as `{"error": "..."}` with a non-zero exit.
