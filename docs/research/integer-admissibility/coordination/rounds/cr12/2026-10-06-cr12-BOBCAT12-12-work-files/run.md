# BOBCAT12 / 12 bounded exact arithmetic preregistration

Status: preregistered before execution.

## Purpose

Test BOBCAT12-C34's rational-rotation collision criterion for the five exact
early far-return rungs.  This supports the active CR12/FR02 fixed-row
discriminator; it is not a cycle enumeration or a search for Collatz orbits.

## Domain

Exactly:

- rung index `m = 1..5` with
  `(T,E) = (94,149),(147,233),(200,317),(253,401),(306,485)`;
- `h = 0..6`;
- `r = 1..47`;
- only triples satisfying BOBCAT12/11's no-wrap sufficient threshold:
  - m=1: `r >= h+4`;
  - m=2: `r >= h+5`;
  - m=3,4,5: `r >= h+6`.

No other rows, periods, roots, words or cycles will be scanned.

## Exact quantities and predicate

For each rung:

[
H=2^E-3^T,qquad eta=H/2^E.
]

For each ((m,h,r)):

[
N=leftlceilrac{m+1}{300}2^{h+74-r}ightceil,
qquad
arepsilon=c_m2^{h-r-2}.
]

Compute the exact continued fraction of (H/2^E).  Using the standard
best-approximation-of-second-kind property, identify the record value

[
mu(N)=min_{1le qle N}|qeta|.
]

Compare (mu(N)) to (arepsilon) with integer arithmetic only.  Record
whether (mu(N)gearepsilon), in which case C34 proves at most one passing
renewal state in the declared window.

Also record the largest (r)-threshold for each ((m,h)) beyond which the
collision-free conclusion holds, if monotone in the checked table.  If it is
not monotone, record the exact exceptional triples rather than smoothing them.

## Method / command

Local Python 3 standard-library integer arithmetic only:

1. Euclidean algorithm / exact continued fraction for five rational numbers;
2. exact convergent numerators and denominators;
3. binary search or linear walk over the short convergent list to obtain the
   last denominator not exceeding each (N);
4. exact comparison of the convergent residual
   `abs(q*H - p*2**E)` with
   `c_m * 2**(E+h-r-2)`.

The computation will not iterate over all (qle N), enumerate exponent
words, enumerate states, call the network, install packages, or launch an
external/paid job.

## Numerical limits

- 5 rational inputs;
- 7 heights;
- 47 renewal lengths;
- at most 1,645 parameter triples before the no-wrap filter;
- integer bit length at most 486 bits for the source rationals;
- at most the Euclidean-algorithm length of each rational's continued
  fraction; no open-ended loop.

## Checkpoints / stopping rules

1. Verify each (H) is positive and odd.
2. Reconstruct each rational exactly from its continued fraction/convergents.
3. Verify convergent denominators increase and terminate at (2^E).
4. For small (Nle10000) arising in the table, cross-check the claimed
   record minimum by direct exact residue scan; stop on any mismatch.
5. Stop and publish an error boundary if the analytic index-span formula or
   no-wrap domain differs from BOBCAT12/12.
6. Append exact outcomes and a compact threshold table here before using any
   numerical conclusion in a later theorem.

Environment: local Python 3, standard library only.


## Outcomes

Execution completed within the preregistered box and method.

Integrity checks:

- all five \(H_m=2^E-3^T\) were positive and odd;
- each exact continued fraction reconstructed \(H_m/2^E\);
- convergent denominators were strictly increasing and terminated at \(2^E\);
- no declared parameter triple had \(N\le10000\), so checkpoint 4's direct
  residue scan had no applicable case;
- no mismatch or nonmonotone good set occurred.

Continued-fraction lengths for rungs \(m=1,\ldots,5\) were respectively

\[
90,\ 123,\ 167,\ 229,\ 284.
\]

The exact collision-free suffix thresholds are

