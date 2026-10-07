# OTTER12 independent audit — selected exact-cell mass and capacity

## Receipt and disposition

This is the separate noncoauthor audit requested by root of
[selected-exact-cell-mass.md](selected-exact-cell-mass.md), Sections 2–6, SC1–SC23. The full
saved text was read after its derivation was supplied by the private
`structure_explorer` helper. The resumed contract/head supplied by root is
`4c23b23588bdcd9c3affcfdcb9c9e55e8b5fb165`.

The exact strong-central definition and one-run claim were source-checked
in [RAVEN12/07](../../2026-10-06-cr12-RAVEN12-07-work.md), R12-RB1 and RB3, author cutoff
`98001b376c1be681b83190b0efbac6ff3d3d90f9`. The third-shell tiling and
selection inputs are IBEX12/06 I13–I14, as already independently audited
in [ibex-selected-corridor-independent-audit.md](ibex-selected-corridor-independent-audit.md). The lattice
input is the previously accepted OTTER SL theorem. This receipt does not
re-audit RAVEN's unrelated HERON high-tail imports or every historical
KITE/FALCON result.

**Disposition: accept SC1–SC23 at the displayed scopes.** The main
weighted result requires $a\ge7$ and $X_t\ge257$. The
finite-low conclusion additionally requires the explicit lattice
threshold in SC21. No material repair is needed in the final saved text.
The initial population strictness and the explanation of the $12G$
modulus have been clarified correctly by the author before this final
audit.

**Subsequent source update:** SC17b, the weaker weighted corollary for
$a\ge4$, has also been read and independently accepted; see EC-A10.
IBEX12/10 I24 already supplies the generalized selected-count formula,
including EC3 as its third-shell case. Accordingly that count is retained
as an independently checked prior consequence, not a new OTTER count
theorem; the weighted transfer is the additional result audited here.

**Further root-proposed refinement:** the joint zero/central removal
argument for $a\ge3$ is independently accepted from the supplied
complete derivation; see EC-A12. It gives a selected extreme finite-window
mass bound on $X\le42R$. The a >= 7 low-side capacity conclusion
retains its separate stronger hypotheses.

The author subsequently saved the complete SC17c section. Its full text
was then read and accepted as matching the audited derivation below,
including the selected-central case split and the narrow constants.

No researcher identity was claimed, and no remote write, research scan,
or numerical execution was performed. All constants below are checked
analytically.

## EC-A1. Frozen witness, exact cell, and endpoint conventions

Retain one nontrivial positive odd integer cycle of least period in
odd-state steps:


```math

2^{e_t}X_{t+1}=3X_t+1,\qquad
n=\sum_te_t=u+z,\qquad
g_t=e_t-1,\qquad a=\gcd_tg_t\ge1.

```


No assumption that the integer $u$ is odd is used. Let $d$ count
non-one exponents, and let $r$ count maximal cyclic exponent-one
runs. Every non-one gap is at least $a$, and every one-run is
followed by a nonempty complementary block, so


```math

r\le d\le z/a.
\tag{EC1}

```


The selected exact dynamic cell is


```math

I=\{t:d_t^{(3)}=1,\ e_{t-1}=e_t=1\}.

```


Its label includes the actual incoming and outgoing exponent-one edges;
it is not merely an arithmetic residue carrier. Define


```math

R=\frac1{2^{n/u}-3},\qquad
L_R=\frac{4R-1}{5},\qquad U_R=\frac{6R+1}{5}.

```


RAVEN's strong-central corridor is the **open** interval
$(L_R,U_R)$. Therefore its strong-extreme complement has the weak
endpoints:


```math

E=\{t\in I:X_t\le L_R\ \text{or}\ X_t\ge U_R\},
\qquad E_{12}=E\cap\{X_t\le12R\}.
\tag{EC2}

```


The two extreme sides are disjoint because $L_R<U_R$. The high
part of $E_{12}$ lies in the closed interval $[U_R,12R]$.
Every low source is already below the truncation $12R$.

## EC-A2. RAVEN's central count and the strengthened population

Adding one to the central interval gives


```math

(L_R+1,U_R+1)
=\left(\frac45(R+1),\frac65(R+1)\right),

```


whose endpoint ratio is exactly $3/2$. Along a one-run,
$X_{t+1}+1=(3/2)(X_t+1)$. Thus at most one source in a one-run
can be strictly central. In particular,
$\#(I\setminus E)\le r$.

This is a bound on the relevant one-run/exact-cell population. It is not
being used as a bound of $r$ on all arbitrary central states of every
exponent type.

