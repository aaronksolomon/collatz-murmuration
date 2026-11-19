# Independent review of ONYX4's native 485/306 witness

Date: 2026-11-18, America/Los_Angeles.
Reviewer: `/root/onyx4_witness_audit`, independent noncoauthor of the
construction and producer code.
Object: [witness.json](witness.json), SHA-256
`262f641ec4656df39f7a30a6504af036f2aaf65cd352a46edbdf371a909dbf88`.
Scope: the full target population in [the frozen SR04 direction](../sr04-direct.md),
selected direction Git blob `e03941ba0186c4723d7916858ddfb6dde5c5a51a`.
Status: **ACCEPT — exact saved-witness verification and semantic consequence.**
Next discriminator: study general construction/occupancy mechanisms; neither
minimum entrance nor prevalence is established by this one witness.

## 1. Verified result

The entrance and selected endpoint are

```math
x=23\cdot2^{94}-1
=455561934457019941162877714431,
```

```math
T^{485}(x)=y
=455096479164449038872094717496,
\qquad
E=x-y=465455292570902290782996935>0.
```

An independent implementation of the shortcut recurrence verifies all 485
transitions and all 486 saved states, exactly 306 odd **sources** among
indices 0 through 484, and every state strictly above two. It reproduces the
entire saved chronological parity word. The endpoint is even, which the
target permits. The exact integer comparison gives

```math
465455292570902290782996935^{10}
<
455561934457019941162877714431^9.
```

The complete two integers and their strictly positive difference are retained
in [independent-verification.json](independent-verification.json). Thus there
is no rounding threshold or approximate logarithmic decision in this result.

For descriptive purposes only, 100-digit Decimal arithmetic gives

| Quantity | Approximate value |
|---|---:|
| $\log_2x$ | 98.5235619560570129 |
| $P_{\rm end}$ | 9.93478888679498246 |
| $Q_{\rm end}$ | 0.100836679973325035 |
| $x^9/E^{10}$ | 1.77070872285826502 |
| First state below the entrance | time 479 |
| Minimum state | 89895600822607217554981672591 |
| Minimum time | 481 |
| Maximum state | 41158621447348127131384048557671143306071086828 |
| Maximum time | 99 |

In particular the survivor check is far from a $1,2$ boundary. The trajectory
is eligible even though its first descent occurs before step 485. It does
**not** supply a first-descent-at-485 counterexample.

## 2. Independent arithmetic route

[The verifier](independent_verify.py) imports no producer code and reads no
producer summaries. It starts from $23\cdot2^{94}-1$ and implements an odd
transition from the quotient/remainder decomposition $v=2q+1$ as $3q+2$;
an even transition is $v/2$.

Separately, from the regenerated odd-source positions
$p_0<\cdots<p_{305}$, it evaluates the direct sum

```math
\rho=\sum_{t=0}^{305}3^{305-t}2^{p_t}.
```

This gives

```math
\rho=
609617568167658327137860870463996984351207708792772810073773450725990816421534314271233195425393476748847865105188412656817321452485276717531363273.
```

The following independent identities and inequalities hold exactly:

```math
2^{485}y=3^{306}x+\rho,
\qquad
[-(3^{306})^{-1}\rho]_{2^{485}}=x,
\qquad
0<x<2^{485},
```

```math
D=2^{485}-3^{306}>0,
\qquad
D^{10}x<2^{4850},
\qquad
0<\rho<Dx,
\qquad
2^{485}E<Dx.
```

The modular inverse is computed modulo $2^{485}$; it exists because
$3^{306}$ is odd. These checks establish that the actual entrance is the
least positive representative of the regenerated native cylinder. The
forward replay already proves native realization; this algebraic computation
is an additional independent consistency check, not a second obstruction.

Reproduction command from the repository root:

```bash
python docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-18-sr04-ONYX4-01-files/independent_verify.py
```