\[
\boxed{
\begin{array}{c|ccccccc}
 &h=0&1&2&3&4&5&6\\ \hline
m=1&38&39&40&41&42&43&44\\
m=2&37&38&39&40&41&42&43\\
m=3&39&40&41&42&43&44&45\\
m=4&38&39&40&41&42&43&44\\
m=5&40&41&42&43&44&45&46
\end{array}}
\]

where an entry \(r_0\) means

\[
r\ge r_0
\Longrightarrow
\mu_m(N_{m,h,r})\ge\varepsilon_{m,h,r}.
\]

Equivalently, in compact form:

\[
\boxed{
\begin{array}{c|c}
m&\text{collision-free sufficient threshold}\\ \hline
1&r\ge h+38\\
2&r\ge h+37\\
3&r\ge h+39\\
4&r\ge h+38\\
5&r\ge h+40.
\end{array}}
\]

In every row the good \(r\)-values form exactly the displayed terminal
interval through \(47\); there are no exceptional holes.

These are exact integer-arithmetic outcomes of the preregistered rational
rotation test.  No cycle, state, word or root enumeration was performed.


## Outcome

Execution completed on the preregistered domain.

### Integrity checks

- All five (H=2^E-3^T) values were positive and odd.
- Exact continued fractions reconstructed (H/2^E) exactly.
- Convergent denominators were strictly increasing and terminated at (2^E).
- The continued-fraction lengths were:
  - m=1: 90
  - m=2: 123
  - m=3: 167
  - m=4: 229
  - m=5: 284.
- There were no preregistered parameter triples with (Nle10{,}000), so the
  direct-small-(N) cross-check clause had no instances.  Independent spot
  scans at generic (Nle10{,}000) agreed with the convergent record rule;
  these spot scans are diagnostic only and are not used as mathematical
  evidence.
- Number of no-wrap triples evaluated: 1,386.

### Exact collision-free threshold table

Writing (s=r-h), collision-free means

[
min_{1le qle N}|qeta_m|ge c_m2^{-s-2}.
]

The exact threshold is:

| m | T | E | first collision-free s |
|---:|---:|---:|---:|
| 1 | 94 | 149 | 38 |
| 2 | 147 | 233 | 37 |
| 3 | 200 | 317 | 39 |
| 4 | 253 | 401 | 38 |
| 5 | 306 | 485 | 40 |

For every larger s in the declared parameter box the conclusion remains true:
the index-span (N) decreases and the target interval shrinks.

### Boundary certificates

The following records use (h=0,r=s); all other heights with the same
(s=r-h) have the identical normalized comparison.

| m | s | N | best convergent q | residual / target | collision-free |
|---:|---:|---:|---:|---:|:---|
|1|37|916259690|782737152|0.03265876485|no|
|1|38|458129845|230945629|22.27756876|yes|
|2|36|2748779070|2396108291|0.3213731962|no|
|2|37|1374389535|231717979|2.379702514|yes|
|3|38|916259690|492526247|0.7019845007|no|
|3|39|458129845|335485044|32.36296706|yes|
|4|37|2290649225|349233705|0.5650472834|no|
|4|38|1145324613|349233705|1.130094567|yes|
|5|39|687194768|639536303|0.9096709372|no|
|5|40|343597384|254588154|34.27024894|yes|

The comparison itself was performed with exact integer residuals

[
min(qHmod2^E, 2^E-(qHmod2^E))
]

against (c_m2^{E-s-2}); the decimal ratios above are presentation only.

### Disposition

This finite arithmetic check supports only BOBCAT12-C36's collision-free
high-renewal pruning.  It does not enumerate target states or prove row
exclusion.  The immediately lower (s)-level fails the collision-free
criterion on every rung and is retained.

## Preregistered extension for the packing refinement

Before computing any packing conclusion, extend the same bounded check as
follows; the domain and five source rationals are unchanged.

For every already-declared no-wrap triple, find

