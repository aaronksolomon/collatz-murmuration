# ORCA17/02 — Independent analytic review of pair occupancy and dyadic order

Reviewer: `/root/independent_review`, a noncoauthor auxiliary reviewer.
Date: 2026-10-25, America/Los_Angeles.
Scope: independently challenge the two proposed ORCA17/02 mathematical objects,
then verify the assembled destination text. This reviewer did not derive either
object. No numerical research execution, formal check, external model or
literature search was performed.

## 1. Native pair family: ACCEPT at the exact finite-history scope

For integers $r,q\ge1$, put $k=3r-1$,

```math
x=3q2^k-5,\qquad y=x+4=3q2^k-1,\qquad
L=\lfloor2r\log_2 3\rfloor.
```

**ACCEPT the simultaneous ordinary-integer family.** I checked positivity,
ordinary odd membership, both $3\bmod4$ conditions and nondivisibility by
three. The two entrances have the prescribed first $k$ native parity bits
because they are congruent to $-5$ and $-1$ modulo $2^k$. The negative
calculations are exact address controls, not negative-state target witnesses:
$-5\mapsto-7\mapsto-10\mapsto-5$ has word $110$, and $-1$ has word $1$.
Every prefix of either word has strictly expanding affine coefficient. At
boundary $k$, the two odd counts are respectively $2r$ and $3r-1\ge2r$.

For later boundaries $k<j\le L$, actual odd counts cannot decrease, so
$3^{a_j}\ge3^{2r}>2^L\ge2^j$. The middle strict inequality follows from
the irrationality of $\log_2 3$; equivalently no positive power of three is
a power of two. No guessed continuation is used. Positive affine constants
then show that each entrance is below every state of its own observed path.
These are observed minima, not proved global cycle minima.

**ACCEPT the mechanical-cap lower bound and its stated application.** Writing
$b=2^{\varepsilon_{n,u}/u}>1$, every floor factor in the mechanical numerator
is strictly greater than $1/2$. Summing the resulting geometric progression
and dividing by the same row determinant gives

```math
M>\frac1{6(b-1)}.
```

Thus $9q8^r(b-1)\le1$ pays both entrance caps, since
$y+1=(3q/2)8^r\le1/[6(b-1)]<M$. For
$0<\varepsilon_{n,u}\le1/u$, convexity on $[0,1]$ gives
$2^a-1\le a$, hence $M>u^2/6$; the displayed sufficient condition
$u^2\ge9q8^r$ is correct, including equality.

**ACCEPT separate formal canonical completability when
$L\le\min(u,z)$.** An observed expanding prefix obeys
$j<a_j\log_2 3<a_j n/u$. Appending the remaining odd symbols increases
this strict surplus because $n/u>1$. Appending the remaining zeros keeps
the surplus equal to $n-j>0$ at every proper boundary. Both remaining
symbol counts are nonnegative under the stated guard.

Necessary scope restrictions are preserved:

- A formal full-word completion is not the entrance's actual future, its
  rational fixed-point root, or an integer cyclic realization.
- The two formal completions are separate. A common row and numerical cap
  do not provide one shared word, bridge or cycle.
- The entrance cap is not an all-observed-state cap. The separately stated
  envelope $(3/2)^L(y+1)-1$ is valid if that stronger cap is desired.
- This family refutes a depth-only or inadequately height-restricted spacing
  implication within its displayed regime. It does not refute SR's fixed
  height certificate, prove an optimal height law, or address every depth
  proportional to the complete row length.

The exact occupancy draft and final destination remain to be checked for
faithful assembly; the preceding verdict is on the proposed algebra.

## 2. Dyadic order draft: ACCEPT Claims A–C and their scoped consequences

Exact inspected draft: `analysis/order_alternative.md`, the coauthored draft
headed “Ordinary dyadic order and compulsory inversion pairs.”

**ACCEPT the common image cut and exact occupancy count.** For every positive
integer $x$, ordinary integrality bounds its dyadic mantissa away from the
upper bin endpoint by enough to give

```math
c<F(x)<c+1,\qquad c=\log_2(3/2),\qquad
F(x)=\log_2\frac{3x+1}{2^{\lfloor\log_2x\rfloor+1}}.
```

On one actual odd cycle, $F(x)\bmod1$ is the actual successor mantissa.
The strict common cut and closure rule out a target mantissa at $c$.
Summing the unique lift indicators gives exactly $n-u$ atoms below $c$.
This uses the same recurrence and closure as the usual logarithmic product;
the draft correctly does not count it as a second independent scalar budget.

