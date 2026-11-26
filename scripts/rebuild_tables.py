"""Rebuilds data/tables/ from the sources: the Department of Transport and Planning's quarterly registration files
(every quarter the dataset lists), OpenStreetMap charging stations in Victoria (through the Overpass API, so today's
map rather than the 13 November 2026 extract the published tables used) and the Victorian Government's list of
state-funded public chargers; the postcodes are data/geometry/postcodes.geojson.
   python scripts/rebuild_tables.py            (run from the repository's root; needs pandas, geopandas, requests)"""
import csv, io, json, math, os, re, collections
import requests, pandas as pd, geopandas as gpd

OUT = os.path.join('data', 'tables'); os.makedirs(OUT, exist_ok=True)
PKG = 'https://opendata.transport.vic.gov.au/api/3/action/package_show?id=54e52c3b-6016-4166-a241-c253e26b8f62'
GOV = 'https://opendata.maps.vic.gov.au/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=open-data-platform:dcav_site&outputFormat=application/json&srsName=EPSG:4326'
OVERPASS = 'https://overpass-api.de/api/interpreter'
UA = {'User-Agent': 'plotlay-showcase-rebuild/1.0'}
ENDS = {'Q1': '03-31', 'Q2': '06-30', 'Q3': '09-30', 'Q4': '12-31'}

# 1. registrations: class 2 (class 3 is motorcycles), fuel type E and all, by postcode and quarter
ev, allv, tesla, quarters = {}, {}, {}, []
for r in requests.get(PKG, headers=UA, timeout=60).json()['result']['resources']:
    m = re.search(r'Q([1-4]) (\d{4})', r['name'])
    if not m: continue
    q = f'{m.group(2)}Q{m.group(1)}'; quarters.append(q)
    e, a, ts = collections.Counter(), collections.Counter(), collections.Counter()
    text = requests.get(r['url'], headers=UA, timeout=600).content.decode('utf-8-sig')
    for row in csv.DictReader(io.StringIO(text)):
        if row['CD_CLASS_VEH'].strip() != '2': continue
        pc = row['POSTCODE'].strip().zfill(4); n = int(row['TOTAL1'])
        a[pc] += n
        if row['CD_CL_FUEL_ENG'].strip() == 'E':
            e[pc] += n
            if row['CD_MAKE_VEH1'].strip() == 'TESLA': ts[pc] += n
    ev[q], allv[q], tesla[q] = e, a, ts
    print(q, sum(e.values()), 'EVs')
quarters.sort()

# 2. charging sites: OpenStreetMap (not access=private) plus state-funded sites more than 200 m from any of them
def dist(a, b, c, d):
    la, lb = math.radians(a), math.radians(c)
    return 6371000 * math.acos(max(-1, min(1, math.sin(la) * math.sin(lb) + math.cos(la) * math.cos(lb) * math.cos(math.radians(d - b)))))
q = '[out:json][timeout:180];area["ISO3166-2"="AU-VIC"]->.a;nwr["amenity"="charging_station"](area.a);out center tags;'
els = requests.post(OVERPASS, data={'data': q}, headers=UA, timeout=300).json()['elements']
FAST = ('socket:type2_combo', 'socket:chademo', 'socket:tesla_supercharger', 'socket:tesla_supercharger_ccs')
rows = []
for e in els:
    t = e.get('tags', {})
    if t.get('access') in ('private', 'no'): continue
    lat, lng = (e['lat'], e['lon']) if 'lat' in e else (e['center']['lat'], e['center']['lon'])
    rows.append({'source': 'OpenStreetMap', 'osm_id': f"{e['type'][0]}{e['id']}", 'name': t.get('name', ''), 'operator': t.get('operator', t.get('brand', '')), 'access': t.get('access', ''),
                 'capacity': t.get('capacity', ''), 'fast': 'yes' if any(k in t for k in FAST) else 'no', 'lat': round(lat, 6), 'lng': round(lng, 6)})
