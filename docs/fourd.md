# 4D results

Malaysian 4D draw results from Magnum 4D (`magnum4d.my`) and Da Ma Cai 1+3D (`damacai.com.my`). Script: `lib/fourd/fourd_results.py`. Design: [`lib/fourd/SPEC.md`](../lib/fourd/SPEC.md).

Sports Toto is not covered: its site refuses non-browser clients, and getting past that would mean defeating bot detection.

## CLI

```bash
lib/.venv/bin/python lib/fourd/fourd_results.py                       # latest draw, every operator
lib/.venv/bin/python lib/fourd/fourd_results.py 2026-10-25            # one draw date
lib/.venv/bin/python lib/fourd/fourd_results.py --recent 10           # the last 10 draw dates
lib/.venv/bin/python lib/fourd/fourd_results.py --operator magnum     # one operator only
lib/.venv/bin/python lib/fourd/fourd_results.py --from 2024-01-01 --to 2024-12-31
lib/.venv/bin/python lib/fourd/fourd_results.py --from 2026-10-01     # a date up to today
lib/.venv/bin/python lib/fourd/fourd_results.py --all --out out/fourd_all.json
```

A date, `--recent`, `--from` and `--all` are alternatives: give at most one. `--to` needs `--from`. `--operator` (`magnum`, `damacai` or `all`) and `--out` combine with any of them.

`--out FILE` writes exactly what stdout would have shown, creating the folder if needed, and prints `{"draws": N, "file": "FILE"}` instead. `--all` is slow for Da Ma Cai.

## Output

```json
{"draws": [{"operator": "magnum", "draw_no": "...", "draw_date": "2026-10-25", "draw_day": "SUN",
            "first": "0831", "second": "...", "third": "...",
            "special": ["...", "..."], "consolation": ["...", "..."], "official": true}]}
```

Newest date first, then Magnum before Da Ma Cai on the same date.

- Numbers are **strings**, with leading zeros kept: `0831` is not `831`.
- `special` and `consolation` are usually 10 each. Blank slots are dropped, so a list can be shorter.
- `draw_no` is the operator's own id (`NNN/YY` for Magnum, `NNNN/YY` for Da Ma Cai). The two counters are unrelated.
- `draw_day` is `MON` to `SUN`. Regular draws are Wednesday, Saturday and Sunday. Special draws fall on other days, usually a Tuesday, and not every one is shared by both operators.
- `official` is whether the operator marks the result final.

History: Magnum from 25 Apr 1985, Da Ma Cai from 1 Jan 2005.

## From Python

```python
import sys
sys.path.insert(0, "lib/fourd")
import fourd_results as fourd

draws = fourd.draws_on("2026-10-25")
history = fourd.recent(20)
year = fourd.between("2024-01-01", "2024-12-31")
fourd.save_json(fourd.fetch_all(), "out/fourd_all.json")
```

| Function | Returns |
| --- | --- |
| `draws_on(day, operators)` | every chosen operator's draw on that date; empty on a non-draw day |
| `latest(operators)` | each operator's most recent draw |
| `recent(count, ...)` | the last `count` draw dates |
| `between(start, end, ...)` | every draw in a range |
| `fetch_all(operators, progress)` | every draw ever published |
| `sort_draws`, `to_json`, `save_json` | ordering and output helpers |

## Over MCP

`fourd_results`, taking a date, `recent`, or `from`/`to`. The bulk `--all` and `--out` modes are not exposed. See [mcp](mcp.md).
