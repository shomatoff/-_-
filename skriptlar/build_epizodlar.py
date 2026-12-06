import gzip, json, os, sys, datetime
D = sys.argv[1]; out = sys.argv[2]; os.makedirs(out, exist_ok=True)
shows = {s['id']: s for s in json.load(gzip.open(f'{D}/_xom_manbalar/tvmaze_shows.json.gz'))}
ep = json.load(gzip.open(f'{D}/_xom_manbalar/tvmaze_kr_uz_episodes.json.gz'))
bym = {}; days = {}; total = 0; future = 0; nodate = 0
for sid, rows in ep.items():
    s = shows.get(int(sid)); 
    if not s: continue
    ch = ((s.get('nw') or {}).get('n')) or ((s.get('wc') or {}).get('n')) or ''
    ctry = ((s.get('nw') or {}).get('c')) or ((s.get('wc') or {}).get('c')) or ''
    for season, num, air, t, name, rt, typ in rows:
        if not air: nodate += 1; continue
        if air > '2026-12-06': future += 1; continue
        r = {'serial': s['n'], 'serial_id': int(sid), 'til': s.get('l'), 'kanal': ch, 'kanal_mamlakat': ctry, 'janr': s.get('g'), 'fasl': season, 'qism': num, 'qism_nomi': name, 'efir_vaqti': t, 'turi': typ, 'manba': 'TVmaze (CC BY-SA 4.0)'}
        bym.setdefault(air[:7], {}).setdefault(air, []).append(r); total += 1
for m, dd in sorted(bym.items()):
    json.dump(dd, open(f'{out}/epizodlar_{m}.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
alld = {d for dd in bym.values() for d in dd}
kr = {d for m, dd in bym.items() for d, v in dd.items() if any(x['kanal_mamlakat'] == 'KR' or x['til'] == 'Korean' for x in v)}
s0 = datetime.date(2000, 1, 1); n = 0; have = 0; hk = 0
while s0 <= datetime.date(2026, 12, 6):
    k = s0.isoformat(); n += 1; have += k in alld; hk += k in kr; s0 += datetime.timedelta(1)
big = [f for f in os.listdir(out) if os.path.getsize(f'{out}/{f}') > 900000]
print(json.dumps({'epizodlar': total, 'kelajak_sana_tashlandi': future, 'sanasiz': nodate, 'kunlar_2000_2026': n, 'epizod_bor_kun': have, 'koreys_epizod_bor_kun': hk, 'fayllar': len(bym), '900KB_dan_katta': big}, ensure_ascii=False))
