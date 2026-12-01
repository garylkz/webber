# Hacker News

Lets an agent show what is on the Hacker News front page and what people say about a story. Two scripts, used in that order: `lib/hacker-news/hacker_news_feed.py` lists stories, `lib/hacker-news/hacker_news_comments.py` reads one thread. Design: [`lib/hacker-news/SPEC.md`](../lib/hacker-news/SPEC.md).

## Front page

```bash
lib/.venv/bin/python lib/hacker-news/hacker_news_feed.py
lib/.venv/bin/python lib/hacker-news/hacker_news_feed.py --page 2
```

Prints the first 10 stories of the page:

```json
{"page": 1, "count": 10, "stories": [{"title": "...", "url": "...", "comments_url": "..."}]}
```

Every story carries both `url` and `comments_url`, and an agent's reply should show both. `comments_url` is the story's `item?id=` page, which the comments tool takes.

## Comment thread

```bash
lib/.venv/bin/python lib/hacker-news/hacker_news_comments.py "https://news.ycombinator.com/item?id=12345"
lib/.venv/bin/python lib/hacker-news/hacker_news_comments.py 12345
```

Takes a `comments_url` or a bare item id. It prints the story's id, title, points, `url`, `comments_url`, the number of top-level comments, `shown`, `max_depth`, and the comment tree (each comment has its text and its replies). Data comes from the Algolia HN API in one call.

### Thread fields

| Key | Meaning |
| --- | --- |
| `id` | the item id, an integer |
| `title`, `points`, `url` | the story; `url` is `null` for a text post such as Ask HN |
| `comments_url` | the thread's `item?id=` page |
| `moved_from` | the original id when the thread was followed to a new one, otherwise `null` |
| `top_level_comments` | how many top-level comments the story has |
| `shown` | how many comments are in `comments` |
| `max_depth` | the depth limit, 4 |
| `comments` | the tree: each comment is `{"text": ..., "replies": [...]}` |
| `note` | only when there are none: `No comments yet.` |

Comment `text` is plain text: paragraphs become newlines, links become their address, and tags and entities are removed. Deleted or empty comments are skipped. Comments have no author or time.

The thread is bounded so an agent can read it: at most 80 comments, 4 levels deep, each cut to 700 characters ending in ` [...]`. `shown` and `max_depth` say how much was kept. If the only top-level comment says "Comments moved to item?id=X", the tool follows to X and sets `moved_from` to the original id (otherwise `null`).

## Feed-lister behaviour

- The feed writes its exact JSON to `/tmp/hn-stories.json` on every run (overwritten), a scratch copy to re-read instead of fetching again. A failed write is ignored.
- Errors go to **stdout** as `{"error": "..."}` with a non-zero exit, so an agent that reads stdout sees why there is no result.

## From Python

```python
import sys
sys.path.insert(0, "lib/hacker-news")
import hacker_news_feed, hacker_news_comments

stories = hacker_news_feed.fetch_hacker_news(page=1)
thread = hacker_news_comments.thread("12345")
```

## Over MCP

`hacker_news_feed` and `hacker_news_comments`. The feed tool returns each title with its Article and Comments links on their own lines, so small models keep every link. See [mcp](mcp.md).
