# Cinema output fields

[`gsc`](gsc.md) and [`tgv`](tgv.md) emit the **same JSON keys** for the same six records, so one consumer reads either chain. The key sets are pinned by `lib/gsc/test_gsc_api.py`; a field added to one scraper and not the other fails the suite. Where a field has no value for a chain, it is `null` or empty, never absent.

Placeholders the sites use (`N/A`, `NA`, `-`, `TBC`, `TBA`) become `null`.

## CLI output shapes

| Command | Top level |
| --- | --- |
| `<cinema> [date]` | `[Movie, ...]`, each with its `showtimes` |
| `--movie <slug>` | `[{"cinema_id": ..., ...Movie}, ...]`, one per cinema that plays it |
| no cinema (tgv) | `{"<cinema_id>": [Movie, ...], ...}` |
| `--listing`, `--all`, `--movies` (gsc) | `[Movie, ...]`, or `{"now-showing": [Movie, ...]}` by default |
| `--detail <slug>` (gsc) | one `Movie` |
| `--cinemas` | `[Cinema, ...]` |
| `--regions` | an object of regions |
| `--dates` | a list of `YYYY-MM-DD` strings |
| `--seat-map` | `[{"cinema_id", "cinema_name", "date", "time", "hall", "movie", "session_id", "seat_plan": SeatPlan}, ...]`; gsc also has `time_text` |

## Movie

| Key | Type | Meaning |
| --- | --- | --- |
| `id`, `title`, `slug`, `url` | string | identity and the film's page |
| `genre`, `tags` | list of strings | |
| `rating` | string or null | classification (for example `P13`) |
| `runtime` | integer or null | minutes |
| `duration` | string or null | runtime as the website writes it, such as `1 hr 45 mins` (set by the detail page) |
| `language`, `languages`, `subtitles` | string, list, list | spoken and subtitle languages |
| `synopsis`, `director`, `distributor` | string or null | |
| `cast` | list of strings | always a list, on both chains |
| `release_date` | string or null | |
| `trailer_url`, `trailer_id` | string or null | `trailer_id` is the YouTube id |
| `poster_url`, `banner_url` | string or null | |
| `experiences` | list of strings | the hall formats the film plays in |
| `session_ids` | list of strings | |
| `cinema_id`, `cinema_name` | string or null | set when the record comes from one cinema |
| `booking_url`, `booking_id` | string, integer or null | GSC only; `null` on TGV |
| `showtimes` | list of Showtime | the sessions found for this query |

## Showtime

| Key | Type | Meaning |
| --- | --- | --- |
| `session_id`, `movie_id`, `cinema_id` | string | identity |
| `hall`, `hall_id` | string or null | `hall_id` is `null` on TGV |
| `date` | string | the **business date**: a show after midnight is listed under the previous day |
| `start`, `ends` | ISO datetime or null | `ends` needs the film's runtime |
| `time` | string | 24-hour `HH:MM` |
| `experience`, `experience_name` | string or null | hall format code, and its display name (such as `Digital 2D`) |
| `seat_types` | list of strings | |
| `seats_total`, `seats_used` | integer or null | what the service reports; `seats_total` is not always the hall size |
| `seats_left` | integer or null | what will still be sold; `null` unless seats were requested |
| `sold_out` | boolean | true when `seats_left` is 0 |
| `status` | integer or null | the service's own session status code |
| `price` | number or null | cheapest standard **single-seat** ticket, in ringgit; `null` without `--prices` |
| `price_range` | string or null | `RM25.00 - RM35.00` when the hall sells more than one single price |
| `price_bundle` | number or null | cheapest multi-seat bundle (a `Twin` pair, TGV `TWIN`); not the cost of one person |
| `per_person` | number or null | cheapest standard price divided by the seats a ticket admits; use this to compare cinemas |
| `sold_out_promos` | list of strings | descriptions of promotions marked sold out; never quoted as a price |
| `ticket_types` | list of TicketType | every ticket on sale, with `--prices` |

## TicketType

| Key | Type | Meaning |
| --- | --- | --- |
| `code`, `description` | string | for example `Adult`, `OKU`, `Twin` |
| `price` | number or null | the advertised price in ringgit (tax is not added) |
| `seats` | integer | how many people one ticket admits (Twin is 2) |
| `package` | boolean | a bundle |
| `area_code` | string or null | the seat category it prices, matching the seat map |
| `sold_out` | boolean | |
| `child_only`, `allocated_seating` | boolean | |
| `standard` | boolean | a plain adult seat at face value; everything else is a concession or bundle and is ignored by `price` |

## Cinema

| Key | Type | Meaning |
| --- | --- | --- |
| `id`, `name`, `slug`, `url` | string | `slug` is TGV's keyword |
| `city`, `state` | string or null | `null` where the chain does not supply them |
| `location`, `region` | string or null | region key (lower-cased) and name |
| `address`, `postcode`, `telephone`, `parking` | string or null | |
| `latitude`, `longitude` | string or null | strings, as the sites send them |
| `opening_hours`, `features`, `experiences` | list of strings | `experiences` are the hall formats |
| `description` | string or null | |

## SeatPlan

Only from `--seat-map` or `seat_plan()`. One request per session.

| Key | Type | Meaning |
| --- | --- | --- |
| `cinema_id`, `session_id`, `hall_id`, `hall_name` | string or null | |
| `seats_total`, `seats_left`, `seats_booked`, `seats_blocked` | integer or null | counted from the seat grid, which is the reliable figure for the hall size |
| `available` | object | seat category name to seats still available |
| `areas` | list of SeatArea | |

**SeatArea**: `number`, `code`, `description`, `seat_count`, `row_count`, `column_count`, and `rows`.
**SeatRow**: `index` (the service's grid row), `name` (the row label), and `seats`.

**Seat**

| Key | Type | Meaning |
| --- | --- | --- |
| `id` | string | the booking identifier |
| `number` | string or null | the label printed on the seat |
| `row`, `column` | integer | grid coordinates. On GSC they are absolute across the hall, so an aisle is a column with no seat. TGV numbers rows independently, so the seat map aligns seats by number unless you pass `--raw-columns` |
| `status` | string | the service's code |
| `state` | string | normalised: `A` free, `B` booked, `D` blocked, `?` unknown |
| `free`, `booked` | boolean | derived from `state` |
| `category`, `seat_type` | integer, string or null | |

## Differences between the chains

- `booking_url` and `booking_id` are filled by GSC only. `city`, `state` and `hall_id` are filled by GSC only.
- GSC alone has `--detail`, `--listing` and `--movies`; TGV alone has `--raw-columns`.
- A film with no sessions is an error, not an empty list.
