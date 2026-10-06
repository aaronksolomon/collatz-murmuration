# OTTER12: selected exact-cell population, weighted window, and lattice capacity

Analytic theory support for the claimed OTTER12 identity. No separate identity
claim, remote write, numerical experiment, or computation was performed.

## 1. Sources, scope, and review status

Parent supplied the resumed contract/head
`4c23b23588bdcd9c3affcfdcb9c9e55e8b5fb165` and verified the existing token.
The changed sources read here are:

- [KITE12/10](../../2026-10-06-cr12-KITE12-10-work.md), KITE12/10 HSO13; author's cutoff
  `c1dc69476d7281e6cb2203bc19fa33dd4d6d4a6c`.
- [RAVEN12/07](../../2026-10-06-cr12-RAVEN12-07-work.md), RAVEN12 RB1/RB3; author's cutoff
  `98001b376c1be681b83190b0efbac6ff3d3d90f9`.
- [IBEX12/06](../../2026-10-06-cr12-IBEX12-06-work.md) and its already independently checked third-shell
  selection/tiling, recorded in
  [ibex-selected-corridor-independent-audit.md](ibex-selected-corridor-independent-audit.md).
- [IBEX12/10](../../2026-10-06-cr12-IBEX12-10-work.md), IBEX12/10 I24--I26; blob
  `2655605f660dd92a41802f857c4a11afc0cc8efb`, author's cutoff
  `99a67af181aefd5ea2e799d195242f46c55d64aa`.
- [PUMA12/08](../../2026-10-06-cr12-PUMA12-08-work.md), PUMA12/08 HAC; blob
  `c96c77a1b4a90443f5f648ae9afda5b931d29638`, author's cutoff
  `3a0aef2a2bbac0250b31eed3485f8f136dd7552a`.
- [RAVEN12/08](../../2026-10-06-cr12-RAVEN12-08-work.md), RAVEN12/08 HC; blob
  `c7e6d2803534db571c6ac49f9b0d5192f432a9b4`, author's cutoff
  `0bb51d3af3db9a95c0e59d1453c784a65f0c5f9e`.
- [RAVEN12/09](../../2026-10-06-cr12-RAVEN12-09-work.md), RAVEN12/09 PA; blob
  `da90f278b0bbdf1ed00bdef5f6b15e290cdaae2e`, author's cutoff
  `b755bc54bb6e7297d8c7ada3359b92ab57bff3e8`.
- Accepted OTTER SL and CT1. CT1 transports the common odd lattice through
  the exact common past of the same actual pair.

**Peer audit:** HSO13's population theorem, its stated `a>=7` scope, and
its CRT lattice are valid. The threshold is substantially nonsharp: using
the alphabet bound before selecting the exponent-one subset gives a positive
population already for `a>=3`, and more than half the period for `a>=7`.

**Priority correction:** the valid strengthened count in Section 2 is
already IBEX12/10 I24 at its third-shell specialization. It is retained as
an independently rederived shared input, with no exclusive OTTER novelty
claim. IBEX I25 also reaches `a=2` using the fifth shell; RAVEN HC.2
rederives the stronger shell-free exact-cell count already shared with
KITE HSO14. Those differently labelled packets must not be conflated.

**New weighted transfer and independent status:** the run argument in
Sections 3--4, the exact-cell lattice explanation, and the conditional
weighted low-side capacity in Sections 5--6 have been independently
accepted by the noncoauthor `identity_check` in
[selected-exact-cell-independent-audit.md](selected-exact-cell-independent-audit.md). This includes SC17b for
`a>=4`. Root supplied the joint-removal improvement SC17c for `a>=3`;
both helpers independently accepted its exact derivation. The separate
PUMA source repair is recorded in
[puma-hac-lattice-source-repair.md](puma-hac-lattice-source-repair.md). These are bounded source
comparisons and proof receipts, not an exhaustive novelty claim.

