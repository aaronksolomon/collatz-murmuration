# Independent review — two endpoint valuations and coordinated edit span

Reviewer: `/root/attachment_review`, independent noncoauthor for QUARTZ3.
Date: **2026-11-13 America/Los_Angeles (2026-11-14 UTC)**.

## Scope, exact inspected bytes and verdict

**ACCEPT the mathematical statements MS3.1–MS3.20 on their declared
domains**, including arbitrary positive ordinary native lifts in the finite
claims, the common-phase qualification for the geometric claims, and the
fixed logarithmic-separation license for the polynomial consequence.
**ACCEPT** the revised asymptotic and end-region wording. **ACCEPT** the
actual first-checkpoint erratum and compact §8 assembly described below.

| Inspected artifact | Exact SHA256 and scope |
|---|---|
| Original `publication3/multiexchange-span.md` | `b944890449aee7a7eedc1c71ece9d2959fa2b171600b8bd60f5ad07857d6202d`; complete proof read, MS3.1–MS3.20 and limiting example. Preserved at `source3/attachment-review/multiexchange-span-checkpoint01.md`. |
| Revised `publication3/multiexchange-span.md` | **`89d1aa774712f40a589101b6af03f20f164bea022bbd13cf8627eef74f27926b`**; actual revision independently diffed and read. Preserved at `source3/attachment-review/multiexchange-span-reviewed.md`. |
| Current work `/03` | **`d6136fcfd2ead320165227b5aea2908f5b06d8b5e29bd8879de162f32b2bbbe3`**; active opening, appended §7 correction and §8 compact assembly. Preserved at `source3/attachment-review/QUARTZ3-03-review02.md`. |

The two changes between the multislot versions make n tending to infinity
explicit and qualify the fixed end region by the corresponding logarithmic
width. They do not change the proof. This receipt does not prospectively
certify later source-comparison, conditioning, operational or publication
changes. It does not treat the coauthor's draft or verdict as independent
review. No research computation, numerical test, source census, trajectory
enumeration, formal check or remote mutation was performed.

Correctness, scientific consequence and external priority are evaluated
separately below. The acceptance is a deterministic compatibility theorem;
it is not acceptance of a realized conditional probability law, a precise
member's existence, a density estimate or an integer-cycle exclusion.

## 1. Retained sources and hypotheses

The relevant source pins remain OSI-B
`4e3d67d7c462d855511b2ee144505cf0c304ae4d`, OSI-C
`b92806302e3d9a12473b5c61096dbb8c98073813`, and SRRP
`f36eecf763d32991081097ee330fc9e7aaafc5e5`. Their relevant contexts and
proofs were read, including OSI-B1's equal-slope blocks and phase interval,
the complete-fiber boundary in B2, C1–C2's seam-factor restrictions, and
SRRP.LG's fixed global constant. The prior/scope review is separately pinned
at `drafts3/prior-scope-review.md`, SHA256
`1ea041abd4c67cdf80e0ec7e88ff7b6d1647291629c6d7123ae2a4b19bd69181`.

For the finite statements one fixes one word length n, positive weight u,
positive determinant D=2^n-3^u, disjoint eight-bit A0/B0 slots, and all
outside bits. Every orientation is included. Each member has its own actual
positive native integer source and its corresponding time-n endpoint.
The source can be any ordinary lift of that word's native residue.
Different members mean different orientation vectors, not two lifts of the
same word. No independently selected endpoint or root is substituted.

For the geometric statements, **all odd positions of the words** obey one
common height-two phase phi in [0,3), at lambda=n/u in [log_2(3),5/3].
B1's equality of the full feasible intervals preserves this condition
under all declared slot orientations. There is no use of the probabilistic
marking schedule, deep valuation bound, phase-cover constant or Fourier
decay premise of B3. Coprimality of n and u, a least cyclic period and
integer closure are not needed.

## 2. Exact first/last valuations — ACCEPT

All slot orientations have the same length and weight. Thus the prefix
odd count and suffix odd count at each slot are independent of the other
orientations. Affine concatenation makes the total numerator difference
the sum in MS3.5, with one signed monomial for each changed slot.
There are no omitted interaction terms.

The starts j_i are strictly increasing, and disjoint blocks contribute at
least eight bits and five odd inputs between successive slot starts.
Consequently both h_i=j_i+4 and A_i=a_i+4 are strictly increasing.
The complete last block also ensures A_i <= u-1, while A_i >= 1 and
h_i < n. The unique earliest changed term has smallest binary valuation;
the unique latest changed term has smallest ternary valuation. This proves

```math
\Delta\rho=2^p3^{u-A}C,\qquad \gcd(C,6)=1,
```