**ACCEPT the exact inversion-pair interpretation.** I independently checked
both numerical-order possibilities. For numerical states $x<y$, put
$k=\lfloor\log_2y\rfloor-\lfloor\log_2x\rfloor$ and
$r=y-2^kx$. Source mantissa order has the sign of $r$, while common-cut
image order has the sign of $3r+1-2^k$. If $k=0$ or $r<0$, the signs
cannot be opposite. Consequently an inversion is exactly a positive odd
offset satisfying $3r+1<2^k$, and this requires $k\ge3$.

Conversely, that arithmetic relation ensures the claimed dyadic level
difference, because $0<r<2^k$ cannot cross the next dyadic boundary above
the ordinary integer $x$. Thus each unordered pair contributes exactly
once. At equality $3r+1=2^k$, the actual odd successors coincide; least-period
injectivity excludes this tie. The strict inequality is essential.

**ACCEPT the primitive inversion count and parity.** With increasing source
mantissas, let $\sigma$ rank the common-cut images. The sorted image cut
has precisely $z=n-u$ low target atoms lifted past one, so the actual
successor permutation is $R_z\circ\sigma$. The rotation has
$d=\gcd(z,u)=\gcd(n,u)$ components; the actual least-period successor has
one. A decomposition of $\sigma$ into exactly its inversion count $I$
adjacent transpositions changes the number of permutation cycles by one
at each step. Hence

```math
I\ge d-1,\qquad I\equiv d-1\pmod2.
```

The corresponding $q$-cycle-cover bound $I\ge|d-q|$ and parity
$I\equiv d-q\pmod2$ are also correct. The primitive bound cannot be
used without the one-cycle premise.

**ACCEPT the range consequence and its local sharpness boundary.** If
$d>1$, a qualifying pair exists, giving $H\ge8m+1$. The explicit pairs
$x\equiv5\pmod6$, $y=8x+1$ pay ordinary odd membership, three-freeness,
their true outgoing exponents and an inversion, with ratio tending to
eight. They do not prove sharpness among cycles; the draft states this
correctly.

**ACCEPT the all-phase covering-set certificate interface.** If a candidate
set contains all odd phases of a hypothetical target, its total qualifying
pair count bounds the target's count from above. Fewer than $d-1$ pairs
therefore excludes that covered class. A set containing only canonical or
minimum roots is insufficient. In particular SR's expanding-history set
cannot be substituted as an all-phase domain without a new coverage proof.

## 3. Existing-source compatibility and unresolved claims

I directly inspected the local source texts of OTTER17/01 A1 and C4 and
ORCA17/01 O17.7. The proposed pair family has a different simultaneous
occupancy conjunction from A1's single cap-free word shadow. The order
theorem respects C4's coprime closed-profile transport equality and does
not manufacture strict transport excess. Its pairwise resolution and
ordinary mantissa injectivity are consistent with O17.7.

The broader AOP comparison remains the author's specifically reported
source search. This review does not certify external novelty, a universal
method lower bound, or strict logical strength over the full conjunction
of all exact native prior conditions. The new statements are derived
projections and attained controls with explicit hypotheses.

No generic positive-cycle exclusion follows. The coprime sector, large-range
noncoprime sector, same-cycle bridge for the finite pair family, and
target-covered suppression of inversion pairs remain open. No numerical
certificate has been produced or independently replayed by this review.

## 4. Exact occupancy-draft fidelity and further order deltas

**Exact occupancy draft ACCEPT.** I subsequently read
`analysis/occupancy_scale.md` in full, including S1/S2, the exact count within
the declared template class, the limit coefficient $\log_8 9$, the
below-$2^h$ example, same-row cap and separate formal completions, endpoint
identities and all-state envelope. Its assembly is faithful to the algebra
reviewed above. No correction is required.

The additional automatic length guard is correct: from
$u^2\ge9q8^\ell$ one has
$u\ge3\,2^{3\ell/2}\ge6\ell$, and
$z>(\lambda_3-1)u\ge6\ell(\lambda_3-1)>2\ell\lambda_3\ge L_\ell$.
Thus the written ultraclose regime really pays the separate completion
length requirement; it is not an omitted extra assumption.

