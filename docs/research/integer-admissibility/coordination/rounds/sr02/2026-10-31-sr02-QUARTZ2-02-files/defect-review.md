# QZNUM2 — Independent review of connected first-hit factor and defect bounds

**Reviewer:** QZNUM2, independent noncoauthor of the candidates by QUARTZ2
and QZALT2. This is an analytic semantic review, not author verification,
canonical adoption, formal verification, or a numerical certificate.

**Reviewed files and frozen hashes:**

- `/workspace/scratch/760141ad51ea/sr02-quartz2/resume-factor-capacity.md`:
  `358794effeaf352e43fcd53e102625bb0ccc628122dcf7bd842bfcbae0833301`.
- `/workspace/scratch/760141ad51ea/sr02-quartz2/resume-local-capacity.md`:
  `b95938d6265f7179731ac8537e63724d58f71fc1e08b5d1202a1144e96141110`.

The full-period refinement in section 7 below was additionally supplied by
QUARTZ2 explicitly for independent review. It is stated in full here; the
hashes above do not silently claim it was already in either frozen file.

**Method:** direct proof checking and read-only inspection of the named
sources. No native trajectory was executed, no row or word census was
performed, and no scalar optimization or table-generation code was run.
Document hashing is the only executed integrity calculation. Displayed
integer substitutions below are checked algebraically. The proposed
11-count scalar table still requires its separate preregistration.

## 1. Verdict and exact target-facing result

**ACCEPT both reviewed files at their stated hypotheses. ACCEPT the
full-period refinement below, restricted to SRNP-R5's full-first-hit
target.** No mathematical repair is required in these reviewed statements.

For an actual positive native coefficient-first-hit word with distinct
source states, the local component argument proves

\[
N-2b-1-\tau\le 2r+cb\le r(b+2),
\]

whenever \(2^b\ge 2v+A\). Here \(r\) counts advanced odd slots,
\(c\) their consecutive components, and \(\tau\) indicates a trailing
component. The same exact numerator defect satisfies \(\Delta>r/12\)
when \(r>0\).

On every actual full or proper SR02 first-hit block, the accepted entrance
and count bounds permit fixed depth \(b=21\). Thus

\[
\boxed{r\ge\left\lceil\frac{N-44}{23}\right\rceil>0,
\qquad
\Delta>\frac1{12}\left\lceil\frac{N-44}{23}\right\rceil.}
\]

For the **full-first-hit** target, SRNP-R5 additionally forces maximum
advance at least two. This yields

\[
r\ge\left\lceil\frac{N-23}{23}\right\rceil,
\qquad
\Delta>\frac r{12}+\frac1{24}.
\]

At the full row \(N=10456\), these become

\[
\boxed{r\ge454,\qquad\Delta>303/8.}
\]

These are necessary conditions on the **same actual word** and its one
normalized numerator defect. No incompatibility with its exact endpoint
budget, exclusion of a proper-hit branch, or exclusion of the entire row
has been established by these inequalities alone.

## 2. Native factor injection and the reference endpoint — ACCEPT

If two actual integer starts follow the same next \(b\) parity bits,
their difference is divisible by \(2^b\). One way to see this is to
subtract their affine equations: the common coefficient numerator is an
odd power of three, hence invertible modulo \(2^b\).

Consequently, two such starts in one half-open interval of width at most
\(2^b\) must be equal. This argument does not require the individual
starts to lie between zero and the modulus. Distinct actual source states
therefore give distinct factors whenever the asserted interval bound is
paid on those same states.

The infinite reference with ones at \(f_j=\lfloor j\lambda\rfloor\)
is exactly

\[
V_i=\lceil(i+1)/\lambda\rceil-\lceil i/\lambda\rceil.
\]

The irrationality of \(\lambda\), and hence of \(1/\lambda\), follows
from the impossibility of a nontrivial equality between a power of two
and a power of three. A length-\(b\) coding changes only at the
\(b+1\) distinct circle boundaries
\(0,-1/\lambda,\ldots,-b/\lambda\). At each boundary the ceiling
convention agrees with an adjacent arc. Thus there are at most \(b+1\)
reference factors, including the factor at initial intercept zero. This
is a direct irrational-reference proof; it does not silently substitute
the different rational row reference.

