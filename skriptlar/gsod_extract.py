import py7zr, sys, os, shutil
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
for y in range(1980, 2021):
    p = os.path.join(src, f"{y}.7z")
    want = [f"{y}/384570-99999-{y}.op", f"{y}/386960-99999-{y}.op"]
    try:
        with py7zr.SevenZipFile(p) as z:
            names = set(z.getnames())
            tg = [w for w in want if w in names]
            if tg: z.extract(path=out, targets=tg)
        print(y, [os.path.basename(t) for t in tg], flush=True)
    except Exception as e:
        print(y, "XATO", e, flush=True)
