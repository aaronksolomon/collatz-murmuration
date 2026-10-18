# H15C1 — independent final review of HERON15 §§12–13

Reviewer: **H15C1**, internal independent noncoauthor of §§12–13.
H15C1 contributed the unrelated §11 comparison/calibration; that authorship
does not extend to the constant-boundary or joint-index results reviewed here.

## 1. Exact object and verdict

Reviewed file:
`/workspace/scratch/0c542c9e4156/Collatz_Project/docs/research/integer-admissibility/coordination/rounds/cr15/2026-10-18-cr15-HERON15-01-work.md`.

| Identifier | Exact value |
|---|---|
| Complete snapshot length | 64042 bytes |
| Complete snapshot SHA-256 | `c7a7bc9df144777160ce8b032b7d1be104e7a292f2e3093b068b014bc6d53e04` |
| Complete snapshot Git blob | `46a4b0790c53a3f8a64ad205c86614800179d143` |
| Reviewed material | §§12–13 only |
| Reviewed append byte offset | 44217, zero-based |
| Reviewed append length | 19825 bytes |
| Reviewed append SHA-256 | `2c55830d5403ae9d952daa63b8c1e91ccb63dbf089553274f6181d93ad63f7eb` |

**Verdict: ACCEPT §§12–13 within their explicit domains. No mathematical
correction or additional scope repair remains required in this snapshot.**

The earlier outside-history qualification is now explicit in §12.1's common
domain and §12.3's affine corollary: every invoked actual outside history is
nonempty. This resolves the only required clarification from the review of
the internal A1 draft. The arithmetic finiteness statement correctly remains
independent of any outside path.

The first 44216 bytes reproduce SHA-256
`f86ecd6ab50a061458d191663bfc07a7995741cddddb0ee1fba275192a35179e`,
the unchanged snapshot previously reviewed by H15B1 for §§9–11.
Earlier review scopes remain separate; this receipt does not reassign
authorship or retroactively expand any earlier acceptance.

| Object | Disposition |
|---|---|
| H15-CB1 and H15-CB-C/P identities | ACCEPT |
| Exact pole classification | ACCEPT |
| H15-CB2 and conditional native-cycle consequences | ACCEPT |
| H15-CP1 polynomial classification | ACCEPT |
| §12.3 exhaustive affine constant-case corollary | ACCEPT |
| H15-CBE1–2 rational curve and integer obstruction | ACCEPT |
| H15-JOINT1–2 | ACCEPT on the stated simultaneously attached/capped native class |
| §13 sign/cap consequences | ACCEPT as dependent first-moment consequences |
| Stated nonattainment, target and fixed-data boundaries | ACCEPT |

## 2. Constant-boundary arithmetic and all exceptional branches

I independently rechecked the actual appended formulas, rather than treating
the earlier internal receipt as acceptance of unseen replacement text.

From the product and moment equations one obtains

```math
zU(At+B)=PrSt,\qquad
Pr=Pz+K-Ct,
```

and therefore exactly

```math
z(Ht-UB)=St(Ct-K),\qquad H=PS-AU.
```

The claimed nondegeneracy is correct: `PS` is even, `AU` odd, so `H`
is odd and nonzero. This uses the stated ordinary odd fixed endpoints and
native powers; it does not require detuning, contraction or a gcd condition.

For nonzero `q=Ht-UB`, multiplication by `H^2` and reduction modulo
`q` yields

```math
q\mid SUB(CUB-KH).
```

No modular inverse of `H` is used. The exact simplification

```math
CUB-KH=P(U-S)(B-H)=P\delta J
```

is valid. Thus `q | SUPB delta J` whenever the latter is nonzero.
Each signed divisor fixes `t=(q+UB)/H`; the two scalar equations then
fix `z,r` exactly as displayed in H15-CB1.3. The bound
`2 tau(|SUPB delta J|)` is a valid overcount, with the remaining
integer, oddness, positivity and native filters explicitly retained.

