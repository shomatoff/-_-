#!/usr/bin/env python3
"""B guruh, 1-toifa: futbol (erkaklar xalqaro terma jamoalar o'yinlari). python3 -I build_B_futbol.py <data_dir> <out_dir>"""
import sys, csv, json, os, datetime as dt
data_dir, out_dir = sys.argv[1], sys.argv[2]
S, E = dt.date(2000,1,1), dt.date(2026,12,6)
by = {}
for r in csv.DictReader(open(os.path.join(data_dir,"results.csv"), encoding="utf-8")):
    d = dt.date.fromisoformat(r["date"])
    if S <= d <= E:
        by.setdefault(d, []).append({"uy": r["home_team"], "mehmon": r["away_team"],
            "hisob": f'{r["home_score"]}-{r["away_score"]}', "turnir": r["tournament"],
            "shahar": r["city"], "davlat": r["country"], "betaraf_maydon": r["neutral"]})
out, cov = {}, ["sana,futbol,ozbekiston"]
d = S; have = uz = n = 0
while d <= E:
    m = by.get(d, [])
    isuz = any("Uzbekistan" in (x["uy"], x["mehmon"]) for x in m)
    out.setdefault(d.year, {})[d.isoformat()] = {"futbol": {"oyinlar": m,
        "manba": "martj42/international_results (GitHub, CC0); faqat erkaklar xalqaro terma jamoalari"} if m else None}
    cov.append(f"{d},{int(bool(m))},{int(isuz)}"); have += bool(m); uz += isuz; n += 1
    d += dt.timedelta(1)
for y,v in out.items(): json.dump(v, open(os.path.join(out_dir,f"B_futbol_{y}.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=1)
open(os.path.join(out_dir,"B_futbol_coverage.csv"),"w").write("\n".join(cov)+"\n")
print(f"kunlar={n} o'yin_bor={have} o'yin_yo'q={n-have} ozbekiston_kunlari={uz}")