The receipt records 22 exact checks, all passing, and both the reviewed
witness hash and the verifier hash. The verification is one saved trajectory,
not a fresh search or census.

## 3. Mechanism and strongest-prior comparison

The native initial run has exactly 94 odd sources. For every
$0\le j\le94$, independently checked in the replay,

```math
T^j(x)=23\cdot3^j2^{94-j}-1.
```

The state at time 94 is even. The remaining 391 native steps contain exactly
212 odd sources. Those tail counts are established by the actual replay;
the prefix formula alone does not imply them.

The fixed root of the full word is

```math
\xi_W=\rho/D\approx5972.81457889895,
\qquad
\xi_W/x\approx1.3110872808\cdot10^{-26}.
```

Consequently the root-alignment contribution is only

```math
P_{\rm end}-P_0\approx1.8914991182\cdot10^{-26}
\quad\text{bits}.
```

The attained quality comes from realizing the exact near-critical signature
at entrance height about 98.524 bits, below the unconditional descending
criterion's 99.348-bit scale. Its tiny root ratio does not exhibit exceptional
root alignment. Its minimum is still approximately $0.1973290436x$, so
the witness likewise does not require a numerically small visited state of
the type used to obtain the published recovery envelope.

The prior direction already proved that a descending native target below
$X_0$ has the required quality. The new ingredient here is an explicit native
target in that regime, with its actual tail attached. This is more than
a failure of a proposed generator, a symbolic profile, or an independently
feasible prefix/suffix pair.

## 4. Correctness and scientific consequence

**Proof correctness: ACCEPT.** Every hypothesis of the full SR04 target is
verified on one actual connected integer trajectory. The exact quality
inequality follows directly from integer arithmetic.

**Scientific consequence: ACCEPT.** This single witness refutes the SR04
hypothesis that the full native 485/306 population has no
$Q_{\rm end}>1/10$ member. The conclusion uses no recovery certificate,
verified convergence basin, probabilistic address assumption, asymptotic
onset, or external theorem. It is compatible with $P_{\rm end}<10$ and the
existing exclusion of exact cycles, because its endpoint miss is nonzero.

**Limits.** The witness does not establish a smallest entrance, prevalence,
an infinite family, the best endpoint quality, an all-time closest return,
a first-descent-at-485 example, a counterexample on the larger 10456/6597
row, or any failure of cycle exclusion. The construction's general tail
count mechanism remains a research question. No surviving defect in the
claimed single-witness refutation was found.


## 5. Separate review of the proposed Entry 2 consequences

Reviewed object: the exact two statements sent by ONYX4 to this independent
reviewer after the witness replay. This subsection does not yet pin an assembled
work-file revision. Both statements are **ACCEPTED as supplied**, with the
prior/result distinction below. No numerical search was performed.

### 5.1 All positive lifts of this one native cylinder

Write $A=2^{485}$, $C=3^{306}$, $D=A-C$, $r=x$, $s=y$ and
$e=r-s>0$. For each integer $k\ge0$, the same native source word sends

```math
r+kA\longmapsto s+kC,
\qquad
E(k)=e+kD.
```

At each proper source time $j<485$, the lifted state differs from the base
state by $k3^{u_j}2^{485-j}$, an even integer. Thus the entire source parity
word is unchanged; every lifted state is at least the base state, and survival
also holds. Since $0<r<A$, these are all positive integer entrances in this
native cylinder.

The relative miss increases strictly because

```math
Dr-Ae=As-Cr=\rho>0.
```

Equivalently, for any $k_2>k_1\ge0$, the difference of relative misses
has positive numerator $(k_2-k_1)\rho$. The endpoint remains positive and
strictly below its entrance, so the precision is positive and decreases
strictly to $P_0$. Meanwhile $\log_2(r+kA)$ increases strictly. Hence the
normalized quality decreases strictly to zero.

The saved witness satisfies the exact inequality

```math
1024e-r=21064285135584004598911147009>0,
```

so $P(r)<10$. For every integer $k\ge1$,

