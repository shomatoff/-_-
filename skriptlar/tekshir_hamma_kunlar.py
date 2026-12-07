#!/usr/bin/env python3
"""Kun Kaliti: 2000-01-01 .. 2026-12-07 har bir kun uchun saytning ma'lumot yuklash qoidasini
takrorlab, har toifa ma'lumotini XOM manbalar va ichki mantiq bilan solishtiradi.
Ishlatish:  python3 -I tekshir_hamma_kunlar.py <repo>/data <natija.json>
Holatlar: ok | mos_emas | malumot_yoq (fayl bor, shu kun yozuvi yo'q: ochiq bo'shliq) |
          fayl_yoq | diapazondan_tashqari (sayt shu yilni qo'llamaydi).
Hech narsa uydirilmaydi: faqat fayllardagi qiymatlar solishtiriladi."""
import json, gzip, sys, os, glob, csv, io, datetime as dt, collections
from math import radians, sin, cos, asin, sqrt
import astronomy as A
from hijridate import Gregorian

DATA = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/-_-/data'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'tekshiruv_natija.json'
START, END = dt.date(2000, 1, 1), dt.date(2026, 12, 7)

RNG = dict(kalendar=(1900, 2026), obhavoUz=(2000, 2025), obhavo=(1980, 2020), osmon=(2000, 2026), musiqa=(2000, 2026),
           kino=(2000, 2025), seriallar=(2000, 2026), epizod=(1971, 2026), oyinlar=(2000, 2026), futbol=(1980, 2026))

IDX = {}
for p in glob.glob(DATA + '/**/*.json', recursive=True):
    IDX.setdefault(os.path.basename(p), p)
_cache = {}
def load(name):
    p = name if os.path.isabs(name) else IDX.get(name)
    if not p: return None
    if p not in _cache:
        if len(_cache) > 30: _cache.clear()
        with open(p, encoding='utf-8') as f: _cache[p] = json.load(f)
    return _cache[p]
def gz(path):
    with gzip.open(path, 'rt', encoding='utf-8') as f: return f.read()

# ---------- xom manbalar ----------
tvm = json.loads(gz(DATA + '/_xom_manbalar/tvmaze_kr_uz_episodes.json.gz'))
epi_raw = collections.defaultdict(set)      # iso -> {(show_id, season, ep)}
for sid, lst in tvm.items():
    for e in lst:
        if e[2]: epi_raw[e[2]].add((int(sid), e[0], e[1]))
shows = json.loads(gz(DATA + '/_xom_manbalar/tvmaze_shows.json.gz'))
prem_raw = collections.defaultdict(set)     # iso -> {tvmaze_id}
for s in shows:
    if s.get('pr'): prem_raw[s['pr']].add(s['id'])
wiki_raw = json.loads(gz(DATA + '/_xom_manbalar/wiki_otd_all.json.gz'))
gsod = {}                                   # (stansiya_id_11, iso) -> (mean,max,min,prcp)
for r in csv.DictReader(io.StringIO(gz(DATA + '/_xom_manbalar/weather_uz_2021_2025_v2.csv.gz')), delimiter='|'):
    gsod[(r['STATION'], r['DATE'])] = r

WIKI = {}
for p in glob.glob(DATA + '/vikipediya_shu_kuni/qismlar/*.json'):
    WIKI.update(load(p))

res = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
ex = collections.defaultdict(list)
def mark(cat, y, st, iso=None, msg=None):
    res[cat][y][st] += 1
    if st == 'mos_emas' and len(ex[cat]) < 30: ex[cat].append([iso, msg])

def hav(a, b, c, d):
    la1, lo1, la2, lo2 = map(radians, (a, b, c, d))
    return 6371 * 2 * asin(sqrt(sin((la2-la1)/2)**2 + cos(la1)*cos(la2)*sin((lo2-lo1)/2)**2))

WD = ['Dushanba', 'Seshanba', 'Chorshanba', 'Payshanba', 'Juma', 'Shanba', 'Yakshanba']
obs_sam = A.Observer(39.6542, 66.9597, 700.0)
TZ = dt.timedelta(hours=5)

def utc_of_local(d, h=0):
    u = dt.datetime(d.year, d.month, d.day, h) - TZ
    return A.Time.Make(u.year, u.month, u.day, u.hour, 0, 0)
