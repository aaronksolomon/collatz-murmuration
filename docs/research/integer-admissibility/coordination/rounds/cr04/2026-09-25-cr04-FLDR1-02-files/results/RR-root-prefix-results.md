# Certified root-driven prefix and whole-record rejection

Date: 2026-09-25. Status: Computer-assisted proved for the displayed finite
prefix certificates; their symbolic soundness and transfers are proved.
This file follows the [results standard](../../../../results-file-standard.md).
Verification, exact source versions and independent executions: [FLDR1/02][audit].

## Common Result Context

Use unchanged [CR03-R1][r1] with original all-rise observations, original
integer anchors and the COMMON tuple-conditioned legal-source distribution.
The core is $n=u+z$, $0<z<u$, $\gcd(n,u)=1$, $D=2^n-3^u>1$.
Write $m_t=\lfloor tn/u\rfloor$, $a_t=m_{t+1}-m_t-1$ on lifted cyclic
indices, $v=\operatorname{Green}(y)$, $x=v_0$ and
$m_{\rm mech}=\operatorname{Green}(\mathbf1)_0$. Fix $X=2^{30}$.
No unobserved integer states, second neighbor generation or separate root
for each supporting atom is imposed.

## RR-R50 — two certified outer prefix tests

### RR-R50.1 — the same-plateau decoder

Suppose consecutive ORIGINAL rises start at phases $p<q$, both at base height
$b$, end at $b+1$, and have no intervening rises. Put $d=q-p$.
Every supporting profile on that corridor has one high plateau of length
$K\in\{1,\ldots,d-1\}$. After multiplying the local source by $2^b$, let
$L^{(K)}$ be the relative profile: zero at $p$, one at $p+1,\ldots,p+K$,
then zero. For the actual original rise states $r,s$ define

```math
P=2\,3^d,\quad Q=2^{m_q-m_p+1},\qquad
C_K=\sum_{i=p}^{q-1}2^{m_i-m_p}3^{q-1-i}2^{1-L_i^{(K)}}.
```

The common Green recurrence necessarily gives
$s=(Pr+\sum_K\pi_K C_K)/Q$. The $C_K$ decrease strictly with $K$.
Original rise-end SUC fixes

```math
f(r)=3+a_{p+1}-\nu_2(9r+5)\in\{0,1\}.
```

For $f=0$ only $K=1$ is allowed; for $f=1$ only $K\ge2$ is allowed.
Original PRE at the next rise further requires

```math
[2^{1+a_{q-1}+\mathbf1_{K=d-1}}s]_9\in\{4,7\}.
```

Intersect these restrictions on the SAME $K$ before testing the convex
interval $Pr+\min C_K\le Qs\le Pr+\max C_K$. Require positive odd-unit
rise states with residue three modulo four. Forgetting cross-corridor
correlations produces an OUTER test; passing it is not R1 admission.

The five rise gaps below have types A,B,C,A,B. Their coefficients are:

| Type | $d$ | $P$ | $Q$ | $C_1,\ldots,C_{d-1}$ | $(a_{p+1},a_{q+1},a_{q-1})$ |
|---|---:|---:|---:|---|---|
| A | 9 | 39366 | 32768 | 120382,114550,106774,101590,94678,85462,79318,71126 | (0,1,0) |
| B | 7 | 4374 | 4096 | 12638,11342,10478,9326,8558,7534 | (1,1,0) |
| C | 8 | 13122 | 16384 | 46106,42218,39626,36170,33866,30794,26698 | (1,0,0) |

In each type $(C_2-C_{d-1})/Q<2$, while $K=1$ is a singleton.
There is therefore at most one possible next odd integer. The finite decoder
can take the first integer $s\equiv3\pmod4$ above the lower endpoint,
intersect with its predecessor restriction, and recheck the interval.
This never uses independently optimized left/right plateau choices.

### RR-R50.2 — TIGR2's canonical-root certificate

Assume $u\ge45$, $\log_2 3<n/u<65/41$, and the complete rise set on
edges $0,\ldots,42$ is

```math
(1,10,17,25,34,41),
```