For a first coefficient contraction, the last source bit is zero: an odd
step would increase an already expanding coefficient. Hence
\(N-1<A\lambda<N\) and \(N=\lceil A\lambda\rceil\).
The finite reference includes only the first \(A\) odd positions, while
the infinite reference has its next one at \(f_A=N-1\). They agree
exactly on positions \(0,\ldots,N-2\).

This explains the essential boundary count: the length-\(N-1\) prefix
contains **\(N-b\)** internal length-\(b\) windows, starting at
\(0,\ldots,N-b-1\), when \(b\le N-1\). The argument does not use
a window crossing the terminal reference discrepancy or an invented
cyclic continuation of this finite reference.

Only source-state distinctness is required. On a full least-period cycle,
time \(N\) may repeat time zero; that endpoint is not an injected source.
Every proper block inherits distinctness from the same least-period cycle.
A first numerical descent segment also has distinct states, since an
earlier repetition would trap its continuation among previous values at
least its entrance and preclude the eventual lower value.

## 3. Global advance/support trade-off — ACCEPT, with its zero case retained

First-hit deadlines give \(p_j\le f_j\), so all advances
\(d_j=f_j-p_j\) are nonnegative and \(d_0=0\). Since successive
\(f_j\) increase by either one or two and actual odd positions increase
by at least one,

\[
d_{j+1}\le d_j+1.
\]

For \(d=\max d_j\), a coefficient immediately after an odd input is
strictly below \(3\,2^d\). Even steps decrease it. The exact normalized
affine prefix sum is at most \(A/3\), because
\(2^{p_j}/3^{j+1}\le1/3\). Thus every actual source state is strictly
below \(2^d(3v+A)\).

With \(B_v=\lceil\log_2(3v+A)\rceil\) and \(b=B_v+d\), this is
a strict safe cylinder bound. The symmetric difference of actual and
finite-reference odd-position sets is contained in
\(\bigcup_{d_j>0}\{p_j,f_j\}\), so their Hamming distance in the
aligned length-\(N-1\) prefix is at most \(2r\).

Each changed bit can affect at most \(b\) internal windows. Distinct
native windows not meeting such a bit are drawn from at most \(b+1\)
reference factors. Therefore

\[
N-b\le2rb+b+1,
\qquad N-1\le(2r+2)(B_v+d).
\]

When \(b>N-1\), the latter inequality is automatic, so the result
does not need an unproved upper bound on the selected cylinder depth.

For \(r>0\), the ascent rule forces distinct slots at every exact level
\(1,\ldots,d\). Their coefficients
\(q_j=2^{f_j}/3^{j+1}\) are strictly greater than \(1/6\). Charging
these slots once, and the other \(r-d\) advanced slots at strictly more
than \(1/12\) each, gives

\[
12\Delta>r+d-2+2^{1-d}.
\]

The two sets of slots are disjoint. This is not the addition of an
independent maximum-height loss to a support loss already counting those
same slots.

Substitution of the factor lower bound for \(r\) gives exactly

\[
\Delta>
\frac1{12}\left[
\frac{N-1}{2(B_v+d)}+d-3+2^{1-d}
\right].
\]

Writing \(b=B_v+d\) and using
\(b+(N-1)/(2b)\ge\sqrt{2(N-1)}\) proves the stated weaker
square-root consequence. If \(r=0\), then \(d=\Delta=0\), and the
separate factor statement is \(N-1\le2B_v\). The strict positive-slot
prices must not be imported into this degenerate case. The new draft
handles this correctly, including when invoking the strict AOP-R21/R40
formulas.

## 4. Fixed maximal-completion core and forced height — ACCEPT

This part concerns the specifically completed fixed-head/fixed-tail word,
not all balanced or bounded-coefficient words. Let

\[
E=f_a,\quad
q_0=\left\lceil\frac{t-k}{\lambda-1}\right\rceil,
\quad C=\lceil q_0\lambda\rceil.
\]

Full-tail contraction gives \(t>k\lambda\), hence \(q_0\ge k+1\)
and \(C>t\). For an odd index with \(q=A-j\),

\[
f_j=N-\lceil\varepsilon+q\lambda\rceil,
\qquad\varepsilon=N-A\lambda\in(0,1).
\]