All claims retain one actual nontrivial positive odd-integer cycle of least
odd period u. The inherited floor `X_t>=2^71` is more than enough; the new
weighted proof only needs `X_t>=257`. No canonical-root/numerical-minimum
mismatch, row coprimality, prime determinant, or nonabsorption is assumed
unless explicitly stated.

## 2. Exact population audit and an earlier use of the alphabet bound

Write


```math

2^{e_t}X_{t+1}=3X_t+1,\quad
n=\sum_t e_t=u+z,\quad
a=\gcd_t(e_t-1)\ge1,\quad s=z/u,
\quad \alpha=\log_2(3/2).

```


Let d be the number of non-one exponents and r the number of maximal
cyclic one-runs. Both kinds of phase occur. Every non-one gap is at least a,
and each one-run is followed by a nonempty complementary block, so


```math

r\le d\le z/a.
\tag{SC1}

```


Use the same third-shell bit `d_t^(3)` as IBEX, and define


```math

\mathcal D_3=\{t:d_t^{(3)}=1\},\quad
I=\{t:d_t^{(3)}=1,\ e_{t-1}=e_t=1\}.

```


Put


```math

\mathcal R=\frac1{2^{n/u}-3},\quad
L_R=\frac{4\mathcal R-1}{5},\quad
U_R=\frac{6\mathcal R+1}{5},
\qquad
E=\{t\in I:X_t\le L_R\text{ or }X_t\ge U_R\}.
\tag{SC2}

```


The central interval is open. Adding one makes it
`((4/5)(R+1),(6/5)(R+1))`, whose endpoint ratio is exactly `3/2`.
Along a one-run, `X+1` grows by the exact factor `3/2` at each step.
Thus at most one state per one-run is central. At most r exponent-one
sources are run starts and fail incoming exponent one.

RAVEN's RB3 therefore correctly gives
`|E|>=|S_3|-2r`, with `S_3={d3=1,e=1}`. Inserting its weaker
`|S_3|>=2z-u` and (SC1) proves KITE's displayed bound


```math

|E|\ge2z-u-2z/a.

```


It is positive for `a>=7`: at a=7 this is equivalent to
`alpha>7/12`, which follows from `3^12>2^19`. The source's exact
coefficient `12 alpha/7-1` is correct; its decimal is only a convenience.
Nothing in this audit promotes RAVEN's unrelated HERON high-tail imports.

There is a stronger same-witness count. IBEX gives exactly
`|D_3|=3z-u`. Remove non-one phases only after using (SC1). At most d
are removed, then at most r run starts and at most r central states:


```math

\boxed{
|E|\ge3z-u-d-2r\ge3z-u-3z/a.}
\tag{SC3}

```


Since `s>alpha`,


```math

\frac{|E|}{u}>3\alpha(1-1/a)-1\qquad(a>1).
\tag{SC4}

```


Thus a positive linear population is forced already for `a>=3`, because
the a=3 coefficient is `2 alpha-1>1/6`. In particular `|E|>u/6` on that
branch. For `a>=7`,


```math

\boxed{|E|>u/2,}
\tag{SC5}

```


again using `alpha>7/12`. This is precisely the `m=3,p_m=1` instance
of the subsequently inspected IBEX I24 formula
`mz-p_m u-3z/a`. It sharpens HSO13 without assuming any false
upper bound on the number of exponent-one phases. The bound is on the
intersection of all labels in (SC2), not a statistical intersection.

## 3. A weighted selector from complete one-runs

This argument is distinct from the root's generic potential between S3
events. It uses exact geometric weights along complete exponent-one runs.

Set


```math

J_t=\frac1{X_t+1},\qquad
J=\sum_tJ_t,\quad
J_1=\sum_{e_t=1}J_t,\quad
J_N=\sum_{e_t\ge2}J_t.

```


Assume `a>=7` and all actual states are at least 257. On a one-edge,
`J_(t+1)=(2/3)J_t` exactly. On a non-one edge, `e_t>=8`, and


