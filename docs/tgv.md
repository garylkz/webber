# TGV Cinemas

Films, showtimes, seat availability, seat maps and ticket prices for TGV Cinemas Malaysia. Script: `lib/tgv/tgv_cinema.py`. Design: [`lib/tgv/SPEC.md`](../lib/tgv/SPEC.md), which also owns the shared cinema contract. Agent guide: [`lib/tgv/SKILL.md`](../lib/tgv/SKILL.md). For GSC, which has the same interface, see [gsc](gsc.md).

```bash
lib/.venv/bin/python lib/tgv/tgv_cinema.py <args>
```

## Pick the command

| You want | Args |
| --- | --- |
| One cinema's sessions | `<cinema> [YYYY-MM-DD]` |
| Where and when one film plays | `--movie <slug-or-title> [<cinema>] [YYYY-MM-DD]`, optionally `--region <region>` |
| Find a cinema or its id | `--cinemas`, optionally `--region <region>` |
| The regions | `--regions` |
| Which dates have sessions | `--dates` |
| One session's seat map | `<cinema> <date> --seat-map --time HH:MM` |
| Every cinema in the country | (no cinema) |

```bash
lib/.venv/bin/python lib/tgv/tgv_cinema.py BU0
lib/.venv/bin/python lib/tgv/tgv_cinema.py --movie other-mommy --region "Klang Valley"
```

- `<cinema>` is the id (`BU0`), a name (`"1 Utama"`) or its keyword. An ambiguous name fails and lists the candidates.
- The date defaults to today, Malaysia time. Use `YYYY-MM-DD`.
- With no cinema, the tool makes one request per outlet. Prefer a cinema, a film or a `--region` when you know the place.

## Narrow first, then add seats or prices

`--from HH:MM`, `--until HH:MM` and `--format <codes>` (for example `deluxe`, `imaxlaser`, `indulge`) filter before seats and prices are fetched. `--seats` costs one request per cinema. `--prices` costs one request per session per hall area, so an unfiltered day with `--prices` is slow. `--per-person` (with `--prices`) quotes per person, for comparing cinemas.

`--raw-columns` (with `--seat-map`) keeps TGV's per-row columns instead of aligning seats by number. `--workers N` and `--no-delay` tune the sweep.

## Reading the output

Every field of every record (Movie, Showtime, TicketType, Cinema, SeatPlan and the seat records) is listed in [cinema output fields](cinema-records.md). The highlights:

- A film is one record with `showtimes`. Each showtime has `time` (24-hour), `hall`, `experience_name` and, when asked for, `seats_left` and `price`.
- `price` is the cheapest ordinary single seat in ringgit. `price_bundle` is a multi-seat bundle such as `TWIN`. Concessions and bank promos are in `ticket_types`. Promos that have run out for the day are in `sold_out_promos` and are never quoted.
- `seats_left` is remaining seats, not the hall size.
- A show after midnight is listed under the previous evening.
- `--dates` includes advance dates with nothing on yet; an empty day there is normal.
- `null` means TGV has not published the value (for example an unreleased film's rating).

## Errors

A bad date, time or cinema exits with a one-line message on stderr. A network or API error is reported as such. A film with no sessions is an error, not an empty list: try another date or region.

## From Python

```python
import sys
sys.path.insert(0, "lib/tgv")
import tgv_cinema as tgv

outlets = tgv.cinemas()
films = tgv.day("BU0", "2026-10-14", prices=True)    # list[Movie], each with .showtimes
found = tgv.movie("other-mommy")                     # list of (cinema, Movie) pairs
plan = tgv.seat_plan("BU0", films[0].showtimes[0])   # a Showtime, or a session id
print(tgv.render_seat_plan(plan))
```

Public functions include `cinemas`, `regions`, `business_dates`, `day`, `schedule`, `movie`, `movies`, `detail`, `tickets`, `session_prices`, `seat_status` and `seat_plan`.

## Over MCP

`cinema_list`, `cinema_showtimes` and `cinema_seat_map`, with `chain: "tgv"`. TGV needs the date set explicitly. See [mcp](mcp.md).
