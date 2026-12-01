# GSC Cinemas

Films, showtimes, seat availability, seat maps and ticket prices for GSC Cinemas Malaysia. Script: `lib/gsc/gsc_cinema.py`. Design: [`lib/gsc/SPEC.md`](../lib/gsc/SPEC.md). Agent guide: [`lib/gsc/SKILL.md`](../lib/gsc/SKILL.md). For TGV, which has the same interface, see [tgv](tgv.md).

```bash
lib/.venv/bin/python lib/gsc/gsc_cinema.py <args>
```

## Pick the command

| You want | Args |
| --- | --- |
| What is showing now, or coming soon | (none), `--listing coming-soon`, `--listing advance-sales`, or `--all` |
| One cinema's sessions | `<cinema> [YYYY-MM-DD]` |
| Where and when one film plays | `--movie <slug-or-title> [<cinema>] [YYYY-MM-DD]` |
| A film's synopsis, director, cast | `--detail <slug>` |
| Find a cinema or its id | `--cinemas`, optionally `--city <town>` or `--region <region>` |
| The regions | `--regions` |
| Which dates have sessions | `--dates` |
| The booking catalogue | `--movies` |
| One session's seat map | `<cinema> [date] --seat-map --time <HH:MM or 10:50AM>` |

```bash
lib/.venv/bin/python lib/gsc/gsc_cinema.py 235 2026-10-14 --prices
lib/.venv/bin/python lib/gsc/gsc_cinema.py --movie digger --region "Klang Valley"
```

- `<cinema>` is the numeric id (`235`), the slug, or a name (`"1 Utama"`). An ambiguous name fails and lists the candidates: pick one and rerun.
- The date defaults to today, Malaysia time. Use `YYYY-MM-DD`.
- `--movie` takes the cinema and the date in either order. `--region` or `--city` narrows it to part of the country.

## Narrow first, then add seats or prices

`--from HH:MM`, `--until HH:MM` and `--format <codes>` (for example `imax,4dx`) filter showtimes **before** seats and prices are fetched. `--seats` and `--prices` each cost one extra request per session, so an unfiltered day with `--prices` is slow. `--per-person` (with `--prices`) quotes per person, which is what to use when comparing cinemas.

`--workers N` sets how many cinemas are fetched in parallel. `--no-delay` skips the polite pause between requests; leave it off unless you have a reason.

## Reading the output

Every field of every record (Movie, Showtime, TicketType, Cinema, SeatPlan and the seat records) is listed in [cinema output fields](cinema-records.md). The highlights:

- A film is one record with `showtimes`. Each showtime has `time` (24-hour), `hall`, `experience_name` (the hall format) and, when asked for, `seats_left` and `price`.
- `price` is the cheapest ordinary single seat in ringgit. `price_bundle` is a pair seat (`Twin`), not the cost of one person. Concessions are in `ticket_types`.
- `seats_left` is what GSC will still sell. Ignore `reported_total`; it is not the hall size.
- A show after midnight belongs to the previous day's schedule, so a 00:15 show is listed under the evening before.
- `null` means GSC has not published the value (`N/A` and `TBA` become `null`).

## Errors

A bad date, time or cinema exits with a one-line message on stderr. A network or site error is reported as such, never as an empty schedule. A film with no sessions on the date is an error, not an empty list: try another date from `--dates`.

## From Python

```python
import sys
sys.path.insert(0, "lib/gsc")
import gsc_cinema as gsc

outlets = gsc.cinemas()
films = gsc.day("235", "2026-10-14", prices=True)    # list[Movie], each with .showtimes
found = gsc.movie("digger")                          # where and when the film plays
plan = gsc.seat_plan("235", films[0].showtimes[0])   # a Showtime, or a session id
```

`seat_plan` takes a `Showtime` taken from a day's results. To pass a bare session id instead, also give `hall_id`, `showdate` and `showtime` as keyword arguments. The public functions are `movies`, `listing`, `detail`, `cinemas`, `regions`, `business_dates`, `day`, `schedule`, `movie` and `seat_plan`. The records (`Movie`, `Cinema`, `Showtime`, `TicketType`, `Seat`, `SeatPlan`) share their key sets with TGV, so one consumer reads either chain.

## Over MCP

`cinema_list`, `cinema_showtimes`, `cinema_seat_map` and `gsc_films`, with `chain: "gsc"`. See [mcp](mcp.md).
