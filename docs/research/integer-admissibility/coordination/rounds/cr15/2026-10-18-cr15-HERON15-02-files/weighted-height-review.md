# Independent review of H15-QH: weighted ordinary height and the Q22 carrier

Date: 2026-10-19 UTC.

Reviewer: internal HERON15 prior-support agent. The reviewer is not a
coauthor of the parent-derived argument in §15. The reviewer's earlier
clumped-word initial-run contribution is a different argument and is not
being independently reviewed here. No CR identity or remote publication
is claimed by this internal receipt.

## 1. Exact object and disposition

**ACCEPT the mathematics and stated scope of §15, H15-QH.1–H15-QH.8,
in the exact assembly identified below. No correction to §15 is required.**

Source path:

docs/research/integer-admissibility/coordination/rounds/cr15/2026-10-18-cr15-HERON15-02-work.md

Local source:

/workspace/scratch/0c542c9e4156/Collatz_Project/docs/research/integer-admissibility/coordination/rounds/cr15/2026-10-18-cr15-HERON15-02-work.md

Requested assembly snapshot:

- Length: 64,154 bytes.
- SHA256: f13a356708eba16a935d556fbdf905d8344831a0383a19083c3b9d58d63a69f8.
- Git blob: d2d1ef94685166f5f8ca0792d5b7416b0a47886c.
- The previously accepted first 55,877 bytes retain SHA256
  0c7eb397dcb0e2fb608c74b57afff61351e9a984932c367fe74743c7a8e54c5c.

The complete text of §15, beginning with its level-two heading and ending
immediately before the §16 heading, was read directly. Its independent
document pin is:

- Length: 5,385 bytes.
- SHA256: 85d7c577cf528c13a7d1e6824adc78cc40aa30c1ca77e89841be86fc827f940d.
- Git blob: 16ea75b0ef937f5762d45b2f352ffca5d5e2d0c5.

During final document checks, the parent's main file had grown to 65,909
bytes, SHA256 483e2baa382a56b6749307a4ac2c6f603af0607c30ac61a20f08a310037d3cd8,
Git blob c8d7f291e09559b653e56fbd2c26d41b2ff0a987. Its first 64,154 bytes
match the requested snapshot exactly, including the entire accepted §15.
This is an append-only documentary observation, not an acceptance of the
additional material.

**Review boundary:** §15 only. This receipt does not review §16 or later
provenance/status text. It does not reopen the already finalized
polynomial-assembly-review.md, independently accept the reviewer's own
§13.4 contribution, or review another agent's whole existence theorem.
The previously accepted Q22 boundary formulas, native terminal pair,
and VAL.1 are checked below for the particular uses made in §15.

## 2. Required common witness and fixed original phases

Fix the ordinary progression

~~~math
s=2016k+1,\qquad k\ge1,
~~~

and its Q22 values

~~~math
t=\frac{(3s+1)(7s-4)}{12},\qquad
z=\frac{(7s-4)(3s+4)}{21},\qquad
r=\frac{(21s-5)(3s+4)}{112}.
~~~

The theorem is conditional on one positive native outside history from
this r to this z, of length u−2 at least one. Append the actual two
exponent-two steps from z. The resulting complete word, with r at
original phase zero, is required to be canonical and to satisfy

~~~math
0<\eta=n-u\log_2 3<1/u.
~~~

The independently assigned free sources s and t occupy original phases
u−2 and u−1. The only numerical phase cap used by H15-QH is

~~~math
t<2M.
~~~

No rotation is taken between defining the actual turn, the mechanical
numerator, the reference root, the ordinary heights, or this cap.
Canonical status at r is required; the numerical root cap r≤M is not.
These are different predicates.

Since u≥3, the ultra-close hypothesis gives
3/2<n/u<2. Thus the final exponent-two pair has

~~~math
L_{u-2}=4-\lceil2n/u\rceil=0,\qquad
L_{u-1}=2-\lceil n/u\rceil=0.
~~~

Accordingly t<2M is the original physical cap at t's actual assigned
phase. No assumption that a cap survives a change of root is present.

The assigned vector and the actual complete trajectory remain distinct:
the assigned final sources are s,t; the actual final sources after the
outside history are z,F(z). The proof combines facts attached to their
common word. It never identifies those two pairs of source values.

## 3. Exact assigned product supplies the particular VAL bound

Write the outside exponent sum as N=n−4. Native telescoping gives its
product as 2^N z/r. The assigned free steps contribute
4F(s)/s and 4F(t)/t. Therefore Q22.2,

~~~math
zF(s)F(t)=rst,
~~~

makes the product on the entire assigned vector exactly 2^n. Equivalently,

~~~math
2^\eta=\prod_{j<u}\left(1+\frac1{3x_j}\right)
>1+\frac1{3s}.
~~~

Strictness uses positive sources and at least one other factor; u≥3
more than suffices. For

~~~math
\kappa=\frac1{3(2^\eta-1)}
~~~