IBEX's exact count is $|D_3|=3z-u$. At most $d$ members fail
outgoing exponent one, at most $r$ further members are one-run starts
and fail incoming exponent one, and at most $r$ further members are
central. Therefore


```math

\boxed{|E|\ge3z-u-d-2r\ge3z-u-3z/a.}
\tag{EC3}

```


At the actual slope $s=z/u$, the sign is $\ge$. Since
$s>\alpha:=\log_2(3/2)>7/12$, it becomes strict after replacing
$s$ by $\alpha$, for $a>1$:


```math

|E|/u>3\alpha(1-1/a)-1.

```


It follows that


```math

\boxed{a\ge3\Longrightarrow |E|>u/6,
\qquad a\ge7\Longrightarrow |E|>u/2.}
\tag{EC4}

```


The comparisons use only $3^{12}>2^{19}$. They require no false
upper bound on the number of exponent-one phases, and all deleted sets
belong to the same actual witness.

## EC-A3. Exact J ratios and concentration on one-sources

For the remainder assume $a\ge7$ and $X_t\ge257$. Put


```math

J_t=\frac1{X_t+1},\qquad
J=\sum_tJ_t,\qquad J_1=\sum_{e_t=1}J_t,
\qquad J_N=\sum_{e_t\ge2}J_t.

```


For $e_t=1$, $J_{t+1}/J_t=2/3$ exactly. Otherwise
$e_t\ge a+1\ge8$, and


```math

\frac{J_{t+1}}{J_t}
=\frac{2^{e_t}(X_t+1)}{3X_t+1+2^{e_t}}
\ge\frac{256(X_t+1)}{3X_t+257}>64.
\tag{EC5}

```


The ratio is increasing in $2^{e_t}$; the final inequality is
equivalent to $X_t>253$, so the retained floor is sufficient.
Telescoping around the actual cycle gives


```math

0=-J_1/3+\sum_{e_t\ge2}(J_{t+1}-J_t)
>-J_1/3+63J_N.

```


Thus $189J_N<J_1=J-J_N$, proving


```math

\boxed{J_N<J/190.}
\tag{EC6}

```


All inequalities and their directions are correct. This calculation
weights the actual sources and successors; it does not replace the
cycle by separately matched exponent classes.

## EC-A4. Complete-run interiors and the third-shell geometric bound

Take a maximal one-run of length $B\ge1$, with initial weight
$J_s$, exit weight $J_e$, and $\rho=2/3$. The outgoing
one-sources have weights $\rho^jJ_s$, $0\le j<B$, and
$J_e=\rho^BJ_s$. Their total is


```math

3(J_s-J_e).

```


The exact incoming-one/outgoing-one sources are the interior positions
$1\le j<B$, whose total is


```math

2J_s-3J_e.

```


IBEX's cyclic $1110/11110$ tiling puts any two zero bits at least
four positions apart. Among these geometrically decreasing interior
weights, the zero-bit mass is bounded by


```math

\sum_{k\ge0}\rho^{1+4k}J_s
=\frac{\rho}{1-\rho^4}J_s
=\frac{54}{65}J_s.
\tag{EC7}

```


Therefore the selected exact-cell mass in this run is at least
$(76/65)J_s-3J_e$. This remains valid for $B=1$, where the
interior is empty and the lower bound is negative.

Complete cyclic runs partition the one-sources. Their exits are distinct
non-one sources, so their total exit mass $J_e^{\rm all}$ is at most
$J_N$. Summing the run identities and using EC6 gives


```math

\begin{aligned}
J_I
&\ge\frac{76}{195}J_1-\frac{119}{65}J_e^{\rm all}\\
&\ge\frac{76}{195}J-\frac{433}{195}J_N\\
&>\left(\frac{76}{195}-\frac{433}{195\cdot190}\right)J
=\frac{4669}{12350}J>\frac38J.
\end{aligned}
\tag{EC8}

```


The finite-run endpoints, exit indexing, and strict final coefficient all
check. The infinite geometric series is only an upper bound on the
finite zero-bit sum, not a purported auxiliary closed orbit.

## EC-A5. Harmonic mass outside the strong central corridor

Let $H(A)=\sum_{t\in A}1/X_t$, and let $H$ be the total.
Since $J_t\ge(257/258)/X_t$, EC8 gives


```math

H(I)>\frac38\frac{257}{258}H
=\frac{257}{688}H>\frac{37}{100}H.
\tag{EC9}

```


Closure and arithmetic mean at least geometric mean imply
$H>u/R$, strictly because the nontrivial least-period state set is
not constant. Similarly $R>\min X_t\ge257$.

The central members of $I$ are at most $r$, each with
$X>L_R$. Using EC1 and the licensed slope $s<3/5$,


