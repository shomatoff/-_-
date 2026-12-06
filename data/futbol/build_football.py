#!/usr/bin/env python3
"""Futbol: barcha manbalarni bitta kunlik jadvalga birlashtiradi.
Ishlatish: python3 -I build_football.py <fb_dir> <martj42_results.csv> <out_dir>
Manbalar (hammasi CC0 yoki tekshirilgan): openfootball/*, footballcsv/cache.footballdata, martj42/international_results,
ewenme/transfers (Transfermarkt'dan olingan; huquqi tekshirilmagan), salimt/football-datasets player_profiles (Transfermarkt; huquqi tekshirilmagan)."""
import sys, os, re, csv, json, datetime as dt, collections

fb, martj, out = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
START, END = dt.date(1980, 1, 1), dt.date(2026, 12, 6)
MON = {m: i + 1 for i, m in enumerate(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])}
WD = {"Mon": 0, "Tue": 1, "Wed": 2, "Thu": 3, "Fri": 4, "Sat": 5, "Sun": 6}

matches = []   # dict(date, comp, home, away, hg, ag, src, season)
problems = collections.Counter()
no_team_samples = []
file_stats = []  # (src, path, parsed, header_count)

SKIP_DIRS = {"archive", "rsssf", "more", "wikipedia", "planetworldcup", "min", ".git", "squads", "NOTES"}
DATE_RE = re.compile(r"^\W*(?:(Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*\.?,?\s+)?(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*[\s/.]+(\d{1,2})(?:,?\s+(\d{4}))?(?:\s+\d{1,2}[:.]\d{2}.*)?\W*$")
SCORE_RE = re.compile(r"(?<![\d(])(\d{1,2})-(\d{1,2})(?![\d])")
TIME_RE = re.compile(r"^\d{1,2}[:.]\d{2}(?:\s+UTC[+-]?\d+)?\s+")

def season_years(rel):
    """Yo'ldan mavsum yillarini topish: (boshlanish, tugash)."""
    parts = rel.replace("\\", "/").split("/")
    for p in reversed(parts):
        m = re.match(r"^(\d{4})-(\d{2})(?!\d)", p) or re.search(r"(\d{4})-(\d{2})(?!\d)", p)
        if m:
            y0 = int(m.group(1)); return y0, y0 + 1
        m = re.match(r"^(\d{4})(?!\d)", p) or re.search(r"(?<!\d)(\d{4})(?!\d)", p)
        if m:
            y0 = int(m.group(1)); return y0, y0
    return None

def resolve_date(wd, mon, day, year, sy):
    if year:
        try: return dt.date(year, mon, day)
        except ValueError: return None
    if not sy: return None
    cands = sorted(set([sy[0], sy[1]]))
    ok = []
    for y in cands:
        try: d = dt.date(y, mon, day)
        except ValueError: continue
        ok.append(d)
    if not ok: return None
    if wd is not None:
        m = [d for d in ok if d.weekday() == WD[wd]]
        if m: return m[0]
        problems["weekday_mismatch"] += 1
    if sy[0] == sy[1]: return ok[0]
    want = sy[0] if mon >= 7 else sy[1]
    for d in ok:
        if d.year == want: return d
    return ok[0]

def clean_team(s):
    s = re.sub(r"\s+@.*$", "", s)
    s = re.sub(r"\([^)]*\)", lambda m: m.group(0) if re.fullmatch(r"\([A-Z]{2,3}\)", m.group(0)) else "", s)
    return re.sub(r"\s+", " ", s).strip(" -–")

