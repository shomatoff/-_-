#!/usr/bin/env python3
"""Wikidata (moda, ovqat, tibbiyot): shu kuni tug'ilgan kasb egalari va shu kuni tashkil topgan tashkilotlar.
Ishlatish: python3 -I build_wikidata_C.py <wikidata.json.gz> <wiki_otd_all.json.gz> <out_dir>
Faqat aniq belgilangan kasb/industriya qoldiriladi (noaniq 'model' kasbi olinmaydi). Wikipedia OTD bilan kesishmada sana mosligi o'lchanadi."""
import sys, gzip, json, os, collections, re, unicodedata
src, otdf, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
w = json.load(gzip.open(src, "rt")); otd = json.load(gzip.open(otdf, "rt"))
KEEP = {"moda": {"people": ("fashion designer", "make-up artist"), "orgs": ("fashion house", "cosmetics industry")},
        "ovqat": {"people": ("chef", "restaurateur"), "orgs": ("food industry",)},
        "tibbiyot": {"people": ("physician", "nurse", "surgeon"), "orgs": ()}}
SRC = "Wikidata (CC0), jamoa tahriri; sitelinks bo'yicha mashhurlik filtri"
def norm(s): return re.sub(r"[^a-z ]", "", unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()).strip()
otdb = {}
for md_, v_ in otd.items():
    for e_ in v_["births"]:
        for t_ in e_["p"]: otdb.setdefault(norm(t_), []).append(f"{e_['y']}-{md_}")
nomuv = []
cal = collections.defaultdict(lambda: collections.defaultdict(lambda: {"tug'ilganlar": [], "tashkil_topganlar": []}))
stat = collections.Counter(); seen = set()
# Wikidata'da bir odamning bir nechta tug'ilgan sanasi bo'lsa (ziddiyat), sana ishonchsiz: chiqarib tashlanadi va alohida ro'yxatga yoziladi.
_dates = collections.defaultdict(set)
for _k in ("moda_odamlar", "ovqat_odamlar", "tibbiyot_odamlar"):
    for _r in w[_k]: _dates[_r["id"]].add(_r["d"])
ZID = {i: sorted(d) for i, d in _dates.items() if len(d) > 1}
zid_chiq = []
def add(cat, kind, r):
    key = (cat, kind, r["id"])
    if kind == "tug'ilganlar" and r["id"] in ZID:
        if key not in seen: seen.add(key); zid_chiq.append({"nomi": r["n"], "wikidata": r["id"], "sanalar": ZID[r["id"]], "kategoriya": cat}); stat[(cat, "ziddiyatli_sana_chiqarilgan")] += 1
        return
    if key in seen: return
    seen.add(key); y, m, d = r["d"].split("-")
    tasdiq = "bitta_manba (Wikidata)"
    if kind == "tug'ilganlar" and norm(r["n"]) in otdb:
        if r["d"] in otdb[norm(r["n"])]: tasdiq = "ikki_manba (Wikidata + Vikipediya)"
        else:
            nomuv.append({"nomi": r["n"], "wikidata_sana": r["d"], "vikipediya_sanalari": otdb[norm(r["n"])], "wikidata": r["id"], "kategoriya": cat}); stat[(cat, "nomuvofiq_chiqarilgan")] += 1; return
    cal[f"{m}-{d}"][cat][kind].append({"nomi": r["n"], "yil": int(y), "kasb_yoki_industriya": r["t"], "wikidata": r["id"], "sitelinks": r["sl"], "tasdiq": tasdiq}); stat[(cat, kind)] += 1
people_src = {"moda": "moda_odamlar", "ovqat": "ovqat_odamlar", "tibbiyot": "tibbiyot_odamlar"}
orgs_src = {"moda": ["moda_brendlar"], "ovqat": ["ovqat_brendlar", "restoranlar"], "tibbiyot": []}
for cat, k in KEEP.items():
    for r in w[people_src[cat]]:
        t = (r["t"] or "").split("|")
        if any(x in k["people"] for x in t): add(cat, "tug'ilganlar", r)
    for s in orgs_src[cat]:
        for r in w[s]:
            t = (r["t"] or "").split("|") if s != "restoranlar" else ["restaurant"]
            if s == "restoranlar" or any(x in k["orgs"] for x in t):
                if s == "restoranlar": r = {**r, "t": "restaurant"}
                add(cat, "tashkil_topganlar", r)
months = collections.defaultdict(dict)
for md in sorted(cal):
    for c in cal[md]:
        for kind in cal[md][c]: cal[md][c][kind].sort(key=lambda e: -e["sitelinks"])
    months[md[:2]][md] = {c: v for c, v in cal[md].items()}
for m, v in months.items(): json.dump({"manba": SRC, "kunlar": v}, open(os.path.join(out, f"moda_ovqat_tibbiyot_{m}.json"), "w"), ensure_ascii=False, separators=(",", ":"))
json.dump(nomuv, open(os.path.join(out, "nomuvofiq_sanalar_qolda_tekshirish.json"), "w"), ensure_ascii=False, indent=0)
json.dump(zid_chiq, open(os.path.join(out, "ziddiyatli_tugilgan_sanalar.json"), "w"), ensure_ascii=False, indent=0)
two = sum(1 for md in cal for c in cal[md] for e in cal[md][c]["tug'ilganlar"] if e["tasdiq"].startswith("ikki"))
one = sum(1 for md in cal for c in cal[md] for e in cal[md][c]["tug'ilganlar"] if e["tasdiq"].startswith("bitta"))
ok, bad, bads = two, len(nomuv), [(x["nomi"], x["wikidata_sana"], x["vikipediya_sanalari"][:2]) for x in nomuv[:8]]
log = {"yozuvlar": {f"{c}/{k}": n for (c, k), n in stat.items()}, "OTD_bilan_kesishma": ok + bad, "sana_mos(ikki_manba)": ok, "sana_mos_emas(chiqarilgan)": bad, "faqat_bitta_manba(tug'ilganlar)": one, "mos_emas_namuna": bads,
       "kalendar_kunlar_ma'lumotli": len(cal)}
json.dump(log, open(os.path.join(out, "moda_ovqat_tibbiyot_build_log.json"), "w"), ensure_ascii=False, indent=1); print(json.dumps(log, ensure_ascii=False))
