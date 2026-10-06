# IBEX11/06 bounded word-level control search — outcome

Execution: local Python 3 standard library, no external services or packages.
Preregistration: [run.md](../run.md).
Checker: [control_search.py](../code/control_search.py).

Checker SHA-256:
\`60d3776637e4bd5b9da48ec8ff6badd63560efc40086d1a7573a324c3663f50d\`.

## Phase 1

The preregistered exhaustive search stopped at its first witness:

- \(u=8,\ z=5,\ n=13,\ k=5\);
- gap word \`10001111\`;
- \(D=1631>0\);
- all eight cyclic length-\(5\) factors are distinct;
- \(H_i=\gcd(C_i^{(5)},C_{i+5}^{(3)})=1\) for all \(i\).

## Phase 2 structured family

Family:
\[
W_{A,k}=1^A0^k1^k0,\qquad
k=\lceil(1-\log_3 2)u\rceil,\qquad
A=u-2k-1.
\]

Admissible positive-\(D\) family members checked for \(20\le u\le1000\):
**968**.

Members with
\[
H_i=\gcd(C_i^{(k)},C_{i+k}^{(u-k)})=1
\quad\text{for every }i:
\]
**82**.

Exact \((u,k,A)\) certificates:

\[
\begin{aligned}
&(29,11,6),(34,13,7),(35,13,8),(37,14,8),(39,15,8),\\
&(46,17,11),(53,20,12),(55,21,12),(56,21,13),(61,23,14),\\
&(62,23,15),(85,32,20),(87,33,20),(95,36,22),(103,39,24),\\
&(127,47,32),(142,53,35),(157,58,40),(159,59,40),(161,60,40),\\
&(174,65,43),(180,67,45),(183,68,46),(189,70,48),(192,71,49),\\
&(208,77,53),(213,79,54),(225,84,56),(237,88,60),(244,91,61),\\
&(249,92,64),(256,95,65),(285,106,72),(288,107,73),(298,110,77),\\
&(306,113,79),(335,124,86),(344,127,89),(358,133,91),(359,133,92),\\
&(360,133,93),(370,137,95),(375,139,96),(377,140,96),(411,152,106),\\
&(417,154,108),(429,159,110),(440,163,113),(441,163,114),(451,167,116),\\
&(465,172,120),(475,176,122),(484,179,125),(493,182,128),(549,203,142),\\
&(554,205,143),(559,207,144),(560,207,145),(561,208,144),(587,217,152),\\
&(620,229,161),(622,230,161),(630,233,163),(631,233,164),(636,235,165),\\
&(684,253,177),(696,257,181),(711,263,184),(712,263,185),(814,301,211),\\
&(819,303,212),(821,304,212),(841,311,218),(855,316,222),(890,329,231),\\
&(893,330,232),(909,336,236),(969,358,252),(976,361,253),(978,361,255),\\
&(993,367,258),(998,369,259).
\end{aligned}
\]

Largest checked all-coprime certificate:
\[
(u,k,A,z,n)=(998,369,259,628,1626).
\]
For its cyclic gap word \(1^{259}0^{369}1^{369}0\), the checker verifies
\(D=2^{1626}-3^{998}>0\) and \(H_i=1\) for all 998 fixed-\(k\) cuts.

The analytic parent contribution separately proves factor uniqueness for the
four-run family under \(1\le A\le k-2\). Thus the computation is used only for
the complementary-gcd certificate, not for the structural-complexity claim.

## Scope

These are **word-level closed controls**, not integer cycles. They retain a
primitive full cyclic exponent word, \(D>0\), exact block/complement
numerators, and maximal cyclic length-\(k\) factor complexity. They do not
impose \(D\mid\rho\), positive integral states, TRA legal-height placement, or
a common integer root.

Therefore the certificates refute only the implication
\[
\text{maximal long-factor complexity + cyclic word closure}
\Longrightarrow
H_i>1\text{ on some/many cuts}.
\]
They do not refute an integrality-sensitive common-content theorem.
