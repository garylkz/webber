# MCP server

`lib/mcp/mcp_server.py` serves webber's tools to MCP clients (Claude Desktop, Claude Code, pi, OpenCode, Unsloth Studio) that have no shell, or that prefer tools to scripts. It is built on the official `mcp` SDK. Design: [`lib/mcp/SPEC.md`](../lib/mcp/SPEC.md).

The server is not a scraper. Each MCP tool builds a command line for one script and runs it in a subprocess from the repo root, so the scripts stay the only interface and the server imports none of them.

## Start it

```bash
lib/.venv/bin/python lib/mcp/mcp_server.py                       # every tool, over stdio
lib/.venv/bin/python lib/mcp/mcp_server.py --tools cinema,fourd  # some groups only
lib/.venv/bin/python lib/mcp/mcp_server.py --http                # http://127.0.0.1:8766/mcp
```

Use the venv's Python: the server needs `mcp`, and the scripts it runs need `requests`.

## Connect a client

**stdio**, for a client that starts the server itself. Use absolute paths:

```json
{"mcpServers": {"webber": {"command": "/path/to/webber/lib/.venv/bin/python",
                           "args": ["/path/to/webber/lib/mcp/mcp_server.py"]}}}
```

Add `"--tools", "cinema,fourd"` to `args` to serve only some groups.

**HTTP**, for a client that connects to a running server (such as Unsloth Studio's chat, which blocks local commands while its remote access is on). Run with `--http` and point the client at `http://127.0.0.1:8766/mcp`. There is no auth, so it binds to 127.0.0.1 and refuses a request whose `Origin` names another host. `--host` and `--port` change the address.

## Tool groups

`--tools` takes a comma-separated list of: `air-quality`, `cinema`, `fenrir-realm`, `fourd`, `goodreads`, `google-maps`, `hacker-news`, `meetup`, `northport`, `novelight`, `rapidbus`, `rps`, `sakuraze`, `youtube`. The default is all.

## Tools

| Tool | Group | Runs | Page |
| --- | --- | --- | --- |
| `cinema_list` | cinema | `gsc`/`tgv` cinemas, regions, dates, or (gsc) movies | [gsc](gsc.md), [tgv](tgv.md) |
| `cinema_showtimes` | cinema | a cinema and date, or one film, plus filters, seats and prices | [gsc](gsc.md), [tgv](tgv.md) |
| `cinema_seat_map` | cinema | the seat map of one session | [gsc](gsc.md), [tgv](tgv.md) |
| `gsc_films` | cinema | GSC listings and film detail | [gsc](gsc.md) |
| `fourd_results` | fourd | a date, `recent`, or a range | [fourd](fourd.md) |
| `northport_enquiry` | northport | container, bl, vessel or booking | [northport](northport.md) |
| `meetup_events` | meetup | list mode | [meetup](meetup.md) |
| `goodreads_shelf` | goodreads | a user id and shelf | [goodreads](goodreads.md) |
| `youtube_rss` | youtube | channel URL to feed URL, optionally the videos | [youtube](youtube.md) |
| `youtube_channel` | youtube | a creator's name to a channel | [youtube](youtube.md) |
| `hacker_news_feed` | hacker-news | one front page | [hacker-news](hacker-news.md) |
| `hacker_news_comments` | hacker-news | one comment thread | [hacker-news](hacker-news.md) |
| `rps_feed` | rps | the article feed | [rps](rps.md) |
| `rps_article` | rps | one article | [rps](rps.md) |
| `air_quality_report` | air-quality | a place, address or point | [air-quality](air-quality.md) |
| `google_maps_link` | google-maps | a short link | [google-maps](google-maps.md) |
| `rapidbus_buses` | rapidbus | live buses, stops or routes | [rapidbus](rapidbus.md) |
| `fenrir_realm_novels` | fenrir-realm | search, detail or taxonomies | [fenrir-realm](fenrir-realm.md) |
| `sakuraze_novels` | sakuraze | search, detail, taxonomies or a chapter | [sakuraze](sakuraze.md) |
| `novelight_novels` | novelight | search, detail, taxonomies or a chapter | [novelight](novelight.md) |

`cinema_*` tools take a `chain` argument (`gsc` or `tgv`). Options only one chain has are rejected for the other.

Left out on purpose: the bulk modes that write files and run for a long time (`fourd --all` and `--out`, `meetup --dump`), and the tuning flags (`--workers`, `--no-delay`). The tools keep the scripts' polite defaults.

## Arguments and errors

- Types, enums, patterns and minimums are checked before a tool runs. The strictness is real: `"3"` and `true` are not taken as integers.
- A bad argument or a failed run comes back as a tool result with `isError: true`, not a protocol error. The result carries the script's own error JSON when it printed one, otherwise `{"error": ...}` with the reason or the end of its stderr.
- A positional value may not start with `-`, so no argument can turn into another option.
- Each run times out after 300 seconds. Calls run on worker threads, so a slow price sweep does not hold up another call.

## Feeds return ready-made text

`hacker_news_feed`, `rps_feed` and `youtube_channel` return their items as text a small model can repeat as is (each title, then its links on their own lines), with the script's JSON as structured content. This was added because a small model dropped or shortened links when composing a list from JSON itself.

## Tests

`lib/mcp/test_mcp.py` is offline. It talks to the server through the SDK's in-memory client with the script runner replaced, so it pins tool names, schemas, argument rules and the command line each tool builds. Two tests start the real server over stdio and HTTP and list its tools.
