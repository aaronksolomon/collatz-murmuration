# Independent review: no height-one ultra-close QUAD22 carrier

Reviewer: internal HERON15 contributor h15r2_continuation. Date: 2026-10-19. This receipt makes no remote publication or new CR identity claim.

## 1. Exact source and independence

The source family is Q22 in §12 of [HERON15/02](../2026-10-18-cr15-HERON15-02-work.md), **55,877 bytes**, SHA256 **0c7eb397dcb0e2fb608c74b57afff61351e9a984932c367fe74743c7a8e54c5c**, Git blob **066175ff89ee354877a320ba0c01340498da6198**. Its supporting QUAD22 formulas are also in §9 of [polynomial-support.md](polynomial-support.md), **32,803 bytes**, SHA256 **572b6691d727aa70fbd6e83c1c27ffc0d364196fb00a86f2fa3876a440ba3233**.

The new proof was supplied by the parent after that main snapshot. Its exact claim and proof are frozen below; it is not represented as already present in the 55,877-byte main.

I did not construct this height-one cap argument. I did coauthor earlier general actual-return/cap interfaces and the height-one short-head syntax with a four-step actual prefix. This receipt independently checks the new cap/return application and its polynomial comparison, not those earlier interfaces or my own syntax construction.

All mathematical checks were analytic and by hand. No numerical research execution, finite search, symbolic algebra execution or formal check was performed.

## 2. Verdict and precise theorem

**ACCEPT. The proposed height-one exclusion is correct for every $k\ge1$. The licensed numerical root cap $r\le M$ is redundant.**

Use the QUAD22 values

$$
s=2016k+1,\qquad
t=\frac{(3s+1)(7s-4)}{12},\qquad
z=\frac{(7s-4)(3s+4)}{21},\qquad
r=\frac{(21s-5)(3s+4)}{112},
$$

with $k$ a positive integer. Let a positive actual odd history of length $\ell$ take this $r$ to this $z$. Append the two actual exponent-two steps at $z,F(z)$ to give a complete word of length $u=\ell+2$ and sum $n$.

There is no such history satisfying all of:

1. The complete word is canonically legal at the displayed numerical root $r$, with
   $E_j=\sum_{i<j}e_i$, $m_j=\lfloor jn/u\rfloor$ and $L_j=m_j-E_j\ge0$.
2. The same row is ultra-close: $0<\eta=n-u\log_2 3<1/u$.
3. Every ordinary height has $L_j\le1$.
4. The independently assigned free source $t$, at its original final source phase, satisfies its original physical cap.

The last condition is $t<2M$, because that source's original height is zero. Here

$$
D=2^n-3^u,\qquad
\rho_0=\sum_{j<u}3^{u-1-j}2^{E_j},\qquad
\rho_{\mathrm m}=\sum_{j<u}3^{u-1-j}2^{m_j},\qquad
q_0=\rho_0/D,\quad M=\rho_{\mathrm m}/D.
$$

Neither $r\le M$ nor another phase's physical cap is an additional needed premise. Thus the parent's stated all-original-cap/root version is a corollary of the stronger theorem above.

## 3. Same-vector product and the zero height at $t$

For $k\ge1$, QUAD22 has $r<z$, so an actual outside history has positive length and $u\ge3$. The ultra-close condition implies

$$
\frac32<\log_2 3<\frac nu
<\frac85+\frac1{u^2}<2.
$$

The estimates $\log_2 3>3/2$ and $\log_2 3<8/5$ follow respectively from $3^2>2^3$ and $3^5<2^8$.

Since the full word ends in $(2,2)$,

$$
E_{u-1}=n-2,\qquad
m_{u-1}=n-\lceil n/u\rceil=n-2,
$$

so the assigned free source $t$ has original height $L_{u-1}=0$. Its required physical cap is therefore exactly $t<2M$.

The full assigned source vector consists of the actual outside sources followed by the independently assigned $s,t$. It is positive. Telescoping through the same outside history and using

$$
zF(s)F(t)=rst
$$

make the exact original product automatic:

$$
2^\eta=\prod_{j<u}\left(1+\frac1{3x_j}\right).
$$

This uses one common word and vector. It does not borrow exact product from a different outside history. The moment identity also holds for that vector but is not used in the new contradiction.

## 4. The height bound, reference gap and exact return

Ordinary heights at most one give, term by term,

$$
2^{E_j}=2^{m_j-L_j}\ge\frac12\,2^{m_j}.
$$

Because $D>0$,

$$
q_0\ge\frac M2.
$$

In fact the inequality is strict: $L_0=0$ makes the $j=0$ numerator term strictly larger than half its mechanical counterpart. The weaker bound used by the parent is sufficient.

Set

$$
d=\frac{3(s-1)}{16}=378k>0.
$$

QUAD22's attained two-step continuation gives the full actual endpoint $r-d$. The complete word's affine endpoint equation therefore yields

$$
d=(1-2^{-\eta})(r-q_0).
$$

Since $d>0$ and $\eta>0$, necessarily $r-q_0>0$. The cap at $t$ gives

$$
q_0\ge M/2>t/4,\qquad
0<r-q_0<r-t/4.
$$

