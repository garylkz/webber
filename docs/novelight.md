# Novelight

Whole-catalogue search, metadata, chapter-list pages and selected anonymous public chapters from `https://novelight.net`. Script: `lib/novelight/novelight_novels.py`. Design: [`lib/novelight/SPEC.md`](../lib/novelight/SPEC.md). Agent workflow: [`lib/novelight/SKILL.md`](../lib/novelight/SKILL.md). Shared behaviour for all three novel tools: [novels](novels.md).

Novelight's catalogue is broader than Sakuraze's translator listings. A translator's name does not mean the result came from the translator's own site; keep source labels explicit.

## CLI

```bash
lib/.venv/bin/python lib/novelight/novelight_novels.py --search destiny
lib/.venv/bin/python lib/novelight/novelight_novels.py --taxonomies
lib/.venv/bin/python lib/novelight/novelight_novels.py --tag 'Limited Lifespan' --page 1
lib/.venv/bin/python lib/novelight/novelight_novels.py --detail a-destiny-that-must-die
lib/.venv/bin/python lib/novelight/novelight_novels.py --detail a-destiny-that-must-die --chapter-page 1
lib/.venv/bin/python lib/novelight/novelight_novels.py --chapter 264593
```

| Option | Meaning |
| --- | --- |
| `--search` | the source's keyword search |
| `--genre`, `--tag` | exact names or numeric ID strings; resolve them with `--taxonomies` |
| `--page` | catalogue page (at most 30 items; there is no results-per-page option) |
| `--detail SLUG` | full synopsis, tags, metadata, translators and one chapter-list page |
| `--chapter-page N`, `--chapter-limit N` | with `--detail`: which chapter-list page, and how many chapters to show (default first 20; a source page holds up to 50) |
| `--taxonomies` | genres and tags |
| `--chapter ID` | one public chapter by its **Novelight ID** |
| `--refresh` | fetch live and update the saved responses |

## Notes

- **Chapter IDs are not chapter numbers.** A link ending `/book/chapter/264593` means `--chapter 264593`. Find IDs in the chapter list from `--detail`.
- Check `chapter_coverage.truncated` on a detail result, and use `--chapter-page` to see more of the list. `next_page` on a search result leads to further catalogue pages. Page links are not an exact total.
- Each result has `provenance` with the source and fetched time of each request. Responses are cached 24 hours under `out/novelight/`.
- Anonymous reading uses the same public AJAX request as the site, with ordinary browser headers. It needs no login, tokens, challenge solving or decryption. A successful read shows only that the chapter is publicly retrievable, not that every chapter is free. Report unavailable chapters honestly, and never substitute another source.

## Output fields

Every result has `source` (`novelight`) and `provenance`: one entry per request, with `source` (`cache` or `network`), `url`, `params` and `fetched_at`.

**Search or browse** adds `query` (the resolved parameters), `novels` and `coverage`:

| Key | Meaning |
| --- | --- |
| `novels[]` | `slug`, `url`, `title` only; fetch detail for the rest |
| `coverage.current_page`, `next_page` | this page, and the next one the source links to (or `null`) |
| `coverage.pages` | page numbers the source linked |
| `coverage.returned`, `catalogue_exhaustive`, `scope` | items on this page (at most 30), always `false`, and a note. Page links are not a total count |

**Taxonomies** adds `genres` and `tags`, each a list of `{id, name}`.

**Detail** adds `slug`, `url` and:

| Key | Meaning |
| --- | --- |
| `title`, `description`, `description_scope` | the full synopsis (`full`) |
| `book_id` | the source's numeric book id |
| `metadata` | the info sidebar as `{label: value}` |
| `genres`, `tags` | lists of `{id, name}` |
| `translators` | list of `{name, url}` |
| `chapters` | one chapter-list page, cut to `chapter_limit`: each has `id`, `url`, `title`, `author`, `date` |
| `chapter_coverage` | `current_page`, `pages`, `next_page`, `on_page`, `returned`, `truncated`, `scope` |

**Chapter** adds `id`, `url`, `title`, `novel_url`, `novel_title`, `previous_url`, `next_url`, `navigation_urls`, and the reading: `text`, `text_available`, `access` (`public_anonymous`) and `scope`.

## From Python

```python
import sys
sys.path.insert(0, "lib/novelight")
import novelight_novels as novelight

novelight.search_novels("destiny", page=1)
novelight.get_novel("a-destiny-that-must-die", chapter_page=1)
novelight.get_chapter(264593)
```

## Over MCP

`novelight_novels`, selecting one of search or browse, `detail` (the only mode that accepts `chapter_page` and `chapter_limit`), `taxonomies: true`, or `chapter`. See [mcp](mcp.md).
