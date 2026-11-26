# The data

## tables/

| File | Rows | What |
|---|---:|---|
| `postcodes.csv` | 694 | `postcode` (ABS postal area, the key), `place` (the locality with the most G-NAF addresses), `postcode_label`, `evs` and `vehicles` (class 2, September 2026), `ev_share_pct`, `teslas`, `evs_jun_2023`, `charging_sites`, `fast_sites`, `evs_per_site` (blank with no site), `site_class` (0 to 5) and `public_charging` (its name) |
| `quarters.csv` | 9716 | `postcode`, `quarter`, `date` (the quarter's last day), `evs`, `vehicles`, `evs_per_1000_vehicles` |
| `charging_sites.csv` | 540 | `source` (OpenStreetMap or Victorian Government), `osm_id`, `name`, `operator`, `access`, `capacity` (where tagged), `fast` (DC fast plugs tagged or listed), `postcode`, `lat`, `lng`. ODbL |
| `summary.json` | | The totals quoted in the README and on the page |

## geometry/

`postcodes.geojson`, `postcodes.topojson`, `postcodes_wkt.csv`: the 694 ABS postal areas of Victoria as Plotlay exported them, keyed by postcode (`key`), simplified for drawing.