```math

\frac{H(I\setminus E)}H
<\frac{5sR}{a(4R-1)}
\le\frac{3R}{7(4R-1)}<\frac3{25}.
\tag{EC10}

```


The final inequality only requires $R>7/3$. Thus the final source's
convenient bound $3/25$ is sound, and EC9–EC10 give


```math

\boxed{H(E)>H/4.}
\tag{EC11}

```


The earlier, sharper central estimate relayed to root is also valid:
$3R/[7(4R-1)]\le771/7189<27/250=0.108$ for $R\ge257$.
It is not needed by the final proof.

At most $u$ sources lie above $12R$, with harmonic mass strictly
less than $u/(12R)<H/12$. Therefore


```math

\boxed{H(E_{12})>H/6.}
\tag{EC12}

```


This is a finite-window weighted packet retaining all of the third-shell,
exact $(1,1)$, and strong-extreme labels. It does not yet choose the
low side of the extreme alternative.

## EC-A6. Logarithmic closure mass conversion

For $X\ge257$,


```math

\frac{771}{772}\frac1{3\ln2}\frac1X
<\log_2\left(1+\frac1{3X}\right)
<\frac1{3\ln2}\frac1X.

```


Write $W(A)$ for the resulting logarithmic mass and $W$ for its
cycle total. EC12 implies


```math

W(E_{12})>\frac{771}{772\cdot6}W>\frac4{25}W.
\tag{EC13}

```


The last comparison is $25\cdot771>4\cdot4632$.
The same mass fraction holds with natural logarithms; the base change
cancels in the ratio. No equality between counts and masses is used.

## EC-A7. The full 12G congruence uses incoming genealogy

Let


```math

Q=2^a-1,\qquad G=\gcd_t\frac{X_t+1}{2}.

```


Accepted SL gives $G\mid Q$, so $G$ is odd, and
$2G\mid X_t+1$ for every state. At an incoming-one state,


```math

2(X_t+1)=3(X_{t-1}+1),

```


which implies $3G\mid X_t+1$. The outgoing exponent-one condition
implies $4\mid X_t+1$. Since $\gcd(4,3G)=1$,


```math

\boxed{X_t\equiv-1\pmod{12G}\quad(t\in I).}
\tag{EC14}

```


This remains valid when $3\mid G$. It cannot be justified merely
by intersecting congruences modulo 12 and $2G$: that bare CRT
intersection would lose a factor of three in that case. The final source
correctly supplies the incoming-one propagation.

If $R_{\rm sh}=Q/\gcd(D,Q)$, then $R_{\rm sh}\mid G$, so
$12R_{\rm sh}$ is also licensed. The stronger residue statement
therefore retains more than a bare difference-span or parity carrier.

## EC-A8. High-side progression capacity and the conditional low selector

Distinct actual states in $I$ lie in one progression of step
$h=12G$. The high part of $E_{12}$ lies in
$[U_R,12R]$. If its ordered states are $x_0<\cdots<x_{N-1}$,
the decreasing reciprocal function gives


```math

\sum_{j=0}^{N-1}\frac1{x_j}
\le\frac1{x_0}+\frac1h\log\frac{x_{N-1}}{x_0}
\le\frac1{U_R}+\frac1h\log\frac{12R}{U_R}.

```


The empty and singleton cases satisfy the same final upper bound. Since
$12R/U_R=60R/(6R+1)<10$,


```math

\boxed{
H(E_{12}\cap\{X\ge U_R\})
<\frac5{6R+1}+\frac{\ln10}{12G}.
}
\tag{EC15}

```


The logarithm in this integral capacity is natural. Ignoring the
third-shell bit makes it an upper capacity; no progression member is
asserted to occur in an actual cycle.

Since the low and high sides of $E_{12}$ are disjoint, EC12 yields


```math

H(E\cap\{X\le L_R\})
>\frac H6-\frac5{6R+1}-\frac{\ln10}{12G}.
\tag{EC16}

```


If


```math

\boxed{u>10,\qquad G\ge\frac{R\ln10}{u-10},}
\tag{EC17}

```


then


```math

\frac5{6R+1}+\frac{\ln10}{12G}
\le\frac5{6R+1}+\frac{u-10}{12R}
<\frac{u}{12R}<\frac H{12}.

```


Thus


```math

\boxed{H(E\cap\{X\le L_R\})>H/12.}
\tag{EC18}

```


All endpoint and strictness choices are consistent, including equality
in the hypothesis on $G$. The threshold is a sufficient condition;
it is not established on every admitted target by this argument.