this yields κ<s. The same original mechanical numerator gives

~~~math
M
=\frac1{3(2^\eta-1)}
  \sum_{j<u}2^{\lfloor jn/u\rfloor-j\log_2 3}
<\frac{u2^\eta}{3(2^\eta-1)}
=u(\kappa+1/3)
<u(s+1/3).
~~~

Each exponent in the sum is strictly less than η: its upper bound is
jη/u, and j<u with η>0. Thus this bound needs no cap at r, s, or any
outside interior, no first-moment hypothesis, and no relative box.

Together with the original t cap, it implies

~~~math
u>\frac{t}{2(s+1/3)}=\frac{7s-4}{8}.
~~~

The cancellation here is exact because s+1/3=(3s+1)/3. This confirms
the use of VAL.1 in H15-QH.2 without importing the extra root-cap
hypothesis from the earlier ordinary-support argument.

## 4. Mechanical weights and the positive return displacement

On the fixed canonical word, let

~~~math
E_j=\sum_{i<j}e_i,\qquad m_j=\lfloor jn/u\rfloor,\qquad
L_j=m_j-E_j\ge0.
~~~

The original numerator and mechanical numerator satisfy

~~~math
\rho_0=\sum_{j<u}3^{u-1-j}2^{E_j}
       =\sum_{j<u}3^{u-1-j}2^{m_j}2^{-L_j},
\qquad
\rho_{\mathrm m}=\sum_{j<u}3^{u-1-j}2^{m_j}.
~~~

As D=2^n−3^u>0, q0=ρ0/D and M=ρm/D are positive. Therefore

~~~math
\omega_j=\frac{3^{u-1-j}2^{m_j}}{\rho_{\mathrm m}}>0,\qquad
\sum_{j<u}\omega_j=1,\qquad
\theta=\frac{q_0}{M}=\sum_{j<u}\omega_j2^{-L_j}.
~~~

This is exactly H15-QH.1. These normalized weights are neither the
unnormalized QG weights with denominator 2^n nor uniform phase weights.

For F(x)=(3x+1)/4, Q22.4 gives the actual terminal pair

~~~math
F(F(z))=r-d,\qquad d=\frac{3(s-1)}{16}=378k>0.
~~~

The affine map of the same complete word also gives

~~~math
(r-d)-r=\frac{\rho_0-Dr}{2^n}
       =-\frac D{2^n}(r-q_0).
~~~

Consequently, with β=D/2^n,

~~~math
d=\beta(r-q_0)=\beta(r-\theta M)>0,
\qquad
\beta=1-2^{-\eta}.
~~~

In particular r−θM>0 is proved before any estimate substitutes an
upper bound for β. This positive sign is essential. It follows from
the attained actual return, without r≤M.

Since 1−exp(−x)<x for x>0,

~~~math
0<\beta<\eta\ln2<1/u.
~~~

No reversal or weakening of the strict comparison is needed.

## 5. Full audit of H15-QH.3

The t cap gives M>t/2, and θ>0. Hence

~~~math
r-\theta t/2>r-\theta M>0.
~~~

The length bound from §3 also gives

~~~math
\frac1u<\frac{2(s+1/3)}t.
~~~

Multiplying only positive quantities now proves every step of

~~~math
d
<\frac{r-\theta M}{u}
<\frac{r-\theta t/2}{u}
<(s+1/3)\left(\frac{2r}{t}-\theta\right).
~~~

Division by s+1/3>0 yields the claimed strict upper bound on θ.
The expansion was checked directly by hand:

~~~math
\frac{2r}{t}
=\frac{3(21s-5)(3s+4)}{14(3s+1)(7s-4)},\qquad
\frac{d}{s+1/3}=\frac{9(s-1)}{16(3s+1)}.
~~~

With common denominator 112(3s+1)(7s−4), the numerator of their
difference is

~~~math
24(21s-5)(3s+4)-63(s-1)(7s-4)
=1071s^2+2349s-732.
~~~

Thus

~~~math
\theta<\Theta(s)
=\frac{1071s^2+2349s-732}{112(3s+1)(7s-4)}
~~~

is correct on the exact stated domain. It combines already available
same-word return, exact assigned product, the mechanical formula, and
one numerical cap. Its classification as a dependent obstruction
rather than an additional conserved scalar is correct.

## 6. Height-one exclusion and the direct contradiction

Set P(s)=105s²−2629s+508. Subtracting the numerator of Θ from one
half of its denominator gives exactly P. The displayed threshold
s≥26 is sufficient:

~~~math
P(s)=s(105s-2629)+508>0\qquad(s\ge26),
~~~

because 105·26−2629=101>0. All denominators are positive on this
range. Every Q22 parameter under review has s≥2017. Therefore

~~~math
\Theta(s)<\frac12.
~~~

