import json
import math
import platform
from pathlib import Path

ROWS = [(41, 24), (101, 61)]
LIMIT = 500_000
counter = 0
out = []

def compositions(total, length, prefix=()):
    if length == 1:
        yield prefix + (total,)
        return
    for first in range(1, total - length + 2):
        yield from compositions(total - first, length - 1, prefix + (first,))

for u, z in ROWS:
    assert math.gcd(u, z) == 1 and 2 ** (u + z) - 3 ** u > 1

for k in range(1, 11):
    modulus = 3 ** k
    emax = max((k * (u + z) + u - 1) // u + 2 for u, z in ROWS)
    assert emax <= 19
    by_e = {}
    for total in range(k, emax + 1):
        hist = {}
        for word in compositions(total, k):
            counter += 1
            assert counter <= LIMIT
            a, prefix_sum, rho = 0, 0, 0
            for j, e in enumerate(word):
                rho += 3 ** (k - 1 - j) * 2 ** prefix_sum
                prefix_sum += e
                mod_j = 3 ** (j + 1)
                a = ((3 * a + 1) * pow(2 ** e, -1, mod_j)) % mod_j
            assert a == (rho * pow(2 ** total, -1, modulus)) % modulus
            hist[a] = hist.get(a, 0) + 1
        assert sum(hist.values()) == math.comb(total - 1, k - 1)
        by_e[total] = hist
    for u, z in ROWS:
        for h in range(3):
            lo = max(k, k * (u + z) // u - h)
            hi = (k * (u + z) + u - 1) // u + h
            hist = {}
            for total in range(lo, hi + 1):
                for a, count in by_e[total].items():
                    hist[a] = hist.get(a, 0) + count
            layers = [0] * (k + 1)
            for a in hist:
                v, b = 0, a + 1
                while v < k and b % 3 == 0:
                    v, b = v + 1, b // 3
                layers[v] += 1
            out.append(dict(u=u, z=z, k=k, h=h, E_min=lo, E_max=hi,
                            words=sum(hist.values()), residues=len(hist),
                            unresolved_words=hist.get(modulus - 1, 0),
                            residue_valuation_layers=layers))
    Path('results/audit.json').write_text(json.dumps(dict(python=platform.python_version(),
        completed_k=k, evaluations=counter, records=out), indent=2) + '\n')

print('completed_k=10; evaluations=' + str(counter) + '; records=' + str(len(out)))
print('u z k h words residues unresolved_words layers')
for r in out:
    if r['k'] in (4, 7, 10):
        print(*(r[c] for c in ('u', 'z', 'k', 'h', 'words', 'residues', 'unresolved_words')),
              r['residue_valuation_layers'])