```math
Q(r+kA)<\frac{P(r)}{485}
<\frac{10}{485}<0.021.
```

Thus **exactly the least entrance $k=0$ in this positive native cylinder
exceeds quality $1/10$**. This is an elementary same-word lift consequence
of the existing cylinder/affine identities, not a new general occupancy
theorem. It explains precisely why large lifts of the very same word lose
the quality threshold. The earlier limitation concerning an infinite family
refers to an infinite family of high-quality counterexamples; this lift family
is infinite, but only its first member qualifies.

### 5.2 Explicit correction bound from the minimum odd source

For any actual path with these counts, let $m$ be the minimum of its 306
odd source states and put $c=306/(3m)$. Assume $c<1$. The product identity gives

```math
\frac yx=(1-g)
\prod_{j<485,\ x_j\ \mathrm{odd}}
\left(1+\frac1{3x_j}\right).
```

Every factor is greater than one, and

```math
\log\prod_j\left(1+\frac1{3x_j}\right)
<\sum_j\frac1{3x_j}
\le c
<-\log(1-c).
```

Therefore

```math
\frac yx<\frac{1-g}{1-c}.
```

If $c<g$, this is strictly less than one, proving descent. Combining this
bound with the exact affine identity gives

```math
\frac{\xi_W}{x}
=\frac{y/x-(1-g)}{g}
<
\frac{(1-g)c}{g(1-c)}
=
\frac{(1-g)306}{g(3m-306)}.
```

For the actual witness,

```math
m=89895600822607217554981672591,
\qquad
c\approx1.1346495164\cdot10^{-27}<g,
```

and the upper bound on $\xi_W/x$ is approximately
$1.1093976333\cdot10^{-24}$. The inequality $c<g$ was checked without
logs by $306A<3mD$; the actual root bound was also checked in integers as
$\rho(3m-306)<306Cr$.

This is an explicit elementary corollary of SRRP-R1's product correction
identity, appropriately labeled as such. It confirms that the observed
quality is compatible with a negligible additive correction and does not
depend on low-state recovery. It does not constrain trajectories whose odd
source minimum fails the stated inequality, and it supplies no independent
probabilistic model for the tail.


## 6. Exact assembled Entries 1–2 review

Reviewed file:
[2026-11-18-sr04-ONYX4-01-work.md](../2026-11-18-sr04-ONYX4-01-work.md).
SHA-256 of the exact full-file bytes read:
`77c29cb85927308e8eb7379b290a8d2b95292d441204e25f44f06b4eeaf8a96c`.
Review scope is the orientation and Entries 1–2. Entry 3 is a separately
attributed literature comparison and is not a premise of the accepted
mathematics; this review does not independently endorse its external-source
claims. The unchanged 22-check witness receipt was reused rather than rerun.

### 6.1 Dispositions

- **Entry 1 and orientation: ACCEPT.** The definitions, exact witness, error,
  native parity count, extrema, first-descent time, integer quality criterion
  and scientific consequence match the independently verified object.
  The stated limitation to the full population, rather than the
  first-descent-at-485 subclass, is explicit. The last four source states
  at times 481 through 484 were additionally checked to be odd.
- **Entry 2.1, correction proof and numerical bounds: ACCEPT.** The general
  product argument agrees with §5.2 above. Exact integer evaluation on the
  saved witness confirms $m>2^{96}$, $D>2^{475}$ and
  $3m-306>2^{97}$. Therefore
  ```math
  \frac{\xi_W}{x}
  <\frac{2^{10}\cdot306}{3m-306}
  <306\cdot2^{-87}
  <2^{-78},
  ```
  where the last step is $306<2^9$. With
  $t=\xi_W/x\in(0,1/2)$, the two elementary logarithmic bounds in the
  work file imply $-\log_2(1-t)<4t<2^{-76}$ exactly. The strict saved
  scale inequality gives $P_0/\log_2x>1/10$, so the quality does not rely
  on the correction.