The explicit guard $u>10$ is harmless: $a\ge7$ gives
$z\ge7$, and $z/u<3/5$ already forces $u>35/3$.
Leaving it explicit makes the denominator's domain unambiguous.

## EC-A9. Capacity interpretation and final scope

The source's final finite-capacity formulation is sound. If $A$
contains every integer progression index $k$ for which
$X=12Gk-1$ satisfies the inherited floor, the finite window
$X\le12R$, the strong-extreme condition, and the third-shell
selection, then distinctness gives


```math

\sum_{k\in A}\frac1{12Gk-1}
\ge H(E_{12})>\frac{u}{6R}.

```


An upper bound contradicting this necessary inequality would exclude its
declared row or branch. None was evaluated or claimed here.

The global selected population, the weighted selected packet, the exact
cell lattice, and the capacity condition are successive restrictions on
the same actual states. They are not independent additive charges. The
mass bounds do not identify a canonical-height band, a distinguished
root/minimum pair, or a specified incoming address.

On the nonabsorption branch $\gcd(D,Q)=1$, accepted SL gives
$G=Q=2^a-1$, which may be substituted in EC17. A prime determinant
needs the additional condition $Q<D$ before that substitution is
licensed. On an absorbed composite branch, the actual $G$ or an
independently established lower bound must meet the threshold; the large
alphabet gcd alone does not force it.

**Final independent disposition:** the complete source SC1–SC23 is
accepted with its stated alphabet/floor guards and its explicitly
conditional low-side conclusion. The substantial unconditional result
on the $a\ge7$ branch is a third-shell selected exact-$(1,1)$
strong-extreme packet inside $X\le12R$, carrying more than
$H/6$ harmonic mass and more than $4W/25$ logarithmic closure
mass. The finite-low $H/12$ conclusion additionally requires EC17.

## EC-A10. Accepted SC17b extension to a >= 4

The author subsequently appended a weaker finite-window conclusion for
$a\ge4$, preserving $X_t\ge257$, the same selected cell, and
the same third-shell tiling. Its full appended text was read.

Now every non-one exponent is at least five. Thus


```math

\frac{J_{t+1}}{J_t}
\ge\frac{32(X_t+1)}{3X_t+33}>10,

```


where the strict comparison is equivalent to $X_t>149$. The
telescoping proof becomes $27J_N<J_1$, giving $J_N<J/28$.
The unchanged interior-run calculation then yields


```math

J_I>
\left(\frac{76}{195}-\frac{433}{195\cdot28}\right)J
=\frac{113}{364}J.

```


Since
$(113/364)(257/258)>3/10$, one has
$H(I)>3H/10$. The central loss is now bounded by


```math

\frac{H(I\setminus E)}H
<\frac{3R}{4(4R-1)}<\frac15,

```


with the last inequality requiring only $R>4$. It follows that


```math

\boxed{
H(E)>H/10,\qquad H(E_{12})>H/60
\quad(a\ge4).
}
\tag{EC19}

```


The same logarithmic conversion gives


```math

W(E_{12})>\frac{771}{772\cdot60}W>\frac W{64},
\tag{EC20}

```


because $64\cdot771=49344>46320=772\cdot60$.
All strict inequalities check. This accepts the a >= 4 finite-window
corollary; it does not extend the a >= 7 low-side $H/12$ conclusion
without adjusting and proving its separate capacity comparison.

## EC-A11. Changed-source priority and the PUMA repair boundary

The newly supplied [IBEX12/10](../../2026-10-06-cr12-IBEX12-10-work.md), IBEX12/10, author cutoff
`99a67af181aefd5ea2e799d195242f46c55d64aa`, states in I24.4 that a stable
shell $m$ has selected exact-cell extreme population at least


```math

mz-p_m u-3z/a.

```


At $m=3,p_3=1$, this is exactly EC3. The local count derivation is
valid but is absorbed by that inspected prior. IBEX also states the
fifth-shell counterpart for $a=2$; it is a differently labelled
packet, and no blanket absence of an a = 2 selected-count theorem should
be inferred from the present third-shell weighted scope.

The additional weighted conclusions EC8–EC13 and EC19–EC20, the
incoming-genealogy lattice explanation, and the conditional weighted
low-side selector have been audited at their exact hypotheses. A broader
literature or canonical novelty claim is not made by this receipt.

PUMA12/08's separate assertions $R_{\rm sh}\mid D$ and
$\gcd(R_{\rm sh},6)=1$ do not follow from SL and are wrong as
general algebraic claims. Its exact-cell modulus and low-side count
capacity can be repaired using incoming-one propagation. The narrow
source repair, including literal replacement text and the unaffected
global harmonic bounds, is recorded in
[puma-hac-lattice-source-repair.md](puma-hac-lattice-source-repair.md).