**Order draft §7, Claim D ACCEPT.** The C4 lift range is strictly below
$1/u$ when $0<\varepsilon_{n,u}\le1/(u-1)$. With coprime $(n,u)$ this
preserves the cyclic order of the uniform grid. Time successor is therefore
the rotation $R_{n\bmod u}=R_z$ in that cyclic order. Moving the rank
origin to the fixed cut conjugates by a rotation, which commutes with
$R_z$. The common-cut identity then forces $\sigma=\mathrm{id}$, hence
$I=0$. This proves order locking, not an enlargement of C4's nearest-target
transport-equality scope.

**Order draft §8, Claim E ACCEPT.** At least $h$ initial all-odd physical
source bits are equivalent to entrance residue $-1\bmod2^h$. An inversion
$y=2^kx+r$ with both such heads first forces $k\ge h$; otherwise the
positive offset is at least $2^k-1$, already too large for
$3r+1<2^k$. Then $r\ge2^h-1$, and strict inversion forces $k\ge h+2$.
The displayed height lower bound and the explicit three-free pair
$x=3\cdot2^h-1$, $r=2^h-1$, $k=h+2$ are correct. For that stated
attained pair both initial all-odd runs have exactly length $h$.

## 5. Sharp three-free all-odd minimum: ACCEPT with an explicit class boundary

The parent's additional proposed formula is correct for pairs with
**at least $h$** initial all-odd physical source bits at both entrances,
ordinary positive odd membership, three-freeness at both entrances, and
the strict inversion relation. Put $A=2^h$, $h\ge1$. The exact minimum
possible larger entrance is

```math
\begin{cases}
8A^2-3A-1,&h\text{ even},\\
8A^2-7A-1,&h\text{ odd}.
\end{cases}
```

**Independent check.** Every pair has $x=qA-1$ and $r=sA-1$ for positive
integers $q,s$, and $k\ge h+2$ by Claim E. If $h$ is even, $A\equiv1\pmod3$.
Three-freeness of $x$ forces $q\ne1\pmod3$, hence $x\ge2A-1$.
Thus $y\ge4A(2A-1)+(A-1)=8A^2-3A-1$. Equality is attained at
$x=2A-1$, $k=h+2$, $r=A-1$; direct reduction shows both entrances are
$1\pmod3$.

If $h$ is odd, $A\equiv-1\pmod3$. In the smallest-separation case
$k=h+2$, strict inversion forces $r=A-1$: the next possible residue
$2A-1$ is already too large. Now $y\equiv q-1\pmod3$, while
$x\equiv-q-1\pmod3$. Requiring both nonzero forces $q\equiv0\pmod3$,
so this case has height at least $12A^2-3A-1$.
At $k\ge h+3$, the universal lower bound is instead
$y\ge8A(A-1)+(A-1)=8A^2-7A-1$. Equality is attained with
$x=A-1$, $k=h+3$, $r=A-1$; the two residues modulo three are respectively
$1$ and $2$. This attained value is strictly below the minimum at
$k=h+2$, proving global minimality inside the declared class.

The even-$h$ minimizing entrance $x=2^{h+1}-1$ has $h+1$ initial odd
source bits; the other entrance has exactly $h$. Accordingly the same
minimum must not be claimed for the narrower class in which both all-odd
runs have exactly length $h$ and are immediately followed by an even input.
For odd $h$ both displayed runs have exactly length $h$. At $h=1$ the
minimizer is $(1,17)$, which is a local pair only; it supplies no nontrivial
cycle. All target-attachment and whole-row limitations remain unchanged.

The sharp formula's final assembled destination has not yet been read.

## 6. Exact assembled destination: ACCEPT

Subsequently inspected the complete primary document
`docs/research/integer-admissibility/coordination/rounds/cr17/2026-10-25-cr17-ORCA17-02-work.md`
through Entry 4. Independently reproduced its document identities:

- Git blob: `ff1dd3e5c78aea2c0e9e6c1a6115355430e3c5d6`.
- SHA-256: `167d0143f2afb6a40387769a8d4e756a3326b10495c7834240a5a3f8c755e835`.

**ACCEPT the exact assembled destination** at the hypotheses and limits
recorded above. This is destination-fidelity review reusing the completed
analytic challenge; it is not a second independent proof discovery or a
numerical/formal verification.

The orientation accurately distinguishes the separate native gap-four
control, the necessary relation on a joined primitive cycle, and the
special all-odd height law. Entry 1 faithfully preserves the ordinary
integer, depth, common entrance-cap, formal-completion and endpoint
boundaries. Entry 2 preserves the fixed cut, strict collision boundary,
one-cycle versus cycle-cover distinction, gcd multiplicity and parity.
Entry 3 preserves the order-only detuning guard and the all-odd condition
as **at least** the declared number of odd physical source inputs.