```math

\frac{J_{t+1}}{J_t}
=\frac{2^{e_t}(X_t+1)}{3X_t+1+2^{e_t}}
\ge\frac{256(X_t+1)}{3X_t+257}>64.
\tag{SC6}

```


The first ratio is increasing in both `2^e` and X; the final strict
inequality is equivalent to `X>253`. Telescoping J around the actual cycle
therefore gives


```math

0=-J_1/3+\sum_{e_t\ge2}(J_{t+1}-J_t)
>-J_1/3+63J_N,

```


so


```math

\boxed{J_N<J/190.}
\tag{SC7}

```


Now take one maximal one-run of length B. Let `J_start` be the weight of
its first source and `J_exit` the weight at the following non-one source.
With `rho=2/3`, its source weights are `rho^j J_start`, `0<=j<B`, and
`J_exit=rho^B J_start`. Its total one-source mass is exactly


```math

3(J_{\rm start}-J_{\rm exit}).
\tag{SC8}

```


The exact-(1,1) sources are the interior positions `1<=j<B`; their total
weight is `2J_start-3J_exit`. IBEX's third-shell tiling is `1110/11110`.
In particular, zero bits are at least four positions apart. Since the
weights decrease geometrically, the maximum possible total zero-bit
weight among these interior positions is at most


```math

\sum_{k\ge0}\rho^{1+4k}J_{\rm start}
=\frac{\rho}{1-\rho^4}J_{\rm start}
=\frac{54}{65}J_{\rm start}.
\tag{SC9}

```


This is only a bound on a finite geometric sum; no artificial continuation
is asserted to be an actual orbit. Therefore the selected interior mass
in this run is at least


```math

\frac{76}{65}J_{\rm start}-3J_{\rm exit}.
\tag{SC10}

```


This remains a valid inequality for short runs, including B=1, even when
its right side is negative. Complete cyclic runs partition all one-sources.
The exit sources are distinct non-one phases. If `J_exit^all` sums their
weights, then `J_exit^all<=J_N` and (SC8) gives
`sum J_start=J_1/3+J_exit^all`. Summing (SC10),


```math

\begin{aligned}
J_I:=\sum_{t\in I}J_t
&\ge\frac{76}{195}J_1-\frac{119}{65}J_{\rm exit}^{\rm all}\\
&\ge\frac{76}{195}J-\frac{433}{195}J_N\\
&>\frac{4669}{12350}J>\frac38J.
\end{aligned}
\tag{SC11}

```


The final comparison is exact: `8*4669>3*12350`. This is a weighted
same-cycle selector into the exact dynamic cell, independent of whether
the selected states are near either distinguished root.

## 4. Strong extremes retain mass in a finite row-scale window

Define harmonic and logarithmic closure masses


```math

H(A)=\sum_{t\in A}\frac1{X_t},\quad H=H(\text{all phases}),\qquad
W(A)=\sum_{t\in A}\log_2\!\left(1+\frac1{3X_t}\right),\quad W=W(\text{all}).

```


Since `X_t>=257`,
`J_t>=(257/258)/X_t`. From (SC11),


```math

H(I)>\frac38\frac{257}{258}H>\frac{37}{100}H.
\tag{SC12}

```


The row scale is the reciprocal displacement of the geometric mean:


```math

3+1/\mathcal R
=\left(\prod_t(3+1/X_t)\right)^{1/u}.

```


The arithmetic-geometric mean inequality, strictly on a nontrivial
least-period cycle, gives


```math

\boxed{H>u/\mathcal R,\qquad \mathcal R>\min_tX_t\ge257.}
\tag{SC13}

```


At most r members of I are strong-central. Each has `X>L_R`, so their
harmonic mass is less than `r/L_R`. Using (SC1), (SC13), and the licensed
third-shell slope bound `s<3/5`,


```math

\frac{H(I\setminus E)}H
<\frac{5s\mathcal R}{a(4\mathcal R-1)}
\le\frac{3\mathcal R}{7(4\mathcal R-1)}
<\frac3{25}.
\tag{SC14}

```


