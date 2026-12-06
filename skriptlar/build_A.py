#!/usr/bin/env python3
"""A guruh: osmon (hisoblangan) + musiqa (Billboard Hot 100) har kun uchun.
Ishlatish: python3 -I build_A.py <data_dir> <out_dir>
Hamma qiymat yo'q bo'lsa None yoziladi, to'ldirilmaydi."""
import sys, json, os, datetime as dt, bisect
import astronomy as A

data_dir, out_dir = sys.argv[1], sys.argv[2]
os.makedirs(out_dir, exist_ok=True)
START, END = dt.date(2000, 1, 1), dt.date(2026, 12, 6)
TZ = dt.timedelta(hours=5)  # Uzbekistan UTC+5 (DST yo'q)
obs = A.Observer(39.6542, 66.9597, 700.0)  # Samarqand
CITY = "Samarqand"

def to_dt(t):
    return t.Utc() + TZ  # astronomy Time.Utc() -> naive datetime

def local_midnight_time(d):
    u = dt.datetime(d.year, d.month, d.day) - TZ
    return A.Time.Make(u.year, u.month, u.day, u.hour, u.minute, 0)

PHASES = [(0, "Yangi oy"), (45, "O'sayotgan o'roq"), (90, "Birinchi chorak"),
          (135, "O'sayotgan oy (to'lishga yaqin)"), (180, "To'lin oy"),
          (225, "Kamayayotgan oy (to'lindan keyin)"), (270, "Oxirgi chorak"),
          (315, "Kamayayotgan o'roq"), (360, "Yangi oy")]
def phase_name(ang):
    best = min(PHASES, key=lambda p: min(abs(ang - p[0]), 360 - abs(ang - p[0])))
    return best[1]

SIGNS = ["Qo'y", "Buzoq", "Egizaklar", "Qisqichbaqa", "Sher", "Parizod",
         "Tarozi", "Chayon", "O'q otuvchi", "Echkiemar", "Qovg'a", "Baliq"]

# global hodisalar (butun dunyo bo'yicha)
events = {}
def add(d, s): events.setdefault(d, []).append(s)
t = local_midnight_time(START)
le = A.SearchLunarEclipse(t)
while to_dt(le.peak).date() <= END + dt.timedelta(days=1):
    kind = {A.EclipseKind.Penumbral: "yarim soyali", A.EclipseKind.Partial: "qisman",
            A.EclipseKind.Total: "to'liq"}.get(le.kind, str(le.kind))
    add(to_dt(le.peak).date(), f"Oy tutilishi ({kind}), butun dunyo bo'yicha eng yuqori nuqta")
    le = A.NextLunarEclipse(le.peak)
se = A.SearchGlobalSolarEclipse(t)
while to_dt(se.peak).date() <= END + dt.timedelta(days=1):
    kind = {A.EclipseKind.Partial: "qisman", A.EclipseKind.Annular: "halqasimon",
            A.EclipseKind.Total: "to'liq"}.get(se.kind, str(se.kind))
    add(to_dt(se.peak).date(), f"Quyosh tutilishi ({kind}), butun dunyo bo'yicha eng yuqori nuqta")
    se = A.NextGlobalSolarEclipse(se.peak)
for y in range(START.year, END.year + 1):
    s = A.Seasons(y)
    for nm, tt in (("Bahorgi tengkunlik", s.mar_equinox), ("Yozgi quyosh turishi", s.jun_solstice),
                   ("Kuzgi tengkunlik", s.sep_equinox), ("Qishki quyosh turishi", s.dec_solstice)):
        add(to_dt(tt).date(), nm)
q = A.SearchMoonQuarter(t)
while to_dt(q.time).date() <= END:
    nm = ["Yangi oy", "Birinchi chorak", "To'lin oy", "Oxirgi chorak"][q.quarter]
    add(to_dt(q.time).date(), f"{nm} (aniq lahza {to_dt(q.time):%H:%M}, Samarqand vaqti)")
    q = A.NextMoonQuarter(q)

