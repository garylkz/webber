# Getting started

How to install webber, run any tool, and read what it prints. Each tool has its own page, listed in the [docs index](README.md).

## Setup

```bash
python3 -m venv lib/.venv
lib/.venv/bin/pip install requests "mcp==2.3.0"
```

`requests` is the scrapers' only Python dependency. `mcp` is needed only by the [MCP server](mcp.md).

## Running a tool

Run from the repo root, with the venv's Python:

```bash
lib/.venv/bin/python lib/gsc/gsc_cinema.py --movie digger
lib/.venv/bin/python lib/youtube/youtube_rss.py "https://youtube.com/@handle"
```

Every tool is one file that is both a CLI and an importable module. `--help` lists a CLI's options.

To import a tool from Python, put its folder on the path first. The folders are not packages (no `__init__.py`):

```python
import sys
sys.path.insert(0, "lib/fourd")
import fourd_results as fourd

draws = fourd.latest()
```

## What every tool prints

- **One JSON value on stdout, nothing else.** There is no text mode.
- **Errors and progress go to stderr**, with a non-zero exit on failure. The two feed listers ([hacker-news](hacker-news.md) and [rps](rps.md)) are the exception: they print `{"error": "..."}` on stdout.
- **Bulk results are saved under `out/`** at the repo root, which is git-ignored. A run that writes a file prints a JSON summary such as `{"draws": N, "file": ...}` instead of the data.
- **Bad arguments fail before any request is made.** A source that cannot be reached is reported as an error, never shown as an empty result.
- **Tools that fan out throttle themselves** (cinema sweeps, 4D history, the Meetup country sweep), so parallel workers do not add up to a burst.

## Anonymous access only

A scraper calls what a logged-out browser can call. No accounts, no credentials, no user-provided keys. Nothing is read from behind a login, and nothing is written to a site. The one bounded exception is [Sakuraze](sakuraze.md), which uses the anonymous key its own website distributes.

## Sources can change

The sites webber reads publish no API for it, and can change without notice. When a tool breaks, run the live tests to see which one, then re-capture its fixtures and update its parser (see below).

## Tests

```bash
cd lib
.venv/bin/python -m pytest          # offline, against saved responses
.venv/bin/python -m pytest -m live  # also hits the real sites
```

Offline tests run each tool's parsers over saved real responses in its `fixtures/` folder and never touch the network. `goodreads`, `meetup` and `rps` have no offline tests, and in `hacker-news` only `hacker_news_comments.py` has them.

## How the pieces fit

- [Goal and requirements](../lib/goal-and-requirements.md): what webber is for.
- [Architecture](../lib/architecture.md): the folder layout, naming, shared rules, and the contract that makes `gsc` and `tgv` interchangeable.
- Output fields are documented on each tool's page, under "Output" or "Output fields". The cinema records shared by `gsc` and `tgv` are in [cinema output fields](cinema-records.md).
- Each tool's design lives in `lib/<tool>/SPEC.md`, linked from its page here. The pages in `docs/` are about using a tool; the specs are about how it is built.
