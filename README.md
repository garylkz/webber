# webber

A personal toolkit of small scrapers. Each one reads a public site the way an
anonymous browser would and prints JSON, for the command line, for other code,
and for AI agents.

| Folder | Tool | What it reads | Docs |
| --- | --- | --- | --- |
| `lib/gsc/` | `gsc_cinema.py` | GSC Cinemas: films, showtimes, seats, prices | [gsc](docs/gsc.md) |
| `lib/tgv/` | `tgv_cinema.py` | TGV Cinemas: the same, through the same interface | [tgv](docs/tgv.md) |
| `lib/fourd/` | `fourd_results.py` | Magnum 4D and Da Ma Cai results | [fourd](docs/fourd.md) |
| `lib/northport/` | `northport_enquiry.py` | Northport container, B/L, vessel and booking enquiries | [northport](docs/northport.md) |
| `lib/meetup/` | `meetup_events.py` | Meetup events near a city or across a country | [meetup](docs/meetup.md) |
| `lib/goodreads/` | `goodreads_shelf.py` | A Goodreads user's shelf | [goodreads](docs/goodreads.md) |
| `lib/fenrir-realm/` | `fenrir_realm_novels.py` | Novel search, summaries, tags and chapter lists, cached locally | [fenrir-realm](docs/fenrir-realm.md) |
| `lib/sakuraze/` | `sakuraze_novels.py` | Cached public catalogue search, metadata, free chapters and labelled previews | [sakuraze](docs/sakuraze.md) |
| `lib/novelight/` | `novelight_novels.py` | Whole-catalogue search, metadata, chapter-list pages and public chapters | [novelight](docs/novelight.md) |
| `lib/youtube/` | `youtube_rss.py`, `youtube_channel.py` | A YouTube channel's RSS feed URL, and a channel found by name | [youtube](docs/youtube.md) |
| `lib/hacker-news/` | `hacker_news_feed.py`, `hacker_news_comments.py` | Hacker News front page and comment threads | [hacker-news](docs/hacker-news.md) |
| `lib/rps/` | `rps_feed.py`, `rps_article.py` | Rock Paper Shotgun feed and articles | [rps](docs/rps.md) |
| `lib/reuters/` | `reuters_feed.py` | Reuters articles, all sections | [reuters](docs/reuters.md) |
| `lib/air-quality/` | `air_quality_report.py` | Air quality of a place, with the official Malaysian reading | [air-quality](docs/air-quality.md) |
| `lib/google-maps/` | `google_maps_link.py` | A short Google Maps link expanded to a full place link | [google-maps](docs/google-maps.md) |
| `lib/rapidbus/` | `rapidbus_buses.py` | Live Rapid Bus positions on a route, with an estimated next stop, its stops, and a map | [rapidbus](docs/rapidbus.md) |
| `lib/mcp/` | `mcp_server.py` | Not a scraper: serves all of the above as MCP tools | [mcp](docs/mcp.md) |

## Quick start

```bash
python3 -m venv lib/.venv
lib/.venv/bin/pip install requests "mcp==2.3.0"
lib/.venv/bin/python lib/gsc/gsc_cinema.py --movie digger
```

`requests` is the scrapers' only Python dependency; `mcp` is for the [MCP server](docs/mcp.md) alone. Every tool prints JSON on stdout, and `--help` lists its options. Setup, the rules every tool follows, and the tests are in [getting started](docs/getting-started.md).

To serve the tools to an MCP client, see [MCP](docs/mcp.md). For finding novels, see [novels](docs/novels.md) and [recommend](docs/recommend.md).

## Docs

How to use each tool is in [`docs/`](docs/README.md), one page per tool.

- [`docs/getting-started.md`](docs/getting-started.md): setup, running tools, output conventions, tests.
- [`docs/mcp.md`](docs/mcp.md): the MCP server.
- [`lib/goal-and-requirements.md`](lib/goal-and-requirements.md): what webber is for.
- [`lib/architecture.md`](lib/architecture.md): how the tools are built and the rules they share.
- `lib/<tool>/SPEC.md`: each tool's design.
- `lib/<tool>/SKILL.md` (gsc, tgv, youtube, fenrir-realm, sakuraze, novelight, recommend): how an agent runs the tool.

