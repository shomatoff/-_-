#!/usr/bin/env python3
"""Avtomobillar (hozircha Formula 1): har kun uchun poygalar, g'oliblar, tug'ilgan va vafot etgan haydovchilar.
Ishlatish: python3 -I build_cars.py <f1db-csv papka> <out>   Manba: F1DB (CC BY 4.0). Hech narsa to'ldirilmaydi."""
import sys, csv, json, os, collections, datetime as dt
src, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True)
rd = lambda n: list(csv.DictReader(open(os.path.join(src, f"f1db-{n}.csv"), encoding="utf-8")))
drivers = {r["id"]: r for r in rd("drivers")}
cons = {r["id"]: r["name"] for r in rd("constructors")}
circ = {r["id"]: r for r in rd("circuits")}
gps = {r["id"]: r["fullName"] for r in rd("grands-prix")}
races = {r["id"]: r for r in rd("races")}
res = collections.defaultdict(list)
for r in rd("races-race-results"): res[r["raceId"]].append(r)
fl = {r["raceId"]: r for r in rd("races-fastest-laps") if r["positionNumber"] == "1"}
pole = {}
for r in rd("races-qualifying-results"):
    if r["positionNumber"] == "1": pole[r["raceId"]] = r
for r in rd("races-starting-grid-positions"):
    if r.get("positionNumber") == "1" and r["raceId"] not in pole: pole[r["raceId"]] = r
dn = lambda i: drivers[i]["name"] if i in drivers else i
by = collections.defaultdict(lambda: {"poygalar": [], "tug'ilgan_haydovchilar": [], "vafot_etgan_haydovchilar": []})
for rid, r in races.items():
    d = dt.date.fromisoformat(r["date"])
    rows = sorted(res.get(rid, []), key=lambda x: int(x["positionDisplayOrder"] or 999))
    win = next((x for x in rows if x["positionNumber"] == "1"), None)
    c = circ.get(r["circuitId"], {})
    e = {"mavsum": int(r["year"]), "bosqich": int(r["round"]), "nomi": r["officialName"], "gran_pri": gps.get(r["grandPrixId"]),
         "trassa": c.get("fullName"), "joy": c.get("placeName"), "davlat_id": c.get("countryId"),
         "boshlanish_soati_UTC": r["time"] or None,
         "g'olib": dn(win["driverId"]) if win else None, "g'olib_jamoa": cons.get(win["constructorId"]) if win else None,
         "podium": [dn(x["driverId"]) for x in rows[:3]] if rows else None,
         "pole": dn(pole[rid]["driverId"]) if rid in pole else None,
         "eng_tez_aylanish": dn(fl[rid]["driverId"]) if rid in fl else None,
         "natija_bor": bool(rows),
         "haydovchilar_chempionligi_hal_bo'ldi": r["driversChampionshipDecider"] == "true",
         "konstruktorlar_chempionligi_hal_bo'ldi": r["constructorsChampionshipDecider"] == "true"}
    by[d]["poygalar"].append(e)
for i, r in drivers.items():
    for key, f in (("tug'ilgan_haydovchilar", "dateOfBirth"), ("vafot_etgan_haydovchilar", "dateOfDeath")):
        if r[f]:
            d = dt.date.fromisoformat(r[f])
            e = {"ism": r["name"], "to'liq_ism": r["fullName"], "tug'ilgan_joy": r["placeOfBirth"] or None, "davlat_id": r["nationalityCountryId"],
                 "poyga_yutuqlari": int(r["totalRaceWins"] or 0), "chempionlik": int(r["totalChampionshipWins"] or 0),
                 "poygalar_soni": int(r["totalRaceStarts"] or 0)}
            if key == "vafot_etgan_haydovchilar" and r["dateOfBirth"]:
                b = dt.date.fromisoformat(r["dateOfBirth"]); e["yoshi"] = d.year - b.year - ((d.month, d.day) < (b.month, b.day))
            by[d][key].append(e)
SRC = "F1DB (github.com/f1db/f1db), CC BY 4.0, 2026-12-06 nusxa; muallif: F1DB hissadorlari"
years = collections.defaultdict(dict); cov = ["sana,poyga,tugilgan,vafot,jami"]
d0, d1 = dt.date(1950, 1, 1), dt.date(2026, 12, 6); d = d0; has = 0
while d <= d1:
    v = by.get(d); p = len(v["poygalar"]) if v else 0; b = len(v["tug'ilgan_haydovchilar"]) if v else 0; o = len(v["vafot_etgan_haydovchilar"]) if v else 0
    if p + b + o: has += 1; years[d.year][d.isoformat()] = {**v, "manba": SRC}
    cov.append(f"{d},{p},{b},{o},{p+b+o}"); d += dt.timedelta(1)
# tug'ilgan va vafot kunlari 1950 dan oldin ham bo'lishi mumkin (haydovchilar)
for d, v in sorted(by.items()):
    if d < d0: years[d.year][d.isoformat()] = {**v, "manba": SRC}
for y, v in years.items():
    json.dump(v, open(os.path.join(out, f"avto_F1_{y}.json"), "w"), ensure_ascii=False, separators=(",", ":"))
open(os.path.join(out, "avto_F1_coverage.csv"), "w").write("\n".join(cov) + "\n")
# oy-kun bo'yicha qamrov
md = collections.defaultdict(int)
for d, v in by.items():
    md[(d.month, d.day)] += len(v["poygalar"]) + len(v["tug'ilgan_haydovchilar"]) + len(v["vafot_etgan_haydovchilar"])
miss = [f"{m:02d}-{dd:02d}" for m in range(1, 13) for dd in range(1, 32) if (m, dd) not in md and not (m in (4, 6, 9, 11) and dd == 31) and not (m == 2 and dd > 29)]
json.dump({"kunlar_1950_2026": (d1 - d0).days + 1, "kunlar_malumotli": has, "poygalar": len(races), "haydovchilar": len(drivers),
           "tug'ilgan_kuni_bor": sum(1 for r in drivers.values() if r["dateOfBirth"]), "vafot_kuni_bor": sum(1 for r in drivers.values() if r["dateOfDeath"]),
           "oy_kunlar_bosh": miss}, open(os.path.join(out, "avto_build_log.json"), "w"), ensure_ascii=False, indent=1)
print(has, len(races), len(miss), miss[:20])