The last inequality only needs `R>7/3`. Hence


```math

\boxed{H(E)>H/4.}
\tag{SC15}

```


Let


```math

E_{12}:=\{t\in E:X_t\le12\mathcal R\}.

```


There are at most u sources beyond that cutoff, so their harmonic mass
is less than `u/(12R)<H/12`. Thus


```math

\boxed{H(E_{12})>H/6.}
\tag{SC16}

```


This retains all four HSO13 labels and adds a common finite upper window.
It does not yet force the finite-low orientation `X<=L_R`; selected
high-side sources may lie between `U_R` and `12R`.

The corresponding closure mass is also positive with a fixed fraction.
For `X>=257`, the elementary logarithm bounds give


```math

\frac{771}{772}\frac1{3\ln2}\frac1X
<\log_2\!\left(1+\frac1{3X}\right)
<\frac1{3\ln2}\frac1X.

```


Therefore (SC16) implies


```math

\boxed{W(E_{12})>\frac4{25}W.}
\tag{SC17}

```


No count-to-mass identification was assumed. The actual state weights,
complete-run geometry, and bounded central population supply the transfer.

### Weaker finite-window corollary for `a>=4`

The same proof, with a weaker growth constant, extends the selected window
to `a>=4`. Here every non-one exponent is at least five, and


```math

\frac{J_{t+1}}{J_t}
\ge\frac{32(X_t+1)}{3X_t+33}>10
\qquad(X_t\ge257).

```


Thus `J_N<J/28`, and the unchanged run/zero-spacing calculation gives


```math

J_I>\left(\frac{76}{195}-\frac{433}{195\cdot28}\right)J
=\frac{113}{364}J,
\qquad H(I)>\frac3{10}H.

```


For `a>=4`, the central harmonic loss is less than
`3R/[4(4R-1)] H < H/5`. Consequently


```math

\boxed{
H(E)>H/10,\qquad H(E_{12})>H/60,\qquad
W(E_{12})>W/64\quad(a\ge4).}
\tag{SC17b}

```


The truncation uses the same `H/12` upper tail, and the clock conversion
uses the same factor `771/772`. This is a change of constants in the
proved run argument; it does not change the selected packet. The stronger
constants (SC15)--(SC17) remain available for `a>=7`.

### Joint zero/central removal extends the weighted selector to `a>=3`

This refinement was supplied by root and independently checked by both
helpers. It retains exactly the same third-shell exact-cell extreme set E.
The improvement is to account for zero-bit and selected-central removal
together inside each one-run.

Its exact-cell interior mass is still `2J_start-3J_exit`. There is at most
one central state in the entire run. A central state with zero shell bit
was already removed among zero bits; a run-start central state is not an
exact-cell interior source. Thus only one **selected** central interior
position k can create an additional loss.

- If `k>=2`, the zero-bit mass is at most `54J_start/65` and the selected
  central mass is at most `rho^2 J_start=4J_start/9`. Their combined loss
  is at most `746J_start/585`.
- If `k=1`, its selected label means that it is not a zero bit. The first
  possible interior zero is at position two, so the zero-bit sum is at
  most `rho^2/(1-rho^4) J_start=36J_start/65`. Adding the selected
  central weight `2J_start/3` gives `714J_start/585`, which is smaller.
- If no selected central interior state exists, the zero-only bound
  `54J_start/65` is smaller as well.

The exact selected extreme weight in a run consequently obeys


```math

J_E(\text{run})\ge
\left(2-\frac{746}{585}\right)J_{\rm start}-3J_{\rm exit}
=\frac{424}{585}J_{\rm start}-3J_{\rm exit}.

```


This also holds for an empty interior, where the right side may be
negative. Summing complete cyclic runs with the same exit identities,


```math

\begin{aligned}
J_E
&\ge\frac{424}{1755}J_1
-\frac{1331}{585}J_{\rm exit}^{\rm all}\\
&\ge\frac{424}{1755}J-\frac{4417}{1755}J_N.
\end{aligned}

```


