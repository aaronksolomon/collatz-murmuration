# Independent review — the three fixed recovery-record controls

**Verdict: ACCEPT the necessary-condition calculation and all three recorded
outcomes, with the first-low-cut scope below.** The independent checker reports
**217/217 checks PASS**, with exactly **239 native transitions** and no entrance
enumeration. In particular, the original floor-only test retains Phase A as an
unresolved relaxed pass. A subsequent tightening must be reported separately;
it must not rewrite this result.

This review was performed by AGATE4's independent analytical helper. The
producer implementation was neither read nor imported. The checker was
authored from the fixed table in [run.md](run.md), the mathematical definitions,
the inherited receipt, and the saved evidence. It is a review within the AGATE4
lineage, not another reserved SR04 lineage or an external-priority claim.

## Evidence and exact domain

- Preregistration recorded by the producer:
  `db56e6d49f7629150f80000f6acc11ac0dba37be`.
- Producer evidence: [recovery-records.json](recovery-records.json) and
  [recovery-progress.jsonl](recovery-progress.jsonl).
- Independent program:
  [verify_recovery_records_independent.py](verify_recovery_records_independent.py).
- Independent receipt:
  [recovery-independent-verification.json](recovery-independent-verification.json).
- Inherited recovery receipt:
  [verification.json](../../../../../../../data/sr-recovery-envelope/verification.json),
  SHA-256
  `80850f7941c14a271b06fa6d6fe5d3a893ee5b7c62b06f476247206d9c953ca6`.

The independent program follows only the three prescribed suffixes, for
$35+83+121=239$ shortcut steps. It checks every saved state and parity bit, the
odd-source clocks and values, survival, selected endpoint and odd count, the
affine numerator from the odd-clock sum, and the correction both as a product
and as an endpoint ratio. It compares all saved exact rational interval
endpoints and open/closed flags, all predicates and dispositions, and all three
progress records. The integer intervals below are obtained by endpoint rounding
and subtraction; none of their entrances is followed.

The full inherited recovery catalogue is **not** rerun. Its coverage and
lifetime theorem remain inherited inputs. The selected table entries are
cross-checked against that receipt, not treated as independently established
global maximizers by this three-record replay. The receipt records the exact
hashes of the evidence, current preregistration file, and independent program.

## The first-low corridor and its hypotheses

Use the shortcut map $T(v)=v/2$ for even $v$ and $T(v)=(3v+1)/2$ for odd $v$.
A target word has 485 source positions and 306 odd sources; all 486 states must
exceed two. Define
\[
 \theta=\frac{3^{306}}{2^{485}},\qquad
 g=1-\theta,\qquad
 M=2256663,\qquad
 A=1+\frac1{3M},\qquad
 \alpha=\frac1{1024g}.
\]
For its own affine root $\xi_W=\rho_W/(2^{485}-3^{306})$,
\[
 \delta=\frac{|x-\xi_W|}{x}=\frac{|y/x-1|}{g}.
\]
Thus $\delta\le\alpha$ is exactly the endpoint-ratio condition
\[
 \frac{1023}{1024}\le \frac yx\le\frac{1025}{1024}.
\]

The inherited certificate, together with
$\theta A^{306}<1023/1024$, forces such a target to have an odd source below
$M$. Its recovery bound gives $x\le B=78533882356$. If $m$ is the
**first** such odd source and is reached at clock $j$, the inherited lifetime
bound gives $j\ge138$: an odd $m<M$ reached by clock 137 reaches a state at most
two by clock $137+348=485$, contrary to the survival requirement.

Let the **actual selected suffix** from $m$ to $y$ have length $L=485-j$
and $q$ odd sources. The suffix includes $m$ as a source and excludes $y$ as a
source. The missing prefix must have $p=306-q$ odd sources. In this branch
$p>0$: otherwise $x=2^jm\ge3\cdot2^{138}>B$.

Every odd prefix source is at least $M$ by the first-low choice. Its correction
therefore satisfies
\[
 1<C_{\rm pre}\le A^p.
\]
The lower inequality is strict because $p>0$. For the actual suffix,
\[
 C_{\rm tail}=\prod_{\substack{\text{odd suffix}\\\text{source }v}}
      \left(1+\frac1{3v}\right)
 =\frac{2^Ly}{3^qm}.
\]
The product identity gives
\[
 \boxed{\quad
 \frac{2^jm}{3^pA^p}\le x<\frac{2^jm}{3^p},
 \qquad
 \theta C_{\rm tail}<\frac yx
       \le\theta A^pC_{\rm tail}.
 \quad}
\]
Both displayed strict/closed endpoint choices are correct.