At `q=0`, the identity gives `UG(t)=St`. Product forces `r=z`,
and moment gives `U+G(t)=S+t`. Equal sum and product yield
`{U,G(t)}={S,t}`, so either `U=S` or `t=U` and `G(U)=S`.
Hence every pole has `delta J=0`; no solution is lost from CB1.

For `delta=0`, cancellation away from the pole gives `z=t` and
`r=G(t)`. The actual outside block closes with the native `G` leg.
At a pole the nonempty outside block itself closes. For `J=0`, one has
`B=H>0`, `K=U(P-A)`, and `q=B(t-U)`. The displayed nonpole
scalings follow exactly, and positivity requires `P>A`. The relation
`G(U)=S` supplies a true native leg by the inherited full-endpoint
converse, so the already actual leg `S -> U` closes with it.

The exceptional cases may overlap, as stated. When `U!=S` the fixed
closing trajectory is nontrivial. When the fixed returns are trivial at
state one, an unbounded nonempty actual outside realization still gives
a return through a growing state greater than one. The snapshot does not
identify this return with every original indexed join or assert any
unproved least-period, physical-root or cap preservation.

**Resolved scope defect:** empty outside histories with `r=z` would not
constitute a genuine cycle. The exact appended common domain now expressly
excludes them wherever actual outside realization is invoked, and the affine
table repeats the requirement. No further repair is needed.

## 3. Polynomial and affine consequences

H15-CP1 correctly uses `gcd(t,ct+d)=1` in the real polynomial ring,
where `d>0`. The product identity forces `t | z`; writing
`z=lambda t` gives the displayed quotient for `lambda`.
Its denominator has degree `deg t` because `1-cU/S` is nonzero by
the same odd/even nondegeneracy. Its numerator has degree at most
`deg t`, so nonzero polynomial `lambda` is constant. Eventual
positivity makes it positive.

Coefficient comparison gives `mu=1+delta/d` and
`lambda=1+c delta/d`, with `mu=(U/S)lambda`. Substitution yields
exactly `(U-S)(G(U)-S)=0`. The resulting constants agree with
H15-CB2. The proof uses infinitely many exact parameter equalities to
obtain polynomial identities; it does not extend to approximate polynomial
growth or arbitrary nonlinear functions.

The affine constant-case table is exhaustive on its stated nonnegative-slope,
eventually positive, unbounded domain. Because `F(s)` has the same degree
as `s`, and `G(t)` the same degree as `t`, product degree balance
forces `deg r=deg z`. If both outside boundaries are constant while a
free source grows, the positive product `F(s)/s * G(t)/t` is strictly
decreasing eventually and cannot equal the fixed ratio on infinitely many
unbounded parameter values. If both outside boundaries grow, the two free
sources are either both growing, one constant, or both constant; these are
respectively AFF1/AFF2, CB1–CB2, and the self-return case `r=z`.

The all-growing affine case is an explicit import from §§9–11 with the
existing independent H15B1 acceptance. The finite-boundary result does not
cover a fixed boundary tuple with growing outside word length, and the
table states that limit. The polynomial proof is correctly marked as an
absorbed consequence on the intended ordinary-integer unbounded domain.

## 4. Rational calibration and source scope

The leg `73 -> 55` has actual exponent two, and with
`G(t)=(3t+1)/2` the constants are `delta=-18`, `H=-19`,
`C=-1`, `K=-35`, `J=20`. These give the two rational formulas
in H15-CBE1 exactly. Both boundaries are positive and unbounded for
real `t>35`. Integer `t=3 (mod 4)` supplies the actual odd `G`
step but does not supply integral outside endpoints.

The fixed remainder magnitude is exactly
`73*55*2*18*20=2890800`. Thus an integral `z` on the displayed
curve requires `19t+55 | 2890800`, proving only finitely many
integer parameter values can pass even before the remaining filters.
The snapshot claims no divisor census, native outside path or hard-domain
attainment from this real curve.

