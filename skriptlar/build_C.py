#!/usr/bin/env python3
"""C guruh: salomatlik (COVID kunlik, OWID/JHU) va oila (AQSh tug'ilishlar kuniga + eng ko'p berilgan ismlar).
Ishlatish: python3 -I build_C.py <owid_dir> <fte_births_dir> <hadley_names_csv> <out_dir>   Hech narsa to'ldirilmaydi."""
import sys, csv, json, os, collections, datetime as dt, statistics
owid, births, names, out = sys.argv[1:5]; os.makedirs(out, exist_ok=True)
f = lambda x: float(x) if x not in ("", None) else None
# ---------- SALOMATLIK: COVID ----------
old = {}
for r in csv.DictReader(open(os.path.join(owid, "owid-covid-data-old.csv"))):
    if r["location"] in ("World", "Uzbekistan"):
        old[(r["location"], r["date"])] = r
new = {}
for r in csv.DictReader(open(os.path.join(owid, "owid-covid-data.csv"))):
    if r["location"] in ("World", "Uzbekistan"):
        new[(r["location"], r["date"])] = r
S1 = "Our World in Data / Johns Hopkins CSSE (owid-covid-data-old.csv), kunlik, 2023-03-07 gacha; CC BY 4.0"
S2 = "Our World in Data / WHO (owid-covid-data.csv), haftalik hisobotlar, 2024-08-04 gacha; CC BY 4.0"
health = collections.defaultdict(dict); n_old = n_new = 0
for (loc, d), r in sorted(old.items(), key=lambda kv: kv[0][1]):
    if f(r["new_cases"]) is None and f(r["new_deaths"]) is None: continue
    health[d][loc] = {"yangi_holat": f(r["new_cases"]), "yangi_vafot": f(r["new_deaths"]), "jami_holat": f(r["total_cases"]),
                      "jami_vafot": f(r["total_deaths"]), "turi": "kunlik (JHU)"}
    n_old += 1
# yangi fayl: faqat eski fayl tugagandan keyingi sanalar (haftalik hisobotlar, kunlik emas)
for (loc, d), r in sorted(new.items(), key=lambda kv: kv[0][1]):
    if d <= "2023-03-07" or f(r["new_cases"]) is None: continue
    health[d][loc] = {"yangi_holat_haftalik": f(r["new_cases"]) if f(r["new_cases"]) else None,
                      "yangi_holat_kunlik_o'rtacha_7kun": f(r["new_cases_smoothed"]),
                      "yangi_vafot_kunlik_o'rtacha_7kun": f(r["new_deaths_smoothed"]),
                      "jami_holat": f(r["total_cases"]), "jami_vafot": f(r["total_deaths"]), "turi": "haftalik hisobotdan 7 kunlik o'rtacha (WHO)"}
    n_new += 1
by_y = collections.defaultdict(dict)
for d, v in sorted(health.items()):
    by_y[d[:4]][d] = {"dunyo": v.get("World"), "o'zbekiston": v.get("Uzbekistan"), "manba": [S1, S2], "izoh": "COVID-19 pandemiyasi. Faqat shu davr kunlari bor."}
for y, v in by_y.items(): json.dump(v, open(os.path.join(out, f"salomatlik_COVID_{y}.json"), "w"), ensure_ascii=False, separators=(",", ":"))
# ---------- OILA: tug'ilishlar ----------
cdc = {}; ssa = {}
for fn, dst in (("US_births_1994-2003_CDC_NCHS.csv", cdc), ("US_births_2000-2014_SSA.csv", ssa)):
    for r in csv.DictReader(open(os.path.join(births, fn))):
        dst[dt.date(int(r["year"]), int(r["month"]), int(r["date_of_month"]))] = int(r["births"])
allb = {}
for d in set(cdc) | set(ssa):
    allb[d] = {"CDC_NCHS": cdc.get(d), "SSA": ssa.get(d)}
# oy-kun bo'yicha o'rtacha (SSA 2000-2014 bo'lsa SSA, aks holda CDC); 29-fevral alohida
md = collections.defaultdict(list)
for d, v in allb.items():
    md[(d.month, d.day)].append(v["SSA"] if v["SSA"] is not None else v["CDC_NCHS"])