More generally, for $0\le\varepsilon\le\alpha$, a necessary tail selector is
\[
 \boxed{\quad
 \frac{1-g\varepsilon}{\theta A^p}
     \le C_{\rm tail}
     <\frac{1+g\varepsilon}{\theta}.
 \quad}
\]
The lower endpoint is closed and the upper endpoint is open. This follows by
intersecting the endpoint-ratio corridor with
$[1-g\varepsilon,1+g\varepsilon]$. It is an exact condition for those **relaxed
real intervals** to intersect, and remains only necessary for a native prefix.

There is also a separate native arithmetic gate:
\[
 \boxed{3\nmid m.}
\]
After any native odd step, the new state is a unit modulo three. Halving a unit
and applying another odd step both preserve that property. Since the prefix
has $p>0$, its final state $m$ cannot be divisible by three. This gate does not
follow merely from an unrestricted rational endpoint interval.

## Fixed results, with Phase A preserved as the adverse case

All three selected suffixes are native, survive above two, and have the printed
endpoints and odd counts. Decimals below are descriptive; the decisions use
exact fractions.

| Selected inherited record | $(L,q)$ | Missing $(j,p)$ | $m\bmod3$ | Upper bound $\theta A^pC_{\rm tail}$ | Original fixed-test outcome |
|---|---:|---:|---:|---:|---|
| Phase A maximum, $m=159487$, $y=8601188876$ | $(35,32)$ | $(450,274)$ | 1 | 0.999025369947302430 | Unresolved relaxed pass |
| Phase B maximum, $m=1988859$, $y=78457189112$ | $(83,62)$ | $(402,244)$ | 0 | 0.999015662025934234 | Excluded at this cut by correction and modulo three |
| Phase B longest record at its printed peak, $m=1723519$, $y=23285935970$ | $(121,85)$ | $(364,221)$ | 1 | 0.999011924248529582 | Excluded at this cut by correction |

The comparison threshold is exactly $1023/1024=0.9990234375$.
The Phase A upper bound exceeds it by approximately
$1.93244730243\cdot10^{-6}$. The two Phase B upper bounds are below it by
approximately $7.77547406577\cdot10^{-6}$ and
$1.15132514704\cdot10^{-5}$, respectively.

At $\varepsilon=\alpha$, intersect the first-low source corridor with
\[
 \left[\frac{1024y}{1025},\frac{1024y}{1023}\right]
\]
and with the native entrance range $[3,B]$. Correct integer rounding respects
the strict prefix upper endpoint: its integer ceiling is
$\lceil 2^jm/3^p\rceil-1$, not simply its floor in the possible integral case.

| Record | Integer lower bound | Integer upper bound | Result |
|---|---:|---:|---|
| Phase A maximum | 8609580032 | 8609596685 | 16,654 integers in the necessary corridor |
| Phase B maximum | 78534493597 | 78533882356 | Empty |
| Phase B longest at peak | 23308966996 | 23308698370 | Empty |

The Phase A count is **not** a count of actual 485/306 paths. It is only the
length of an arithmetic interval. No member of that interval was enumerated
or tested.

## What may and may not be adopted

The two exclusions are valid for the selected native suffix attached at its
specified first-$M$ cut, with the stated remaining length and odd count.
For the Phase B maximum, the modulo-three obstruction in fact rules out any
prefix with the stipulated positive odd count attaching to that $m$ at that
clock, even without the first-low floor. This does not rule out another
decomposition ending at the same numerical endpoint.

The Phase A suffix passes the original floor-only correction, modulo-three,
real-overlap, and integer-nonemptiness tests. The missing implication is still
an **actual native prefix** of length 450 with 274 odd sources, entrance in the
displayed interval, endpoint 159487, and every earlier odd source at least $M$.
The bound $B<2^{37}<2^{450}$ also places any such entrance in the least residue
class representative for its actual prefix word; an arbitrary rational
solution or independently chosen prefix correction does not establish it.

These controls do not establish a full-row native witness, a unique maximizing
record, a globally unattainable endpoint, the sharpness of the inherited
recovery bound, or an optimal alignment theorem. A later analytic test of the
retained Phase A prefix is a separate discriminator.

The conceptual source is the same-path low-state attachment question in
JASPER4/01 §6.3 (source blob
`812ac8aa597cf08d7986135458eed2d417dfd5f4`), together with the inherited
recovery/correction identity. The corridor concretizes that question using
actual suffix count and correction. It does not introduce an independent
resource or combine separately feasible fragments into an attained path.