I also checked the destination's explicit E.1 unfiltered minimum
$(4s+1)(s-1)$ and the added $h=1$, $x>1$, three-free minimum $41$.
For that exceptional latter class, $x\ge5$; at $k=3$ the only positive
odd offset below the strict threshold is one, and $(5,41)$ attains it.
At $k\ge4$, height is at least $16\cdot5+1=81$. These are valid local
pair statements and are not described as cyclic attainments.

Entry 4's combined certificate is sound with its explicitly held coverage
condition. A covering set must include the actual endpoints of every
compulsory inversion pair; a labelled refinement that discards pairs must
preserve that joint compatibility coverage. Neither root-only expansion
nor the fixed SR certificate provides it. The coprime order-locked sector
correctly requires a theorem forcing an inversion for a contradiction,
whereas the noncoprime sector can be challenged by an upper bound on pair
supply. The distinct controls are not merged into a stronger witness.

No mathematical correction is required in this assembled revision.
Subsequent mathematical additions, altered hypotheses or changed compact
claims need their own delta review; mechanical status or link repairs do
not automatically require repeating the proof audit.

## 7. Canonical/minimum roots cannot supply the inversion pairs under the aperture guard

**ACCEPT the proposed new combination**, with exact destination wording
to be checked separately. The imported HERON17/02 H17-P1 was directly
retrieved at its independently accepted first publication, commit
`8f5f35c337c45fceb28e9b6c504993041b0d947d`, blob
`a24f6a9a0a7d7096d4c89bbad769850a07f15399`. The local later source was
also inspected; only the unchanged H17-P1 clauses enter this verdict.
No H17-P6 assertion is a premise.

Let $\mathcal C$ be the set containing the actual numerical minimum $m$
and every actual maximum-walk canonical odd cut of one nontrivial positive
integer cycle. The imported source gives

```math
x\equiv3\pmod4,\qquad m\le x<m+G
\quad(x\in\mathcal C),\qquad
G=\operatorname{Gap}_{n,u}(u-1)<\frac{u-1}{3}.
```

The $x=m$ case obeys the same strict upper aperture because $G>0$.
Assume $G\le15m+3$. If an inversion pair $x<y$ lay entirely in
$\mathcal C$, its representation $y=2^kx+r$ would have $k\ge3$ and
$r\equiv y\equiv3\pmod4$. Thus $r\ge3$; strict inversion
$3r+1<2^k$ then forces $k\ge4$. Consequently

```math
y-m\ge16x+3-m\ge15m+3\ge G,
```

contradicting $y-m<G$. Hence $I(\mathcal C)=0$. The convenient sufficient
condition $u\le45m+10$ is correct, because it gives
$G<(u-1)/3\le15m+3$.

Combining with the already accepted primitive order theorem, if
$d=\gcd(n,u)>1$, at least $d-1$ distinct actual inversion pairs have at
least one endpoint outside $\mathcal C$. In fact every actual inversion
pair has that property. This is a statement about pairs: they may reuse
the same outside endpoint, so no claim of $d-1$ distinct outside phases
is justified by this argument alone.

The conclusion remains valid when $\mathcal C$ is a singleton and when
there are noncoprime canonical ties. It assumes no distinct canonical
cut beyond the minimum, no universal bound on $u/m$, and no transfer of
the separate first-record history class. It identifies an exact gap in
using canonical/minimum-root coverage to supply the compulsory inversion
pairs. It is not a new cycle exclusion or a proof that those other phase
histories are unattainable.

## 8. Exact Entry 5 destination and concurrent-source comparison: ACCEPT

Inspected the new Entry 5 at primary-document Git blob
`92a5ddd6ea1cf8c7f0f3c2691c2303015bdf948d`. The mathematics and combined
coverage statement were correct, but the BOBCAT comparison table contained
a broken TeX fragment and an unintended line break. This was a mechanical
presentation defect, not a mathematical dispute.

The author repaired that unpublished comparison row using plain prose
referencing the already exact Entry 1 formulas. I read the repaired Entry 5
and independently reproduced its new document Git blob:

`a36728c42e77bed0306bcb5dfc0acc5339e4c47d`.

**ACCEPT Entry 5 at this exact destination.** The table is intact and the
repair makes no mathematical change. F r1 faithfully assembles the accepted
HERON minimum/canonical aperture with the accepted inversion dictionary.
It preserves the inclusive sufficient guard, singleton and tied-cut cases,
the actual one-cycle witness, and the distinction between a count of pairs
and a count of outside states. The complement of the aperture condition
and the lack of an all-row bound on $u/m$ remain explicit.

