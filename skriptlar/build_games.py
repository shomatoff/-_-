#!/usr/bin/env python3
"""O'yinlar: har kun uchun shu kuni chiqqan o'yinlar. Ishlatish: python3 -I build_games.py <steamdb.min.json.gz> <game-db content dir> <out>
Faqat kun aniqligidagi sanalar. Oy/yil aniqligidagilar alohida CSV. Hech narsa to'ldirilmaydi."""
import sys, gzip, json, glob, os, csv, datetime as dt, collections
src, cdir, out = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
START, END = dt.date(1971,1,1), dt.date(2026,12,6)
rows = json.load(gzip.open(src))
by = collections.defaultdict(lambda: {"pc_steam": [], "konsol_AQSh": []})
skipped = collections.Counter()
for r in rows:
    rd = r.get("release_date")
    if not rd or r.get("release_precision") != "day":
        skipped["kun_aniqligi_yoq"] += 1; continue
    try: d = dt.date.fromisoformat(rd)
    except ValueError: skipped["sana_noto'g'ri"] += 1; continue
    if not (START <= d <= END):
        skipped["oraliqdan_tashqari(kelajak/xato)"] += 1; continue
    e = {"nomi": r["name"], "steam_appid": r.get("steam_appid"),
         "ishlab_chiqaruvchi": r.get("developers") or None, "nashriyotchi": r.get("publishers") or None,
         "janrlar": r.get("genres") or None, "platforma": r.get("platforms") or None,
         "sharhlar_soni": r.get("steam_reviews_count"), "ijobiy_sharh_foiz": r.get("steam_reviews_percent"),
         "metacritic": r.get("metacritic_score"),
         "erta_kirish_sanasi": r.get("early_access_date"),
         "do'kon_sanasi": r.get("store_release_date") if r.get("store_release_date") != rd else None}
    by[d]["pc_steam"].append(e)
# konsol (NES/SNES/GB/Genesis/TG16/TG-CD, AQSh)
month_only = []
for f in glob.glob(os.path.join(cdir, "platforms/*/*/*/index.json")):
    p = f.split("/"); region, plat, comp = p[-2], p[-3], p[-4]
    d = json.load(open(f))
    for k, v in d.get("games", {}).items():
        rel = v.get("released", {})
        if "day" in rel:
            dd = dt.date(rel["year"], rel["month"], rel["day"])
            by[dd]["konsol_AQSh"].append({"nomi": v["name"], "konsol": plat, "firma": comp, "nashriyotchi": v.get("publisher"),
                "ishlab_chiqaruvchi": v.get("developers")})
        else:
            month_only.append([v["name"], plat, region, rel.get("year"), rel.get("month"), v.get("publisher")])
for dd in by:
    by[dd]["pc_steam"].sort(key=lambda e: -(e["sharhlar_soni"] or 0))
SRC = {"pc_steam": "leinstay/steamdb (Game Gauntlets, Steam/GOG/IGDB/Metacritic birlashmasi), 2026-12-05 nusxa; GPL-3.0 repo, ma'lumot huquqi tekshirilmagan",
       "konsol_AQSh": "jasonsperske/game-db (MIT), faqat Shimoliy Amerika, NES/SNES/GB/Genesis/TG16/TG-CD"}
years = collections.defaultdict(dict); cov = ["sana,steam_soni,konsol_soni,jami"]
d = START; has = 0
while d <= END:
    v = by.get(d); s = len(v["pc_steam"]) if v else 0; c = len(v["konsol_AQSh"]) if v else 0
    if s + c: has += 1
    if v and s + c:
        years[d.year][d.isoformat()] = {"jami": s + c, "o'yinlar": v, "manba": SRC}
    cov.append(f"{d},{s},{c},{s+c}"); d += dt.timedelta(1)
for y, v in years.items():
    json.dump(v, open(os.path.join(out, f"oyinlar_{y}.json"), "w"), ensure_ascii=False, separators=(",", ":"))
open(os.path.join(out, "oyinlar_coverage.csv"), "w").write("\n".join(cov) + "\n")
with open(os.path.join(out, "oyinlar_konsol_faqat_oy_yoki_yil.csv"), "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["nomi","konsol","hudud","yil","oy","nashriyotchi"]); w.writerows(sorted(month_only, key=lambda r:(r[3] or 0, r[4] or 0, r[0])))
json.dump({"kunlar_jami": (END-START).days+1, "kunlar_oyinli": has, "o'tkazib_yuborilgan_Steam": dict(skipped),
           "konsol_oy_yoki_yil": len(month_only)}, open(os.path.join(out, "oyinlar_build_log.json"), "w"), ensure_ascii=False, indent=1)
print((END-START).days+1, has, dict(skipped), len(month_only))
