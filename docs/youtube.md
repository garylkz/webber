# YouTube

Two small tools: turn a channel URL into its RSS feed URL, and find a channel by a creator's name. Scripts: `lib/youtube/youtube_rss.py` and `lib/youtube/youtube_channel.py`. Design: [`lib/youtube/SPEC.md`](../lib/youtube/SPEC.md). Agent guide: [`lib/youtube/SKILL.md`](../lib/youtube/SKILL.md).

## Channel URL to RSS feed

```bash
lib/.venv/bin/python lib/youtube/youtube_rss.py "https://youtube.com/@handle"
lib/.venv/bin/python lib/youtube/youtube_rss.py "https://youtube.com/@handle" --fetch
```

Accepts `youtube.com/@handle`, `/channel/UC...` and `/user/...` URLs. It prints:

```json
{"channel_url": "...", "channel_id": "UC...",
 "feed_url": "https://www.youtube.com/feeds/videos.xml?channel_id=UC..."}
```

Reply with the `feed_url`. Add `--fetch` only when you also want the recent videos: the result then gains `videos`, each with `title`, `url` and `published`.

A URL that is not a YouTube channel, a page that cannot be fetched, or a page with no channel id is reported on stderr with a non-zero exit.

## Find a channel by name

```bash
lib/.venv/bin/python lib/youtube/youtube_channel.py "alex meyers"
```

The name is searched on YouTube, channels only, in any language. It prints one of:

```json
{"status": "found", "name": "...", "channel": "@handle", "subscribers": 123000, "url": "..."}
{"status": "ambiguous", "query": "...", "candidates": [{"name": "...", "channel": "...", "subscribers": 0, "url": "..."}]}
```

A channel is picked as `found` only when the match is clear: its name or handle equals the query (ignoring case, spaces and punctuation), and it has at least 5 times the subscribers of every other close result. Otherwise the close results come back as `ambiguous` for you to choose from. Traditional and Simplified Chinese count as the same, using macOS's own converter. When nothing comes close, it exits 1 with the reason on stderr.

## From Python

```python
import sys
sys.path.insert(0, "lib/youtube")
import youtube_rss, youtube_channel

youtube_rss.channel_id_from_url("https://youtube.com/@handle")
youtube_rss.rss_for_channel("UC...")
youtube_channel.find_channel("alex meyers")
```

## Over MCP

`youtube_rss` (with optional `fetch`) and `youtube_channel`. See [mcp](mcp.md).
