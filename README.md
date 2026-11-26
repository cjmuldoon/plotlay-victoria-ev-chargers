# How many electric vehicles share each public charger in Victoria?

Registered electric vehicles by postcode, quarter by quarter from June 2023 to September 2026, against Victoria's public charging sites. **Live version, with an interactive map and a quarter slider:** [getplotlay.com/showcase/victoria-ev-chargers](https://www.getplotlay.com/showcase/victoria-ev-chargers/)

![Electric vehicles per public charging site, Melbourne, September 2026](visuals/msites_16x9.png)

Victoria had **157,370 electric vehicles** on its register at the end of September 2026, 4.6 times the 34,044 of June 2023. There are **291 for every public charging site** (540 sites, 345 with DC fast charging). **96 postcodes have 100 or more EVs and no public site**: 41,104 vehicles, 26% of the state's.

[Plotlay](https://www.getplotlay.com) puts it on one map: the ABS postal areas within Victoria from its official boundaries, each postcode's EVs linked by code, a long table of the 14 quarters with the date as the time axis, and the charging sites placed by their position and counted in each postcode with a formula.

[![Open in Plotlay](https://img.shields.io/badge/Open_in-Plotlay-1d4f91)](https://app.plotlay.io/?example=victoria-ev-chargers&as=client)

## What is counted

- **Electric vehicles**: vehicles on the Victorian register with fuel type E in vehicle class 2 (cars, vans, utes and trucks; motorcycles are class 3 and left out), at the postcode they are registered to, at the end of each quarter. Most hybrids are filed under M (multi-fuel), so E is mostly battery electric: Tesla is 35% of it. Plug-in hybrids cannot be told apart.
- **Public charging sites**: 516 charging stations in OpenStreetMap (13 November 2026), leaving out those tagged private, plus 24 from the Victorian Government's list of state-funded public chargers that were more than 200 m from any OpenStreetMap site (one more on the list lies outside Victoria's postal areas). 11 listed sites due to open from November 2026 are left out. A site is one place, whatever its number of plugs.
- **Postcodes**: the 694 ABS postal areas of Victoria (2021). 146 vehicles registered to post office box postcodes are left out of the postcode figures.

## The most EVs with no public site, September 2026

| Postcode | EVs | Share of vehicles |
|---|---:|---:|
| Blackburn (3130) | 1,267 | 5.2% |
| Doreen (3754) | 1,137 | 3.1% |
| Bentleigh (3204) | 1,136 | 5.0% |
| Glen Iris (3146) | 1,094 | 6.2% |
| Balwyn North (3104) | 1,087 | 7.2% |
| Fraser Rise (3336) | 1,081 | 3.8% |
| Bentleigh East (3165) | 970 | 4.5% |
| Vermont South (3133) | 889 | 5.2% |
| Surrey Hills (3127) | 821 | 6.1% |
| West Footscray (3012) | 818 | 3.7% |
| Officer (3809) | 793 | 3.8% |
| Northcote (3070) | 787 | 5.1% |
| Mount Eliza (3930) | 771 | 5.0% |
| Wollert (3750) | 767 | 2.8% |
| Hampton (3188) | 729 | 5.4% |

## EVs per site, postcodes with 500 or more EVs

| Postcode | EVs | Sites | EVs a site |
|---|---:|---:|---:|
| Mount Waverley (3149) | 1,619 | 1 | 1,619 |
| Doncaster (3108) | 1,207 | 1 | 1,207 |
| Doncaster East (3109) | 1,206 | 1 | 1,206 |
| Kew (3101) | 1,182 | 1 | 1,182 |
| Brighton (3186) | 1,082 | 1 | 1,082 |
| Croydon (3136) | 1,058 | 1 | 1,058 |
| Narre Warren (3805) | 1,017 | 1 | 1,017 |
| Wyndham Vale (3024) | 974 | 1 | 974 |
| Berwick (3806) | 1,797 | 2 | 898 |
| Pakenham (3810) | 855 | 1 | 855 |

![The most EVs with no public site](visuals/nosite_16x9.png)

## Quarter by quarter

| Quarter | EVs on the register |
|---|---:|
| Jun 2023 | 34,044 |
| Sep 2023 | 39,562 |
| Dec 2023 | 44,907 |
| Mar 2024 | 51,533 |
| Jun 2024 | 58,552 |
| Sep 2024 | 64,168 |
| Dec 2024 | 70,646 |
| Mar 2025 | 76,333 |
| Jun 2025 | 85,281 |
| Sep 2025 | 94,435 |
| Dec 2025 | 102,879 |
| Mar 2026 | 114,062 |
| Jun 2026 | 135,418 |
| Sep 2026 | 157,370 |

![EVs each quarter](visuals/quarters_16x9.png)

## Read it carefully

- **Most charging is at home.** A postcode with no public site is not a postcode without charging.
- **The map of sites is not complete.** Of 141 open state-funded sites, 116 were already in OpenStreetMap. Unmapped sites at shops, hotels and car parks are missing, so EVs per site is an upper bound.
- **Sites, not plugs.** 345 of the 540 sites have DC fast charging: 456 EVs for each.
- **Registered, not garaged.** Company and leased cars can sit at a business address (Melbourne 3000: 11% of its vehicles are EVs).

## What is here

- `data/tables/postcodes.csv`, `quarters.csv`, `charging_sites.csv`, `summary.json`; `data/geometry/` (GeoJSON, TopoJSON, CSV with WKT).
- `python/victoria_ev_chargers.ipynb`: a narrated notebook that recomputes every number here.
- `powerbi/`: a Power BI Project (`.pbip`), see `powerbi/OPEN-ME.md`.
- `visuals/`: charts and map pictures made in Plotlay.
- `scripts/rebuild_tables.py`: downloads the Department's quarterly files, the charging sites (OpenStreetMap through Overpass, and the government's list) and rebuilds the tables. OpenStreetMap changes daily, so a later download gives later numbers.

## Sources and licences

- [Whole Fleet Vehicle Registration Snapshot by Postcode](https://opendata.transport.vic.gov.au/dataset/whole-fleet-vehicle-registration-snapshot-by-postcode), Q2 2023 to Q3 2026: Department of Transport and Planning, Victoria, Creative Commons Attribution 4.0.
- [Government Funded Public EV Chargers](https://discover.data.vic.gov.au/dataset/government-funded-public-ev-chargers), as at 22 November 2026: Department of Energy, Environment and Climate Action, Victoria, Creative Commons Attribution 4.0.
- Charging stations © OpenStreetMap contributors, available under the Open Database Licence (ODbL), extract of 13 November 2026. `data/tables/charging_sites.csv` is a derived database and is under the ODbL (`LICENSE-ODbL`).
- Australian Bureau of Statistics: ASGS Edition 3 postal areas. CC BY 4.0. Based on ABS data.
- Place names: G-NAF August 2026, incorporates or developed using G-NAF © Geoscape Australia licensed by the Commonwealth of Australia under the Open G-NAF End User Licence Agreement.

Our postcode and quarter tables, shapes and visuals are CC BY 4.0 (`LICENSE-DATA`); the sites table is ODbL; the code is MIT (`LICENSE`). See `NOTICE`. Independent work using open data, not endorsed by the Victorian Government, the ABS or OpenStreetMap.