If \(q\ge q_0\), its linear cap is at least \(f_j\), so the middle
odd remains exactly at its reference position. If \(q\le q_0-1\),
both its reference position and its capped position are at least
\(N-C\). This reference-position conclusion also covers tail indices:
their \(q\le k<q_0\). Actual tail positions are beyond \(N-t>N-C\).
All actual and reference head positions are below \(E\). Thus the
physical interval \([E,N-C)\) is an unchanged reference core.

For actual source peak \(P\), choose
\(b=\lceil\log_2(P+1)\rceil\). The unchanged core's internal windows
are distinct native factors, but there are at most \(b+1\) reference
factors. If the core has length at least \(b\), counting yields
\(N-E-C\le2b\); if shorter or empty, that inequality is automatic.
Therefore

\[
N\le E+C+2\lceil\log_2(P+1)\rceil,
\qquad P+1>2^{(N-E-C-2)/2}.
\]

The strict second inequality follows from \(\lceil z\rceil<z+1\),
including at integer \(z\). Combining it with the previously reviewed
\(P<K(x+A/3)\) gives precisely the displayed lower bound on \(x\).
Because \(E,C,K\) are fixed, this rules out polynomial launch heights
along unbounded counts **for this specified completion family with
distinct native source states**. It supplies an additional proof beyond
the earlier sufficient large-lift choice. It does not supply an
exponential lower bound for a broader class without the unchanged core.

## 5. Physical component localization — ACCEPT

Partition source positions into \(I_j=[p_j,p_{j+1})\), with
\(p_A=N\). If \(d_j=0\), then the coefficient at its odd source is
\(3^j/2^{f_j}<2\), and immediately after it is less than three.
The remaining inputs in that physical block are even. Consequently all
source states in such a block are strictly below \(3v+A\), irrespective
of advances elsewhere.

Every source boundary before \(N\) is also at least \(v\), since
noninitial proper coefficients exceed one and affine offsets are
nonnegative. Thus these low states lie in the **one common interval**
\([v,3v+A)\), of width \(2v+A\). A proper returning block can end
below \(v\); its endpoint is not a source boundary used here.

For a maximal consecutive positive-delay component \([a,b]\), the
previous delay is zero and ascent is at most one, so \(d_a=1\).
For a nontrailing component,

\[
J_C=[p_a,p_{b+1}),\qquad
|J_C|=f_{b+1}-f_a+1\le2r_C+1.
\]

For a trailing component, \(J_C=[p_a,N)\), giving
\(|J_C|\le2r_C+2\). These intervals are unions of consecutive
physical blocks, and are disjoint for disjoint odd-index components.

Every actual moved odd site lies in its component interval by temporal
order. Every removed reference odd site also lies there: the left endpoint
is \(f_a-1\), and the right endpoint is either the next unadvanced
reference position or \(N\). Thus **both sides of the entire symmetric
difference** are contained in the union. This checks a stronger fact than
merely containing the actual advanced positions.

Outside this union, the source belongs to an unadvanced physical block
and its bit agrees with the finite reference. The same positions pay both
the low-height premise and the reference-factor premise. With \(c\)
components and trailing indicator \(\tau\),

\[
\sum_C|J_C|\le2r+c+\tau.
\]

## 6. Window boundary counts and the selected depth 21 — ACCEPT

An interval containing \(\ell\) integer source positions meets at most
\(\ell+b-1\) internal length-\(b\) windows. Summing over the component
intervals is a safe upper bound even if the window neighborhoods overlap;
finite-end clipping only reduces their number. Thus at most

\[
2r+cb+\tau
\]

of the \(N-b\) windows meet a component. Every other window is native,
starts in the common interval of width \(2v+A\), and equals an infinite
reference factor. Distinctness and the \(b+1\) reference capacity give

\[
N-b-(2r+cb+\tau)\le b+1,
\]

which is exactly

\[
N-2b-1-\tau\le2r+cb\le r(b+2).
\]

If \(b>N-1\), the inequality is automatic. If \(r=0\), then
\(c=\tau=0\) and it reduces to \(N-1\le2b\). These boundary cases
are correctly retained in the source.