def parse_openfootball(path, rel, src):
    sy = season_years(rel)
    cur = None
    n = 0
    header = None
    comp = os.path.splitext(os.path.basename(rel))[0]
    for raw in open(path, encoding="utf-8", errors="replace"):
        line = raw.rstrip("\n")
        s = line.strip()
        if not s or s.startswith("=") or s.startswith("("):
            continue
        if s.startswith("#"):
            m = re.match(r"#\s*Matches\s+(\d+)", s)
            if m: header = int(m.group(1))
            continue
        if s.startswith("▪") or s.startswith("»"):
            # Matchday boshiga sana ham bo'lishi mumkin: "▪ Matchday 1 | Sun Nov 20" ni sana deb olmaymiz
            continue
        sl = s.strip("[] ")
        md = re.match(r"^(?:(Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*\.?,?\s+)?(\d{1,2})\.(\d{1,2})\.(?:(\d{4}))?$", sl)
        if md:
            cur = resolve_date(md.group(1), int(md.group(3)), int(md.group(2)), int(md.group(4)) if md.group(4) else None, sy)
            continue
        # to'g'ridan-to'g'ri sana qatori (jamoalarsiz)
        m = DATE_RE.match(sl)
        if m and not SCORE_RE.search(sl):
            wd, mo, dd, yy = m.group(1), MON[m.group(2)], int(m.group(3)), m.group(4)
            cur = resolve_date(wd, mo, dd, int(yy) if yy else None, sy)
            continue
        # "Fri Aug 15 19:00 UTC+0 @ Anfield..." sana+soat+joy qatori (maydon bilan)
        m = re.match(r"^(?:(Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*\.?,?\s+)?(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+(\d{1,2})(?:\s+(\d{4}))?\s+\d{1,2}[:.]\d{2}", sl)
        if m and not re.search(r"\s{2,}\d+-\d+|\sv\s", sl):
            cur = resolve_date(m.group(1), MON[m.group(2)], int(m.group(3)), int(m.group(4)) if m.group(4) else None, sy)
            continue
        sc = SCORE_RE.search(s)
        if not sc or cur is None:
            continue
        body = TIME_RE.sub("", s)
        body = re.sub(r"\s+@.*$", "", body)
        sc = SCORE_RE.search(body)
        if not sc: continue
        left, right = body[:sc.start()].strip(), body[sc.end():]
        right = re.sub(r"\([^)]*\)", " ", right)
        right = re.sub(r"\b(a\.?e\.?t\.?|aet|pen\.?|awarded|w/o|\d+-\d+)\b", " ", right)
        right = re.sub(r"\s+", " ", right).strip()
        if re.search(r"\sv\s", left):
            h, a = re.split(r"\s+v\s+", left, maxsplit=1)
        elif left and right:
            h, a = left, right
        else:
            problems["no_teams"] += 1; no_team_samples.append(s[:90]); continue
        h, a = clean_team(h), clean_team(a)
        if not h or not a: problems["empty_team"] += 1; continue
        matches.append({"date": cur, "comp": comp, "home": h, "away": a, "hg": int(sc.group(1)), "ag": int(sc.group(2)),
                        "src": src, "path": rel})
        n += 1
    file_stats.append((src, rel, n, header))

def parse_cache(path, rel):
    comp = os.path.basename(rel)[:-4]
    n = 0
    for r in csv.reader(open(path, encoding="utf-8", errors="replace")):
        if not r or r[0] == "Date" or len(r) < 5: continue
        m = re.match(r"^(?:(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*\s+)?(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+(\d{1,2})\s+(\d{4})$", r[0].strip())
        if not m: problems["cache_baddate"] += 1; continue
        sc = re.match(r"^(\d+)-(\d+)", r[2].strip())
        if not sc: problems["cache_noscore"] += 1; continue
        matches.append({"date": dt.date(int(m.group(3)), MON[m.group(1)], int(m.group(2))), "comp": comp, "home": r[1].strip(),
                        "away": r[4].strip(), "hg": int(sc.group(1)), "ag": int(sc.group(2)), "src": "footballcsv/cache.footballdata", "path": rel})
        n += 1
    file_stats.append(("footballcsv/cache.footballdata", rel, n, None))

OPEN = ["england", "deutschland", "espana", "italy", "austria", "europe", "world", "europe-champions-league",
        "club-world-cup", "south-america"]
for repo in OPEN:
    base = os.path.join(fb, repo)
    for root, dirs, files in os.walk(base):
        rel_root = os.path.relpath(root, base)
        parts = rel_root.split(os.sep)
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS or (d == "archive" and repo == "england")]
        for f in files:
            if not f.endswith(".txt") or f.upper().startswith(("README", "NOTES", "COUNTRIES")): continue
            if f.endswith("-full.txt"): continue  # asosiy fayl bilan bir xil o'yinlar
            rel = os.path.join(rel_root, f)
            if not season_years(rel): continue
            parse_openfootball(os.path.join(root, f), os.path.join(repo, rel), "openfootball/" + repo)

cache = os.path.join(fb, "cache.footballdata")
for s in sorted(os.listdir(cache)):
    p = os.path.join(cache, s)
    if os.path.isdir(p) and re.match(r"^\d{4}", s):
        for f in sorted(os.listdir(p)):
            if f.endswith(".csv"): parse_cache(os.path.join(p, f), os.path.join(s, f))

# --- takrorlarni olib tashlash ---
# 1) aniq bir xil yozuvlar
seen, uniq = set(), []
for m in matches:
    k = (m["date"], m["home"].lower(), m["away"].lower(), m["hg"], m["ag"])
    if k in seen: problems["exact_dup"] += 1; continue
    seen.add(k); uniq.append(m)
matches = uniq

# 2) cache.footballdata bilan openfootball bir xil liga: sana-multiset o'xshashligi bo'yicha cache ni tashlaymiz
by_of = collections.defaultdict(collections.Counter)  # (path) -> Counter(date)
of_files = collections.defaultdict(list)
for m in matches:
    if m["src"].startswith("openfootball"):
        by_of[m["path"]][(m["date"], m["hg"], m["ag"])] += 1
cache_files = collections.defaultdict(list)
for i, m in enumerate(matches):
    if m["src"].startswith("footballcsv"): cache_files[m["path"]].append(i)
