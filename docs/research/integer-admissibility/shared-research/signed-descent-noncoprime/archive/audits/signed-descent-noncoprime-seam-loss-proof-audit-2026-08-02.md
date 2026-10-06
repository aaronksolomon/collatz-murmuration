# Signed Descent Noncoprime Seam-Loss, Ground, And Carry Proof Audit

Date: 2026-08-02

Status: completed claim, dependency, edge-case, and scope audit for every
result promoted in this round: SDN-R3b--SDN-R3c and SDN-R7c--SDN-R7i

## Audit Inputs

The push used three independent read-only reviews of the active noncoprime
workspace and the current SDP loss ladder. No theory pass ran computation or
edited repository files. The promoted arguments were then reconstructed
against:

1. SDN-R1--SDN-R3a for sheet legality, seam cells, positive mass, and the
   full loss ladder;
2. IA-R3.29 for the universal cofactor divisor of a full-zero loss;
3. RT-R6 and RT-R9 for integral cofactor admissibility and quantized sheet
   oscillation;
4. SDN-R7 for proper-period reduction;
5. the fixed-numerator decoding proof used by SDP-R18g and SDN-R7a;
6. SDP-R18j for the primitive reduced ground residue and first-phase pin;
7. IA-R7.1 for the mechanical-floor envelope;
8. the positive first/last-contact argument of SDP-R18k, reconstructed
   directly with the full sheet weights rather than imported outside its
   coprime scope;
9. the closure-free bottom-gap and no-wrap geometry of SDP-R18h/SDP-R18l,
   again reconstructed in the sheet ideal without importing SDP-R18l's
   coprime support floor; and
10. SDN-R7b's endpoint-zero block inequality for the final all-sheet
    two-bottom ground separation. The logarithmic R7f contact window
    additionally uses the row-uniform CC-R11 determinant bound.

## Claim Disposition