For `a>=3` each non-one exponent is at least four. With the retained
floor `X>=257`,


```math

\frac{J_{t+1}}{J_t}
\ge\frac{16(X_t+1)}{3X_t+17}>5.

```


The final inequality needs only `X>69`. Telescoping gives
`12J_N<J_1` and hence `J_N<J/13`. Therefore


```math

J_E>
\left(\frac{424}{1755}-\frac{4417}{1755\cdot13}\right)J
=\frac{73}{1521}J.

```


Since `J>=(257/258)H`,


```math

H(E)>\frac{73\cdot257}{1521\cdot258}H>\frac H{21}.

```


The narrow comparison is exact:
`73*257*21=393981>392418=1521*258`. Truncating at `42R` discards
harmonic mass less than `u/(42R)<H/42`, and the same logarithm conversion
as before then gives


```math

\boxed{
H(E)>H/21,\qquad
H(E\cap\{X\le42\mathcal R\})>H/42,\qquad
W(E\cap\{X\le42\mathcal R\})>W/43
\quad(a\ge3).}
\tag{SC17c}

```


The logarithmic comparison uses `43*771>42*772`. This result does not
combine separately chosen packets: the joint removal and the final
truncation retain the same exact dynamic cell, third-shell bit, and
strong-extreme label. The stronger `12R` windows in SC17b and SC16--17
remain available on their respective alphabet branches.

## 5. The exact cell has a stronger SL/CT1 lattice

Retain


```math

Q=2^a-1,\qquad G=\gcd_t\frac{X_t+1}{2},\qquad
R_{\rm sh}=Q/\gcd(D,Q).

```


Accepted SL gives `G|Q`, `R_sh|G`, and `X_t+1` divisible by `2G`.
KITE's CRT intersection modulo `lcm(12,2R_sh)` is correct. The exact
incoming-one label gives more. If t has incoming exponent one, then


```math

2(X_t+1)=3(X_{t-1}+1),

```


so `3G|X_t+1`. Its outgoing exponent one gives `4|X_t+1`. Since G is
odd, every exact-(1,1) state satisfies


```math

\boxed{X_t\equiv-1\pmod{12G}.}
\tag{SC18}

```


At minimum, `12R_sh` is a licensed modulus. When `3|R_sh`, this is a
factor-three improvement over the simple CRT modulus in HSO13.

For any two selected states, the incoming-one label already supplies one
common exact backward exponent. CT1 therefore gives its additional factor
three on the same pair; the outgoing-one label supplies the dyadic factor
four. Formula (SC18) makes the residue explicit, not just the difference
modulus. This is a bulk selected-pair application of CT1. It does not use
the canonical-root/minimum mismatch corridor or claim that either root is
in the packet.

## 6. A concrete conditional finite-low selector

This section returns to the `a>=7` branch and its stronger demand
`H(E12)>H/6`. Its low-side constants are not being asserted on the
weaker `a>=3` or `a>=4` branches.

Set `h=12G`. The high part of E12 lies in `[U_R,12R]` and in one integer
progression of step h. For a decreasing reciprocal function, the first
term plus an integral bounds the sum on such a progression. Hence


```math

H(E_{12}\cap\{X\ge U_R\})
\le\frac1{U_R}+\frac1h\log\frac{12\mathcal R}{U_R}
<\frac5{6\mathcal R+1}+\frac{\log10}{12G}.
\tag{SC19}

```


The same upper bound is valid if the progression contains no state or a
single state. It deliberately discards the third-shell bit within the
high interval, so it is an upper capacity, not a presumed realization.

Since `E12` is the disjoint union of its low and high orientations,


```math

\boxed{
H(E\cap\{X\le L_R\})
>\frac H6-\frac5{6\mathcal R+1}-\frac{\log10}{12G}.}
\tag{SC20}

```


This is a concrete same-witness demand/capacity comparison. In particular,
if


```math

\boxed{u>10,\qquad
G\ge\frac{\mathcal R\log10}{u-10},}
\tag{SC21}

```


