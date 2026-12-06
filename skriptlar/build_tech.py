#!/usr/bin/env python3
"""Texnologiya: mashhur loyihalarning barqaror reliz sanalari (git teglaridan). python3 -I build_tech.py <tagrepos_dir> <out_dir>"""
import sys, os, re, subprocess, json, collections, datetime as dt
base, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
P = {  # repo -> (ko'rinadigan nom, teg regex, versiya guruhi)
 "python_cpython": ("Python", r"^v(\d+\.\d+(?:\.\d+)?)$"),
 "nodejs_node": ("Node.js", r"^v(\d+\.\d+\.\d+)$"),
 "rust-lang_rust": ("Rust", r"^(\d+\.\d+\.\d+)$"),
 "golang_go": ("Go", r"^go(\d+\.\d+(?:\.\d+)?)$"),
 "git_git": ("Git", r"^v(\d+\.\d+(?:\.\d+)*)$"),
 "tensorflow_tensorflow": ("TensorFlow", r"^v(\d+\.\d+\.\d+)$"),
 "pytorch_pytorch": ("PyTorch", r"^v(\d+\.\d+\.\d+)$"),
 "huggingface_transformers": ("Hugging Face Transformers", r"^v(\d+\.\d+\.\d+)$"),
 "openai_whisper": ("OpenAI Whisper", r"^v(\d+)$"),
 "keras-team_keras": ("Keras", r"^v?(\d+\.\d+\.\d+)$"),
 "scikit-learn_scikit-learn": ("scikit-learn", r"^(\d+\.\d+(?:\.\d+)?)$"),
 "numpy_numpy": ("NumPy", r"^v(\d+\.\d+\.\d+)$"),
 "pandas-dev_pandas": ("pandas", r"^v(\d+\.\d+\.\d+)$"),
 "kubernetes_kubernetes": ("Kubernetes", r"^v(\d+\.\d+\.\d+)$"),
 "moby_moby": ("Docker (Moby)", r"^v(\d+\.\d+\.\d+)$"),
 "facebook_react": ("React", r"^v(\d+\.\d+\.\d+)$"),
 "microsoft_vscode": ("Visual Studio Code", r"^(1\.\d+\.\d+)$"),
 "JetBrains_kotlin": ("Kotlin", r"^v(\d+\.\d+\.\d+)$"),
 "vuejs_core": ("Vue.js", r"^v(\d+\.\d+\.\d+)$"),
 "angular_angular": ("Angular", r"^(\d+\.\d+\.\d+)$"),
 "bitcoin_bitcoin": ("Bitcoin Core", r"^v(\d+\.\d+(?:\.\d+)*)$"),
 "ethereum_go-ethereum": ("Ethereum (Geth)", r"^v(\d+\.\d+\.\d+)$"),
 "openssl_openssl": ("OpenSSL", r"^openssl-(\d+\.\d+\.\d+[a-z]?)$"),
 "redis_redis": ("Redis", r"^(\d+\.\d+\.\d+)$"),
 "google_jax": ("JAX", r"^jax-v(\d+\.\d+\.\d+)$"),
 "torvalds_linux": ("Linux yadrosi", r"^v(\d+\.\d+(?:\.\d+)?)$"),
}
AI = {"TensorFlow","PyTorch","Hugging Face Transformers","OpenAI Whisper","Keras","scikit-learn","JAX"}
START, END = dt.date(1980,1,1), dt.date(2026,12,6)
events = collections.defaultdict(list); stat = {}
for repo,(name,rx) in P.items():
    gd = os.path.join(base, repo + ".git")
    if not os.path.isdir(gd): stat[name] = "yuklanmagan"; continue
    r = subprocess.run(["git","--git-dir",gd,"for-each-ref","--format=%(refname:short)|%(creatordate:format:%Y-%m-%d)","refs/tags"],capture_output=True,text=True)
    n = 0
    for l in r.stdout.splitlines():
        tag, d = l.split("|",1)
        m = re.match(rx, tag)
        if not m: continue
        try: day = dt.date.fromisoformat(d)
        except: continue
        if not (START <= day <= END): continue
        events[day].append({"loyiha": name, "versiya": m.group(1), "turi": "sun'iy intellekt" if name in AI else "dasturiy texnologiya",
                            "manba": f"git tegi {tag} ({repo.replace('_','/',1)} ombori)"}); n += 1
    stat[name] = n
by = collections.defaultdict(dict); days = 0
d = START
while d <= END:
    by[d.year][d.isoformat()] = {"texnologiya_relizlari": events.get(d)}
    days += d in events; d += dt.timedelta(1)
for y,v in by.items(): json.dump(v, open(os.path.join(out,f"texnologiya_{y}.json"),"w",encoding="utf-8"), ensure_ascii=False)
tot = sum(len(v) for v in events.values())
print("relizlar:", tot, "kunlar (1980-2026):", days, "/", (END-START).days+1)
d2 = sum(1 for d in events if d >= dt.date(2000,1,1)); print("2000-2026 kunlar:", d2, "/ 9837")
print(stat)
