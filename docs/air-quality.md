# Air quality

The air quality of a place now, and optionally the next hours, as one JSON object. Inside Malaysia it adds the official reading of the nearest DOE APIMS monitoring station. Script: `lib/air-quality/air_quality_report.py`. Design: [`lib/air-quality/SPEC.md`](../lib/air-quality/SPEC.md).

## CLI

```bash
lib/.venv/bin/python lib/air-quality/air_quality_report.py                       # Petaling Jaya
lib/.venv/bin/python lib/air-quality/air_quality_report.py --place "Kuala Lumpur"
lib/.venv/bin/python lib/air-quality/air_quality_report.py --address "Jalan Gasing, 46000 Petaling Jaya, Selangor"
lib/.venv/bin/python lib/air-quality/air_quality_report.py --lat 3.1 --lon 101.6 --hours 6
```

Give at most one of `--place`, `--address` or `--lat`/`--lon`. `--hours` is 0 to 48 and adds the hourly US AQI.

A place name is geocoded with Open-Meteo, which reads a city or district. For a full street address use `--address`: it is narrowed down, from the whole address to the region, until the geocoder knows it.

## Output

```json
{"label": "Petaling Jaya, Selangor, Malaysia", "latitude": 3.1, "longitude": 101.6,
 "time": "2026-11-16T00:00", "timezone": "Asia/Kuala_Lumpur",
 "us_aqi": 85, "us_aqi_band": "Moderate", "european_aqi": 60, "european_aqi_band": "Moderate",
 "pollutant_unit": "μg/m³",
 "pollutants": {"pm2_5": 28.1, "pm10": 30.2, "carbon_monoxide": 412.0,
                "nitrogen_dioxide": 14.3, "sulphur_dioxide": 6.1, "ozone": 52.0},
 "advice": "Air quality is acceptable. ...",
 "official_value": 55.0, "official_band": "Moderate",
 "official_station": "Petaling Jaya, SELANGOR", "official_distance_km": 2.4,
 "hourly": [{"time": "2026-11-16T00:00", "us_aqi": 85, "us_aqi_band": "Moderate"}]}
```

- The model values come from Open-Meteo for the grid point, not a street monitor.
- The four `official_` keys appear only inside Malaysia, and only when some station has a reading. If APIMS does not answer, they are left out and the rest stands.
- `hourly` appears only with `--hours`.
- Any reading may be `null`, and its band is then `no reading`.

## From Python

```python
import sys
sys.path.insert(0, "lib/air-quality")
import air_quality_report as aq

report = aq.report_for(place="Kuala Lumpur", hours=6)
```

`report_for` accepts `place`, `address`, or `lat` and `lon`. The bands (`us_band`, `eu_band`), `advice` and the parsers are pure functions.

## Over MCP

`air_quality_report`, with a place, an address or a point, and optional `hours`. See [mcp](mcp.md).
