#!/usr/bin/env python3
"""TVmaze seriallar premyera sanalari (kun aniqligi) -> kun bo'yicha fayllar. Koreya serial ro'yxati alohida.
Ishlatish: python3 -I build_tv.py <tvmaze.json.gz> <out_dir>   Manba: TVmaze (CC BY-SA 4.0)."""
import sys, gzip, json, os, collections, datetime as dt
src, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True)
rows = json.load(gzip.open(src, "rt"))
SRC = "TVmaze.com (api.tvmaze.com/shows), CC BY-SA 4.0"
by = collections.defaultdict(list); skip = collections.Counter(); kr = []
for s in rows:
    p = s.get("pr")
    if not p: skip["premyera_sanasi_yo'q"] += 1; continue
    try: d = dt.date.fromisoformat(p)
    except ValueError: skip["sana_xato"] += 1; continue
    net = s.get("nw") or s.get("wc") or {}
    e = {"nomi": s["n"], "turi": s.get("ty"), "til": s.get("l"), "janrlar": s.get("g") or None, "holati": s.get("st"),
         "tugagan_sana": s.get("en"), "kanal": net.get("n"), "kanal_davlat": net.get("c"), "reyting": s.get("rt"), "davomiyligi_daqiqa": s.get("rn"),
         "imdb_id": s.get("im"), "tvmaze_id": s["id"]}
    by[d].append(e)
    if s.get("l") == "Korean" or net.get("c") == "KR": kr.append({**e, "premyera": p})
for d in by: by[d].sort(key=lambda e: (-(e["reyting"] or 0), e["nomi"]))
yrs = collections.defaultdict(dict)
for d, v in sorted(by.items()): yrs[d.year][d.isoformat()] = {"jami": len(v), "seriallar": v, "manba": SRC}
for y, v in yrs.items(): json.dump(v, open(os.path.join(out, f"seriallar_{y}.json"), "w"), ensure_ascii=False, separators=(",", ":"))
kr.sort(key=lambda e: e["premyera"]); json.dump(kr, open(os.path.join(out, "seriallar_koreya.json"), "w"), ensure_ascii=False, separators=(",", ":"))
d0, d1 = dt.date(2000, 1, 1), dt.date(2026, 12, 6); c = tot = 0; d = d0
cov = ["sana,soni"]
while d <= d1: n = len(by.get(d, [])); c += n > 0; tot += 1; cov.append(f"{d},{n}"); d += dt.timedelta(1)
open(os.path.join(out, "seriallar_coverage_2000_2026.csv"), "w").write("\n".join(cov) + "\n")
md = {(d.month, d.day) for d in by if d.year >= 1980}
log = {"seriallar_jami": len(rows), "premyera_kuni_bor": sum(len(v) for v in by.values()), "o'tkazilgan": dict(skip),
       "2000_2026_kunlar_seriali_bor": c, "2000_2026_jami_kunlar": tot, "oy_kun_366_dan_(1980+)": len(md), "koreya_seriallar": len(kr)}
json.dump(log, open(os.path.join(out, "seriallar_build_log.json"), "w"), ensure_ascii=False, indent=1); print(log)
