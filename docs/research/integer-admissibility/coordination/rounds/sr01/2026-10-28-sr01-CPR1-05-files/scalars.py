"""Independent fixed-integer arithmetic for the integration statements."""
from fractions import Fraction
import json
from pathlib import Path
import signal

signal.alarm(30)
def require(ok):
    if not ok:
        raise ValueError('Fixed scalar obligation failed')
n, u = 10456, 6597
require(1000*2**n > 1001*3**u)
require(665*2**n < 667*3**u)
require(3*2**n < 4*3**u)
require(2**1054 < 3**665)
require(3**5985 < 2*2**9486)
cap = (Fraction(2**485, 3**306)-1)*960407 - (1-Fraction(2**306,3**306))
require(981 < cap < 982)
p3 = [3**t for t in range(u+1)]
f = [v.bit_length()-1 for v in p3]
def numerator(word):
    out = 0
    for j, b in enumerate(word):
        out = 3*out + 2**j if b == '1' else out
    return out

def hull(word, count):
    a = word.count('1'); h = len(word); r = count-a
    common = p3[r]*numerator(word)
    return common + 2**h*(p3[r]-2**r), common + sum(p3[count-1-t]*2**f[t] for t in range(a,count))
words = [(614395,'1101101101'),(614399,'1111111111'),(614911,'1111111110')]
for root, word in words:
    x = root
    for b in word:
        require(x%2 == int(b))
        x = (3*x+1)//2 if int(b) else x//2
N,A,L,V = 6809,4296,3647,2301
plo,phi = hull(words[0][1][:9], A)
slo,shi = hull(words[1][1][:9], V)
for y in (614399,614911):
    m = 614395; gap = y-m
    P = (2**N-p3[A])*m + 2**N*gap
    S = (2**L-p3[V])*m - p3[V]*gap
    require(plo < P < phi)
    require(slo < S < shi)
    require(p3[V]*y < 2**L*m)
# Reconstruct the historical complete 192-way necessary-condition certificate.
small_cap = 1 + Fraction(82, Fraction(2**65, 3**41)**6-1)
require(1152 < small_cap < 1153)
deadlines = [65*t//41 for t in range(41)]
first_failures = []
for root in [12*k+r for k in range(96) for r in (7,11)]:
    x = root; odd_positions = []; first = None
    for j in range(29):
        s = len(odd_positions); v = 41-s; r = 65-j
        feasible = (0 <= v <= r and
                    all(p <= deadlines[t] for t,p in enumerate(odd_positions)) and
                    (v == 0 or j <= deadlines[s]))
        if feasible:
            E = 2**r*root-3**v*x
            lo = 3**v-2**v
            hi = sum(3**(40-t)*2**(deadlines[t]-j) for t in range(s,41))
            feasible = lo <= E <= hi
        if not feasible and first is None:
            first = j
        if j < 28:
            if x%2:
                odd_positions.append(j)
                x = (3*x+1)//2
            else:
                x //= 2
    require(first is not None)
    first_failures.append((root,first))
require(sum(j == 0 for _,j in first_failures) == 62)
require([(m,j) for m,j in first_failures if j == 28] == [(223,28)])
result = {'status':'PASS', 'exact_power_inequalities':5, 'small_row_roots':192, 'small_row_native_transitions':5376, 'small_row_last_failure':[223,28], 'native_transitions':30,
          'hull_comparisons':4, 'return_ratio_comparisons':2, 'width_interval':[981,982],
          'scope':'SRAT-R3 coarse powers, SRNP-R8 fixed control, and complete SRSM-R5 certificate'}
(Path(__file__).parent/'scalar-verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result)); signal.alarm(0)