This also confirms positivity of the factor that will be multiplied by upper bounds below.

For positive $\eta$,

$$
1-2^{-\eta}
<\eta\log 2
<\eta
<\frac1u.
$$

Consequently

$$
d<\frac{r-t/4}{u}.
$$

The inequalities have the correct strictness. No use of the licensed root cap $r\le M$ occurs in this argument.

## 5. The same free cap forces the necessary length scale

For this same full assigned vector, the positive exact-product identity contains the source $s$ as one factor and has at least one additional factor. Thus, writing $\kappa=1/[3(2^\eta-1)]$, one has $\kappa<s$.

The mechanical numerator bound gives

$$
M<u(\kappa+1/3)<u(s+1/3).
$$

This is the already recorded VAL.1 input. Applying it to the same cap $t<2M$ gives

$$
u>\frac{t}{2(s+1/3)}
=\frac{7s-4}{8}.
$$

The denominator $7s-4$ is positive on the stated progression. Combining this length bound with the previous section,

$$
d<
\frac{8(r-t/4)}{7s-4}.
$$

The use of $t$ in both inequalities is legitimate: these are two consequences of the same original cap, not two independently available resources.

## 6. Exact polynomial contradiction

Directly over denominator $336$,

$$
r-\frac t4
=\frac{189s^2+207s-60-(147s^2-35s-28)}{336}
=\frac{21s^2+121s-16}{168}.
$$

Hence the necessary strict bound becomes

$$
d<\frac{21s^2+121s-16}{21(7s-4)}.
$$

The difference between the claimed defect and this upper bound is

$$
\frac{3(s-1)}{16}
-\frac{21s^2+121s-16}{21(7s-4)}
=\frac{105s^2-2629s+508}{336(7s-4)}.
$$

All denominators are positive. For $s\ge26$,

$$
105s^2-2629s+508
=s(105s-2629)+508>0,
$$

because $105\cdot26=2730>2629$. Every QUAD22 parameter has $s\ge2017$, so the necessary upper bound is strictly smaller than $d$ itself. This is the contradiction.

The all-parameter claim has no omitted small-$k$ or equality case. The proof does not use the even/odd first-exponent split and therefore also gives the advertised statement uniformly over all positive parameters.

## 7. What the accepted theorem changes

The new obstruction rules out **all ordinary-height-at-most-one** QUAD22 actual outside attachments on the specified ultra-close canonical domain with the cap at $t$. This includes any attempted full attachment of the dense height-one short-head construction, despite that construction's genuine four-step actual prefix.

The earlier local syntax/prefix result remains true. Its conclusion never supplied the full outside endpoint or physical caps. The new contradiction uses those missing simultaneous conditions; it is not an extension of the clumped initial-run proof.

The ordinary-support count and this pointwise height bound are different restrictions. A word can have a linear number of positive ordinary heights while all of them equal one. The previous support test alone did not reject such a word. This new argument uses $q_0\ge M/2$ and the large free-source cap to leave too little reference gap for the specified negative return.

No basin bound, all-phase distinctness, incoming PIN precision, overlap condition, bounded outside length, quotient-gcd restriction or separately assumed exponent ceiling is used. The actual outside premise already supplies positive ordinary states and the common assigned exact product.

The theorem retains the specific canonical placement at $r$ and the pointwise ordinary-height hypothesis. It does not exclude height-two or higher words, other root placements, other boundary families or the general ordinary periodic-reference branch. No universal cycle exclusion or normal-form assertion is being made.

This is a receipt for the parent-supplied new proof as frozen here. Promotion into a changed main manuscript requires only a check that its printed statement and proof preserve this accepted scope; this receipt does not silently amend the earlier exact-assembly acceptance.

## 8. Exact-assembly acceptance of the direct height-one theorem

The new proof is now assembled in §15.2 of the main, **64,154 bytes**, SHA256 **f13a356708eba16a935d556fbdf905d8344831a0383a19083c3b9d58d63a69f8**, Git blob **d2d1ef94685166f5f8ca0792d5b7416b0a47886c**. I read that assembly and its printed domain in §15.1. A document hash check also verified that its first 55,877 bytes are exactly the previously reviewed prefix with SHA256 0c7eb397dcb0e2fb608c74b57afff61351e9a984932c367fe74743c7a8e54c5c.

**ACCEPT §15.2's direct height-one theorem, including QH.5, under the exact domain printed in §15.1.** The direct proof and the printed list of unnecessary additional gates preserve the independently accepted argument above. In particular, the licensed root cap remains unnecessary, the original cap at $t$ remains required, and the statement keeps the same canonical word and actual outside attachment.

The printed comparison QH.4 uses the same positive polynomial numerator checked in §6 above. The direct QH.5 proof establishes the theorem without needing a separately accepted weighted generalization. This receipt does not independently accept the broader weighted condition QH.3 or the occupancy statements in §15.3; those are assigned to internal prior support. It also does not independently reaccept my own §13.5 local construction.

No correction is required in the accepted assembled statement or its direct proof. This exact-assembly acceptance is limited to the 64,154-byte snapshot and the named scope; later documentary appendices do not expand it.
