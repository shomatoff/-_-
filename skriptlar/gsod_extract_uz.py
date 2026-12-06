import py7zr, sys, os, csv
src, out, stfile = sys.argv[1], sys.argv[2], sys.argv[3]
ids = [r["STNID"] for r in csv.DictReader(open(stfile))]
os.makedirs(out, exist_ok=True)
for y in range(2000, 2021):
    p = os.path.join(src, f"{y}.7z")
    want = [f"{y}/{i}-{y}.op" for i in ids]
    with py7zr.SevenZipFile(p) as z:
        names = set(z.getnames())
        tg = [w for w in want if w in names]
        if tg: z.extract(path=out, targets=tg)
    print(y, len(tg), "stansiya", flush=True)