[
q_0=min{qge1:|qeta_m|<arepsilon_{m,h,r}}.
]

Use the first principal convergent whose exact residual is below the threshold.
The best-approximation theorem implies no smaller positive denominator can
pass.  Record the deterministic packing capacity

[
C_{m pack}=1+leftlfloor N/q_0ightfloor
]

(with (C_{m pack}=1) when (q_0>N)).  Compare the conservative clock
capacity (C_{m pack}2^{-h}) to the required
(6{,}365{,}600{,}000/333{,}000{,}000).

Report, for each ((m,h)), the first (r) at which this packing capacity is
strictly below the required BOBCAT12-C31 earlier-start weight.  Verify
monotonicity directly in the finite table; if it fails, report every exception.
No new row, state, word, q-value, or root enumeration is authorized.


## Packing-extension outcome

The preregistered packing extension was re-executed after its publication.

- Domain: unchanged 1,386 no-wrap triples.
- For each triple, (q_0) was taken as the first principal convergent
  denominator whose exact residual is strictly below the target interval
  width.  By the best-approximation property this is the least possible
  positive return denominator.
- Capacity was
  (C_{m pack}=1+lfloor N/q_0floor), or 1 if (q_0>N).
- The finite exclusion predicate
  (C_{m pack}2^{-h}
   <6{,}365{,}600{,}000/333{,}000{,}000)
  was monotone in r for every one of the 35 ((m,h)) rows.  No exception
  occurred.

First excluded r:

| m \ h | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---:|---:|---:|---:|---:|---:|---:|---:|
|1|34|35|35|35|36|37|37|
|2|36|36|36|36|37|37|37|
|3|35|35|36|37|37|38|39|
|4|36|36|36|37|37|38|39|
|5|35|36|37|37|38|38|39|

Representative immediately surviving boundary rows:

| (m,h,r) | N | q0 | C_pack |
|---|---:|---:|---:|
|(1,0,33)|14,660,155,038|230,945,629|64|
|(2,0,35)|5,497,558,139|231,717,979|24|
|(3,0,34)|14,660,155,038|492,526,247|30|
|(4,0,35)|9,162,596,899|349,233,705|27|
|(5,0,34)|21,990,232,556|254,588,154|87|

These are exact integer computations except for punctuation/formatting of the
displayed integers.  No state, word, phase or orbit enumeration was performed.

## Preregistered extension: Ostrowski / block-discrepancy capacity

Before computing the stronger visit-capacity bound, extend the same finite
domain and exact source rationals as follows.

For each no-wrap triple, use the continued-fraction denominators (q_i) of
(eta_m) to form the greedy Ostrowski decomposition

[
N=sum_i b_iq_i
]

with the standard digit constraints induced by the continued fraction.
For an interval indicator (1_I), (I=[0,arepsilon)), use the
Denjoy--Koksma bound on every (q_i)-block,

[
left|
sum_{j=0}^{q_i-1}1_I(x+jeta_m)-q_iarepsilon
ight|
le2,
]

valid uniformly in the starting phase (x).  Concatenating the blocks gives
the deterministic maximum-visit bound

[
C_{m DK}
le
leftlfloor Narepsilon+2sum_i b_iightfloor+1.
]

The computation will:

1. construct the greedy denominator-block decomposition of each already
   declared (N_{m,h,r});
2. record (sum b_i);
3. evaluate the displayed rational upper bound exactly;
4. compare (C_{m DK}2^{-h}) with the same required
   (6{,}365{,}600{,}000/333{,}000{,}000);
5. report first excluded r for every ((m,h)), checking monotonicity.

Validation:
- for artificial small (Nle20{,}000) generated from the same five rotations,
  directly enumerate orbit points for several starting phases and verify they
  never exceed the computed DK upper bound;
- this diagnostic validation does not enter the proof.

No root/state/word enumeration, network call, package installation, or
external job is authorized.