with p from the first changed slot and A from the last. The signs of the
other terms cannot cancel either unique extreme. The signed residual C
need not be a unit, and the artifact correctly retains its magnitude.

In the actual endpoint identity

```math
2^n\Delta y=3^u\Delta z+\Delta\rho,
```

reduction modulo 2^n gives v_2(Delta z)=p because p<n. For the other
prime, 3^u Delta z has valuation at least u, whereas Delta rho has
valuation u-A<u. Since 2^n is a ternary unit, this gives exactly
v_3(Delta y)=u-A. Both differences are nonzero.

This argument is unaffected by any allowed ordinary source lifts. Changing
a lift changes the actual endpoint by the corresponding multiple of 3^u,
which cannot erase the nonzero endpoint residue difference modulo 3^u.
Thus the stated noncoalescence is correct for this fiber. It is not a
general assertion that equal-signature Collatz words have different
endpoints.

## 3. Nonzero carry and the joint source/root inequality — ACCEPT

Cancelling the ternary factor from the source congruence produces

```math
3^A\Delta z+2^pC=2^n\ell.
```

The carry is nonzero because A>=1 and 3 does not divide C. Here the
actual root movement gives t=2^p|C|/3^A. Therefore

```math
2^n\le3^A(S+t)
=\frac{2^{h_{i_+}}}{r_+}(S+t)
\le\frac{2^L S}{r_+}(S+t).
```

The last inequality is exactly S>=2^p, and h_(i_+)=p+L. This proves
MS3.10. Its one-slot specialization has L=0 and r_+=t, as claimed.
The factor 2^L cannot simply be dropped while retaining this argument for
several changes. No cancellation assumption about the size of C has been
smuggled into the proof.

For a common source interval of length H and a bound R on root difference,
S<=H and t<=eta R. Monotonicity of the nonnegative expression then proves
MS3.11. This finite inequality allows large source difference, large root
movement or long edit span; it does not choose among those alternatives.

## 4. The two boxes and the common phase — ACCEPT

The exact local interval implies

```math
h_{i_+}>\phi-1+(A-2)\lambda.
```

If S<=H and |Delta y|<=J, the exact valuations give
p<=log_2 H and u-A<=log_3 J. Inserting the latter bound into the
last-slot inequality and using phi>=0 gives

```math
h_{i_+}>n-\lambda\log_3J-(2\lambda+1).
```

Subtracting the first-slot bound yields MS3.14, including its strict
inequality and the coefficient lambda/log_2(3). The integer exponent
refinement using floors is valid. If either permitted difference is below
one, no distinct integer pair satisfies the hypotheses; no logarithmic
argument is being used to create such a pair.

For the source/root rectangle, positivity and D>0 make each actual
endpoint a convex combination

```math
y=(3^u/2^n)z+(D/2^n)\xi.
```

Thus z<=H and xi<=R give the stated endpoint cap Y. Two positive
endpoints below Y have difference at most Y, so MS3.14 applies with J=Y.
This consequence requires no selected-return quality and no probability
law. The same two words supply the first slot, the last slot, both sources,
both roots and both endpoints throughout.

The conclusion concerns **span**, not the count of changed slots. Two
distant changed slots remain allowed. A bound on a future trajectory peak
is not among the hypotheses or conclusions.

## 5. Polynomial roots and sources — ACCEPT as inherited baseline

Since D>0, lambda>log_2(3), so Q=2^lambda/3>1 and the geometric sum in
MS3.16 has no zero denominator. The band upper bound tau_t<3+t lambda
gives the strict numerator estimate term by term. Dividing by eta and
using Q^u=1+eta gives xi<8/[3(Q-1)]. Since Q=exp(Lcal/u), the
inequality exp(v)-1>=v supplies xi<8u/(3 Lcal).

SRRP.LG applies to the present counts: 1<=u<=n and Lcal=n ln2-u ln3>0.
For one fixed sigma>0 it supplies the fixed exponent
nu=4.1163051+sigma and a constant 0<c_W<=1. This proves the stated
polynomial root cap, with its unevaluated constant. The separate lower
bound on kappa=1-exp(-Lcal) follows by splitting Lcal<=1 and Lcal>=1.
It is valid globally under that license, not only when detuning is tiny.

For a fixed epsilon>0, the source consequence has a complete two-case
proof. If z<2xi, the root cap gives a constant times (n+1)^(nu+1).
Otherwise the signed endpoint identity and the assumed return error give

```math
\kappa z/2\le |y-z|\le z^{1-\epsilon},
\qquad
z^\epsilon\le 2/\kappa
\le (4/c_{\mathrm W})(n+1)^\nu.
```

Taking the maximum of the two polynomial exponents proves MS3.19 with
a constant uniform over the admitted words and phases. Positive integer
sources satisfy z>=1, so z^(1-epsilon)<=z and y<=2z. Exact returns
are included; neither the small-source case nor epsilon>1 causes an
exception. No source tending to infinity is silently assumed in this
finite polynomial implication.

