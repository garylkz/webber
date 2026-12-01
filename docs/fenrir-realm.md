# Fenrir Realm

Public Fenrir Realm (`https://fenrirealm.com`) novel search, full summaries, tags and chapter lists, cached locally. Script: `lib/fenrir-realm/fenrir_realm_novels.py`. Design: [`lib/fenrir-realm/SPEC.md`](../lib/fenrir-realm/SPEC.md). Agent workflow: [`lib/fenrir-realm/SKILL.md`](../lib/fenrir-realm/SKILL.md). Shared behaviour for all three novel tools: [novels](novels.md).

## CLI

```bash
lib/.venv/bin/python lib/fenrir-realm/fenrir_realm_novels.py --search 'demon hunter' --per-page 10
lib/.venv/bin/python lib/fenrir-realm/fenrir_realm_novels.py --genre Fantasy --tag Demons --page 1
lib/.venv/bin/python lib/fenrir-realm/fenrir_realm_novels.py --taxonomies
lib/.venv/bin/python lib/fenrir-realm/fenrir_realm_novels.py --detail american-demon-hunting-idol
```

| Option | Meaning |
| --- | --- |
| `--search` | source keyword search |
| `--genre`, `--tag` | exact names, slugs or UUIDs; use `--taxonomies` to find valid ones |
| `--page`, `--per-page` | pagination |
| `--detail SLUG` | one novel: full summary, tags, the first 20 chapters, the latest chapter and the total count |
| `--chapter-limit N` | with `--detail`, how many chapters to list |
| `--taxonomies` | every genre and tag (very large output; save it to a file and search that) |
| `--refresh` | fetch live and update the saved responses |

## Finding a novel from a description

1. Pull distinctive clues from the description: setting, roles, events, tropes. Separate must-haves from vague memories.
2. Search short keywords and alternative phrasings. Do not paste the whole description.
3. Check `coverage` and request more pages when useful. Broaden a failed query before concluding the novel is absent. Several source filters do not guarantee every trait, so verify candidates' metadata.
4. Fetch `--detail` for promising slugs. Catalogue summaries are truncated and omit tags.
5. Compare the evidence with the clues. If nothing fits, say what is missing and ask for a discriminating detail. Do not invent a match.

Report each candidate's title and exact `url`, which clues the summary or tags support, and what is unverified. Never claim to have read chapters.

## Limits

- Responses are cached 24 hours under `out/fenrir-realm/`. This is a response cache, not an exhaustive local index.
- Chapter lists and prices are metadata only. **Protected chapter text is unsupported**, even if a chapter costs zero. The tool does not solve challenges, negotiate read authorization, decrypt content or bypass login or payment.

## Output fields

Every result has these keys: `operation` (`search`, `browse`, `detail` or `taxonomies`), `requests`, `chapter_text_available` (always `false`) and `chapter_text_unavailable_reason`.

`requests` has one entry per source request: `url`, `params`, `source` (`cache` or `live`) and `fetched_at` (UTC ISO time). Filter lookups add their own entries.

**Search or browse** adds `novels` and `coverage`, sorted by title:

| `novels[]` key | Meaning |
| --- | --- |
| `uuid`, `title`, `slug`, `url` | identity and the novel's page |
| `description` | the catalogue summary, **truncated** |
| `description_scope` | `catalogue_truncated` here, `full` in detail |
| `genres` | list of `{uuid, name, slug, description}` |
| `status`, `type` | strings or `null` |

`coverage` has `current_page`, `per_page`, `last_page`, `total`, `returned`, `catalogue_exhaustive` (always `false`) and `scope`.

**Detail** adds:

| Key | Meaning |
| --- | --- |
| `novel` | the same fields as above with the **full** description, plus `alt_title`, `tags` and `sub_tags` (each a list of `{uuid, name, slug, description}`) |
| `chapters` | the first `chapter_limit` chapters: `number`, `part`, `title`, `url`, `price`, `is_read_only` |
| `latest_chapter` | the last chapter in the same shape, or `null` |
| `coverage` | `chapters_total`, `chapters_returned`, `chapters_truncated`, `catalogue_exhaustive`, `scope` |

`price` is `null` when the chapter has no lock information. A price or `is_read_only` is metadata, not proof the chapter is readable.

**Taxonomies** adds `genres` and `tags` (lists of `{uuid, name, slug, description}`) and `coverage`.

## From Python

```python
import sys
sys.path.insert(0, "lib/fenrir-realm")
import fenrir_realm_novels as fenrir

fenrir.search_novels("demon hunter", genres=("Fantasy",), per_page=10)
fenrir.get_novel("american-demon-hunting-idol", chapter_limit=20)
fenrir.get_taxonomies()
```

## Over MCP

`fenrir_realm_novels`, with `search`, `genres` and `tags` arrays, `page` and `per_page`; or `detail`, or `taxonomies: true` (these cannot be combined with search parameters). Add `refresh: true` to bypass the cache. See [mcp](mcp.md).
