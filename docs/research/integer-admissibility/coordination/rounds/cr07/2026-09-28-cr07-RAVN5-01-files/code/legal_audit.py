import json
import math
import platform
from pathlib import Path

ROWS = [(41, 24), (101, 61)]
counter = comparisons = 0
records = []

def compositions(total, length, prefix=()):
    if length == 1:
        yield prefix + (total,)
    else:
        for first in range(1, total - length + 2):
            yield from compositions(total - first, length - 1, prefix + (first,))

for k in range(1, 11):
    mod = 3 ** k
    emax = max((k*(u+z)+u-1)//u+2 for u,z in ROWS)
    assert emax <= 19
    buckets = {}
    windows = {}
    for u,z in ROWS:
        win = {}
        for t in range(u):
            a = tuple((t+j)*z//u-t*z//u for j in range(1,k+1))
            win.setdefault(a, t)
        windows[u,z] = win
        for h in range(3):
            buckets[u,z,h] = dict(words=0, residues=set(), unresolved_words=0, witness=None)
    for total in range(k,emax+1):
        for w in compositions(total,k):
            counter += 1
            assert counter <= 500_000
            a = G = 0
            gaps = []
            for j,e in enumerate(w):
                a = (3*a+1)*pow(2**e,-1,3**(j+1)) % (3**(j+1))
                G += e-1
                gaps.append(G)
            for u,z in ROWS:
                best = None
                for A,t in windows[u,z].items():
                    need = 0
                    for gj,aj in zip(gaps,A):
                        comparisons += 1
                        assert comparisons <= 50_000_000
                        need = max(need, gj-aj)
                    minimum_h = max(need, need+A[-1]-G)
                    if best is None or minimum_h < best[0]:
                        best = (minimum_h,t,need)
                for h in range(3):
                    if best[0] > h:
                        continue
                    b = buckets[u,z,h]
                    b['words'] += 1
                    b['residues'].add(a)
                    if a == mod-1:
                        b['unresolved_words'] += 1
                        if b['witness'] is None:
                            b['witness'] = dict(word=w, phase=best[1], initial_height=best[2])
    for (u,z,h),b in buckets.items():
        residues = b.pop('residues')
        layers = [0]*(k+1)
        for a in residues:
            v,q = 0,a+1
            while v<k and q%3==0:
                v,q = v+1,q//3
            layers[v] += 1
        records.append(dict(u=u,z=z,k=k,h=h,**b,residues=len(residues),layers=layers))
    Path('results/legal-audit.json').write_text(json.dumps(dict(python=platform.python_version(),
        completed_k=k,evaluations=counter,prefix_comparisons=comparisons,records=records),indent=2)+'\n')
print('completed_k=10; evaluations='+str(counter)+'; prefix_comparisons='+str(comparisons))
print('u z k h words residues unresolved_words')
for r in records:
    if r['k'] in (4,7,10):
        print(*(r[c] for c in ('u','z','k','h','words','residues','unresolved_words')))
        if r['witness'] is not None:
            print('witness',r['witness'])