This is an elementary use of the old geometric numerator envelope,
signed endpoint identity and logarithmic-separation license. The author's
classification of it as an inherited baseline is correct. It is not a
new logarithmic-form estimate, an evaluated moderate-row bound or an
independent arithmetic budget.

## 6. Almost-full changed span — ACCEPT with the revised quantifiers

For a sequence with n tending to infinity and one fixed epsilon>0,
MS3.19 gives common polynomial caps for both sources and endpoints.
Their differences are bounded by those same caps. Substitution into
MS3.14, with lambda<=5/3, proves MS3.20 with constants depending only
on epsilon and the retained separation license. The separate valuation
bounds also show that the first changed slot begins within O(log n) of
the start and the last within O(log n) of the end. Constant slot offsets
do not change these orders.

The revised text explicitly states n tending to infinity. It also requires
a fixed end region to be wider than the corresponding derived logarithmic
bound before inferring that two precise members cannot agree throughout
that region. These actual revisions resolve the two scope concerns raised
in review. An arbitrary short fixed prefix or suffix would not support
that inference.

A polynomial source is below 2^n for all sufficiently large n, so each
such source is already the least positive representative of its parity
cylinder. This is a consequence of the polynomial cap, rather than an
extra source-selection hypothesis. The conditional assertion about two
integer closing words is valid; it does not supply either word.

## 7. Boundary control and scientific consequence

The `100`/`001` control is correct by direct symbolic evaluation: their
least sources 5 and 4 both have time-three endpoint 2, and their numerator
difference is 3. The relevant ternary factor cancels completely. This
adversarial control falsifies unrestricted noncoalescence and illustrates
why the B1 fiber's unique last ternary valuation is essential. It was
checked analytically; no trajectory computation was run.

**Scientific consequence — ACCEPT as a necessary compatibility
restriction.** Small actual entrances and endpoints force simultaneous
changes near both ends of the same word. The source/root rectangle version
makes this a condition on the joint ordinary placement of the moving root
and native source. The fixed-positive-quality corollary follows after the
inherited polynomial envelope. This is more information than the neighboring
common-divisor test alone and more than a separate upper bound for each
root.

The result nevertheless permits distant two-site changes, permits an
isolated precise member, and supplies no precise-member witness. Its
description of dependence is accepted in this deterministic necessary
sense. No nontrivial conditioned ensemble or quantitative failure of
probabilistic independence has been exhibited in this proof. OSI-B2's
unconditioned orientation law cannot be transferred through an additional
source/root selection merely by citing this theorem; a separate conditioning
argument remains necessary.

**Priority — unresolved.** OSI-B1 supplies the exchange and additive
translation. C1–C2 and Merle–Macindoe L-A5 supply general transfer and
shared-divisibility antecedents, with their seam factors retained. Primary
[paper 132/v2](https://rstation.ai/problems/collatz/papers/132) §5 (15)–(16)
already uses dyadic/ternary carry arithmetic. The polynomial envelope is
absorbed as stated. This receipt accepts the extraction of first/last
valuation constraints and its span consumer; it does not establish external
novelty. The potentially closer RWZ/XRS edge and span comparisons mentioned
by the author have not been independently inspected in this receipt.

## 8. Actual erratum and compact work assembly — ACCEPT

The current work at the hash in the opening table was independently diffed
against the first checkpoint. Historical §§1–6 are retained, apart from
the active opening and the section-boundary whitespace. The appended §7
explicitly supplies u>0 and replaces Q3.10's selected-quality equality
by the one-sided Q3.10c inequality. It explains that the O-term bounds the
positive upper expression and that selected quality may be negative.
This exactly addresses the two requirements in independent review 01,
SHA256 `91842bf431096cc2bf329f704f20ba2da6434aa7591b5d903c93c221164923e2`.
The actual correction, rather than a promised later edit, is now accepted.

Section 8's Q3.11–Q3.14 faithfully state the reviewed finite valuation,
joint carry, common-phase span and polynomial-precision consequences.
It retains actual native lifts, fixed outside bits, D>0, positive weight,
the common height-two domain, the necessary width of any fixed end region,
and unevaluated constants. The active opening's polynomial-size rectangle
summary is supported by the finite rectangle bound. It makes no existence
or exclusion claim beyond the proof. The earlier address-separation summary
now explicitly states an at-least bound, resolving possible ambiguity in
“order” language.

The status and future-work text are consistent with the mathematical
scope inspected here. Remote delivery hashes, eventual return metadata,
the not-yet-supplied conditioning proof and any subsequent source-priority
comparison are outside this semantic acceptance.