| Candidate | Disposition | Principal check |
|---|---|---|
| Unconditional pure-seam exclusion | Promoted by strengthening SDN-R3b | A seam subset is $\mathsf V$ times a proper positive subsum of $D_{\mathrm{cof}}$, and $\gcd(\mathsf V,D_{\mathrm{cof}})=1$. |
| Internal-seam rung budget | Promoted as SDN-R3c | Every positive seam contributes its bottom seam cell, while rung-$j$ ideal mass is at most $24(j+1)D$. |
| Cleared sheet-loss integrality | Promoted inside SDN-R7c | Within-sheet legality gives $L_{su_0+r}\le h_s+\lfloor rz_0/u_0\rfloor$, so clearing by the maximum seam height leaves only nonnegative dyadic exponents. |
| Arbitrary-seam loss factorization | Promoted inside SDN-R7c | The full mechanical weight at $t=su_0+r$ factors as $\mathsf U^s\mathsf V^{d-1-s}\omega_r^{(0)}$. |
| Constant cleared vector implies repetition | Promoted inside SDN-R7c | Equal complementary numerators have strictly increasing dyadic exponent lists; fixed-numerator decoding forces identical height slices. |
| Integral arbitrary-seam oscillation | Promoted as SDN-R7c.6 | IA-R3.29 and the cleared factorization give the exact RT-R6 cofactor criterion; RT-R9.5 applies to the resulting integral nonconstant vector. |
| Uniform loss floor $\Delta>55\cdot3^u/96$ | Promoted as SDN-R7c.7 | Heights zero and one use oscillation; height two uses two forced local entries plus oscillation; height at least three uses the maximal seam and two forced predecessors. |
| Two-sheet loss floor $\Delta>3\mathsf V^2/4$ | Promoted as SDN-R7c.12 | The only two cleared entries obey the RT-R9 oscillation directly; heights through four are checked by orientation, and four forced phases settle every height at least five. |
| Rung and ground separation | Promoted as SDN-R7c.8--SDN-R7c.10 | Combine the loss floor with $\Delta\le4(j+1)D$ and $D=3^u(2^{\varepsilon_{n,u}}-1)$. |
| Ground-cycle scale above $9.48\times10^{20}$ odd steps | Promoted conditionally as SDN-R7c.11 | Uses the same verified-basin cycle-product import as SDP-R18h.8. |
| Seam-height prefix-carry valuation | Promoted as SDN-R7d | Direct affine prefix composition; positive seams make the residual bracket odd. |
| Primitive reduced ground residue and exact rung cofactor content | Promoted as SDN-R7e.1--SDN-R7e.3 | SDP-R18j applies only on the coprime reduced row; SDN-R7a then restores the full odd cofactor exactly. |
| Positive-candidate reduced-row window | Promoted as SDN-R7e.2a | $3\le x<m_{\mathrm{mech}}\le(2^{n_0/u_0}-3)^{-1}$ forces $z_0/u_0<\log_2(10/3)-1<3/4$. |
| All-rung first-phase pin | Promoted as SDN-R7e.4 | The first occupied top cell is the unique least-dyadic term, and the geometric cofactor is odd. |
| Ground first-sheet lock | Promoted as SDN-R7e.5--SDN-R7e.7 | A contact after the first sheet misses the only possible Beatty floor; contact at the seam reduces to four exact carry residues, of which only the proper-period branch survives. |
| Sheet zero-atom reformulation | Promoted as SDN-R7f.1--SDN-R7f.2 | The full normalized rung masses are $G_0^{\mathrm{full}}+jD$ with $0<G_0^{\mathrm{full}}<D$, so atomic mass below $D$ is exactly ground level. |
| Comparable-rung carry corridor and skip barrier | Promoted as SDN-R7f.3--SDN-R7f.8 | Unique first dyadic and last ternary filter terms give the exact valuations directly in the sheet ideal. |
| Two-sided cofactor carry lock | Promoted as SDN-R7f.9--SDN-R7f.11 | Every parent cell inherits both the first dyadic order and last ternary order, so every contained neutral filter and rung drop inherit their coprime product. |
| Adjacent-drop endpoint pin | Promoted as SDN-R7f.11a | At drop $r=1$, both carry-lock orders vanish; SDN-R7f.6 then forces $p_j=2$, $q_j=u-1$, and $L_2=1$. |
| Logarithmic contact window | Promoted as SDN-R7f.12--SDN-R7f.13 | IA-R7.1 and CC-R11 bound the all-row candidate ladder polynomially; the exact carry valuations confine comparable contacts to logarithmic end windows. |
| One-bottom cofactor exclusion | Promoted as SDN-R7g.1--SDN-R7g.3 | The only one-bottom profiles have normalized mass a $2,3$ monomial or five times one, while $D_{\mathrm{cof}}\ge7$ is coprime to six and divides every decoded mass. |
| Two-bottom component splitting | Promoted as SDN-R7g.3a--SDN-R7g.3b | Exhausting the four possible connected increment words gives stripped coefficients at most $97$; the only small cofactor is $59$ and divides none, so two bottoms must lie in two singleton/domino components. |
| No-wrap higher-rung closure | Promoted as SDN-R7g.4--SDN-R7g.7 | At least two bottom cells and the positive no-wrap mass inequality force $j< b/(b-1)\le2$ and give the exact remaining rung-one corridor. |
| Two-sheet ground three-bottom floor | Promoted as SDN-R7h | The two-token congruence has four exhaustive placements relative to the second sheet; only equal component types at the same reduced phase survive, and they have proper sheet period. |
| Two-bottom last-sheet localization | Promoted as SDN-R7i | A cofactor-size comparison excludes every sheet before the last and the last-sheet seam; the remaining $d\ge3$ configuration is endpoint-zero and nonconstant, so SDN-R7b applies. |
| Uniform lower-rung production or ground exclusion | Remains open | Neither the loss floor nor the prefix valuation constructs a full-$D$ neutral legal filter. |

## Ground-Contact Audit

The full ground mass is not treated as a primitive residue modulo $D$.
SDN-R7e first descends to the coprime reduced row, where SDP-R18j proves

```math
1\le G_0^{\mathrm{red}}<D_{\mathrm{red}},
\qquad
\gcd(G_0^{\mathrm{red}},D_{\mathrm{red}})=1,
```

and only then restores
$G_0^{\mathrm{full}}=D_{\mathrm{cof}}G_0^{\mathrm{red}}$.
This distinction is essential: every full rung has gcd exactly
$D_{\mathrm{cof}}$ with $D$, not gcd one.

Candidate nonemptiness supplies a positive quotient congruent to three
modulo four. The exact audited chain is

```math
3
\le x
<m_{\mathrm{mech}}(n_0,u_0)
\le\frac1{2^{n_0/u_0}-3},
```

which proves
$z_0/u_0<\log_2(10/3)-1<3/4$. The last comparison was checked exactly by
$10^4<3^4 2^7$, not numerically.