def sign_idx(t): return int(A.SunPosition(t).elon // 30) % 12
def hm(t):
    u = t.Utc() + TZ  # naive datetime in local
    return u.strftime('%H:%M')
def hmin(s): h, m = s.split(':'); return int(h)*60 + int(m)

# burj nomi <-> belgi indeksi: ma'lumotdan o'rganiladi, keyin ko'pchilikka mos kelmaganlar xato
burj_votes = collections.defaultdict(collections.Counter)
cal_rows = []

def check_kalendar(d, r):
    iso = d.isoformat(); msgs = []
    if r.get('hafta_kuni') != WD[d.weekday()]: msgs.append('hafta_kuni %s != %s' % (r.get('hafta_kuni'), WD[d.weekday()]))
    if r.get('yil_kuni') != d.timetuple().tm_yday: msgs.append('yil_kuni')
    if r.get('ISO_hafta') != d.isocalendar()[1]: msgs.append('ISO_hafta')
    # oy yoritilishi: mahalliy 12:00 yoki UTC 12:00
    ok = False
    for t in (utc_of_local(d, 12), A.Time.Make(d.year, d.month, d.day, 12, 0, 0)):
        if abs(A.Illumination(A.Body.Moon, t).phase_fraction*100 - r['oy_yoritilgan_foiz']) <= 2.0: ok = True
    if not ok: msgs.append('oy_yoritilgan_foiz %s' % r['oy_yoritilgan_foiz'])
    try:
        h = Gregorian(d.year, d.month, d.day).to_hijri()
        hj = r.get('hijriy')
        if not hj or (hj['yil'], hj['oy'], hj['kun']) != (h.year, h.month, h.day): msgs.append('hijriy %s vs %s' % (hj and (hj['yil'], hj['oy'], hj['kun']), (h.year, h.month, h.day)))
    except Exception as e:
        msgs.append('hijri hisoblab bo\'lmadi')
    # xitoy yili
    cny = dt.date.fromisoformat(r['xitoy_yangi_yili'])
    if not (cny.year == r['xitoy_yili'] and cny <= d and (d - cny).days < 385): msgs.append('xitoy_yili/yangi yil')
    # burj: kun ichidagi belgilar
    s0, s1 = sign_idx(utc_of_local(d, 0)), sign_idx(A.Time.Make(*(lambda u: (u.year, u.month, u.day, u.hour, 0, 0))(dt.datetime(d.year, d.month, d.day, 23, 59) - TZ)))
    cal_rows.append((iso, r.get('burj'), r.get('keyingi_burj'), {s0, s1}, r.get('muchal'), r['xitoy_yili']))
    return msgs

def check_osmon(d, o):
    msgs = []
    try:
        mid = utc_of_local(d, 0)
        sr = A.SearchRiseSet(A.Body.Sun, obs_sam, A.Direction.Rise, mid, 1)
        ss = A.SearchRiseSet(A.Body.Sun, obs_sam, A.Direction.Set, mid, 1)
        if sr and abs(hmin(hm(sr)) - hmin(o['quyosh_chiqishi'])) > 1: msgs.append('quyosh_chiqishi %s vs %s' % (o['quyosh_chiqishi'], hm(sr)))
        if ss and abs(hmin(hm(ss)) - hmin(o['quyosh_botishi'])) > 1: msgs.append('quyosh_botishi %s vs %s' % (o['quyosh_botishi'], hm(ss)))
        L = hmin(o['quyosh_botishi']) - hmin(o['quyosh_chiqishi'])
        if abs(L - o['kun_uzunligi_daqiqa']) > 1: msgs.append('kun_uzunligi %s vs %s' % (o['kun_uzunligi_daqiqa'], L))
    except Exception as e:
        msgs.append('hisob xatosi %s' % e)
    return msgs

def check_musiqa(d, m):
    msgs = []
    js = dt.date.fromisoformat(m['jadval_sanasi'])
    if not (0 <= (js - d).days <= 6): msgs.append('jadval_sanasi %s sanadan %d kun' % (m['jadval_sanasi'], (js - d).days))
    if js.weekday() != 5: msgs.append('jadval_sanasi shanba emas')
    t = m.get('top10') or []
    if [x["o'rin"] for x in t] != list(range(1, len(t)+1)): msgs.append("o'rinlar ketma-ket emas")
    if not t: msgs.append("top10 bo'sh")
    return msgs

def check_kino(d, f):
    msgs = []
    if [x["o'rin"] for x in f] != list(range(1, len(f)+1)): msgs.append("o'rinlar ketma-ket emas")
    rv = [x['kunlik_tushum_usd'] for x in f if x.get('kunlik_tushum_usd') is not None]
    if any(v < 0 for v in rv): msgs.append('manfiy tushum')
    if rv != sorted(rv, reverse=True): msgs.append('tushum kamayish tartibida emas')
    return msgs

def check_serial(d, r):
    iso = d.isoformat(); msgs = []
    ids = {s['tvmaze_id'] for s in r['seriallar']}
    if r['jami'] != len(r['seriallar']): msgs.append('jami != len')
    raw = prem_raw.get(iso, set())
    if ids != raw: msgs.append('xom premyera: fayl %d, xom %d (farq %s)' % (len(ids), len(raw), sorted(ids ^ raw)[:3]))
    return msgs

def check_epizod(d, lst):
    iso = d.isoformat(); msgs = []
    got = {(e['serial_id'], e['fasl'], e['qism']) for e in lst}
    raw = epi_raw.get(iso, set())
    if got != raw: msgs.append('xom epizod: fayl %d, xom %d' % (len(got), len(raw)))
    if len(got) != len(lst): msgs.append('takror epizodlar')
    return msgs

def check_oyin(d, r, y):
    msgs = []
    g = r.get("o'yinlar") or {}
    n = 0
    for pk, items in g.items():
        for it in items:
            n += 1
            for k in ('do\'kon_sanasi', 'erta_kirish_sanasi'):
                v = it.get(k)
                if v:
                    try: dt.date.fromisoformat(v)
                    except Exception: msgs.append('%s noto\'g\'ri sana %s' % (k, v))
            if not it.get('nomi'): msgs.append('nomi yo\'q')
    if r.get('jami') is not None and r['jami'] != n: msgs.append('jami %s != %d' % (r['jami'], n))
    return msgs

DEDUP = collections.Counter()
def check_futbol(d, rec_list, born, kinds):
    """Sayt qoidasi: kalit uy|mehmon|hisob, birinchi ko'rilgani qoladi (intl birinchi)."""
    msgs = []; seen = {}; 
    for g in rec_list:
        key = '%s|%s|%s' % (g.get('uy'), g.get('mehmon'), g.get('hisob'))
        lab = g.get('musobaqa') or g.get('turnir')
        if key in seen:
            DEDUP['olib_tashlangan'] += 1
            if seen[key] != lab: DEDUP['olib_tashlangan_turnir_nomi_boshqa'] += 1
        else: seen[key] = lab
        h = g.get('hisob')
        if h is not None and not (isinstance(h, str) and h[:1].isdigit()): msgs.append('hisob formati %s' % h)
        for k in ('sana', "o'yin_sanasi"):
            if g.get(k) and g[k][:10] != d.isoformat(): msgs.append("o'yin sanasi %s != kalit" % g[k])
    return msgs

def check_wiki(d, md, y):
    iso = d.isoformat(); msgs = []
    rec = WIKI.get(md)
    raw = wiki_raw.get(md)
    if rec is None or raw is None: return None, 'malumot_yoq'
    def site(k): return sorted(q['matn'] for q in (rec.get(k) or []) if q['yil'] == y)
    rmap = {'hodisalar': 'events', "tug'ilganlar": 'births', 'vafot_etganlar': 'deaths'}
    for k, rk in rmap.items():
        if rk not in raw: continue
        r = sorted(q['t'] for q in raw[rk] if q['y'] == y)
        if site(k) != r: msgs.append('%s: sayt %d, xom %d' % (k, len(site(k)), len(r)))
    # aniq_sana fayli bilan ham
    a = load('aniq_sana_%d.json' % y)
    if a is not None and iso in a:
        for k in rmap:
            if sorted(q['t'] for q in a[iso].get(k, [])) != site(k): msgs.append('aniq_sana_%d %s farq' % (y, k))
    n = sum(len(site(k)) for k in rmap)
    return msgs, ('ok' if n else 'malumot_yoq')

def check_weather(d, iso):
    """Sayt: obhavoUz (2000-2025, Toshkentga eng yaqin stansiya <=120 km), aks holda obhavo (1980-2020 Toshkent<=60km)."""
    y = d.year; mm = '%02d' % d.month
    msgs = []; got = False; fileex = False
    if RNG['obhavoUz'][0] <= y <= RNG['obhavoUz'][1]:
        j = load('obhavo_uzbekiston_%d__%d-%s.json' % (y, y, mm))
        if j:
            fileex = True
            lst = (j.get('kunlar') or {}).get(iso)
            if lst:
                best = None
                for s in lst:
                    km = hav(41.2995, 69.2401, s['kenglik'], s['uzunlik'])
                    if best is None or km < best[0]: best = (km, s)
                km, s = best
                if km <= 120:
                    got = True
                    a, mx, mn, pr = s["o'rtacha_C"], s['maks_C'], s['min_C'], s['yogin_mm']
                    if None not in (a, mx, mn) and not (mn - 0.15 <= a <= mx + 0.15): msgs.append('min<=o\'rtacha<=maks buzilgan %s %s %s' % (mn, a, mx))
                    if pr is not None and pr < 0: msgs.append('manfiy yog\'in')
                    if a is not None and not (-50 < a < 60): msgs.append('harorat g\'ayrioddiy %s' % a)
                    if y >= 2021:
                        r = gsod.get((s['id'].replace('-', ''), iso))
                        if r is None: msgs.append('GSOD xomda yo\'q')
                        else:
                            def num(x):
                                return None if x in ('', '99.9', '9999.9', '999.9') else round((float(x) - 32) / 1.8, 1)  # GSOD: Farengeyt
                            raw = (num(r['TEMP']), num(r['MAX']), num(r['MIN']))
                            if None not in (a, mx, mn) and any(abs(x - z) > 0.16 for x, z in zip((a, mx, mn), raw) if z is not None): msgs.append('GSOD xom: %s vs %s' % ((a, mx, mn), raw))
    if not got and RNG['obhavo'][0] <= y <= RNG['obhavo'][1]:
        j = load('obhavo_%d.json' % y)
        if j:
            fileex = True
            rec = j.get(iso)
            if rec and rec.get('obhavo', {}).get('Toshkent'):
                got = True
                t = rec['obhavo']['Toshkent']
                if None not in (t.get("o'rtacha_C"), t.get('maks_C'), t.get('min_C')) and not (t['min_C'] - 0.15 <= t["o'rtacha_C"] <= t['maks_C'] + 0.15): msgs.append('Toshkent min<=o\'rt<=maks')
    if got: return msgs, 'ok'
    return msgs, ('malumot_yoq' if fileex else ('fayl_yoq' if y <= 2025 else 'diapazondan_tashqari'))

def get_rec(fname, iso, pick=None):
    j = load(fname)
    if j is None: return 'nofile', None
    r = pick(j, iso) if pick else j.get(iso)
    return ('ok' if r else 'none'), r

# ---------- asosiy aylanish ----------
d = START; n_days = 0
while d <= END:
    iso = d.isoformat(); y = d.year; mm = '%02d' % d.month; md = iso[5:]; n_days += 1
    def done(cat, st, msgs=None):
        if st == 'ok' and msgs: st = 'mos_emas'
        mark(cat, y, st, iso, '; '.join(msgs) if msgs else None)

    # kalendar
    st, r = get_rec('kalendar_%d.json' % y, iso)
    if st == 'ok': done('kalendar', 'ok', check_kalendar(d, r))
    else: done('kalendar', 'fayl_yoq' if st == 'nofile' else 'malumot_yoq')
    # osmon + musiqa
    st, r = get_rec('A_%d.json' % y, iso)
    if st == 'ok':
        if r.get('osmon'):
            ms = check_osmon(d, r['osmon'])
            kr = (load('kalendar_%d.json' % y) or {}).get(iso)
            if kr and (kr['oy_fazasi'] != r['osmon']['oy_fazasi'] or kr['oy_yoritilgan_foiz'] != r['osmon']['oy_yoritilgan_foiz']): ms.append('oy_fazasi kalendar bilan farq')
            done('osmon', 'ok', ms)
        else: done('osmon', 'malumot_yoq')
        if r.get('musiqa'): done('musiqa', 'ok', check_musiqa(d, r['musiqa']))
        else: done('musiqa', 'malumot_yoq')
    else:
        done('osmon', 'fayl_yoq' if st == 'nofile' else 'malumot_yoq'); done('musiqa', 'fayl_yoq' if st == 'nofile' else 'malumot_yoq')
    # kino
    if y <= RNG['kino'][1]:
        st, r = get_rec('kino_%d.json' % y, iso)
        f = r.get('kino_amerika') if r else None
        if f: done('kino', 'ok', check_kino(d, f))
        else: done('kino', 'fayl_yoq' if st == 'nofile' else 'malumot_yoq')
    else: done('kino', 'diapazondan_tashqari')
    # seriallar
    fn = ('seriallar_%d__%d-%s.json' % (y, y, mm)) if y >= 2015 else 'seriallar_%d.json' % y
    st, r = get_rec(fn, iso)
    if st == 'ok' and r.get('seriallar'): done('seriallar', 'ok', check_serial(d, r))
    else:
        raw = prem_raw.get(iso)
        done('seriallar', 'fayl_yoq' if st == 'nofile' else ('mos_emas' if raw else 'malumot_yoq'), ['xomda %d bor, saytda yo\'q' % len(raw)] if raw else None)
    # epizodlar
    st, r = get_rec('epizodlar_%d-%s.json' % (y, mm), iso)
    if st == 'ok': done('epizod', 'ok', check_epizod(d, r))
    else:
        raw = epi_raw.get(iso)
        done('epizod', 'fayl_yoq' if st == 'nofile' else ('mos_emas' if raw else 'malumot_yoq'), ['xomda %d bor, saytda yo\'q' % len(raw)] if raw else None)
    # oyinlar
    fn = ('oyinlar_%d__%d-%s.json' % (y, y, mm)) if y >= 2016 else 'oyinlar_%d.json' % y
    st, r = get_rec(fn, iso)
    if st == 'ok' and any((r.get("o'yinlar") or {}).values()): done('oyinlar', 'ok', check_oyin(d, r, y))
    else: done('oyinlar', 'fayl_yoq' if st == 'nofile' else 'malumot_yoq')
    # futbol (sayt qoidasi: qism + klub + intl birlashtiriladi)
    games = []; born = []; any_file = False
    if 1993 <= y <= 2025:
        j = load('futbol_%d__%d-%s.json' % (y, y, mm))
        if j is not None:
            any_file = True; rr = j.get(iso)
            if rr: games += rr.get('oyinlar') or []; born += rr.get('tugilgan_futbolchilar') or []
    if y <= 1993:
        j = load('klub_%d.json' % y)
        if j is not None:
            any_file = True; rr = j.get(iso)
            if isinstance(rr, list): games += rr
            elif rr: games += rr.get('oyinlar') or []
    if y >= 2000:
        j = load('B_futbol_%d.json' % y)
        if j is not None:
            any_file = True; rr = (j.get(iso) or {}).get('futbol')
            if rr: games += rr.get('oyinlar') or []
    if games or born: done('futbol', 'ok', check_futbol(d, games, born, None))
    else: done('futbol', 'malumot_yoq' if any_file else 'fayl_yoq')
    # vikipediya (shu aniq yil)
    ms, st = check_wiki(d, md, y)
    done('vikipediya', st, ms)
    # wikidata moda/ovqat/tibbiyot (kalendar kuni bo'yicha)
    j = load('moda_ovqat_tibbiyot_%s.json' % mm)
    if j is None: done('wikidata', 'fayl_yoq')
    else:
        rr = (j.get('kunlar') or {}).get(md)
        done('wikidata', 'ok' if rr else 'malumot_yoq')
    # ob-havo
    ms, st = check_weather(d, iso); done('obhavo', st, ms)
    d += dt.timedelta(1)

# burj nomi <-> belgi: ma'lumotdan ko'pchilik ovozi, so'ng mos kelmaganlar
for iso, b, nb, ss, mu, cy in cal_rows:
    for s in ss: burj_votes[b][s] += 1
b2s = {b: c.most_common(1)[0][0] for b, c in burj_votes.items()}
bad = 0
bj = collections.Counter()
for iso, b, nb, ss, mu, cy in cal_rows:
    okb = b2s.get(b) in ss or (nb and b2s.get(nb) in ss)
    if not okb:
        y = int(iso[:4]); res['kalendar'][y]['ok'] -= 1; res['kalendar'][y]['mos_emas'] += 1; bad += 1
        if len(ex['kalendar']) < 30: ex['kalendar'].append([iso, 'burj %s Quyosh belgisiga mos emas (%s)' % (b, sorted(ss))])
mu_votes = collections.defaultdict(collections.Counter)
for iso, b, nb, ss, mu, cy in cal_rows: mu_votes[(cy - 4) % 12][mu] += 1
mu_bad = [(k, dict(v)) for k, v in mu_votes.items() if len(v) > 1]

out = {'kunlar': n_days, 'boshlanish': START.isoformat(), 'tugash': END.isoformat(),
       'toifa_yil': {c: {str(y): dict(v) for y, v in sorted(ys.items())} for c, ys in res.items()},
       'futbol_dedup': dict(DEDUP), 'misollar': ex, 'burj_xaritasi': b2s, 'muchal_nomuvofiq': mu_bad}
json.dump(out, open(OUT, 'w'), ensure_ascii=False, indent=1)

tot = {}
for c, ys in res.items():
    t = collections.Counter()
    for v in ys.values(): t.update(v)
    tot[c] = t
print('kunlar:', n_days)
for c in ['kalendar', 'obhavo', 'osmon', 'musiqa', 'kino', 'seriallar', 'epizod', 'oyinlar', 'futbol', 'vikipediya', 'wikidata']:
    print('%-10s' % c, dict(tot[c]))
print('muchal nomuvofiq:', mu_bad); print('futbol dedup:', dict(DEDUP))
for c, l in ex.items():
    print('---', c)
    for x in l[:6]: print('  ', x)
