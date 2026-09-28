import json
from pathlib import Path

source = json.loads(Path('results/legal-audit.json').read_text())
checks = []
steps = 0
for r in source['records']:
    u,z,k,h = (r[c] for c in ('u','z','k','h'))
    numerator = 2**(h+1) * 2**(u+z) * (3+k)
    denominator = 3**(u+1)
    ceiling = (numerator+denominator-1)//denominator
    assert ceiling <= 500
    accepted = set()
    for N in range(1,ceiling,2):
        x = -N
        word = []
        for j in range(k):
            steps += 1
            assert steps <= 300_000
            q = 3*x+1
            e = 0
            while q % 2 == 0:
                e += 1
                q //= 2
            x = q
            word.append(e)
        if x != -1:
            continue
        for t in range(u):
            for l0 in range(h+1):
                height = l0
                valid = True
                for j,e in enumerate(word):
                    aj = (t+j+1)*z//u-(t+j)*z//u
                    height += aj-(e-1)
                    if height < 0:
                        valid = False
                        break
                if valid and height <= h:
                    accepted.add(tuple(word))
    assert len(accepted) == r['unresolved_words'], (r,accepted)
    checks.append(dict(u=u,z=z,k=k,h=h,N_strict_ceiling=ceiling,
                       unresolved_words=len(accepted),words=sorted(accepted)))
Path('results/shadow-check.json').write_text(json.dumps(dict(steps=steps,
    all_counts_match=True,checks=checks),indent=2)+'\n')
print('All 60 legal unresolved-history counts match negative-shadow enumeration.')
print('negative_steps='+str(steps)+'; max_N_ceiling='+str(max(r['N_strict_ceiling'] for r in checks)))