The source comparison is correctly typed against the directly cited
AOP-R55/R56/R59/R61 and CPR1/25 statements. The divisor method and native
converse are inherited architectures, with the scoped difference that the
third block word can vary while `(S,U)` and `G` remain fixed.
It is not a uniform bound when those fixed data vary, and not a count of
complete outside histories. This receipt accepts the mathematics and
comparisons at that cited cutoff. The parent's separately announced review
of newly arrived peer results and any later absorption/provenance appendix
is outside this receipt; no current-source novelty certificate is implied.

## 5. Simultaneous native indices — independent audit of §13

On the capped native partition, each block's source and terminal use the
same nonnegative native index:

```math
x_i=r_{i,*}+2P_i k_i,\qquad z_i=z_{i,*}+2A_i k_i.
```

When the original receiver is attached to the exact past class of this
same block, the positive past converse gives another nonnegative index
`j_i` with `x_(i+1)=z_(i,*)+2A_i j_i`. At the same time the next
block's source is `r_(i+1,*)+2P_(i+1) k_(i+1)`. Equating these is
precisely H15-JOINT1. The displayed equation therefore enforces one actual
integer at the shared original boundary; it does not combine unrelated
local witnesses.

On this simultaneously attached class,

```math
d_i=2A_i(k_i-j_i).
```

Cyclic summation gives `sum(z_i-x_i)=sum d_i`, so the separately
paid first moment is exactly `sum A_i(k_i-j_i)=0`. The displayed
product equation is the original block product equality after substituting
the same native source/terminal indices. Every coefficient, orientation
and index shift is correct. Unattached receivers do not acquire free
indices `j_i`; the equations are expressly for simultaneous attachment.

The strict-cap sign claims follow without additional assumptions:

- If `d_i>0`, then `k_i>j_i>=0`, hence `k_i>=1` and the strict
  source cap gives `U_i>r_(i,*)+2P_i>2P_i`.
- If `d_i<0`, then `j_i>k_i>=0`, hence `j_i>=1` and the strict
  receiver cap gives `U_(i+1)>z_(i,*)+2A_i>2A_i`.
- A nonzero defect population paying the moment must contain both signs.
- If all caps force `k_i=0`, all defects are nonpositive; zero moment
  forces every defect to vanish. If all caps force `j_i=0`, the same
  argument applies with nonnegative defects.

These are necessary sign/cap restrictions and one-sign closure consequences,
not sufficient conditions for a coupled nonzero population to exist.
They use no additional scalar and make no target rejection claim.

For a fixed complete word with its finite caps, all native-index ranges
are finite. The statement does not pass that finiteness through a union
of varying words, representatives, caps or remainders. An actual cycle
belongs to the all-zero-defect branch, as the snapshot explicitly states.

## 6. Disposition table and review boundary

Section 13's table accurately preserves the previously proved branch limits:
the KITE alias is empty under its guard; the suffix and guard comparison
are local gluing conclusions; the affine and constant-leg results constrain
particular construction classes; the real curve fails unbounded integer
transfer; and independent local index choices do not pay the shared
receiver equations. I checked that H15B1's separate receipt accepts the
section 11 local guard comparison/calibration, so that review-status
description is supported without treating H15C1 as its independent reviewer.

No theorem here forces a genuine target into a rejected class, constructs
an unrestricted nonlinear integer family, or establishes that every
outside-varying family fits the classified affine/constant-leg cases.
The remaining target, original-root, physical-cap, basin, scalar and
outside-genealogy obligations remain explicit.

Review method: independent symbolic reasoning, direct inspection of the
actual appended statements and cited dependencies, and document hashing.
No numerical research code, search, formal checking, external model,
installation, repository edit, board claim or remote write was performed
by this reviewer. The owned proof file was not edited.
