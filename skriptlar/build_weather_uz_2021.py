#!/usr/bin/env python3
"""NOAA GSOD 2021-2025 (brauzer orqali NCEI'dan olingan, kompakt CSV) -> kunlik JSON, 2000-2020 formati bilan bir xil.
Ishlatish: python3 -I build_weather_uz_2021.py <weather_uz_2021_2025_v2.csv.gz> <uz_stansiyalar_royxati.csv> <out_dir>"""
import sys, gzip, csv, json, os, collections
src, stf, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
st = {}
for r in csv.DictReader(open(stf, encoding="utf-8")):
    st[r.get("STNID") or r.get("id")] = r
def f2c(x): return round((x - 32) * 5 / 9, 1)
def num(s, miss):
    try:
        v = float(s); return None if v >= miss else v
    except ValueError: return None
by = collections.defaultdict(lambda: collections.defaultdict(list)); n = 0; names = {}
rows = gzip.open(src, "rt").read().strip().split("\n")
hdr = rows[0].split("|"); ix = {h: i for i, h in enumerate(hdr)}
for line in rows[1:]:
    c = line.split("|"); sid = c[ix["STATION"]]; sid = sid[:6] + "-" + sid[6:]
    d = c[ix["DATE"]]
    t, mx, mn = num(c[ix["TEMP"]], 9999), num(c[ix["MAX"]], 9999), num(c[ix["MIN"]], 9999)
    pr = num(c[ix["PRCP"]], 99.99); pa = c[ix["PRCPA"]]
    meta = st.get(sid, {})
    by[d[:4]][d].append({"stansiya": meta.get("NAME", sid).title() if meta else sid, "id": sid,
        "kenglik": float(meta["LAT"]) if meta.get("LAT") else None, "uzunlik": float(meta["LON"]) if meta.get("LON") else None,
        "o'rtacha_C": f2c(t) if t is not None else None, "maks_C": f2c(mx) if mx is not None else None, "min_C": f2c(mn) if mn is not None else None,
        "yogin_mm": round(pr * 25.4, 1) if (pr is not None and pa != "I") else None})
    n += 1
M = "NOAA NCEI GSOD (global-summary-of-the-day, AQSh hukumati, jamoat mulki), 2021-2025; stansiyalar ro'yxati NOAA ISD"
for y, v in by.items():
    json.dump({"manba": M, "kunlar": dict(sorted(v.items()))}, open(os.path.join(out, f"obhavo_uzbekiston_{y}.json"), "w"), ensure_ascii=False, separators=(",", ":"))
tot = sum(len(v) for v in by.values())
print("qatorlar", n, "kunlar", tot, {y: len(v) for y, v in by.items()}, "stansiya/kun o'rtacha", round(n / tot, 1))