of_by_year = collections.defaultdict(list)
for p, c in by_of.items():
    ds = list(c.elements())
    yrs = {d[0].year for d in ds}
    for y in yrs: of_by_year[y].append((p, c))
drop = set(); dropped_files = []
for p, idxs in cache_files.items():
    c = collections.Counter((matches[i]["date"], matches[i]["hg"], matches[i]["ag"]) for i in idxs)
    yrs = {d[0].year for d in c}
    best = 0; bp = None
    for y in yrs:
        for (op, oc) in of_by_year.get(y, []):
            inter = sum((c & oc).values()); union = sum((c | oc).values())
            j = inter / union if union else 0
            if j > best: best, bp = j, op
    if best >= 0.8:
        drop.update(idxs); dropped_files.append((p, bp, round(best, 2), len(idxs)))
matches = [m for i, m in enumerate(matches) if i not in drop]

# 3) xalqaro terma jamoalar: martj42
for r in csv.DictReader(open(martj, encoding="utf-8")):
    d = dt.date.fromisoformat(r["date"])
    matches.append({"date": d, "comp": r["tournament"], "home": r["home_team"], "away": r["away_team"],
                    "hg": int(r["home_score"]) if r["home_score"] not in ("", "NA") else None,
                    "ag": int(r["away_score"]) if r["away_score"] not in ("", "NA") else None,
                    "src": "martj42/international_results", "path": "results.csv", "city": r["city"], "country": r["country"]})

matches = [m for m in matches if START <= m["date"] <= END and m["hg"] is not None]

# --- o'yinchilar: tug'ilgan kunlar (salimt player_profiles) va transferlar (ewenme) ---
births = collections.defaultdict(list)
pp = os.path.join(fb, "salimt_football-datasets/datalake/transfermarkt/player_profiles/player_profiles.csv")
with open(pp, encoding="utf-8") as f:
    for r in csv.DictReader(f):
        b = (r.get("date_of_birth") or "").strip()
        if re.match(r"^\d{4}-\d{2}-\d{2}$", b):
            births[b].append({"ism": r["player_name"], "mamlakat": r.get("citizenship"), "pozitsiya": r.get("position"),
                              "hozirgi_klub": r.get("current_club_name"), "tug'ilgan_joyi": r.get("place_of_birth")})

transfers = []
tdir = os.path.join(fb, "ewenme_transfers/data")
for fn in sorted(os.listdir(tdir)):
    if fn.endswith(".csv"):
        with open(os.path.join(tdir, fn), encoding="utf-8") as f:
            for r in csv.DictReader(f):
                transfers.append(r)

json.dump({"matches": len(matches), "problems": dict(problems), "dropped_cache_files": dropped_files},
          open(os.path.join(out, "football_build_log.json"), "w"), ensure_ascii=False, indent=1)

# --- fayllarni yozish ---
per_day = collections.defaultdict(list)
for m in matches:
    per_day[m["date"]].append(m)
by_year = collections.defaultdict(dict)
cov = ["sana,oyin_soni,manbalar"]
d = START; have = 0; nd = 0
while d <= END:
    ms = per_day.get(d, [])
    srcs = sorted({m["src"] for m in ms})
    entry = None
    if ms:
        entry = [{"musobaqa": m["comp"], "uy": m["home"], "mehmon": m["away"], "hisob": f'{m["hg"]}-{m["ag"]}',
                  "manba": m["src"]} for m in ms]
    bl = births.get(d.isoformat(), [])
    by_year[d.year][d.isoformat()] = {"oyinlar": entry, "tugilgan_futbolchilar": bl or None}
    cov.append(f"{d},{len(ms)},{'|'.join(srcs)}")
    have += bool(ms); nd += 1; d += dt.timedelta(1)
for y, v in by_year.items():
    json.dump(v, open(os.path.join(out, f"futbol_{y}.json"), "w", encoding="utf-8"), ensure_ascii=False)
open(os.path.join(out, "futbol_coverage.csv"), "w").write("\n".join(cov) + "\n")
with open(os.path.join(out, "futbol_transferlar_ewenme.csv"), "w", newline="", encoding="utf-8") as f:
    if transfers:
        w = csv.DictWriter(f, fieldnames=list(transfers[0].keys())); w.writeheader(); w.writerows(transfers)
with open(os.path.join(out, "futbol_fayl_tekshiruvi.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["manba", "fayl", "o'qilgan", "sarlavhadagi_son"]); w.writerows(file_stats)
print(f"kunlar={nd} oyin_bor={have} oyin_yoq={nd-have} jami_oyin={len(matches)} transferlar={len(transfers)} tugilgan_kunlar={len(births)}")
print("muammolar:", dict(problems))
print("no_teams namunalar:", no_team_samples[:12])
print("cache tashlandi:", len(dropped_files), "fayl")