For SR02, use the actual block entrance \(v=m\) on a minimum-starting
block and \(v=y\) on the complementary return. The larger allowance
\(y\le961387\), rather than silently using the canonical cap for
\(y\), gives

\[
2v+A\le2\cdot961387+6597=1929371<2097152=2^{21}.
\]

Thus fixed \(b=21\) can be used directly on every actual full/proper
first-hit block. Since \(N\ge485\), the zero-defect capacity is
impossible. With \(\tau\le1\),

\[
N-44\le2r+21c\le23r.
\]

Taking the integer ceiling and then the strict one-slot price proves the
generic selected target bound in section 1. The coarser origin-height
depth 22 and square-root inequalities remain valid diagnostics; they are
not additional defect charges.

## 7. Full-period-only strengthening — ACCEPT / RESTRICT

**ACCEPT:** SRNP-R5 excludes the entire H1 language for an actual
full-period first hit. Therefore such a target must have
\(d_{\max}\ge2\). This inference uses the actual first-hit reference
positions and the same numerical minimum; it is not imported onto a proper
block.

Reaching level two requires two consecutive positive delays, so at least
one advanced component has at least two slots. Hence \(c\le r-1\).
Using this in the same fixed-depth window inequality gives

\[
N-44\le2r+21c\le23r-21,
\qquad
r\ge\left\lceil\frac{N-23}{23}\right\rceil.
\]

At \(N=10456\), the integer comparison is

\[
23\cdot453=10419<10433=N-23
\le10442=23\cdot454,
\]

so \(r\ge454\).

Choose one level-one slot and one distinct level-two slot. They cost
strictly more than \(1/12\) and \(1/8\), respectively. The remaining
\(r-2\) positive slots each cost strictly more than \(1/12\). Thus

\[
\Delta>\frac{r-2}{12}+\frac1{12}+\frac18
=\frac r{12}+\frac1{24}
\ge\frac{454}{12}+\frac1{24}=\frac{303}{8}.
\]

This does not count a slot twice. The component restriction tightens the
necessary total count; the extra \(1/24\) is only the level-two slot's
increment over its already counted base price.

**RESTRICT:** neither \(c\le r-1\) nor the extra \(1/24\) has been
supplied for the proper blocks by SRNP-R5. Their selected bound remains
the generic ceiling in section 1 unless another hypothesis is separately
proved. The full-period inequality is still a necessary condition, not a
contradiction with the full return equation.

## 8. Prior credit, remaining comparison and execution boundary

The directly inspected primary sources are:

| Source | Role in the reviewed statements |
|---|---|
| `resume-sources/SR01-native-placement-results.md`, common context, R1/R2 and R5 | Exact first-hit coordinates; the actual full/proper branch structure and root allowances; the full-period H1 exclusion. No underlying certificate was rerun. |
| `resume-sources/actual-orbit-packing-results.md`, AOP-R21 and R40 | The one normalized mechanical defect, the positive-slot price, and the ascent/level accounting. Strict prices are used only when positive slots exist. |
| `resume-sources/IA-temporal-information-results.md`, IATI-R1 finite internal factors and IATI-R2 BIT1 | Existing integer-cylinder injection, aligned mechanical-factor repertoire, and same-position locality. The present finite first-hit bounds are directly proved at their different actual-state hypotheses. |
| The already reviewed `resume-connected-appendix.md` | Supplies the specific maximal completion and its fixed coefficient envelope used only in the forced-launch-height statement. |

The novelty classification remains subject to the separate strongest-prior
audit. This review accepts mathematical validity; it does not certify a new
factor-injection mechanism or claim these bounds outrun every canonical
Farey/CBR/IATI result.

For a block from actual entrance \(v\) to actual endpoint \(w\), the
same defect obeys the exact identity

\[
\Delta
=\frac{F_A}{3^A}-\left(\frac{2^N}{3^A}w-v\right).
\]

Any exclusion must compare the new necessary lower bound with this
same-block endpoint budget and its licensed bounds. The two complementary
blocks exist on the same target cycle, so the theorem applies to each;
their differently normalized defects must not be added as unweighted
independent physical costs without a justified connecting identity.

No numerical run is pending from this review. It does not authorize an
expanded search. The fixed scalar table, if desired, is a separate bounded
evaluation to be executed only under the parent's exact preregistration.
