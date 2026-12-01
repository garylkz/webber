# Sakuraze

Cached public-catalogue search, metadata, free chapters and labelled previews from Sakuraze. Script: `lib/sakuraze/sakuraze_novels.py`. Design: [`lib/sakuraze/SPEC.md`](../lib/sakuraze/SPEC.md). Agent workflow: [`lib/sakuraze/SKILL.md`](../lib/sakuraze/SKILL.md). Shared behaviour for all three novel tools: [novels](novels.md).

The site is `https://sakuraze.vercel.app`, not the parked sakuraze.com domain. Use this tool only when Sakuraze is the chosen source; never substitute Novelight silently.

## CLI

```bash
lib/.venv/bin/python lib/sakuraze/sakuraze_novels.py --search father
lib/.venv/bin/python lib/sakuraze/sakuraze_novels.py --genre 'Sci-fi' --page 1 --per-page 20
lib/.venv/bin/python lib/sakuraze/sakuraze_novels.py --taxonomies
lib/.venv/bin/python lib/sakuraze/sakuraze_novels.py --detail the-demonic-cult-knows-how-to-communicate
lib/.venv/bin/python lib/sakuraze/sakuraze_novels.py --novel the-demonic-cult-knows-how-to-communicate --chapter 1
```

| Option | Meaning |
| --- | --- |
| `--search` | case-insensitive substring across titles, full descriptions, authors and taxonomy names |
| `--genre` | matches **any** selected exact name or known UUID |
| `--tag` | matches **all** selected exact names (tag IDs are not available) |
| `--page`, `--per-page` | pagination over the local matches |
| `--detail SLUG` | full novel details and the chapter list |
| `--taxonomies` | valid genre and tag names |
| `--novel SLUG --chapter N` | one chapter by ordinal number |
| `--refresh` | fetch live and update the saved responses |

## How coverage works

Sakuraze filters a **cached snapshot** of up to 500 public, approved, non-NSFW novels, including summaries and tags. Different keyword searches reuse that one snapshot rather than making separate live title searches, and pagination is over local matches. A zero result does not prove the whole site lacks a match: check `coverage` (the source count and `partial`) first. Responses are cached 24 hours under `out/sakuraze/`.

## Reading chapters

Keep two fields in your interpretation:

- `chapter.access_status` and `chapter.is_full_content`.
- `free` with full content is a retrieved full chapter. `preview` with `is_full_content` false is only a public excerpt: say "the preview shows" and never imply the rest was read.

Locked novels and unsupported access states are unavailable. Select individual chapters for specific plot claims, and do not bulk-download books.

## Anonymous key

The script uses only the anonymous API key and configuration that Sakuraze's own website distributes publicly to every visitor. No personal credentials and no user configuration are needed. It never uses account tokens, raises preview limits, unlocks chapters, purchases, increments views or writes reading history.

## Output fields

Every result has `source` (`sakuraze`), `source_url`, `operation` (`search`, `browse`, `detail`, `taxonomies` or `chapter`) and `requests`. Each `requests` entry has `url`, `method`, `params`, `body`, `source` (`cache` or `live`), `fetched_at` and `cache_ttl_seconds`. The anonymous key is never included.

**Novel record** (in `novels` for search, and `novel` for detail):

| Key | Meaning |
| --- | --- |
| `id`, `slug`, `title`, `url` | identity and the novel's page |
| `description` | the full summary, with HTML cleaned |
| `genres`, `tags` | lists of names (strings) |
| `is_locked` | whether the novel is locked; locked novels give no chapter text |
| `alternative_title`, `original_author`, `novel_type`, `type`, `country_of_origin`, `status`, `translation_status`, `updated_at` | strings or `null` |
| `year_of_release` | integer, string or `null` |
| `authors` | de-duplicated list of the original author and the uploader's names |

**Search or browse** adds `novels` (the requested page), `coverage` and `filter_semantics`. `coverage` has `snapshot_count`, `source_count`, `snapshot_cap` (500), `partial`, `scope`, `matched_count`, `page`, `per_page` and `returned`.

**Detail** adds `novel`, `chapters` and `coverage`. Each chapter is `id`, `title`, `chapter_number`, `is_premium`, `coin_cost`, `url`, `scheduled_free_at`, `created_at`, sorted by number.

**Taxonomies** adds `genres`, `tags` (distinct names from the snapshot only), `tags_scope` and `coverage`.

**Chapter** adds `novel` (`id`, `slug`, `title`, `url`) and `chapter`: the chapter fields above plus `access_status`, `is_full_content`, `content_html` and `text`.

## From Python

```python
import sys
sys.path.insert(0, "lib/sakuraze")
import sakuraze_novels as sakuraze

sakuraze.search_novels("father", genres=("Sci-fi",), per_page=20)
sakuraze.get_novel("the-demonic-cult-knows-how-to-communicate")
sakuraze.get_chapter("the-demonic-cult-knows-how-to-communicate", 1)
```

## Over MCP

`sakuraze_novels`, with `search`, `genres`, `tags`, `page`, `per_page`; or one of `detail`, `taxonomies: true`, or `chapter` with `novel`. Search parameters cannot accompany those modes. See [mcp](mcp.md).
