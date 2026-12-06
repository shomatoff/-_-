import csv, json, os, re, sys, glob, unicodedata, difflib, datetime
OF = '/tmp/claude-0/s/710292508691/scratchpad/of'
EX = '/home/claude/-_-/data/futbol'
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
MON = {m:i+1 for i,m in enumerate(['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'])}
def pdate(s):
    s = re.sub(r'\(W\d+\)','',s); s = re.sub(r'\([A-Za-z]{3}\)','',s).strip()
    m = re.search(r'([A-Za-z]{3})[a-z]* (\d{1,2}) (\d{4})', s)           # Fri Aug 9 1985
    if m and m.group(1) in MON and not re.match(r'^\d', s): return datetime.date(int(m.group(3)), MON[m.group(1)], int(m.group(2)))
    m = re.search(r'(\d{1,2}) ([A-Za-z]{3}) (\d{4})', s)                  # 18 Sep 1985
    if m: return datetime.date(int(m.group(3)), MON[m.group(2)], int(m.group(1)))
    m = re.search(r'([A-Za-z]{3}) (\d{1,2}) (\d{4})', s)
    if m: return datetime.date(int(m.group(3)), MON[m.group(1)], int(m.group(2)))
    return None
def norm(t):
    t = unicodedata.normalize('NFKD', t).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9 ]','',t).strip()
def clean(t): return re.sub(r'\s*›.*$','',t).strip()
NAMES = {'eng':'Angliya, 1-divizion','es':'Ispaniya, Primera','it':'Italiya, Serie A','fr':'Fransiya, Ligue 1','de':'Germaniya, Bundesliga','at':'Avstriya, Bundesliga','nl':'Niderlandiya, Eredivisie','pt':'Portugaliya, Primeira Liga','ar':'Argentina, Primera','br':'Braziliya, Serie A'}
rows = {}  # key -> dict
bydate = {}
def add(d, comp, h, a, sc, src, extra=None):
    if d is None or d < datetime.date(1980,1,1) or d > datetime.date(1993,6,30): return
    if not re.match(r'^\d+-\d+$', sc.strip()): return
    nh, na = norm(h), norm(a)
    k = (d.isoformat(), nh, na)
    if k in rows: return
    for (dd, oh, oa) in bydate.get(d.isoformat(), ()):
        if rows[(dd, oh, oa)]['hisob'] == sc.strip() and difflib.SequenceMatcher(None, nh, oh).ratio() >= 0.6 and difflib.SequenceMatcher(None, na, oa).ratio() >= 0.6: return
    bydate.setdefault(d.isoformat(), []).append(k)
    r = {'musobaqa':comp,'uy':h,'mehmon':a,'hisob':sc.strip(),'manba':src}
    if extra: r.update(extra)
    rows[k] = r
SRC = 'Soccerverse (schochastics/football-data), footballcsv CC0'
for f in sorted(glob.glob(f'{OF}/fc_france/19[89]*/*.csv')):
    code = os.path.basename(f)[:-4]; 
    for r in csv.DictReader(open(f, encoding='utf-8')):
        add(pdate(r['Date']), NAMES.get(code, code), r['Team 1'], r['Team 2'], r['FT'], SRC)
for f in sorted(glob.glob(f'{OF}/fc_scotland/1900s/198*/eng.*.csv')+glob.glob(f'{OF}/fc_scotland/1900s/199[0-2]*/eng.*.csv')):
    tier = os.path.basename(f).split('.')[1]
    for r in csv.DictReader(open(f, encoding='utf-8')):
        add(pdate(r['Date']), f'Angliya, {tier}-divizion', r['Team 1'], r['Team 2'], r['FT'], 'footballcsv CC0')
for f in sorted(glob.glob(f'{OF}/fc_deutschland/198*/*/de.1.csv')+glob.glob(f'{OF}/fc_deutschland/1990s/199[0-2]*/de.1.csv')):
    for r in csv.DictReader(open(f, encoding='utf-8')):
        add(pdate(r['Date']), NAMES['de'], r['Team 1'], r['Team 2'], r['FT'], 'footballcsv CC0')
for f in sorted(glob.glob(f'{OF}/fc_europe-champions-league/198*/champs.csv')+glob.glob(f'{OF}/fc_europe-champions-league/199[0-2]*/champs.csv')):
    for r in csv.DictReader(open(f, encoding='utf-8')):
        ft = re.sub(r'\s*\(.*?\)','', r['FT'] or '').strip()
        ex = {k:v for k,v in (('qoshimcha_vaqt', re.sub(r'\s*\(.*?\)','', r.get('ET') or '').strip()), ('penaltilar', re.sub(r'\s*\(.*?\)','', r.get('P') or '').strip())) if v}
        add(pdate(r['Date']), 'Yevropa chempionlar kubogi (' + r['Round'] + ')', clean(r['Team 1']), clean(r['Team 2']), ft, 'footballcsv europe-champions-league CC0', ex)
# dedupe against existing data for dates >= 1992-08-01
exist = {}
for y in (1992, 1993):
    p = f'{EX}/futbol_{y}.json'
    if os.path.exists(p):
        for d, v in (json.load(open(p)) or {}).items():
            v = v if isinstance(v, dict) else {}
            for g in (v.get('oyinlar') or []): exist.setdefault(d, []).append((norm(g['uy']), norm(g['mehmon'])))
def same(d, h, a):
    for eh, ea in exist.get(d, []):
        if difflib.SequenceMatcher(None, h, eh).ratio() >= 0.8 and difflib.SequenceMatcher(None, a, ea).ratio() >= 0.8: return True
    return False
byyear = {}; dropped = 0
for (d, h, a), r in sorted(rows.items()):
    if d >= '1992-08-01' and same(d, h, a): dropped += 1; continue
    byyear.setdefault(d[:4], {}).setdefault(d, []).append(r)
tot = 0; days = 0
for y, dd in byyear.items():
    json.dump(dd, open(f'{out}/klub_{y}.json','w'), ensure_ascii=False, separators=(',',':')); tot += sum(len(v) for v in dd.values()); days += len(dd)
# coverage
s = datetime.date(1980,1,1); e = datetime.date(1992,7,31); n = 0; have = 0
while s <= e:
    n += 1; have += s.isoformat() in byyear.get(str(s.year), {}); s += datetime.timedelta(1)
from collections import Counter
c = Counter(r['musobaqa'].split(' (')[0] for v in rows.values() for r in [v])
print('jami', tot, 'kun', days, 'takror (mavjud bilan)', dropped, '| 1980-01-01..1992-07-31 kunlar', n, 'o\'yinli', have)
for k, v in c.most_common(): print(' ', k, v)