## EC-A12. Root's joint-removal refinement to a >= 3

Root supplied the following improvement after the a >= 4 corollary.
Both `identity_check` and `structure_explorer` independently checked the
algebra and selection intersections. This section records the full proof
from that supplied derivation rather than claiming an unperformed new
historical source audit.

The subsequently saved SC17c text has also been read in full and is
accepted. This is a check of the current formal statement, not a broader
historical novelty review.

Retain the same selected exact-cell extreme set $E$, and assume
$a\ge3$, $X_t\ge257$. In one maximal one-run, exact-cell
interior weights are $\rho^jJ_s$, $1\le j<B$, with
$\rho=2/3$. Their total is $2J_s-3J_e$.

To obtain $E$, remove the interior zero-bit states and any selected
central interior state. At most one central state exists in the entire
one-run. If it is not selected, it was already removed among the zero
bits; if it is the run start, it was never part of the exact-cell interior.
Thus the only additional removal to consider is one **selected** central
interior position $k\ge1$.

- If $k\ge2$, the zero-bit mass is at most $54J_s/65$, and the
  extra central weight is at most $\rho^2J_s=4J_s/9$. Their total is
  at most $(746/585)J_s$.
- If $k=1$, the fact that this central position is selected means it
  cannot be a zero bit. The earliest possible interior zero is therefore
  at index two. Zero spacing bounds its total by
  $\rho^2/(1-\rho^4)\,J_s=(36/65)J_s$. Adding the central weight
  $2J_s/3$ gives $(714/585)J_s$, which is smaller.
- If there is no selected central interior state, the zero-only bound
  $(54/65)J_s$ is also smaller than $(746/585)J_s$.

Consequently the exact selected extreme mass in each run obeys


```math

J_E(\text{run})
\ge\left(2-\frac{746}{585}\right)J_s-3J_e
=\frac{424}{585}J_s-3J_e.
\tag{EC21}

```


The short-run cases, including an empty interior, remain valid even when
the right side is negative. Summing complete runs and using the same
exit identities as EC-A4 gives


```math

\begin{aligned}
J_E
&\ge\frac{424}{1755}J_1
-\frac{1331}{585}J_e^{\rm all}\\
&\ge\frac{424}{1755}J
-\frac{4417}{1755}J_N.
\end{aligned}
\tag{EC22}

```


For $a\ge3$, every non-one exponent is at least four. Hence


```math

\frac{J_{t+1}}{J_t}
\ge\frac{16(X_t+1)}{3X_t+17}>5,

```


where the last inequality is equivalent to $X_t>69$. Telescoping
therefore gives $12J_N<J_1$, or $J_N<J/13$. Substituting in
EC22,


```math

\boxed{
J_E>
\left(\frac{424}{1755}-\frac{4417}{1755\cdot13}\right)J
=\frac{73}{1521}J.
}
\tag{EC23}

```


Since $J\ge(257/258)H$ and $H(E)>J_E$,


```math

H(E)>
\frac{73\cdot257}{1521\cdot258}H>\frac H{21}.
\tag{EC24}

```


The narrow last margin checks exactly:
$73\cdot257\cdot21=393981>392418=1521\cdot258$.
Truncating now at $42R$ discards harmonic mass strictly less than
$u/(42R)<H/42$. Therefore


```math

\boxed{H(E\cap\{X\le42R\})>H/42.}
\tag{EC25}

```


The same logarithmic conversion then gives


```math

\boxed{
W(E\cap\{X\le42R\})
>\frac{771}{772\cdot42}W>\frac W{43}.
}
\tag{EC26}

```


The final comparison is $43\cdot771=33153>32424=42\cdot772$.
All these bounds retain the exact incoming/outgoing $(1,1)$ cell,
the third-shell selected bit, and the strong-extreme label. The gain
comes from removing the zero-bit and selected-central positions jointly
within the same run; it does not add separately chosen populations.

### Updated independently accepted weighted scopes

| Alphabet-gcd premise | Selected extreme window | Harmonic mass | Logarithmic closure mass |
|---|---|---|---|
| $a\ge3$ | $X\le42R$ | $>H/42$ | $>W/43$ |
| $a\ge4$ | $X\le12R$ | $>H/60$ | $>W/64$ |
| $a\ge7$ | $X\le12R$ | $>H/6$ | $>4W/25$ |

All rows retain $X_t\ge257$. The conditional low-side $H/12$
conclusion in EC18 continues to use the a >= 7 row and its explicit
lattice threshold. It is not automatically extended by the weaker a >= 3
finite-window demand.