If all original ordinary heights obey 0≤Lj≤1, each 2^(−Lj) is at
least 1/2. H15-QH.1 gives θ≥1/2, contradicting θ<Θ(s)<1/2.
The height-one exclusion in §15.2 is accepted for every k≥1, without
restricting the positive exponent alphabet to {1,2}.

The alternate direct contradiction H15-QH.5 also checks exactly.
Height at most one gives q0≥M/2>t/4. Since r−q0>0, this implies
r−t/4>0. Accordingly

~~~math
d=\beta(r-q_0)
<\frac{r-q_0}{u}
<\frac{r-t/4}{u}.
~~~

Direct expansion gives

~~~math
r-t/4
=\frac{3(21s-5)(3s+4)-7(3s+1)(7s-4)}{336}
=\frac{21s^2+121s-16}{168}.
~~~

Using u>(7s−4)/8 and the established positive numerator gives

~~~math
\frac{r-t/4}{u}
<\frac{21s^2+121s-16}{21(7s-4)}.
~~~

Finally,

~~~math
\frac{3(s-1)}{16}
-\frac{21s^2+121s-16}{21(7s-4)}
=\frac{105s^2-2629s+508}{336(7s-4)}>0.
~~~

The intermediate rational expression is therefore forced to be both
greater than d and less than d. Its strictness does not rest on an
unstated strict root cap.

## 7. Weighted height-two requirements and limits

Let W≥2 be the sum of ωj at ordinary heights at least two.
At each remaining phase the height is zero or one, and its factor
2^(−Lj) is at least 1/2. The nonnegative contributions at the other
phases can be dropped. Therefore

~~~math
\theta\ge\frac{1-W_{\ge2}}2.
~~~

Combined with θ<Θ(s), this proves the strict finite requirement

~~~math
W_{\ge2}>1-2\Theta(s).
~~~

The leading coefficient ratio is

~~~math
\Theta(s)\longrightarrow\frac{1071}{112\cdot21}
=\frac{51}{112}.
~~~

Along any unbounded family satisfying all the same simultaneous
carrier hypotheses, s→∞ and hence

~~~math
\liminf W_{\ge2}\ge1-\frac{102}{112}=\frac5{56}.
~~~

If all original heights are additionally at most two, every height-two
phase contributes exactly ωj/4, while every other phase contributes
at least ωj/2. Thus, for W2 equal to the weight at height exactly two,

~~~math
\theta\ge\frac{1-W_2}{2}+\frac{W_2}{4}
=\frac12-\frac{W_2}{4}.
~~~

This yields

~~~math
W_2>2-4\Theta(s),\qquad
\liminf W_2\ge2-\frac{204}{112}=\frac5{28}.
~~~

Strict finite inequalities do not imply strict limiting inequalities;
the weak liminf statements in §15.3 are correct. No existence of an
unbounded admitted family is assumed or proved by writing these
conditional limits.

## 8. Exact scope and surviving boundary

**ACCEPT:** the assembled statement pays the common-witness and fixed
original-phase dependencies. It needs no numerical cap at r, no other
phase cap, no high-basin or global distinctness requirement, no higher
PIN or reconstructed-overlap requirement, no coprimality assumption,
and no binary exponent assumption. First moment is available from
the Q22 assignment but is not used by the proof.

**RESTRICT any broader use:** the result concerns this Q22 family with
one attained outside history, its complete canonical original word,
the ultra-close inequality, and the original t cap. Independent local
boundary identities or a legal word do not supply that history. The
finite native prefix in §13.5 does not establish a full carrier.
Changing the original root changes q0, the mechanical weights, heights,
and the interpretation of phase caps; that alteration is not licensed
by the present proof.

The new exclusion correctly supersedes the earlier full-carrier
frontier for ordinary heights at most one. The continuation agent's
height-one word syntax and four actual native initial steps remain
valid local facts. They cannot all be extended to the full
actual-history/cap conjunction now excluded. This conclusion uses a
different argument from the reviewer's clumped initial-run obstruction.

**RESTRICT any mass-to-count transfer:** W≥2 and W2 are normalized
mechanical-numerator weights, not proportions of indices. The present
receipt accepts no unweighted phase-count lower bound from QH.6–QH.8
alone, no quotient-height interpretation, and no identification with
the earlier QG support count. Any such further conversion needs its
own estimate.

No complete outside construction at greater height, closure of the
three false assigned joins, or exclusion of the whole positive-cycle
target follows. No mathematical dispute remains within the assembled
§15 scope.

## 9. Validation declaration

The review used direct source inspection, analytic derivation and
hand-checked expansions and inequalities. Executed commands read
documents and checked their lengths, hashes, section boundaries and
unchanged prefixes. No numerical research run, parameter search,
computer algebra, symbolic execution, Lean/Lake invocation, or formal
check was performed.

Final disposition: **ACCEPT exact §15 at the requested assembly pin,
with the scope boundaries recorded above.** The observed later append
does not alter this acceptance because the complete requested snapshot,
including §15, remains its byte-identical prefix.
