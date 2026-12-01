# Google Maps links

Expands a short Google Maps link (`maps.app.goo.gl/...`) into a full `google.com/maps/place` link. Script: `lib/google-maps/google_maps_link.py`. Design: [`lib/google-maps/SPEC.md`](../lib/google-maps/SPEC.md).

## CLI

```bash
lib/.venv/bin/python lib/google-maps/google_maps_link.py "https://maps.app.goo.gl/XXXX"
```

```json
{"short_url": "https://maps.app.goo.gl/XXXX", "url": "https://www.google.com/maps/place/...", "kind": "place"}
```

`kind` says what the redirect was:

| kind | The redirect | `url` |
| --- | --- | --- |
| `place` | a `/maps/place/` link | the redirect as it is |
| `place_id` | a search for `place_id:...` | `https://www.google.com/maps/place/?q=place_id:...` |
| `coordinates` | a search for `lat, lon` | `.../maps/place/@lat,lon` (the pin resolves to the nearest address, not the exact place) |
| `query` | a search for text | `.../maps/place/<text>` |
| `redirect` | anything else | the redirect as it is |

## Behaviour

- It reads only the redirect's `Location` header (a HEAD request, or GET if HEAD is refused). It never loads the map page.
- Only `maps.app.goo.gl` and `goo.gl/maps` links are accepted. Any other host is refused before a request is made.
- A link that does not redirect is an error: `No redirect found (not a short link?)` on stderr, exit 1.

## From Python

```python
import sys
sys.path.insert(0, "lib/google-maps")
import google_maps_link as gm

result = gm.expand("https://maps.app.goo.gl/XXXX")
```

## Over MCP

`google_maps_link`. See [mcp](mcp.md).