osm = [(r['lat'], r['lng']) for r in rows]
for f in requests.get(GOV, headers=UA, timeout=120).json()['features']:
    p = f['properties']; when = str(p.get('estimated_project_completion') or '')
    if any(k in when for k in ('November 2026', 'December 2026', '2027')): continue
    lng, lat = (float(p['longitude']), float(p['latitude'])) if p.get('latitude') is not None else f['geometry']['coordinates'][:2]
    if any(abs(lat - a) < 0.01 and dist(lat, lng, a, b) <= 200 for a, b in osm): continue
    rows.append({'source': 'Victorian Government', 'osm_id': '', 'name': p.get('location') or '', 'operator': p.get('company') or p.get('lead_organisation') or '', 'access': 'yes',
                 'capacity': p.get('number_of_chargers') or '', 'fast': 'yes' if re.search(r'CCS|CHAdeMO', p.get('plug_type') or '', re.I) else 'no', 'lat': round(lat, 6), 'lng': round(lng, 6)})
pc = gpd.read_file(os.path.join('data', 'geometry', 'postcodes.geojson'))[['key', 'geometry']].rename(columns={'key': 'postcode'})
pts = gpd.GeoDataFrame(rows, geometry=gpd.points_from_xy([r['lng'] for r in rows], [r['lat'] for r in rows]), crs=4326)
sites = gpd.sjoin(pts, pc.to_crs(4326), predicate='within', how='inner').drop(columns=['geometry', 'index_right'])
sites[['source', 'osm_id', 'name', 'operator', 'access', 'capacity', 'fast', 'postcode', 'lat', 'lng']].to_csv(os.path.join(OUT, 'charging_sites.csv'), index=False)

# 3. per postcode and per quarter (the place names are kept from the published table)
old = pd.read_csv(os.path.join(OUT, 'postcodes.csv'), dtype={'postcode': str}).set_index('postcode') if os.path.exists(os.path.join(OUT, 'postcodes.csv')) else None
NAMES = ['No site, under 100 EVs', 'Under 100 EVs a site', '100 to 199 EVs a site', '200 to 499 EVs a site', '500 or more EVs a site', 'No site, 100 or more EVs']
n_s = sites.groupby('postcode').size(); n_f = sites[sites.fast == 'yes'].groupby('postcode').size()
last, first = quarters[-1], quarters[0]
out = []
for code in sorted(pc.postcode):
    e, a, s = ev[last].get(code, 0), allv[last].get(code, 0), int(n_s.get(code, 0))
    k = (5 if e >= 100 else 0) if not s else 4 if e / s >= 500 else 3 if e / s >= 200 else 2 if e / s >= 100 else 1
    place = old.loc[code, 'place'] if old is not None and code in old.index else code
    out.append({'postcode': code, 'place': place, 'postcode_label': f'{place} {code}', 'evs': e, 'vehicles': a, 'ev_share_pct': round(100 * e / a, 2) if a else None,
                'teslas': tesla[last].get(code, 0), 'evs_jun_2023': ev[first].get(code, 0), 'charging_sites': s,
                'fast_sites': int(n_f.get(code, 0)), 'evs_per_site': round(e / s, 1) if s else None, 'site_class': k, 'public_charging': NAMES[k]})
pd.DataFrame(out).to_csv(os.path.join(OUT, 'postcodes.csv'), index=False)
qr = [{'postcode': code, 'quarter': f'{qq[:4]} {qq[4:]}', 'date': f'{qq[:4]}-{ENDS[qq[4:]]}', 'evs': ev[qq].get(code, 0), 'vehicles': allv[qq].get(code, 0),
       'evs_per_1000_vehicles': round(1000 * ev[qq].get(code, 0) / allv[qq][code], 1) if allv[qq].get(code) else None} for qq in quarters for code in sorted(pc.postcode)]
pd.DataFrame(qr).to_csv(os.path.join(OUT, 'quarters.csv'), index=False)
print(len(out), 'postcodes,', len(sites), 'sites,', sum(r['evs'] for r in out), 'EVs at', last)
