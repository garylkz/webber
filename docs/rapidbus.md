# Rapid Bus

Live positions of Rapid Bus buses on one route, with an estimated next stop, the route's stops, and street maps. Script: `lib/rapidbus/rapidbus_buses.py`. Design: [`lib/rapidbus/SPEC.md`](../lib/rapidbus/SPEC.md).

## CLI

```bash
lib/.venv/bin/python lib/rapidbus/rapidbus_buses.py 200              # live buses on route 200
lib/.venv/bin/python lib/rapidbus/rapidbus_buses.py U2000            # the same, by the kiosk's route code
lib/.venv/bin/python lib/rapidbus/rapidbus_buses.py --routes         # every route in the saved table
lib/.venv/bin/python lib/rapidbus/rapidbus_buses.py --routes --search kjl
lib/.venv/bin/python lib/rapidbus/rapidbus_buses.py --stops T789     # stops, no request
lib/.venv/bin/python lib/rapidbus/rapidbus_buses.py T852 --map       # live JSON, plus a map saved under out/
lib/.venv/bin/python lib/rapidbus/rapidbus_buses.py T852 --format svg > t852.svg
lib/.venv/bin/python lib/rapidbus/rapidbus_buses.py --routes --format svg --save
```

A route is a label (`200`, `T789`, `KJL6`) or a kiosk code (`U2000`). A label that names several routes is an error that lists their codes, so one call never fans out to several requests.

| Option | Meaning |
| --- | --- |
| `--routes`, `--search` | list routes from the saved table, optionally filtered by label or code |
| `--stops` | the route's stops instead of live buses |
| `--map` | also draw the live buses on a street map saved under `out/` (JSON output only) |
| `--format json\|svg` | answer as JSON (default) or as an SVG: a live map, a stops map, or a table of routes |
| `--save` | with `--format svg`, save the SVG under `out/` and print `{"format": "svg", "file": ..., "bytes": ...}` |
| `--source auto\|kiosk\|feed` | the kiosk with the open data feed as fallback (default), the kiosk only, or the feed only |

## Output

Live mode:

```json
{"route": "200", "code": "U2000", "region": "RKL", "source": "kiosk", "fetched_at": "2026-11-23T20:12:00+08:00",
 "count": 4, "dropped_stale": 1,
 "buses": [{"bus_no": "WVB4105", "lat": 3.1696, "lon": 101.6985, "speed_kmh": 20.0, "heading": 187.0,
            "direction": "2", "gps_time": "...", "age_seconds": 7,
            "at_stop": {"stop_id": "...", "name": "..."}, "at_terminus": null, "on_route": true,
            "accessible": true, "next_stop": {"stop_id": "...", "name": "...", "distance_m": 524}}]}
```

- `source` is `kiosk` or `open data feed`. A feed answer carries a `note` saying what is missing, so an empty list is not read as "no buses".
- `direction` is `1` or `2`, the same numbers `--stops` uses. `at_terminus` is `start`, `end` or `null`.
- `next_stop` is an **estimate** from straight lines between stops, and `distance_m` is as the crow flies. It is `null` when the bus is over 500 m from every line between stops, or the route lists no stops.
- The kiosk drops a bus whose last fix is over 5 minutes old (`dropped_stale` counts them).

`--stops` and `--routes` output:

| Mode | Keys |
| --- | --- |
| `--routes` | `captured` (when the table was exported), `count`, and `routes`: each has `label`, `code`, `region`, `kiosk_ids` and `stops` (the stop count) |
| `--stops` | the same route summary and `captured`, plus `directions`: an object keyed by direction (`"1"`, `"2"`), each a list of stops `{stop_id, name, street, lat, lon}` in order |

A live answer also carries `next_stop_method`, a note on how the estimate is made. `--stops` gives the route summary and `directions`, each with its stops in order (`stop_id`, `name`, `street`, `lat`, `lon`). `--routes` gives each route's `label`, `code`, `region`, `kiosk_ids` and stop count.

## Things to know

- **The route table is saved, not fetched.** The kiosk's route pages sit behind a bot check, so labels, codes and stops ship in `lib/rapidbus/rapidbus_routes.json`, exported once from a browser. `--routes` and `--stops` read only that file and make no request. A code missing from the table is still tried as given.
- **Live mode is one request.** If the kiosk answers with its bot check, `auto` falls back to Malaysia's open data feed of Rapid Bus positions (`api.data.gov.my`, GTFS Realtime), which has fewer buses and older fixes. With `--source kiosk` that case is an error, never shown as a route with no buses.
- **Maps** use street tiles fetched at draw time. A map is about 1 MB, which is why the MCP tool always saves it and returns the path.
- The driver's id in the kiosk data is never passed on.

## From Python

```python
import sys
sys.path.insert(0, "lib/rapidbus")
import rapidbus_buses as rb

table = rb.load_table()
result = rb.live(table, "200")
stops = rb.route_stops(table, rb.resolve_route(table, "200"))
```

## Over MCP

`rapidbus_buses`, with a route (optional `map`, `source`, `format: "svg"` with save), `stops`, or `routes` with an optional `search`. See [mcp](mcp.md).
