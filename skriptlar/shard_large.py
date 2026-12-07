import json, os, re, sys
ROOT = sys.argv[1]; LIM = 900_000
DATE = re.compile(r'^\d{4}-\d{2}-\d{2}$'); MD = re.compile(r'^\d{2}-\d{2}$')
def month_of(k): return k[:7] if DATE.match(k) else k[:2]
def dump(o): return json.dumps(o, ensure_ascii=False, separators=(',',':'))
done, skipped = [], []
for dp, dn, fn in os.walk(ROOT):
    if '_xom_manbalar' in dp or '/qismlar' in dp or '/.git' in dp: continue
    for f in sorted(fn):
        p = os.path.join(dp, f)
        if not f.endswith('.json') or os.path.getsize(p) <= LIM: continue
        d = json.load(open(p, encoding='utf-8'))
        meta = {}; body = None; wrapper = None
        if isinstance(d, dict) and d and all(DATE.match(k) or MD.match(k) for k in d): body = d
        elif isinstance(d, dict):
            for k, v in d.items():
                if isinstance(v, dict) and v and all(DATE.match(x) or MD.match(x) for x in v): wrapper = k; body = v
                else: meta[k] = v
        if body is None: skipped.append(p); continue
        groups = {}
        for k, v in body.items(): groups.setdefault(month_of(k), {})[k] = v
        base = f[:-5]; outdir = os.path.join(dp, 'qismlar'); os.makedirs(outdir, exist_ok=True)
        def emit(name, part):
            obj = dict(meta, **{wrapper: part}) if wrapper else part
            s = dump(obj)
            if len(s.encode()) > LIM and len(part) > 1:
                ks = list(part); h = len(ks)//2
                emit(name + 'a', {k: part[k] for k in ks[:h]}); emit(name + 'b', {k: part[k] for k in ks[h:]}); return
            open(os.path.join(outdir, name + '.json'), 'w', encoding='utf-8').write(s); done.append(name)
        for m, part in sorted(groups.items()): emit(f'{base}__{m}', part)
        os.remove(p)
print('shards', len(done), 'skipped', skipped)
