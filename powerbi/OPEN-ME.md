# Opening the Power BI report

`VictoriaEVChargers.pbip` is a Power BI Project: the report (`VictoriaEVChargers.Report`, PBIR format) and the semantic model (`VictoriaEVChargers.SemanticModel`, TMDL) saved as text, so the repo can show every change. Power BI Desktop opens it like a `.pbix`.

## What you need

- Power BI Desktop for Windows, a recent version (2026). If Desktop is older than about mid 2025, turn on **File, Options and settings, Options, Preview features, Power BI Project (.pbip) save option** and **Store reports using enhanced metadata format (PBIR)**, then restart Desktop.
- The repo folder on the Windows machine.

## Open it

1. In Windows, open File Explorer and go to the repo's `powerbi` folder.
2. Double-click `VictoriaEVChargers.pbip`, or in Desktop: **File, Open report, Browse reports**, file type *Power BI project files (\*.pbip)*.
3. The visuals are empty the first time. Select **Refresh** on the Home ribbon.
   - By default the data is read from the repo's public copy on GitHub (`DataFolder` is `https://raw.githubusercontent.com/cjmuldoon/plotlay-victoria-ev-chargers/main/data/`). If Desktop asks how to connect, choose **Anonymous** and **Connect**.
   - To read the files on disk instead: **Home, Transform data, Edit parameters**, set `DataFolder` to the full path of the repo's `data` folder **ending with a backslash**, then **OK** and **Apply changes**.
   - If Desktop warns about privacy levels, choose **Ignore privacy levels** for this file (all sources are public open data) or set them to Public.
4. Check the numbers (below).

If the report was updated while open, close Power BI and reopen the .pbip rather than using Apply external changes.

## Check the numbers after Refresh

After **Refresh**:

| Page | Card | Should read |
|---|---|---|
| Postcodes | EVs, Sep 2026 | 157,224 |
| Postcodes | Public charging sites | 540 |
| Postcodes | EVs per site | 291 |
| Postcodes | 100+ EVs, no site | 96 |

On **Postcodes**, Blackburn 3130 tops the bar chart (1,267). On **Quarter by quarter**, 2026 Q3 is the tallest column (157,370 statewide; the postcode tables leave out 146 at post office box postcodes).

## The map

- **Shape Map** (Postcodes page). The custom map is saved inside the report, a copy of `data/geometry/postcodes.topojson` keyed by postcode, so the postcodes draw on open, shaded by EVs per public charging site. Postcodes with no public site have no value and stay grey; the bar chart beside it lists the ones with the most EVs. The saved file also carries context: ABS suburbs round Victoria in a pale ground tone.
- If the map shows the United States instead: select the map, **Format visual**, **Visual**, **Map settings**, **Map type: Custom map**, **Add map type**, and choose `..\data\geometry\postcodes.topojson`. If the Shape Map is not in the Visualizations pane, turn it on in **File, Options and settings, Options, Preview features, Shape map visual** and restart Desktop.
- If the Shape Map comes up empty after opening, drag the fields back: Location `Postcodes[postcode]`, Color saturation `[EVs per site]`.

## The quarters

The **Quarter by quarter** page draws `Quarters[quarter]` on two column charts: EVs on the register and EVs per 1,000 registered vehicles, June 2023 to September 2026.

## What the numbers are

Registered electric vehicles (Department of Transport and Planning, fuel type E, vehicle class 2: cars, vans, utes and trucks) against public charging sites in OpenStreetMap (13 November 2026) and the Victorian Government's list of state-funded public chargers. Most EVs charge at home; sites are counted, not plugs, and unmapped sites are missing, so EVs per site is an upper bound.
