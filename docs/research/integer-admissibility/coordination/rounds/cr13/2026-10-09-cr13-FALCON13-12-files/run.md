# CR13 FALCON13/12 — bounded height-entropy adversarial numerical prerecord

- Date: 2026-10-09 America/Los_Angeles; agent FALCON13. Authorized active CR13 round; bounded mathematical verification only, not a Collatz cycle search.
- Frozen source CR13 r3; analytic candidates are independent of the results of this check. Source prior ORCA13-SP6.v1 and FALCON13-UNI1.v1. Python 3 stdlib, exact integers and \`math\` logs, no installs/network/models/background tasks.
- **Hypothesis to falsify:** The actual integer/basin class \(a\ge3,\eta=n-u\log_23\ge1/u\) can use \(M<u^2\) and \(\beta<3/(5a)\). For \(G(x)=(1+x)\ln(1+x)-x\ln x\), \(A=2/\ln3,\lambda=\ln2/\ln3,\rho=3/5,\ S=A+\lambda av\), define \(F_a(v)=S G(\rho/a+v/S)\). On \(0\le v\le1/(500\ln(a+1))\), propose \(F_a(v)<1\) uniformly in \(a\ge3\), with an independent analytic proof using \(F_a(0)<197/200\) and \(F'_a(v)<5.2\ln(a+1)\).
- **Checks/command:** one local Python 3 program, independent integer inequality \`2**480 * 3**283 < 5**400\`; and deterministic fixed grid of \(3\le a\le10000\) (all integers), \(v\in\{0,v_{\max}/2,v_{\max}\}\) evaluating \(F_a(v)\), derivative and strict margin. Total at most 30,000 double-precision function pairs, 10000 integers, under 5 seconds typical; stop and record any violation. This is *finite calibration*, not an infinite-range proof. No long searches, numerical Collatz trajectories or external jobs.
- **Falsifiers:** failure of the exact integer inequality, \(F_a(v)\ge1\) at a tested pair or \(F'_a(v)\ge5.2\ln(a+1)\); record smallest tested \((a,v)\) and details. If all pass, report maximum with argmax and remind that the uniform proof remains symbolic, not established by this run.
- **Future middle-attachment checks:** none authorized or executed by this prerecord. A separate exact generator/command must be preregistered before any AB1 integer-trajectory enumeration or completion scan.

## Execution result

See executed output below; prerecord above is retained unchanged.


### Executed bounded result (2026-10-09, Python 3 stdlib, after prerecord)

Command executed in one local Python 3 kernel (3.11+ compatible) using \`math.log\`; no external calls/packages and no repository modifications by the script.

~~~python
from math import log
rho, A, lam = 3/5, 2/log(3), log(2)/log(3)
def G(x): return (1+x)*log(1+x)-x*log(x)
def F(a,v):
    S=A+lam*a*v
    return S*G(rho/a+v/S)
def dF(a,v):
    S=A+lam*a*v
    x=rho/a+v/S
    return lam*a*G(x)+(A/S)*log(1+1/x)
assert 2**480 * 3**283 < 5**400
records = []
for a in range(3, 10001):
    v_max = 1/(500*log(a+1))
    for v in (0, v_max/2, v_max):
        records.append((F(a,v),dF(a,v)/log(a+1),a,v))
assert all(x[0] < 1 and x[1] < 5.2 for x in records)
print(max(records, key=lambda x:x[0]))
print(max(records, key=lambda x:x[1]))
~~~

Exact integer inequality true. Evaluated **29,994** \((a,v)\) pairs across \(3\le a\le10000\) with the 3 predeclared values of \(v\). Maximum \(F_a(v)\) approximately **0.9883433815132504**, at \(a=3,\ v=0.0014426950408889636=1/[500\ln4]\). Maximum normalized derivative \(F'_a(v)/\ln(a+1)\) approximately **2.030694525712311**, at \(a=3,v=0\). No threshold violations or exceptions. \(F_3(0)\approx0.9842843671356434\); conservative symbolic margin \(1-(197/200+5.2/500)=0.0046>0\).

These finite tests are **not** the uniform \(a\to\infty\) proof: exact integer certification and the analytic monotonicity/differentiation bounds in FALCON13/12 supply that. No Collatz existence/cycle assertion follows.


## Prerecord B — independent HERON13/10 PD1c language-count falsification

**Theory question:** does the corrected *Dyck-prefix* bad-run encoding distinguish every locally legal height path (where the previous balanced-Dyck code lost its final height), and is its new \(42\cdot4^m\) run-count bound valid? Does a binary-height clean run admit no more than \(2F_{\ell+3}\) paths even when its terminal height 2 is permitted? These are *finite checks* supporting, not proving, an independent semantic audit of [HERON13/10 H13-PD0c–PD3c](../2026-10-09-cr13-HERON13-10-work.md) (author-corrected source), before any attempt to reuse its density statement.

**Bounded domain and program:** enumerate all mechanical edge codes \(c\in\{0,1\}^m\) for \(m=0,\dots,6\), all locally legal nonnegative integer height paths starting \(h\in\{0,1,2\}\), with \(L_{i+1}\le L_i+c_i\), encode \(U^h\prod_i(U D^{L_i+1-L_{i+1}})\), test injectivity **at each fixed h** and path count \(\le42\cdot4^m\). Separately for each \(\ell=0,\dots,12\) and all \(c\in\{0,1\}^\ell\), count height-0/1-started paths with clean exponent \(e_i=1+c_i+L_i-L_{i+1}\in\{1,2\}\), all pre-edge heights \(\le1\), terminal height \(\le2\), and test count \(\le2F_{\ell+3}\). Python 3 stdlib, no network/packages or repository code mutation; at most \(2^{13}\) code strings plus finite locally bounded path states and a few integer arithmetic operations per state; stop on first counterexample and save smallest witness. **No claim about all length-s paths from a finite pass.** No source/promotion files will be modified.


### Prerecord B executed result (Python 3 stdlib; no external calls)

The following independent algorithm, executed **after** the above prerecord, checks exactly the declared finite languages:

~~~python
from itertools import product
from collections import defaultdict

def paths(c, initial):
    states = [(initial,)]
    for edge in c:
        states = [p + (v,) for p in states
                  for v in range(p[-1] + edge + 1)]
    return states

def code(p):
    return "U"*p[0] + "".join(
        "U" + "D"*(p[i]+1-p[i+1]) for i in range(len(p)-1))

bad_paths_checked = 0
for m in range(7):
    for c in product((0,1), repeat=m):
        total = 0
        for h in (0,1,2):
            pp = paths(c,h)
            encodings = [code(p) for p in pp]
            assert len(set(encodings)) == len(pp)
            total += len(pp)
            bad_paths_checked += len(pp)
        assert total <= 42 * 4**m

fib = [0,1]
for j in range(2,18):
    fib.append(fib[-1]+fib[-2])
clean_words_checked = 0
for ell in range(13):
    for c in product((0,1),repeat=ell):
        dp = {0:1, 1:1}
        for bit in c:
            nxt = defaultdict(int)
            for h,ways in dp.items():
                if h > 1: continue
                for new_h in range(h+bit+1):
                    exponent = 1+bit+h-new_h
                    if 1 <= exponent <= 2:
                        nxt[new_h] += ways
            dp = nxt
        assert sum(dp.values()) <= 2*fib[ell+3]
        clean_words_checked += 1
print(bad_paths_checked,clean_words_checked)
~~~

Results: **56,023** locally legal bad-run height paths checked, **zero prefix-encoding collisions** at a fixed initial height, zero \(42\cdot4^m\) bound violations for \(m\le6\) and every length-\(m\) binary mechanical edge sequence. The largest ratio observed of total bad-run count to that generous cap was \(3/42=0.07142857\) at \(m=0\).

A total of **8,191** binary mechanical edge strings for clean lengths \(\ell=0,\ldots,12\) were tested; **zero** \(2F_{\ell+3}\) clean-run count violations. The maximum tested ratio was \(4/6=2/3\) at \(\ell=1,c=(1)\).

These checks falsify neither corrected H13-PD0c nor its clean-run transition premise. They are only finite sanity evidence. The general injectivity, Fibonacci bound and actual-integer factor transport are independently reasoned in FALCON13/12, not established by 56,023 cases.
