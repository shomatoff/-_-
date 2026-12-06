import csv, json, sys, datetime as dt
from collections import defaultdict
D = sys.argv[1]
start, end = dt.date(2000,1,1), dt.date(2026,12,6)
days = [start + dt.timedelta(n) for n in range((end-start).days+1)]
print("jami kunlar 2000-01-01..2026-12-06:", len(days))

# futbol
by_day = defaultdict(list)
with open(f"{D}/results.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        d = dt.date.fromisoformat(r["date"])
        if start <= d <= end:
            by_day[d].append(r)
have = sum(1 for d in days if d in by_day)
print("futbol: o'yin bor kunlar:", have, "| o'yin yo'q kunlar:", len(days)-have)
uz = [d for d in days if any("Uzbekistan" in (m["home_team"], m["away_team"]) for m in by_day.get(d, []))]
print("O'zbekiston o'yin kunlari:", len(uz))
last = max(by_day); print("futbol bazasidagi oxirgi sana:", last)
# yillar bo'yicha bo'sh kunlar
miss = defaultdict(int)
for d in days:
    if d not in by_day: miss[d.year]+=1
print("yillar bo'yicha o'yinsiz kunlar:", dict(sorted(miss.items())))

# billboard
data = json.load(open(f"{D}/hot100_all.json", encoding="utf-8"))
weeks = sorted(dt.date.fromisoformat(c["date"]) for c in data)
print("hot100 haftalar soni:", len(weeks), weeks[0], weeks[-1])
w2000 = [w for w in weeks if w >= start]
print("2000 dan keyingi haftalar:", len(w2000), "birinchi:", w2000[0], "oxirgi:", w2000[-1])
gaps = [(a,b,(b-a).days) for a,b in zip(w2000, w2000[1:]) if (b-a).days != 7]
print("7 kundan farqli oraliqlar:", gaps[:10], "jami:", len(gaps))
# 2000-01-01 dan oldingi birinchi hafta qamrovi uchun
import bisect
uncovered = [d for d in days if d > weeks[-1] ]
print("Billboard bazasidan keyingi (qamralmagan) kunlar:", len(uncovered), (uncovered[0], uncovered[-1]) if uncovered else None)
