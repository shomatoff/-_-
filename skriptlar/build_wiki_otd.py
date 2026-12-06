#!/usr/bin/env python3
"""Vikipediya "On this day" (inglizcha, REST feed) -> kalendar kuni bo'yicha fayllar + aniq yil bo'yicha indeks.
Ishlatish: python3 -I build_wiki_otd.py <otd.json.gz> <out_dir>. Hech narsa to'ldirilmaydi; matn o'zgartirilmaydi (inglizcha, CC BY-SA 4.0)."""
import sys, gzip, json, os, collections, datetime as dt
src, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True)
d = json.load(gzip.open(src, "rt"))
SRC = "Wikipedia 'On this day' (en.wikipedia.org REST feed), CC BY-SA 4.0; matn inglizcha, o'zgartirilmagan"
months = collections.defaultdict(dict); n = collections.Counter(); empty = []
for md in sorted(d):
    v = d[md]; m = md[:2]
    rec = {k: v.get(k, []) for k in ("events", "births", "deaths", "holidays", "selected")}
    for k, lst in rec.items(): n[k] += len(lst)
    if not any(rec.values()): empty.append(md)
    months[m][md] = {"hodisalar": [{"yil": e["y"], "matn": e["t"], "sahifalar": e["p"]} for e in rec["events"]],
                     "tug'ilganlar": [{"yil": e["y"], "matn": e["t"], "sahifalar": e["p"]} for e in rec["births"]],
                     "vafot_etganlar": [{"yil": e["y"], "matn": e["t"], "sahifalar": e["p"]} for e in rec["deaths"]],
                     "bayramlar": [{"matn": e["t"], "sahifalar": e["p"]} for e in rec["holidays"]],
                     "tanlangan": [{"yil": e["y"], "matn": e["t"], "sahifalar": e["p"]} for e in rec["selected"]],
                     "manba": SRC}
for m, v in months.items(): json.dump(v, open(os.path.join(out, f"shu_kuni_{m}.json"), "w"), ensure_ascii=False, separators=(",", ":"))
# 2000-2026 aniq sanali hodisalar (yil == shu yil)
exact = collections.defaultdict(dict); cov = ["sana,hodisa,tugilgan,vafot"]
for md, v in d.items():
    mm, dd = int(md[:2]), int(md[3:])
    for y in range(1900, 2027):
        try: dt.date(y, mm, dd)
        except ValueError: continue
        ev = [e for e in v["events"] if e["y"] == y]; br = [e for e in v["births"] if e["y"] == y]; de = [e for e in v["deaths"] if e["y"] == y]
        if ev or br or de:
            exact[y][f"{y}-{md}"] = {"hodisalar": ev, "tug'ilganlar": br, "vafot_etganlar": de, "manba": SRC}
for y, v in exact.items(): json.dump(dict(sorted(v.items())), open(os.path.join(out, f"aniq_sana_{y}.json"), "w"), ensure_ascii=False, separators=(",", ":"))
c = 0; tot = 0; d0 = dt.date(2000, 1, 1)
while d0 <= dt.date(2026, 12, 6):
    tot += 1; c += d0.isoformat() in exact.get(d0.year, {}); d0 += dt.timedelta(1)
yr = sorted((y for y in exact if 2000 <= y <= 2026))
log = {"kalendar_kunlar": len(d), "jami": dict(n), "bo'sh_kalendar_kunlar": empty,
       "2000_2026_aniq_sanali_kunlar": c, "2000_2026_jami_kunlar": tot, "eng_oxirgi_aniq_yil": max(exact) if exact else None,
       "2000_2026_yillar_bo'yicha": {y: len(exact[y]) for y in yr}}
json.dump(log, open(os.path.join(out, "shu_kuni_build_log.json"), "w"), ensure_ascii=False, indent=1)
print(json.dumps(log, ensure_ascii=False)[:1500])