- **Entry 2.1, scientific wording: RESTRICT to its demonstrated quantitative
  meaning.** The prose phrase “a numerically small visited state” has no
  universal numerical definition. The exact supported conclusion is that
  quality above $1/10$ on this finite row does not force any visited state
  to be at most $2^{96}$, nor does it force
  $\xi_W/x\ge2^{-78}$. In that explicit sense the claimed mechanism
  separation is accepted. No arbitrary alternative definition of “small”
  is excluded.
- **Entry 2.2, complete positive-cylinder lift classification: ACCEPT.**
  The common source parities, full target survival, affine endpoints,
  positive error, strict monotonicities, limit statements and finite
  $10/485$ bound are valid as written. The conclusion that exactly $k=0$
  exceeds quality $1/10$ applies to this one entire native cylinder and
  is not generalized to all words.
- **Entry 2.3: ACCEPT as an unresolved next question, not a result.**
  No first-descent-at-485 conclusion or negative family-wide conclusion
  is asserted there.

No mathematical defect or omitted target predicate was found in the assembled
proof. The only restriction is the quantitative interpretation of the
descriptive “numerically small” sentence. No producer rerun, larger search,
new external theorem or recovery-envelope dependency was needed for this
assembly review.


## 7. Exact assembled Entry 4 review and earlier wording delta

Reviewer remains `/root/onyx4_witness_audit`, acting only as an independent
proof auditor, not a coauthor of G1–G3.
Reviewed file:
[2026-11-18-sr04-ONYX4-01-work.md](../2026-11-18-sr04-ONYX4-01-work.md).
SHA-256 of the exact full-file bytes:
`e2e8af27f159f4ec5ab6c30c5ee72b222b62d54a68f782ea5818f9a718b59905`.

**Overall disposition: ACCEPT — correctness and stated finite scientific
consequence.** This review covers the assembled Entry 4 and the described
wording/uptake changes to Entry 2. It does not promote a canonical theorem
or establish external novelty.

### 7.1 G1: interval exclusion and descent time

**ACCEPT without an assumption $q\le u$.** The proof correctly obtains
$0<\eta<1/u$, classifies prefix coefficients by the sign of the integer
$\delta_j$, and applies the complementary suffix to the same actual state.

The zero-odd suffix case is handled: at a proper boundary its determinant
would be $q(n-j)>0$, contradicting $1-\delta_j\le0$. Hence every suffix
used as expanding has a positive odd count and a strictly expanding
coefficient. Likewise a nonempty prefix with $\delta_j\le0$ cannot have
zero odd count. All necessary strict inequalities survive.

Both displayed implications are equivalences because the determinant cases
exhaust the integer possibilities and the state regions $x_j>x$ and
$x_j<y<x$ are disjoint. Boundary $n$ has determinant one and is descending
by hypothesis, so the first-descent and first-coefficient-crossing minima
exist and agree. No exact return, cyclic minimum or first-descent-at-$n$
assumption is concealed in this step.

The stated extension to positive prescribed affine branch paths is also
valid. The proof uses positive states, the two prescribed branch maps,
their nonnegative offsets and integer branch counts; it does not use an
ordinary integer lattice inequality. In that extension “odd count” means
the number of prescribed odd branches, not parity of a real state.

### 7.2 G2: the quantitative gap and unique window minimizer

**ACCEPT with the added $q\le u$ and $c-1\ge g$ hypotheses.**
Coprimality of $p,q$ follows from $qn-pu=1$. The determinant-zero case
therefore has $(j,a_j)=(kp,kq)$ with $k\ge1$. In the negative-determinant
case the estimate
$1/q\ge1/u>\eta$ is valid precisely under the stated additional size guard.
Thus the coefficient lower bound by $c$ is proved for every expanding
proper prefix.