with each rise at height zero to one and the mandatory $L_0=L_1=0$.
There is no rise at edge 42. Heights and the terminal stratum outside the
prefix are unrestricted.

**Bound Result.** Such a record has no R1 witness with $0<x\le X$.
Every admitted root would satisfy $x>X$.

**Proof and finite obligation.** Original head arithmetic gives
$x\equiv7\pmod8$, $3\nmid x$, hence $x\equiv7,23\pmod{24}$, and the
first rise state is $(3x+1)/2$. The first 43 mechanical increments are fixed:
their exact floor cell is $[19/12,65/41)$ and $2^{19}<3^{12}$ puts the core
inside its lower boundary. The five decoders are the displayed A,B,C,A,B;
at the final original rise-end successor impose $f\in\{0,1\}$, which is
necessary at base zero when there is no further rise.

The first-stage input period is $P_x=3\,2^{20}$, with endpoint increment
$5668704=32\,3^{11}$. The Green numerator translates by exactly the
denominator times that increment. Translations preserve the relevant residues
modulo four/nine and the valuation decisions (accepted valuations are at most
four; larger, rejected valuations remain outside the range). Thus both
acceptance and rejection are periodic at this first stage. Enumerating its
whole first period and lifting every passing pair through $X$ is exhaustive.
The exact completed counts are

```math
262144\text{ first-period inputs},\quad2952\text{ passing pairs};\qquad
1007616\to10848\to214\to5\to0.
```

Every full R1 witness would produce a chain in this outer test, so the empty
last set proves rejection. This tests rational common-source innovations,
not an unreported census of hidden integer trajectories. QED.

### RR-R50.3 — FOX2's released-boundary certificate

Assume $u\ge43$ and an arbitrary cyclic position $p$ has the 42-edge word

```text
101011010110101011010110101011010110101011
```

and complete rise offsets $(0,9,16,24,33,40)$, all at the SAME base
$b\ge0$ to $b+1$. There are no other rises on these 42 edges.
No canonical-head condition, leading predecessor guard or lower bound on
the final successor relative height is imposed.

**Bound Result.** Every R1 witness in this class has

```math
x_p=2^b\operatorname{Green}(y)_p>X,\qquad x_p\ge X+3.
```

**Proof and changed finite obligation.** Normalize locally by $2^b$. The
actual first rise is already an ORIGINAL integer odd-unit state $r=x_p$,
$r\equiv3\pmod4$; no virtual root is introduced. The same five plateau
decoders apply. Intermediate successor heights still lie in $\{0,1\}$.
At the last rise the original SUC rule and absence of another rise give only
$f\le1$; negative relative heights are deliberately allowed by the outer
test. They must not be discarded by importing the base-zero lower bound.

For this FREE first-rise state the period is $P_r=3\,2^{19}$ and endpoint
increment $1889568=32\,3^{10}$. The same exact translation and residue
argument applies to the first stage. Complete enumeration/lifting gives

```math
262144\text{ first-period inputs},\quad2952\text{ passing pairs};\qquad
2015234\to21638\to418\to8\to0
```

through the SAME ceiling $X$, using $f\le1$ at the final step. Hence no such
actual response chain exists below the ceiling. Original rise observations
and height translation preserve every used exponent and PRE/SUC predicate.
Finally $x_p\equiv3\pmod4$ gives the sharper integer threshold $X+3$. QED.

The two certificates bound DIFFERENT variables: RR-R50.2 bounds the canonical
root $x$, whereas RR-R50.3 bounds a first-rise state $r$. Do not replace one
ceiling by the other. Earlier guarded translations of TIGR2's test can have
larger first-rise states since $r=(3x+1)/2$; they are not numerically subsumed
by the released test. Their entrance and final lower guards remain necessary
when using the older decoder.

### RR-R50.4 — whole-record consequences and the benchmark

For the canonical-prefix class, $y\le\mathbf1$ gives $x\le m_{\rm mech}$.
Consequently $\lfloor m_{\rm mech}\rfloor\le X$ rejects the ENTIRE R1
record: every candidate root, tuple and common source, not merely an inner
source face. With $\delta=D/3^u$ the useful sufficient estimate is