For a decoded ground contact after the first reduced sheet, SDN-R7d gives

```math
\mathsf U(X_1-x)=4G_0^{\mathrm{red}}.
```

Odd-state parity and $0<G_0^{\mathrm{red}}<\mathsf U$ leave only
$X_1-x=2$ and $G_0^{\mathrm{red}}=\mathsf U/2$. The phase pin would then
require an additional Beatty floor of exactly two. The first phase after
the seam contributes one, and every later phase contributes at least three,
so this case is impossible.

At contact exactly on the seam, the prefix residue is

```math
X_1=2x+q,
\qquad
q\in\{1,3,5,7\}.
```

The local residue table excludes $q=7$. The $q=1$ shadow returns to the seam
state after one reduced block, including the separate $u_0=3$ terminal
case. For $d=2$ this height-one state would occur at the normalized endpoint
and contradict $L_u=0$; for $d\ge3$ it is an internal return and gives
proper period. The $q=3$ shadow forces alternating increments and
contradicts either positivity or its necessary $\mathsf U/\mathsf V$ ratio.

For $q=5$, the ratio gate and the strict row window imply $u_0\ge10$. The
finite carry audit uses the recurrence only for $0\le r\le u_0-2$ and
appends the universal terminal increment $a_{u_0-1}=1$ separately. If
$2m$ is the first even phase with increment one, then $m\le3$ and the exact
intervals

```math
m=1:\ \frac23\le\alpha<\frac34,
\qquad
m=2:\ \frac35\le\alpha<\frac23,
\qquad
m=3:\ \frac47<\alpha<\frac35
```

force the transition word $101$ before phase eight. The carry states then
enter an alternating tail. Its exact increment count is incompatible with
coprimality and positive $D_{\mathrm{red}}$. This proves that a least-period
ground survivor has $p_0<u_0$ and
$\nu_2(G_0^{\mathrm{red}})\le n_0-5$; it does not exclude that remaining
interior-first decoding.

## Atomic And Comparable-Rung Audit

The normalized full masses satisfy

```math
S_{+}^{\mathrm{sh}}(I_j)=G_0^{\mathrm{full}}+jD,
\qquad
0<G_0^{\mathrm{full}}<D.
```

Finiteness of the sheet-ideal lattice therefore makes “every higher rung
contains a lower rung” exactly equivalent to “every sheet zero atom has
mass below $D$.” No coprime residue or scalar-core sufficiency is used.

For a comparable pair, the normalized filter mass is $(j-i)D$. The top
cell in the first differing column is its unique least-dyadic term, while
the last differing column contributes the complete least-ternary sum

```math
2^{e_q(L)-2}\left(2^{L_q-M_q}-1\right)3^{u-q-1}.
```

This proves the exact $2$-adic valuation, the ternary lower valuation and
its odd-height equality case, and the combined divisibility in SDN-R7f.
The proof uses the full temporal phases and full determinant throughout;
there is no projection to independent reduced blocks.

The first-contact term is positive and bounded by the filter mass, yielding
the skip barrier and the adjacent threshold $D/3^u\ge1/27$. Separately,
the parent's first occupied cell is the unique least-dyadic term in its
whole mass, and its last occupied column supplies the common ternary order.
Hence every contained filter inherits
$2^{\nu_2(G_j^{\mathrm{red}})}3^{u-q_j-1}$, proving the two-sided carry lock.
For an adjacent drop $r=1$, both inherited orders must be zero. Substitution
in the first-contact identity SDN-R7f.6 gives
$p_j=2$, $q_j=u-1$, and $L_2=1$, exactly the endpoint pin in
SDN-R7f.11a.
The row-uniform polynomial candidate bound then converts the exact
valuations into the logarithmic contact windows of SDN-R7f.13. These are
necessary conditions for an already comparable pair; they do not prove that
such a pair exists.

## Bottom-Gap And No-Wrap Audit

SDN-R2.5 with zero child gives the exact bottom-gap formula used in
SDN-R7g. Since the positive mechanical increment word has no consecutive
zeros, a one-bottom profile is either one height-one cell or two adjacent
height-one cells. Their normalized masses are respectively

```math
2^A3^B,
\qquad
5\cdot2^A3^B.
```