The full positive offset gives $E<gx$ strictly. This pays uniqueness even
when $c-1=g$: every proper state above $x$ misses by at least $gx>E$,
and every proper state below $y$ misses by more than $E$. G1 supplies full
coverage of the proper times. The excluded initial time zero is not
accidentally included in the closest-return window.

### 7.3 G3 and the fixed controls

**ACCEPT.** The exact row arithmetic was independently checked during the
preceding message-level review and is reused here. In particular,

```math
53\cdot485-84\cdot306=1,\qquad
2^{84}<3^{53},\qquad
3^{306}<2^{485},
```

and

```math
2^{401}3^{53}+3^{306}-2^{486}
=
106748538078084220200824133475675826556043930684944649825631520618514087713767983280461728414965752017887701770780496325476638622644980178057161
>0.
```

Therefore every descending path with this row has a unique closest return
through time 485 at its endpoint. For $x>2$, maximizing the stated quality
over that window is equivalent to minimizing the positive miss, so the
quality interpretation follows. This proves no all-time claim.

The $x=75$ control was independently replayed in the earlier review. Its
misses $38,95,10,53,11$ and failure of the coefficient-gap guard are correct.
The determinant-two control is also exact: the native branches send
$13\to20\to10\to5\to8$, with two odd sources, total determinant two,
and proper state $10\in(8,13)$. Each two-step half has coefficient $3/4$.
It demonstrates that replacing the unit determinant by two invalidates G1.

The fixed-check implementation and saved receipt were inspected at these
SHA-256 values:

- `mechanism_verify.py`:
  `0c207b5f95da3f0421991ee0260e7869d9e0cec88707265d8b21dbd6a30db123`.
- `mechanism-verification.json`:
  `4764f821d0e2b6754ca3c6b9d79bc1da23dc55a45a0d86c9452fa1006e5aae07`.

The implementation correctly encodes the native step, odd-source count,
determinants, exact row inequality, state classification and unique-window
minimum. The saved results instantiate the proof on the two supplied
target paths. The ONYX4 full trajectory already has the independent
22-check review above; no unchanged full trajectory was rerun for this
assembly review. The AGATE4 fixture replay is the separately attributed
ONYX4 check shown in the inspected code/receipt, not a claimed additional
replay by this reviewer.

The run record transparently reports 1,464 actual fixture transitions
against the declared 979, caused by replaying the unchanged ONYX4 fixture
once more for its minimum. This accounting deviation adds no seed, parameter
or coverage claim and does not affect the mathematical proof. It was not
hidden or used as evidence of a broader computation.

### 7.4 Prior comparison, consequence and resolved wording restriction

**Scientific consequence: ACCEPT.** The same integer determinant resource
is present in the inspected SRSM-R1 and SRNP-R1 antecedents. The new
application explicitly joins an open path by $y<x$ and derives the
endpoint interval exclusion; its added quantitative gap then identifies a
universal bounded-window minimizer on 485/306. This is a substantive finite
prediction shared by different attained shapes. It supplies neither native
existence nor an ordinary-entrance occupancy law.

The work correctly labels this as a newly stated finite corollary/application
of existing determinant geometry, preserves candidate status, and makes no
external novelty claim. The author's broader targeted duplicate search is
reported as such; this audit independently checked the two identified
strongest structural antecedents, not an exhaustive external literature.

The Entry 2.1 wording now states the exact thresholds $2^{96}$ and
$2^{-78}$. **The descriptive restriction recorded in §6.1 is resolved.**
Replacing Entry 2.3's contemplated first-descent search with the already
supplied AGATE4 attainment introduces no new theorem premise into G1–G3,
and the file explicitly says no such ONYX4 search was run.

No missing hypothesis, clock error, incorrect state-domain transfer or
unproved all-time extrapolation was found in this exact assembly.


## 8. Exact assembled Entry 5 and final mathematical frontier

