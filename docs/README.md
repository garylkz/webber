# webber docs

How to use and interact with each tool. Start with [getting started](getting-started.md) for setup and the rules every tool follows.

| Tool | Page | What it reads |
| --- | --- | --- |
| `gsc` | [gsc](gsc.md) | GSC Cinemas: films, showtimes, seats, prices |
| `tgv` | [tgv](tgv.md) | TGV Cinemas: the same, through the same interface |
| `gsc`, `tgv` fields | [cinema-records](cinema-records.md) | Every output field of the shared cinema records |
| `fourd` | [fourd](fourd.md) | Magnum 4D and Da Ma Cai results |
| `northport` | [northport](northport.md) | Northport container, B/L, vessel and booking enquiries |
| `meetup` | [meetup](meetup.md) | Meetup events near a city or across a country |
| `goodreads` | [goodreads](goodreads.md) | A Goodreads user's shelf |
| `fenrir-realm` | [fenrir-realm](fenrir-realm.md) | Novel search, summaries, tags and chapter lists, cached locally |
| `sakuraze` | [sakuraze](sakuraze.md) | Cached public catalogue search, metadata, free chapters and labelled previews |
| `novelight` | [novelight](novelight.md) | Whole-catalogue search, metadata, chapter-list pages and public chapters |
| `recommend` | [recommend](recommend.md) | A workflow for recommending novels from tastes; adds no tool |
| `youtube` | [youtube](youtube.md) | A channel's RSS feed URL, and a channel found by name |
| `hacker-news` | [hacker-news](hacker-news.md) | Front page and comment threads |
| `rps` | [rps](rps.md) | Rock Paper Shotgun feed and articles |
| `air-quality` | [air-quality](air-quality.md) | Air quality of a place, with the official Malaysian reading |
| `google-maps` | [google-maps](google-maps.md) | A short Google Maps link expanded to a full place link |
| `rapidbus` | [rapidbus](rapidbus.md) | Live Rapid Bus positions, stops and maps |
| `mcp` | [mcp](mcp.md) | Not a scraper: serves all of the above as MCP tools |

The three novel tools share behaviour (caching, coverage, reading limits), described once in [novels](novels.md).

## Where else to look

- [`lib/goal-and-requirements.md`](../lib/goal-and-requirements.md): what webber is for.
- [`lib/architecture.md`](../lib/architecture.md): the folder layout, naming, shared rules and the cinema contract.
- `lib/<tool>/SPEC.md`: each tool's design, for when you are changing it rather than using it.
- `lib/<tool>/SKILL.md` (gsc, tgv, youtube, fenrir-realm, sakuraze, novelight, recommend): the instructions an agent follows to run the tool.
