import glob, collections, math
ff = {}; ar = {}
for f in sorted(glob.glob("w3_*.out")):
    s = f[3:-4]
    for line in open(f):
        if not line.startswith("class "): continue
        d = dict(kv.split("=") for kv in line.split()[1:])
        lg = float(d["log2D"]); L = int(d["lyndon"]); N = int(d["closes"]); st = int(d["stratum"])
        if s.startswith("M"):
            if st != 0: continue  # balanced only
            key = int(round(lg)); tgt = ff
        else:
            key = int(math.floor(lg)); tgt = ar
        g = tgt.setdefault((s, key), [0, 0, 0.0]); g[0] += L; g[1] += N; g[2] += L * 2.0 ** (-lg)
def table(t, label, pool_systems):
    pooled = collections.defaultdict(lambda: [0, 0, 0.0])
    for (s, k), (L, N, E) in t.items():
        if s in pool_systems: p = pooled[k]; p[0] += L; p[1] += N; p[2] += E
    print(f"### {label}")
    print("| size | words | closes | expected | ratio |")
    for k in sorted(pooled):
        L, N, E = pooled[k]
        if E >= 0.3 or N:
            print(f"| {k} | {L:,} | {N} | {E:.2f} | {N/E if E else float('nan'):.2f} |")
fsys = ["M0","M1","M1b","M2","M3a","M3b","M4","M5","M6","M7"]
table(ff, "function field, balanced classes, by deg D (all ten maps pooled)", fsys)
for s in fsys:
    tot = [0,0,0.0]; unit=[0,0]
    for (ss,k),(L,N,E) in ff.items():
        if ss!=s: continue
        if k==0: unit[0]+=L; unit[1]+=N
        else: tot[0]+=L; tot[1]+=N; tot[2]+=E
    print(f"{s}: deg D = 0 classes: {unit[1]} of {unit[0]} close; deg D >= 1: closes {tot[1]} / expected {tot[2]:.2f}")
table(ar, "5x+1, by floor log2|D|", ["INT5"]); table(ar, "T_2, by floor log2 N(D)", ["T2"])