avg = {k: statistics.mean(v) for k, v in md.items()}
rank = {k: i + 1 for i, (k, _) in enumerate(sorted(avg.items(), key=lambda kv: -kv[1]))}
stat = []
for k in sorted(avg):
    stat.append({"oy": k[0], "kun": k[1], "o'rtacha_tug'ilish_AQSh": round(avg[k]), "o'rin_366_dan(1=eng_ko'p)": rank[k], "yillar_soni": len(md[k])})
json.dump(stat, open(os.path.join(out, "oila_oy_kun_statistikasi.json"), "w"), ensure_ascii=False, indent=0)
SB = "FiveThirtyEight/data births (CC BY 4.0): CDC NCHS 1994-2003 va AQSh Ijtimoiy Sug'urta Boshqarmasi (SSA) 2000-2014. Faqat AQSh."
yb = collections.defaultdict(dict)
for d in sorted(allb):
    v = allb[d]; ref = v["SSA"] if v["SSA"] is not None else v["CDC_NCHS"]
    yb[d.year][d.isoformat()] = {"tug'ilishlar_AQSh": {"SSA": v["SSA"], "CDC_NCHS": v["CDC_NCHS"]},
        "oy_kun_o'rtachasidan_foiz_farq": round((ref / avg[(d.month, d.day)] - 1) * 100, 1),
        "oy_kun_o'rni_366_dan": rank[(d.month, d.day)], "manba": SB}
for y, v in yb.items(): json.dump(v, open(os.path.join(out, f"oila_tugilishlar_{y}.json"), "w"), ensure_ascii=False, separators=(",", ":"))
# ---------- OILA: ismlar ----------
nm = collections.defaultdict(lambda: {"boy": [], "girl": []})
for r in csv.DictReader(open(names)):
    nm[int(r["year"])][r["sex"]].append((r["name"], float(r["percent"])))
res = {}
for y in sorted(nm):
    res[y] = {"o'g'il_bolalar_top10": [{"ism": n, "foiz": round(p * 100, 2)} for n, p in sorted(nm[y]["boy"], key=lambda t: -t[1])[:10]],
              "qizlar_top10": [{"ism": n, "foiz": round(p * 100, 2)} for n, p in sorted(nm[y]["girl"], key=lambda t: -t[1])[:10]],
              "manba": "hadley/data-baby-names (AQSh Ijtimoiy Sug'urta Boshqarmasi ma'lumotlari), faqat AQSh; foiz = shu yilda tug'ilgan shu jinsdagi bolalarning necha foizi"}
json.dump(res, open(os.path.join(out, "oila_ismlar_yil_boyicha_1880_2008.json"), "w"), ensure_ascii=False, indent=0)
# qamrov
d0, d1 = dt.date(2000, 1, 1), dt.date(2026, 12, 6); d = d0; cov = ["sana,covid,tugilish"]; c_h = c_b = 0
while d <= d1:
    h = int(d.isoformat() in health); b = int(d in allb); c_h += h; c_b += b; cov.append(f"{d},{h},{b}"); d += dt.timedelta(1)
open(os.path.join(out, "C_qamrov_2000_2026.csv"), "w").write("\n".join(cov) + "\n")
json.dump({"covid_kunlar_jami(1.kunlik+2.haftalik)": len(health), "covid_kunlik_JHU_qatorlar": n_old, "covid_haftalik_qatorlar": n_new,
           "tugilish_kunlar": len(allb), "tugilish_oy_kun": len(avg), "ismlar_yillar": [min(res), max(res)],
           "kunlar_2000_2026": (d1 - d0).days + 1, "covid_2000_2026": c_h, "tugilish_2000_2026": c_b},
          open(os.path.join(out, "C_build_log.json"), "w"), ensure_ascii=False, indent=1)
print(open(os.path.join(out, "C_build_log.json")).read())
top = sorted(avg.items(), key=lambda kv: -kv[1])
print("eng_kop", [(k, round(a)) for k, a in top[:4]], "eng_kam", [(k, round(a)) for k, a in top[-4:]])
