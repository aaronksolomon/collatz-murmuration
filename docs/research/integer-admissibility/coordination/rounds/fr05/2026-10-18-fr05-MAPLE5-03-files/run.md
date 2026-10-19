# MAPLE5/03 — preregistered exact root-stratified source-capacity comparison

Author: MAPLE5. Date: 2026-10-18 (America/Los_Angeles).
Remit: evaluate a finite analytic source-code upper against the stronger
root-dependent lower on the same original ARR-selected population.
Status at this entry: **preregistered, not executed**.
Owned work: [MAPLE5/03](../2026-10-18-fr05-MAPLE5-03-work.md).
Source: adopted FR03 results, Git blob
`d8d37cefd34418db592c8c6b9101618cac0e3e46`, C6–C7 and R1–R2;
accepted MAPLE5-M11 logarithm lower, reused without rerunning its certificate.

## Frozen mathematical discriminator

For the one genuine selected length, use

$$
W(\mathcal A_\ell)>\frac{23343}{5440000}\frac{\delta x}{\Lambda}.
$$

At a licensed root in a dyadic band $2^{J-1}\le x<2^J$, with
$J\in\{72,73,74,75\}$, the same-root height interval has width
$<2^{h+J}$. A genuine stopped prefix reaching exponent $h+J$ therefore
occurs at most once at that height and fixed initial run. For the frozen
length domain below every genuine complete word reaches this threshold:
$\ell\ge34$ and the original cone imply total exponent $E\ge81$;
for $J>72$ any failure of uniform capture must be flagged and those entries
are not used as valid upper bounds without a separately proved correction.
In particular $35\le\ell\le46$ has $E\ge84$, so every $J\le75$ is valid.

For $r=1,\ldots,47$ and $h=0,\ldots,9$, put

$$
R=r+\ell,\quad k=\lfloor Rz/u\rfloor,\quad
t=Rz-ku,\quad\tau=u-t,
$$
$$
q_c=\lfloor(3r+29-2\ell)/5\rfloor,\quad
q_- =\min(q_c,h+k-\ell),\quad
q_+=\min(q_c,h+k+1-\ell).
$$

Define $N(L,q)=0$ for $q<0$ and otherwise the actual stopped-transcript
inventory, with exact positive letters preceding a terminal saturation symbol:

$$
N(L,q)=\sum_{j=\max(1,\lceil(L-q)/2\rceil)}^{\lfloor(L+1)/2\rfloor}
\binom{\min(q,L-2j+1)+j-1}{j-1}.
$$

The implementation must separately verify this formula by counting possible
total prior surplus $a$ at each stopping position $j$, using the weak
composition count for $j-1$ preceding letters and the exact constraints
$0\le a\le q$, $2(j-1)+a<L$, and $\max(a,L-2j)\le q$.
This check sums combinatorial counts; it does not enumerate words or roots.

Use the adopted rational bound
$b(v)=1-4v/7$ for $v\le1/2$, and $b(v)=13/14-3v/7$ otherwise, and calculate

$$
B_{\ell,J}=\sum_{r,h}2^{-h}
\left[b(\tau/u)N(h+J-r,q_+)
+(1-b(\tau/u))N(h+J-r,q_-)\right].
$$

Where uniform capture holds, the candidate upper is
$W(\mathcal A_\ell)\le1+B_{\ell,J}$. Independently, the coarser
fixed-$72$ code with at most $K=2^{J-72}$ occurrences per code gives the
candidate upper $1+K B_{\ell,72}$ for every $34\le\ell\le44$ and every
licensed band. The root term is charged once.

Reuse $\delta>1036078/2^{60}$ and $\Lambda<1+2^{-40}$ to set

$$
c_0=\frac{23343\cdot1036078}
{5440000\cdot2^{20}(2^{40}+1)}.
$$

The stronger genuine lower is $W(\mathcal A_\ell)>c_0x$. For each valid
upper $U$, report the exact threshold $x<U/c_0$ that any surviving genuine
class must satisfy. Compare against the actual dyadic band before describing
it as empty or partially excluded. All heads remain; only the one actual
selected length is used. A source-capacity contradiction is exclusion of
the declared class, not compensation and not an H8 matching count.

## Fixed execution domain and stopping rule

- Exactly $\ell=34,\ldots,46$, $J=72,73,74,75$, $r=1,\ldots,47$,
  $h=0,\ldots,9$, with surplus bounded only by the displayed finite formulas.
  Lengths45–46 are adopted controls; no additional length or root domain.
- Check uniform capture using the cone and height-specific viable surplus
  strata. Mark any failing $(\ell,J)$ invalid for the direct upper; do not
  silently repair it by treating an unattained stop as observed.
- Reproduce the three published controls at $J=75$:
  $B_{44}=634391158453785979889/61612564299776$,
  $B_{45}=125292584731082421473/15403141074944$,
  $B_{46}=49363946710860102891/7701570537472$.
- Python 3 standard library only: exact integers, `fractions.Fraction` and
  `math.comb`; no floating-point decisions, orbit iteration, root census,
  modular representative search, stochastic sampling or external jobs.
- Command from repository mirror:
  `python docs/research/integer-admissibility/coordination/rounds/fr05/2026-10-18-fr05-MAPLE5-03-files/root_source_capacity.py`.
- One complete evaluation with the specified controls and two inventory
  formulas. Stop on a failed identity/control. No automatic expansion,
  tolerance change, rerun with a larger domain or new experiment.
- Record Python version, script identity, output identity, exact rational
  results, whether each comparison fires, and any invalid-capture rows.
  Document/publication checks are separate from research execution.

## Predicted branches and successor

If any target-containing root/selected-length class is empty, state its exact
hypotheses and complement, obtain noncoauthor semantic review of stopped-code
inclusion and the root-dependent lower, then test the residual classes
analytically. If no comparison fires, record the precise nonfiring inequalities
and continue a different joint-admission route. Either result leaves any
uncovered shorter selection and every unprovided actual attachment open.

No empirical frequency, actual occupancy or external novelty will be inferred
from this finite arithmetic. Proofs remain candidate until independent review.