then the high capacity is strictly below `u/(12R)<H/12`; (SC16) forces


```math

\boxed{H(E\cap\{X\le L_R\})>H/12.}
\tag{SC22}

```


The hypotheses `a>=7` and `s<3/5` already make `u>10`, but that guard
is left explicit in the denominator. On nonabsorption one may replace
G by `2^a-1`. Prime D requires the existing `Q<D` argument before making
that replacement. In a composite branch, the actual G or a proved lower
bound for it must meet (SC21); the alphabet gcd alone does not do so.

More generally the exact finite capacity can retain every label. Let A
be the integers k for which `x=12Gk-1` satisfies the inherited state floor,
`x<=12R`, the strong-extreme condition, and the third-shell event. Then
distinctness of the actual cycle gives the necessary inequality


```math

\sum_{k\in A}\frac1{12Gk-1}
\ge H(E_{12})>\frac{u}{6\mathcal R}.
\tag{SC23}

```


An upper bound violating (SC23) would exclude that row/branch. No such
firing evaluation was performed here, and the upper capacity must not be
reported as an actual cycle accommodation.

## 7. What changed, what remains, and fixed-FR scope

The selected count improvement is already shared with IBEX I24. The
independently accepted weighted scopes are:

| Alphabet premise | Selected extreme window | Harmonic mass | Logarithmic closure mass |
|---|---|---|---|
| `a>=3` | `X<=42R` | `>H/42` | `>W/43` |
| `a>=4` | `X<=12R` | `>H/60` | `>W/64` |
| `a>=7` | `X<=12R` | `>H/6` | `>4W/25` |

All retain `X_t>=257`, the third-shell selected bit, the exact
incoming/outgoing `(1,1)` cell, and the strong-extreme label.

This gives a finite window for a positive weighted subpacket.
It does not automatically put that subpacket below `L_R`. The explicit
lattice threshold (SC21) is one sufficient condition that does force a
positive low-side mass. Current inputs do not force that threshold on
every target; small G under composite absorption remains a live case.

The population, the weighted packet, the lattice and the capacity are
successive restrictions of the same actual states. Their masses are not
independent charges. A global harmonic packing bound from SL should be
compared with any use of the weakened version of (SC23); the selected
finite interval and its retained labels are the additional information
here, not another copy of total closure mass.

The strongest inspected overlap is explicit:

| Existing ingredient | Use in this review |
|---|---|
| IBEX I24 | Already gives exactly SC3 by specializing `mz-p_m u-3z/a` to the third shell; this count is absorbed prior |
| IBEX I25; KITE HSO14 / RAVEN HC.2 | Fifth-shell and shell-free exact-cell extreme counts already reach `a=2`; neither alone proves this third-shell weighted window |
| RAVEN RB1/RB3 | Supplies the exact dynamic cell and at most one central state per one-run |
| Known one-run shifted recurrence | Supplies the geometric J weights; SC9--SC11 add the third-shell zero-spacing and the large-a non-one mass bound |
| Root's generic S3 potential | Gives weighted selected sources without the exact incoming-one/extreme labels; the large-a proof here supplies those additional labels and cannot be added as separate closure mass |
| SL/CT1 | Supplies the odd lattice before incoming transport; SC18 records the resulting exact-cell residue and SC19 uses ordinary integer slots |
| PUMA HAC1; RAVEN HC | Existing global harmonic and typed low/high capacities are compared below; they are not additional closure budgets |

This is a scoped source comparison, not an exhaustive novelty claim.
The count and weighted-run arguments themselves also hold for positive
rational cycles satisfying the same recurrence, integer exponent alphabet,
and real state floor. They are selection theorems, not denominator-one
obstructions by themselves. The ordinary lattice and finite progression
capacity are the integer-sensitive steps. No rational control is asserted
to satisfy those integer requirements.