# Hot 100
hot = json.load(open(os.path.join(data_dir, "hot100_all.json")))
hot.sort(key=lambda c: c["date"])
hdates = [dt.date.fromisoformat(c["date"]) for c in hot]

def chart_for(d):
    """Shu kunni o'z ichiga olgan hafta (yakshanba-shanba) jadvali: sanasi shanba >= d, <= d+6."""
    i = bisect.bisect_left(hdates, d)
    if i < len(hdates) and (hdates[i] - d).days <= 6:
        return hot[i]
    return None

def sky(d):
    mid = local_midnight_time(d)  # mahalliy 00:00 = oldingi kun UTC 19:00
    noon = mid.AddDays(0.5)
    ang = A.MoonPhase(noon)
    ill = A.Illumination(A.Body.Moon, noon).phase_fraction
    sr = A.SearchRiseSet(A.Body.Sun, obs, A.Direction.Rise, mid, 1)
    ss = A.SearchRiseSet(A.Body.Sun, obs, A.Direction.Set, mid, 1)
    mr = A.SearchRiseSet(A.Body.Moon, obs, A.Direction.Rise, mid, 1)
    ms = A.SearchRiseSet(A.Body.Moon, obs, A.Direction.Set, mid, 1)
    lon = A.SunPosition(noon).elon
    def hm(tt):
        if tt is None:
            return None
        x = to_dt(tt)
        return x.strftime("%H:%M") if x.date() == d else None
    day_len = None
    if sr and ss:
        day_len = round((to_dt(ss) - to_dt(sr)).total_seconds() / 60)
    return {
        "shahar": CITY,
        "oy_fazasi": phase_name(ang),
        "oy_yoshi_kun": round(ang / 360 * 29.530588, 1),
        "oy_yoritilgan_foiz": round(ill * 100),
        "quyosh_chiqishi": hm(sr), "quyosh_botishi": hm(ss),
        "kun_uzunligi_daqiqa": day_len,
        "oy_chiqishi": hm(mr), "oy_botishi": hm(ms),
        "quyosh_burji_tropik": SIGNS[int(lon // 30) % 12],
        "hodisalar": events.get(d, []),
        "manba": "astronomy-engine 2.1.19 (MIT) bilan hisoblangan; kuzatuv emas, hisob",
    }

def music(d):
    c = chart_for(d)
    if not c:
        return None
    top = [{"o'rin": r["this_week"], "qo'shiq": r["song"], "ijrochi": r["artist"],
            "jadvalda_hafta": r["weeks_on_chart"]} for r in c["data"] if r["this_week"] <= 10]
    top.sort(key=lambda r: r["o'rin"])
    return {"jadval": "Billboard Hot 100 (AQSh)", "jadval_sanasi": c["date"], "top10": top,
            "manba": "mhollingshead/billboard-hot-100 (GitHub, norasmiy nusxa; huquqi tekshirilmagan)"}

by_year = {}
cov = ["sana,osmon,musiqa"]
n = 0
d = START
sky_ok = music_ok = 0
while d <= END:
    s = sky(d); m = music(d)
    full = all(s[k] is not None for k in ("quyosh_chiqishi", "quyosh_botishi", "oy_fazasi"))
    sky_ok += full; music_ok += m is not None
    by_year.setdefault(d.year, {})[d.isoformat()] = {"osmon": s, "musiqa": m}
    cov.append(f"{d},{int(full)},{int(m is not None)}")
    n += 1; d += dt.timedelta(1)
for y, v in by_year.items():
    json.dump(v, open(os.path.join(out_dir, f"A_{y}.json"), "w"), ensure_ascii=False, indent=1)
open(os.path.join(out_dir, "A_coverage.csv"), "w").write("\n".join(cov) + "\n")
print(f"kunlar={n} osmon_to'liq={sky_ok} musiqa_bor={music_ok} musiqa_yo'q={n-music_ok}")
missing = [l.split(",")[0] for l in cov[1:] if l.endswith(",0")]
print("musiqasi yo'q kunlar:", missing[:10], "...", len(missing))
