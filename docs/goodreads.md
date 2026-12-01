# Goodreads shelf

A user's bookshelf, read through the public RSS endpoint that Goodreads left open after it retired its official API. Script: `lib/goodreads/goodreads_shelf.py`. Design: [`lib/goodreads/SPEC.md`](../lib/goodreads/SPEC.md).

## CLI

```bash
lib/.venv/bin/python lib/goodreads/goodreads_shelf.py                    # a default user's read shelf
lib/.venv/bin/python lib/goodreads/goodreads_shelf.py search "tim clark" # look up a user id first
lib/.venv/bin/python lib/goodreads/goodreads_shelf.py 12345678 to-read   # a user id and a shelf
```

The user id is the number in a profile URL: `/user/show/{id}-{slug}`. The shelf is `read`, `currently-reading`, `to-read`, or a custom shelf. An unknown shelf is not an error: it reads as an empty shelf.

## Output

A shelf run prints:

```json
{"user": "...", "shelf": "read", "pages": 1, "count": 40, "file": "out/gr_books_..._....json", "books": [...]}
```

The same `books` array is saved to `out/gr_books_{id}_{shelf}_{timestamp}.json`, so successive runs do not overwrite each other. `search` prints a JSON array of user ids.

Pages are fetched 200 at a time until one comes back empty, up to 50 pages (10,000 reviews). Duplicates are dropped by review GUID, so a book read twice stays two rows.

## A review record

Keys are kept as Goodreads writes them. A field the feed does not carry is absent, not empty.

| Field | Meaning |
| --- | --- |
| `guid` | the review permalink and the dedupe key |
| `title`, `author` | the book |
| `name` | the shelf owner's display name |
| `average rating` | the book's mean rating across readers |
| `rating` | **the owner's own rating**, not the book's |
| `book published` | publication year |
| `read at`, `date added` | when they finished it, and shelved it |
| `shelves` | every shelf the book is on for this user |
| `review` | the review text |
| `book_url` | the book's page, without its tracking query |

Ratings are strings, as Goodreads sends them.

## From Python

Both network calls take a `requests` session first:

```python
import sys
import requests
sys.path.insert(0, "lib/goodreads")
import goodreads_shelf as gr

session = requests.Session()
books, pages = gr.scrape(session, "1123497", "read")
ids = gr.find_user(session, "tim clark")
```

## Over MCP

`goodreads_shelf`, with a user id and shelf. See [mcp](mcp.md).
