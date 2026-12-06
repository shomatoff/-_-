#!/usr/bin/env python3
"""Kalendar ma'lumoti har sana uchun (1900-01-01 .. 2026-12-06): hafta kuni, burj (tropik), muchal (Xitoy yangi yiliga ko'ra),
hijriy sana (1924+), oy fazasi, bayramlar (2000+). Hammasi HISOB (astronomy-engine, hijridate), uydirma emas.
Ishlatish: python3 -I build_kalendar.py <out_dir>"""
import sys, os, json, datetime as dt, bisect
import astronomy as A
from hijridate import Gregorian
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
START, END = dt.date(1900, 1, 1), dt.date(2026, 12, 6)
UZ = dt.timedelta(hours=5)
def utc(t): return t.Utc()  # naive datetime UTC
def mk(d, hh=0):  # naive UTC datetime -> Time
    return A.Time.Make(d.year, d.month, d.day, d.hour, d.minute, d.second)
WD = ["Dushanba", "Seshanba", "Chorshanba", "Payshanba", "Juma", "Shanba", "Yakshanba"]
BURJ = [("Hamal", "Qo'y", "Aries"), ("Savr", "Buzoq", "Taurus"), ("Javzo", "Egizaklar", "Gemini"), ("Saraton", "Qisqichbaqa", "Cancer"),
        ("Asad", "Sher", "Leo"), ("Sunbula", "Parizod", "Virgo"), ("Mezon", "Tarozi", "Libra"), ("Aqrab", "Chayon", "Scorpio"),
        ("Qavs", "O'q otuvchi", "Sagittarius"), ("Jaddiy", "Echkiemar", "Capricorn"), ("Dalv", "Qovg'a", "Aquarius"), ("Hut", "Baliq", "Pisces")]
HMON = ["Muharram", "Safar", "Rabiul avval", "Rabiul oxir", "Jumodul avval", "Jumodul oxir", "Rajab", "Sha'bon", "Ramazon", "Shavvol", "Zulqa'da", "Zulhijja"]
MUCHAL = ["Sichqon", "Sigir", "Yo'lbars", "Quyon", "Ajdaho", "Ilon", "Ot", "Qo'y", "Maymun", "Tovuq", "It", "Cho'chqa"]
ELEM = ["Metall", "Metall", "Suv", "Suv", "Yog'och", "Yog'och", "Olov", "Olov", "Tuproq", "Tuproq"]
PH = [(0, "Yangi oy"), (45, "O'sayotgan o'roq"), (90, "Birinchi chorak"), (135, "O'sayotgan oy (to'lishga yaqin)"), (180, "To'lin oy"),
      (225, "Kamayayotgan oy (to'lindan keyin)"), (270, "Oxirgi chorak"), (315, "Kamayayotgan o'roq"), (360, "Yangi oy")]
def phname(a): return min(PH, key=lambda p: min(abs(a - p[0]), 360 - abs(a - p[0])))[1]
# --- burj kirish vaqtlari (UTC) ---
ing = []  # (datetime UTC, sign index kirilgan)
t = A.Time.Make(1899, 12, 1, 0, 0, 0)
for y in range(1899, 2028):
    for k in range(12):
        lon = k * 30
        tt = A.SearchSunLongitude(lon, A.Time.Make(y, 1, 1, 0, 0, 0), 400)
        # har yil uchun har uzunlik bir marta; yil ichiga tushganini olamiz
        d = utc(tt)
        if d.year == y: ing.append((d, k))
ing.sort(); ing_t = [x[0] for x in ing]
def burj_for(day):
    s = dt.datetime(day.year, day.month, day.day) - UZ; e = s + dt.timedelta(days=1)
    i0 = bisect.bisect_right(ing_t, s) - 1; i1 = bisect.bisect_left(ing_t, e) - 1
    cur = ing[i0][1]
    r = {"burj": BURJ[cur][0], "burj_uzbekcha": BURJ[cur][1], "burj_inglizcha": BURJ[cur][2]}
    if bisect.bisect_left(ing_t, e) - bisect.bisect_right(ing_t, s) > 0:  # shu mahalliy (UTC+5) kunda kirish bo'ldi
        j = bisect.bisect_right(ing_t, s); when = ing[j][0] + UZ; prev = ing[j - 1][1]; new = ing[j][1]
        r = {"burj": BURJ[prev][0], "burj_uzbekcha": BURJ[prev][1], "burj_inglizcha": BURJ[prev][2], "chegara_kuni": True,
             "kirish_vaqti_UTC+5": when.strftime("%H:%M"),
             "izoh": f"Kirish vaqtigacha tug'ilganlar: {BURJ[prev][0]}. Undan keyin: {BURJ[new][0]}.",
             "keyingi_burj": BURJ[new][0], "keyingi_burj_uzbekcha": BURJ[new][1], "keyingi_burj_inglizcha": BURJ[new][2]}
    return r