The geometric cofactor is odd, is congruent to
$\mathsf U^{d-1}$ modulo three, and is at least
$\mathsf U+\mathsf V\ge7$. Thus its required divisibility is impossible in
both one-bottom forms. This proves $b_{\min}^{\mathrm{sh}}\ge2$ without a
cycle or least-period hypothesis.

At the boundary $b_{\min}^{\mathrm{sh}}=2$, connected support has exactly
one internal mechanical increment one. The no-consecutive-zero rule leaves
only $1,10,01,010$. Independent enumeration of every legal height vector
gives the complete stripped coefficient set

```math
\{1,7,13,23,29,35,85,97\}.
```

The smallest possible cofactor is $59$, occurring only for
$(u_0,z_0,d)=(3,2,2)$, and it divides none of these coefficients. Every
other cofactor is at least $209$ (or $2617$ on the same reduced row with
$d\ge3$), exceeding them all. Hence connected two-bottom support is
impossible. Two disconnected components each consume one bottom; neither
can contain an internal increment one, so each is exactly a height-one
singleton or zero-increment domino. This audits both the component split and
the two-token cofactor congruence in SDN-R7g.3b.

For $d=2$, write the two component starts as $p<q$ with $p<u_0$. The exact
two-token congruence was audited in four exhaustive placements:

1. $q<u_0$, where its positive representative is smaller than
   $\mathsf U+\mathsf V$;
2. $q=u_0+r$ with $r>p$, where reduction gives a nonzero difference of a
   term below $\mathsf V$ and a term below $\mathsf U$;
3. the analogous $r<p$ reduction after multiplication by a modular
   $2,3$ monomial; and
4. $r=p$, where unequal component types give residue
   $\pm2\mathsf V$ and equal types are exact $u_0$-shifts.

The first three cases and the unequal fourth case are impossible; the equal
case has proper sheet period. Combined with SDN-R7e's $p_0<u_0$, this proves
the least-period two-sheet ground floor
$b_{\min}^{\mathrm{sh}}\ge3$.

For general $d$, writing the second component as $q=su_0+r$ gives a positive
cofactor representative bounded by

```math
\frac5{32}\mathsf U^{s+1}
+
\frac5{9}\mathsf V^{s+1}.
```

It is smaller than $D_{\mathrm{cof}}$ whenever $s\le d-2$, so the component
must lie in the last sheet. A separate coefficientwise endpoint estimate
uses at most $5/9$ of $\mathsf V^{d-1}$ and $5/8$ of
$\mathsf U^{d-1}$ to exclude $r=0$. Thus it begins strictly inside the last
sheet. On a least-period ground profile with $d\ge3$, the first and last
blocks are separated by an empty middle block and all seams vanish. This is
exactly the nonconstant endpoint-zero domain of SDN-R7b, which proves the
$\varepsilon_{n,u}>\log_2 3$ separation in SDN-R7i.

Under no-wrap, every bottom-cell normalized weight is greater than $S-D$.
Summing the distinct bottom cells gives

```math
b(S-D)<S,
\qquad
S=G_0^{\mathrm{full}}+jD.
```

Therefore $j<b/(b-1)\le2$, closing every no-wrap rung $j\ge2$. At rung one,
the same strict inequality gives SDN-R7g.6, and subtracting the other bottom
weights gives SDN-R7g.7.

SDP-R18l's numerical support floor was separately reviewed but not
transported. It uses IA-R8.0c/IA-R3.36 on a coprime admissible scalar Knight
boundary; full sheet obstruction zero does not make an individual sorted
reduced layer admissible. Accordingly no noncoprime $1867$, $934$, or
square-root support claim appears in the results.

## Positive-Row And Small-Block Audit

The theorem domain has

```math
0<z_0<u_0,
\qquad
\mathsf U=2^{n_0}>\mathsf V=3^{u_0}.
```

Hence $z_0/u_0>\log_2 3-1>1/2$. In particular $u_0\ge3$,
$2z_0>u_0$, and the last two reduced mechanical increments are both one.
At an internal seam $t=su_0$, this gives the exact predecessor weights

```math
\omega_t=\frac P3,
\qquad
\omega_{t-1}=\frac P4,
\qquad
\omega_{t-2}=\frac{3P}{16},
\qquad
P=\mathsf U^s\mathsf V^{d-s}.
```

There is therefore no exceptional $u_0=1$ or $u_0=2$ positive row hidden in
the three-phase argument.

## Height-Two Constant Audit

At a maximum seam $h_s=2$, the cleared losses satisfy