These are generic all-row statements with the displayed alphabet and
state-floor guards. On the fixed FR row they apply conditionally when
that target has the required a. They do not identify a canonical height
band or a fixed head/tail address, and they do not assert that the actual
FR G meets (SC21). MR15's root/minimum coincidence does not make this
bulk packet empty: its states are not a root-mismatch pair. Conversely,
fixed-FR reset/address predicates may not be imported into this packet
without proving that they select these same states.

**Current boundary:** the third-shell weighted finite-window selector
now reaches `a>=3`. The `a>=4` and `a>=7` branches retain stronger
`12R` windows, and the `a>=7` low-side conclusion retains its explicit
G gate. Selected counts already reach `a=2` through both fifth-shell
and shell-free priors. The present third-shell weighted proof does not
reach `a<=2`. The next concrete task is a firing integer capacity bound
on the same progression/third-shell image, or a proof that the
same-witness lattice crosses (SC21). No cycle exclusion is asserted
without such a capacity comparison.

## 8. Changed-source disposition and the exact surviving capacity predicate

### PUMA HAC: repaired lattice and valid global harmonic baseline

PUMA HAC's claims `R_sh|D` and `gcd(R_sh,6)=1` are false in general.
For even a, `3|Q` whereas `3` does not divide D, so
`v_3(R_sh)=v_3(Q)>0`. The correct bare CRT modulus is


```math

\operatorname{lcm}(12,2R_{\rm sh})
=\frac{12R_{\rm sh}}{\gcd(3,R_{\rm sh})}.

```


Actual incoming-one propagation in SC18 restores the full modulus
`12R_sh` and in fact `12G`. Thus PUMA's exact-cell low count capacity
and its dependent conditional conclusions survive with that proof
repair. At `a=2`, SL forces `G=R_sh=3`, so the exact-cell class is
`X=-1 mod36`. This also corrects any suggestion that the fifth-shell
a = 2 packet has only its bare `11 mod12` constraint. IBEX I25's
fifth-shell count remains valid; no fifth-shell weighted window is
inferred from the present third-shell proof.

PUMA HAC.7--11 independently supplies a valid global harmonic upper bound.
Set `phi(x)=ln(1+1/(3x))` and
`H_u^odd=sum_(j=1)^u 1/(2j-1)`. Ordered distinct states satisfy
`X_(j)>=2Gj-1>=G(2j-1)`, and actual closure gives


```math

\boxed{
G<A_u(\mathcal R):=
\frac{H_u^{\rm odd}}{3u\phi(\mathcal R)}
<
\frac{\mathcal R+1/3}{u}
\left(1+\frac12\ln(2u-1)\right).}
\tag{SC24}

```


The strict upper relaxation follows from `phi(R)>1/(3R+1)` and
`H_u^odd<=1+(1/2)ln(2u-1)`. It uses neither false divisibility claim.
Our sufficient low gate is the lower requirement
`G>=T_u(R):=R ln10/(u-10)`. This upper bound does not force that gate.
If both apply, they require `T_u(R)<=G<A_u(R)`; no actual target was
shown to enter or violate that interval.

### RAVEN HC supplies a global high-count capacity

The changed RAVEN HC source genuinely bounds the high count by using
the common closure balance. To avoid colliding with harmonic H above,
write


```math

q=2R_{\rm sh},\quad
h_{\rm CRT}=\operatorname{lcm}(12,q),\quad
K=2^{71},\quad M=\max(K,q-1).

```


Actual positivity and the common residue put every state above or at M;
nontrivial closure gives `R>M`. RAVEN's low spacing capacity and
global low harmonic budget are


```math

B_h=\max\left(0,1+\left\lfloor\frac{L_R-M}{h_{\rm CRT}}\right\rfloor\right),
\qquad
A_q=\frac1{3M}+\frac1{3q}\ln\frac{\mathcal R}{M}.

```


The first expression is a valid conservative slot bound; exact alignment
of M with the residue can only reduce the occupied slots. With
`delta_R=phi(R)-phi(U_R)`, direct simplification gives


