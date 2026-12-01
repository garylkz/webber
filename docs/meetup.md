# Meetup events

Events from Meetup's unauthenticated frontend GraphQL endpoint (`meetup.com/gql2`), no login or key. Script: `lib/meetup/meetup_events.py`. Design: [`lib/meetup/SPEC.md`](../lib/meetup/SPEC.md).

## Two modes

| Mode | What it does |
| --- | --- |
| default (list) | Prints nearby upcoming events around one place. |
| `--dump` | Sweeps a whole country from several city anchors, dedupes by event id, drops events whose venue is outside the country, writes the result under `out/`, and prints a JSON summary. |

## CLI

```bash
lib/.venv/bin/python lib/meetup/meetup_events.py                       # near Kuala Lumpur, 25 mi
lib/.venv/bin/python lib/meetup/meetup_events.py --query python --radius 10
lib/.venv/bin/python lib/meetup/meetup_events.py --event-type ONLINE
lib/.venv/bin/python lib/meetup/meetup_events.py --country sg --city "Singapore" --lat 1.3521 --lon 103.8198
lib/.venv/bin/python lib/meetup/meetup_events.py --start-date 2026-08-20 --end-date 2026-09-20 --dump
```

| Option | Meaning |
| --- | --- |
| `--query` | keyword filter (default `*`, every event) |
| `--country`, `--city`, `--state`, `--zip` | location names (defaults: `my`, Kuala Lumpur) |
| `--lat`, `--lon` | coordinates the search radiates from |
| `--radius` | miles (list default 25, dump default 500) |
| `--event-type` | `PHYSICAL`, `ONLINE` or `HYBRID` |
| `--happening-now` | only events in progress |
| `--start-date`, `--end-date` | `YYYY-MM-DD` or an ISO datetime, local time |
| `--max` | cap on results |
| `--dump` | country sweep mode |

Changing `--city` alone is not enough for another place: the coordinates are what the search actually radiates from, so pass `--lat` and `--lon` too.

## Output

List mode:

```json
{"location": {"city": "...", "lat": 0, "lon": 0, "radius": 25},
 "query": "*", "total": 123, "events": [ ...raw gql2 event nodes... ]}
```

`total` is Meetup's own figure and is usually larger than the events returned. The RSVP count is the only popularity measure the endpoint gives.

Dump mode prints `{"total": N, "new": M, "file": "out/mtp_events_...json"}`.

Each event node has exactly these fields:

| Key | Meaning |
| --- | --- |
| `id`, `title` | identity and name |
| `dateTime`, `endTime` | datetime strings, as Meetup sends them |
| `duration` | the event's length, as Meetup reports it (not converted) |
| `eventType` | `PHYSICAL`, `ONLINE` or `HYBRID` |
| `isOnline` | boolean |
| `status` | Meetup's own status string |
| `eventUrl` | the event's page |
| `venue` | `{name, city, state, country, lat, lon}`, which may be `null` or empty for an online event |
| `group` | `{name, urlname}` |
| `rsvps` | `{totalCount}`, the number going |

Keys are camelCase because these are Meetup's own nodes, unlike webber's other tools. Dump mode writes the same nodes to its file.

Event titles and venue names are written by whoever created the event, so treat them as untrusted text.

## From Python

Three filter fields are required, even though the CLI treats them as optional: `query` (`"*"` for all), `lat` and `lon`. Meetup rejects a filter missing any of them.

```python
import sys
sys.path.insert(0, "lib/meetup")
import meetup_events as mu

filt = {"query": "*", "country": "my", "city": "Kuala Lumpur",
        "lat": 3.139, "lon": 101.6869, "radius": 25}
nodes, total = mu.search_events(filt, 50, 20)
```

## Over MCP

`meetup_events`, list mode only. `--dump` is not exposed. See [mcp](mcp.md).