Reviewer: `/root/onyx4_witness_audit`, independent audit role.
Reviewed file:
[2026-11-18-sr04-ONYX4-01-work.md](../2026-11-18-sr04-ONYX4-01-work.md).
SHA-256 of the exact full-file bytes:
`fcf0308ce4e82691a080e210a1035440c029d1cfacd49b329e08f49e228de016`.

**Disposition: ACCEPT — correctness and stated finite scientific
consequence.** This is a semantic review of the assembled G4–G6 and
frontier definition. No numerical check, trajectory replay or search was
performed for it. Entries 1–4 retain their preceding dispositions.

### 8.1 G4: endpoint order is unnecessary for the state bounds

The same positive length-$n$ branch path with $u$ odd branches is retained
from G1; only the endpoint-order assumption is removed. The two endpoints
are not independent free values. Under the neighboring, unit-determinant
and $q\le u$ hypotheses, whichever proper segment has nonpositive
determinant has coefficient at least $c$, contains an odd branch and
therefore has strictly positive offset. This proves exactly

```math
\delta_j\le0\Longrightarrow x_j>cx,
\qquad
\delta_j\ge1\Longrightarrow x_j<y/c.
```

The determinant alternatives still exhaust every proper boundary.
The claimed excluded closed band is valid when $y/c\le cx$, including
the equal-endpoint case in which it is a singleton. When those band
endpoints reverse, the text correctly makes no nonempty excluded-band
claim. No descending endpoint was used.

### 8.2 G5: sufficient closest-return interval

The descending and ascending cases in the assembled proof are correct.
For $r\le1$, the lower guard $r\ge2-c$ supplies
$(c-1)x\ge(1-r)x$, while $x_j<y/c<y$ handles the other band.
For $r\ge1$, the upper guard implies
$r\le2c/(c+1)<c$ and

```math
1-r/c\ge r-1.
```

Hence above-band states exceed $y$, and below-band states have misses
strictly larger than $y-x$. Equality in either ratio guard is harmless
because the state bounds are strict.

At $r=1$, the endpoint error is zero and all proper-state errors are
strictly positive. The file correctly states unique exact return in the
bounded window without evaluating a zero-error precision quotient.
No necessity or optimality of this sufficient interval is claimed.

### 8.3 G6 and descending recovery

The ascending 485/306 threshold is the exact specialization

```math
\frac{c-1}{c+1}
=
\frac{3^{53}-2^{84}}{3^{53}+2^{84}}.
```

The guard is retained explicitly, with no ascending-attainment assertion,
no proof that a normalized-quality threshold implies it, and no coverage
claim over all ascending endpoints. For descending 485/306 paths,
$E/x<g<c-1$ indeed implies $r>2-c$, recovering G3 automatically.

**Scientific consequence: ACCEPT.** The same reviewed determinant/affine
mechanism now describes either endpoint direction and gives a precise
conditional ascending consequence while preserving the stronger
unconditional descending specialization. It does not establish a new
integer-admission obstruction, all-time bound or prevalence statement.

### 8.4 Frontier definition and retained attachment

The frontier explicitly returns to the original forced-rise family; its
$q$ is newly declared as the positive odd multiplier, rather than the
lower-neighbor denominator used in G1–G6. For the displayed
$x=2^aq-1$, the initial $a$ sources are native and odd and the actual
state at the cut is $3^aq-1$. The sum indexed by
$j=0,\ldots,484-a$ includes exactly $485-a$ sources and requires
$306-a$ additional odds. Thus it states the remaining count obligation
on the same actual suffix, with no off-by-one error or separately chosen
tail.

The interval $2<2^aq-1\le X_0$ retains the ordinary entrance restriction.
The frontier does not claim that the earlier truncated parameter check
completed this domain, does not estimate occupancy from the one witness,
and does not presume the sufficient ascending ratio guard. The requested
future count or structural description remains unresolved and is not
presented as an authorized larger computation.

No remaining mathematical or domain-transfer restriction is required
for this exact assembly. Subsequent factual return/delivery additions
or active-header/status changes do not expand this acceptance beyond
the reviewed proof text.