```math
A_s\ge\mathsf V,
\qquad
A_{s-1}\ge\frac{\mathsf U}{2}.
```

RT-R9 gives an index $m$ with $A_m\ge\mathsf U+\mathsf V$. Writing
$r=\mathsf U/\mathsf V>1$, the three possibilities
$m=s$, $m=s-1$, and $m\notin\{s,s-1\}$ give respectively

```math
\frac{\Theta(\boldsymbol A)}{\mathsf V^d}
>
\frac52,
\qquad
>3,
\qquad
>\frac72.
```

Since the clearing factor is four, height two has the stronger floor
$\Delta>5\mathsf V^d/8$.

## Height-Three Endpoint Audit

For $H\ge3$, the three forced contributions have normalized coefficient

```math
C(H)
=
\frac13(1-2^{-H})
+
\frac14(1-2^{-(H-1)})
+
\frac3{16}(1-2^{-(H-2)}).
```

This is increasing for integer $H\ge3$ and
$C(3)=55/96$. Since a positive internal seam has
$P=\mathsf U^s\mathsf V^{d-s}>\mathsf V^d$, the final loss inequality is
strict. This is the unique source of the uniform constant; improving it
requires additional cofactor or mixed-cancellation structure, not merely the
existing oscillation inequality.

## Two-Sheet Sharpening Audit

For $d=2$, write

```math
\Delta=\mathsf V\delta_0+\mathsf U\delta_1,
\qquad
B_i=2^H\delta_i.
```

There are only two cleared entries, so nonconstancy gives the exact
alternative $|B_1-B_0|\ge\mathsf U+\mathsf V$. The local lower bounds used
in the results proof are:

| $H$ | $B_1$ at the seam | $B_0$ from forced predecessors |
|---:|---:|---:|
| $2$ | $\mathsf V$ | $\mathsf U/2$ |
| $3$ | $7\mathsf V/3$ | $9\mathsf U/4$ |
| $4$ | $5\mathsf V$ | $55\mathsf U/8$ |

Substitution into the two possible oscillation orientations gives the floors
displayed in SDN-R7c. For $H\ge5$, the seam plus three predecessors already
contribute at least

```math
\left(
\frac{31}{96}
+\frac{15}{64}
+\frac{21}{128}
+\frac{27}{256}
\right)
\mathsf U\mathsf V
=
\frac{635}{768}\mathsf U\mathsf V
>
\frac34\mathsf V^2.
```

The last predecessor coefficient uses the worse of
$\lceil3z_0/u_0\rceil=2$ and $3$; every term increases beyond height five.
This verifies the all-height two-sheet constant without a finite row
exception.

## Scope Boundary

SDN-R7c closes the earlier scope gap in applying an oscillation theorem to
nonzero seams. It proves a cofactor-level loss floor, not:

- full-$D$ neutral-filter existence;
- comparability with a lower decoded rung;
- impossibility of every new cofactor decoding;
- exclusion of the remaining interior-first ground decoding above the
  displayed separation and reduced-row-window thresholds; or
- independent integral splitting of cyclotomic sheet components.

SDN-R7d is an exact carry diagnostic. At a zero seam it only gives a proper
period when the orbit state itself returns; divisibility beyond the formal
block boundary is not asserted to force a return.

SDN-R7f is likewise conditional on comparability when it states its carry
corridor. Its atomic reformulation identifies the missing theorem but does
not prove the atomic mass bound.

SDN-R7g closes every no-wrap rung at level at least two. It does not exclude
the remaining no-wrap rung-one atom, any wrapped higher-rung atom, or the
interior-first ground atom. SDN-R7h closes only the two-bottom, two-sheet
least-period ground subcase. SDN-R7i localizes the $d\ge3$ two-bottom ground
subcase and strengthens its separation, but does not exclude it.

## Bounded Implementation Audit

The focused seam-loss probe completed an exact height-capped panel of
$74{,}657$ legal profiles on seven declared rows. It found one
cofactor-admissible nonrepeated profile and zero failures in the factorization,
cofactor-equivalence, repetition, oscillation, height-split, uniform, and
two-sheet checks. The exact domain, raw records, commands, log, and scope
boundary are in
[`seam_loss_panel_20260802_summary.md`](../../../../working_data/signed_descent_noncoprime/seam_loss_panel_20260802_summary.md).
This is a bounded implementation audit only; no finite observation enters the
proofs above.
