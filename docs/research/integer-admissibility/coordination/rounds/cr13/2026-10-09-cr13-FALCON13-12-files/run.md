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