```math
m_{\rm mech}<\frac{u(1+\delta)}{3\delta}.
```

It follows by bounding each coefficient
$2^{m_t}3^{u-1-t}<2^n/3$ and summing. Thus, when $u<3X$,
$\delta\ge u/(3X-u)$ is sufficient for whole-record rejection of this
prefix class. Survival implies the reverse STRICT critical-proximity bound;
it does not establish admission there.

For a released motif at $(p,b)$, put $\mathcal M_p=\operatorname{Green}(\mathbf1)_p$.
Positivity and the translated-floor formula give
$v_p\le\mathcal M_p<2m_{\rm mech}$. Therefore either

```math
\lfloor2^b\mathcal M_p\rfloor\le X
\quad\text{or}\quad
2^{b+1}m_{\rm mech}\le X+3
```

rejects every root of its record. These are record-dependent sufficient
conditions, not a proof that every zero contains a matching motif.

At $(n,u)=(24727,15601)$ exact arithmetic gives

```math
\lfloor m_{\rm mech}\rfloor=206178386<X.
```

The generated SG3 record has first rises $(1,10,17,25,34,41)$ and satisfies
the prefix hypotheses. Its full R1 admission is empty, despite the nonempty
legal/source geometry established for the construction. More generally,
every record at this row with that initial prefix is rejected. This does NOT
exclude other records of the row, arbitrary rise placements or all cycles.

The same initial coefficient cell is automatic for every generated SG3 row
with $u\ge1024$ and $0<\delta\le1/u$. Indeed
$(n/u-\log_2 3)\log2<1/u^2$, whereas
$100\,2^{65}>101\,3^{41}$ gives
$(65/41-\log_2 3)\log2>1/4141$.
The SG3 rise rule $t_j=\min\{t\in\{8j+1,8j+2\}:a_t=1\}$ then supplies
the six stated rises and no additional one through edge 42. This is the
OTTR2 O8 hypothesis inclusion, independently checked by LYNX2 and FLDR1,
composed here only with the independently verified $2^{30}$ certificate.
The stronger historical $2^{33}$ and $2^{39}$ ceilings are NOT imported.

**Compute Support.** The finite obligations above are supported by the
[unchanged RAVN2 independent checker][ravn-code], its [FLDR1 replay][tigr-run],
and the [FLDR1 independent released-boundary checker][fox-code] with
[complete output][fox-run]. These programs regenerate the coefficients,
cover their entire declared first periods and bounded lifts, and retain the
last nonempty traces. The first-period pair SHA-256 values are respectively
`9705bddc934b40ef1cad1798a4c5f2519152c340fa7b3177a64626fd7193ed86`
and `d9200e60beaeaca2ee182f1cf35aa2279f37128f4bb2e84dd820b8560954d6ac`.
The finite obligation is part of this all-source admission theorem; no
independent empirical-result or larger-census claim is created.

## Attribution and prior relationship

TIGR2 TC/TP4/TP5 owns the canonical-root/whole-record mechanism, independently
audited by RAVN2, IBEX2 and FOX2. FOX2 F1--F3 releases the entrance and final
lower boundary; FLDR1 supplies the independent changed-boundary verification.
IBEX2/ORCA2's guarded transports identified the boundary that cannot be silently
removed. Generic Green positivity, floor-word intervals and exact residue
lifting are ingredients, not separate discoveries. SG4-only bounds and
phase-specific cutoff optimizations are not separately promoted.

[r1]: RR-screened-carrier-model.md
[audit]: ../../../coordination/rounds/cr04/2026-09-25-cr04-FLDR1-02-rev.md
[ravn-code]: ../../../coordination/rounds/cr04/2026-09-25-cr04-RAVN2-04-files/code/independent_prefix_audit.py
[tigr-run]: ../../../coordination/rounds/cr04/2026-09-25-cr04-FLDR1-02-files/evidence/prefix-replay.json
[fox-code]: ../../../coordination/rounds/cr04/2026-09-25-cr04-FLDR1-02-files/code/released_prefix_audit.py
[fox-run]: ../../../coordination/rounds/cr04/2026-09-25-cr04-FLDR1-02-files/evidence/released-prefix-replay.json