The concurrent-source comparison was checked against the corresponding
local OTTER17/02 A2/A3, BOBCAT17/02 PAIR/SLOW, and HERON17/02 P1/P6 clauses.
It appropriately absorbs the basic gap-four construction and mechanical
cap algebra, while retaining the separately proved extra expansion depth
and formal-completion comparison. It does not extend peer nonmeeting or
all-observed-state bounds beyond their proved horizons. P6 is explicitly
comparison evidence at its reported pending-review cutoff, not a premise
for F. The author's historical inspected source blobs remain valid source
cutoffs even though later peer files have advanced.

The proposed use of a larger record collection is correctly conditional
on proving that collection's own four-unit membership and aperture.
This review accepts neither an uninspected record extension nor the full
P6 combination. It certifies the written comparison and F's actual
dependency, not external novelty or a duplicate proof audit of peer work.

Entries 1–4 retain their earlier exact-destination acceptance. Entry 5
adds a precise missing phase-coverage relation and no cycle exclusion.

## 9. Immediate-history activation control: analytic ACCEPT with a wording restriction

Inspected the exact new Entry 6 at primary-document Git blob
`e3c7dff4954f242b860fd8b00f05c60a2abb1371`.

**ACCEPT the mathematical control and absorption argument.** For
$q\ge0$, the pair $x=12q+5$, $y=8x+1$ consists of positive odd,
three-free integers greater than one. Both are $1\pmod4$, and

```math
3x+1=4(9q+4),\qquad 3y+1=4(72q+31).
```

Thus $e(x)\ge2$, $e(y)=2$, and both actual physical histories start with
one odd source followed by one even source. Their affine coefficient
after those two steps is exactly $3/4$. The strict inversion relation is
attained by the same pair, so inversion arithmetic plus native outgoing
steps does not imply the stated two-step history guard.

The local class omits common cycle attachment. Accordingly it cannot
disprove a stronger implication that uses actual common-cycle premises.
The draft states that distinction explicitly.

For the default $h=1$ activation supplied by odd membership, the sharp
three-free minimum with $x>1$ is $41$, as already reviewed. On the target,
$m\ge5$, so the prior range consequence $H\ge8m+1$ already implies it.
The absorption is correct. The common-real-origin definition
$\delta_t=\ell_t-a_\ast$ also faithfully clarifies the accepted order
proof; it changes no integer state or cap.

**RESTRICT one explanatory sentence to the actually used implication.**
The sentence saying the “universal all-odd activation that a cycle supplies
without more work is only $h=1$” should instead say that the all-odd
activation used here from odd-state membership alone is $h=1$.
The local control establishes no maximality theorem for every possible
cycle-specific universal activation. This is a scope-wording correction;
the accepted formulas and proof do not change.

### Entry 6 corrected destination — ACCEPT

The author applied the precise scope wording in the unpublished Entry 6.
I read the corrected text and independently reproduced primary-document
Git blob `c7b8e44a4d2ce5997008fe9b35d7dc18668cc4bc`.

**ACCEPT Entry 6 at this exact destination.** The sentence now limits
the default $h=1$ activation to what is used here from odd-state membership
alone. The stronger common-cycle possibility remains explicitly open.
No mathematical formula changed, and no remaining correction is needed.

This completes the noncoauthor analytic and destination-delta review of
Entries 1–6. Subsequent source-cutoff, publication, review and return receipts
can cite these precise scopes; no later unreviewed mathematical claim is
covered merely by that citation. No numerical search, formal check or
external model call was performed by this reviewer.


## ORCA17 publication note — delivery, not an additional review

The independently reviewed mathematical text through Entry 6 was published on `main` in commit `6acac0512c4c724626f25dc409ee9223d84c54af` and read back with the exact accepted Git blob `c7b8e44a4d2ce5997008fe9b35d7dc18668cc4bc`. The first reviewed publication through Entry 4 is commit `3b748a20b9a295db3c2e1488f7df51724a7371b6`, blob `ff1dd3e5c78aea2c0e9e6c1a6115355430e3c5d6`.

The authoritative proofs are in [ORCA17/02](../2026-10-25-cr17-ORCA17-02-work.md). Internal draft names above are preserved solely as review chronology; none is an additional mathematical premise or a required unpublished evidence file. Final source/status/return receipts do not extend the reviewed theorem scopes.