# --- Xitoy yangi yili ---
def cst(dtu, year):  # UTC datetime -> mahalliy sana (Pekin)
    off = dt.timedelta(hours=8) if year >= 1929 else dt.timedelta(hours=7, minutes=45, seconds=40)
    return (dtu + off).date()
nm = []; q = A.SearchMoonPhase(0, A.Time.Make(1899, 9, 1, 0, 0, 0), 40)
while utc(q).year <= 2027:
    nm.append(utc(q)); q = A.SearchMoonPhase(0, q.AddDays(20), 40)
nmd = [cst(x, x.year) for x in nm]
zq = []  # zhongqi (har 30 daraja)
for y in range(1899, 2028):
    for k in range(12):
        tt = A.SearchSunLongitude(k * 30, A.Time.Make(y, 1, 1, 0, 0, 0), 400); d = utc(tt)
        if d.year == y: zq.append((cst(d, d.year), k * 30))
zqd = sorted(x[0] for x in zq)
def has_zq(i):
    return bisect.bisect_left(zqd, nmd[i + 1]) - bisect.bisect_left(zqd, nmd[i]) > 0
def winter_solstice_date(y):
    return cst(utc(A.Seasons(y).dec_solstice), y)
def cny(year):
    w0 = winter_solstice_date(year - 1); w1 = winter_solstice_date(year)
    i0 = bisect.bisect_right(nmd, w0) - 1; i1 = bisect.bisect_right(nmd, w1) - 1
    n = i1 - i0
    if n == 12: return nmd[i0 + 2]
    leap = next((i - i0 for i in range(i0 + 1, i1) if not has_zq(i)), None)
    if leap is None: return nmd[i0 + 2]
    return nmd[i0 + 3] if leap <= 2 else nmd[i0 + 2]
CNY = {y: cny(y) for y in range(1900, 2028)}
def muchal_for(day):
    cy = day.year if day >= CNY[day.year] else day.year - 1
    return {"muchal": MUCHAL[(cy - 4) % 12], "xitoy_yili": cy, "element": ELEM[cy % 10], "yin_yang": "Yang" if cy % 2 == 0 else "Yin",
            "xitoy_yangi_yili": CNY[cy].isoformat() if cy in CNY else None}
# --- bayramlar ---
FIX = {(1, 1): "Yangi yil", (3, 8): "Xalqaro xotin-qizlar kuni", (3, 21): "Navro'z", (5, 9): "Xotira va qadrlash kuni",
       (9, 1): "Mustaqillik kuni", (10, 1): "O'qituvchi va murabbiylar kuni", (12, 8): "Konstitutsiya kuni"}
def hijri(day):
    if day < dt.date(1924, 8, 1): return None
    try:
        h = Gregorian(day.year, day.month, day.day).to_hijri(); return h
    except Exception: return None
rows = {}; cnt = 0
d = START
while d <= END:
    noon = A.Time.Make(d.year, d.month, d.day, 7, 0, 0)  # mahalliy tush (UTC+5)
    ang = A.MoonPhase(noon); ill = A.Illumination(A.Body.Moon, noon).phase_fraction
    h = hijri(d); rec = {"hafta_kuni": WD[d.weekday()], "yil_kuni": d.timetuple().tm_yday, "ISO_hafta": d.isocalendar()[1],
        **burj_for(d), **muchal_for(d),
        "oy_fazasi": phname(ang), "oy_yoshi_kun": round(ang / 360 * 29.530588, 1), "oy_yoritilgan_foiz": round(ill * 100),
        "hijriy": {"yil": h.year, "oy": h.month, "kun": h.day, "matn_uz": f"{h.day}-{HMON[h.month-1]} {h.year}-yil", "izoh": "Umm al-Qura hisobi; mahalliy kuzatuvdan \u00b11 kun farq qilishi mumkin"} if h else None}
    hol = []
    if d.year >= 2000:
        if (d.month, d.day) in FIX: hol.append(FIX[(d.month, d.day)])
        if h and h.month == 10 and h.day == 1: hol.append("Ramazon hayit (hisoblangan)")
        if h and h.month == 12 and h.day == 10: hol.append("Qurbon hayit (hisoblangan)")
    rec["bayramlar"] = hol
    rec["manba"] = "Hisoblangan: astronomy-engine (MIT), hijridate (Umm al-Qura); uydirma emas"
    rows.setdefault(d.year, {})[d.isoformat()] = rec; cnt += 1; d += dt.timedelta(1)
for y, v in rows.items(): json.dump(v, open(os.path.join(out, f"kalendar_{y}.json"), "w"), ensure_ascii=False, separators=(",", ":"))
json.dump({"xitoy_yangi_yili": {y: CNY[y].isoformat() for y in CNY}}, open(os.path.join(out, "xitoy_yangi_yili.json"), "w"), indent=0)
print("kunlar", cnt)