```math

\delta_R=
\ln\left(1+\frac{\mathcal R+1}{18\mathcal R^2+8\mathcal R}\right)
\ge\frac1{18\mathcal R}.

```


The last inequality needs `R>=1/9`, well inside the retained floor.
Centered closure balances all high-state deficits against all low-state
surpluses. Distinct low states occupy the common q progression, giving
`N_high*delta_R<=A_q`. Its same-cycle conclusion is valid:


```math

\boxed{
u-\frac{3z}{a}\le B_h+\frac{A_q}{\delta_R}.}
\tag{SC25}

```


Thus no claim that global high capacity is absent survives this intake.
RAVEN uses closure once and bounds the count of a larger, shell-free
exact-cell extreme packet. SC17c/SC17b/SC16 instead force a definite
mass of the third-shell subpacket inside a finite window. The retained
shell label and finite mass window are the additional information here.
These constraints on the same cycle cannot be added as independent
closure charges. SC18 strengthens the packet CRT modulus to `12G`,
including its extra factor three when `3|G`. It does not give the
all-state budget an incoming-one label that those states need not have.

### RAVEN PA's polynomial scale is already covered by PUMA HAC1

RAVEN/09 correctly develops a polynomial absorber from HC and the
imported CC-R11 bound. Its polynomial scale is not new over the current
PUMA HAC1 baseline. Set `C=gcd(D,Q)`. Then `R_sh<=G` and (SC24)
already give


```math

\frac{C}{Q}=\frac1{R_{\rm sh}}
>\frac{3u\phi(\mathcal R)}{H_u^{\rm odd}}.

```


The accepted CC-R11 row ceiling
`R<(1000/3)u n^13.3` therefore yields directly


```math

\boxed{
\frac CQ>
\frac{3u}{
(1000u n^{13.3}+1)
\left(1+\frac12\ln(2u-1)\right)}.}
\tag{SC25b}

```


This has leading scale `6/(1000 n^13.3 ln u)`, whereas PA.12's
polynomial alternative has leading coefficient `c_a/1000` with
`c_a=1-9/(5a)<1`. Thus the scalar polynomial-scale claim is absorbed
by the stronger inspected HAC1 consequence at large u. RAVEN HC's
typed low/high balance remains a useful distinct formulation. No
wholesale rejection of HC or PA follows from this priority correction.
KITE HSO9's earlier nonabsorption run ceiling also has a smaller leading
alphabet coefficient on its stated branch; its guards must be retained.
Prime determinant specialization throughout still requires `Q<D`
before setting `C=gcd(D,Q)=1`.

### Exact finite capacity that still has to fire

For c equal to 12 or 42, let `A_c(G,R,K)` consist of positive integers k
whose `x=12Gk-1` satisfies the state floor, `x<=cR`, the strong-extreme
condition, and the third-shell selected bit. On the exact outgoing-one
cell that bit is tested by


```math

\left\lfloor3\log_2\frac{3x+1}{2}\right\rfloor
-\left\lfloor3\log_2x\right\rfloor=2.

```


The candidate set may include states that no actual cycle realizes;
its reciprocal sum is an upper capacity. Every actual selected packet
state is included. The direct necessary predicates from the proved
weighted windows are


```math

\sum_{k\in A_c(G,\mathcal R,K)}\frac1{12Gk-1}>
\begin{cases}
u/(42\mathcal R),&a\ge3,\ c=42,\\
u/(60\mathcal R),&a\ge4,\ c=12,\\
u/(6\mathcal R),&a\ge7,\ c=12.
\end{cases}
\tag{SC26}

```


A same-row upper capacity at or below the applicable right side would
contradict the actual selected mass. None is proved or evaluated here.
The survivor must also satisfy PUMA's global harmonic upper bound and
RAVEN's global low/high capacity; further scalar rearrangement alone
does not prove incompatibility. The remaining question is a firing
capacity comparison retaining the same progression, shell label, and
row, or a licensed same-state transfer forcing the low gate (SC21).
