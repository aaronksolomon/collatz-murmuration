# MCC, First-Crossing Arithmetic And Parent-Only Rejection

Date: 2026-09-11. Status: proved analytic consequences; MCC remains open.

This file follows the [results-file standard](../../../../results-file-standard.md),
including stable labels, status, scope, derivations and reusable named
subresults. Numbered derivations below are the proof record. See the
[audit](../audits/TRA-mcc-audit.md) and
[work Entry 32](../work/tractable-row-atlas-work-02.md#entry-32-mcc-audit-and-parent-only-bounds).

## Common Result Context

```math
\begin{gathered}
n=u+z,\quad 0<z<u,\quad \gcd(u,z)=1,\quad D=2^n-3^u>1,\\
U_t=\lfloor tz/u\rfloor,\quad m_t=t+U_t,\quad a_t=U_{t+1}-U_t,\\
\mathcal L_{u,z}=\{L\in\mathbb Z_{\ge0}^{u+1}:L_0=L_u=0,
\ L_{t+1}\le L_t+a_t\},\\
g_t(L)=a_t+L_t-L_{t+1},\quad j_t(L)=m_t-L_t,\quad
w(L)=\prod_{t=0}^{u-1}10^{g_t(L)},\\
\rho(w(L))=\sum_{t=0}^{u-1}2^{j_t(L)}3^{u-1-t},\quad
x_L=\rho(w(L))/D,\quad m_{\mathrm{mech}}=\rho(w(0))/D,\\
\Lambda_{n,u}=2^n/3^u>1,\quad
\mathcal Z_{u,z}=\{L\in\mathcal L_{u,z}:x_L\in\mathbb Z_{>0}\},\quad
\operatorname{Cof}_D(w)=D/\gcd(D,\rho(w)).
\tag{TRA-MCC.1}
\end{gathered}
```

$K<L$ is proper coordinatewise containment. $I(L)$ is the corresponding
ideal in the positive gap poset $P_{u,z}$ of the semigroup
$\Gamma=\langle u,z\rangle$. Retain the integer cell masses $s_+(g)$ and
$S_+(I)=\sum_{g\in I}s_+(g)$. A removal is an upper filter of $I(L)$;
proper removals retain a nonempty ideal. Define $E(\varnothing)=0$ and

```math
\begin{gathered}
E(I)=\max_{F\subsetneq I\text{ upper}}S_+(F)
=S_+(I)-\min_{g\in\operatorname{Min}_\Gamma I}s_+(g)quad(I\ne\varnothing),\\
\operatorname{NoWrap}(I)\iff E(I)<D,\qquad
\operatorname{Exposed}(I)\iff E(I)\ge D,\\
\operatorname{MinPhase}_0=\{L\in\mathcal Z_{u,z}:
\nexists K<L\text{ in }\mathcal Z_{u,z}\},\\
\sigma(L)=|\{t\in\mathbb Z/u\mathbb Z:L_t>0\}|,\quad
H(L)=\max_tL_t,\quad c_{\mathrm{supp}}(L)=
\#\text{ cyclic support components}.
\tag{TRA-MCC.2}
\end{gathered}
```

**Imported proved.** [OAC-R2–R5 and R13–R17](../../../descent-completion/order-apery-carry/results/order-apery-carry-results.md)
give the rung, exposure, crossing, seam and mass identities used below.
Packet 14 `MW14.OAC1`–`MW14.OAC4a` fixes the representative
$G=\langle4^{-1}\rho(w(0))\rangle_D\in(0,D)$ and MCC's exact existential
meaning. In particular $L=0$ is not a zero. For a zero,
$S_+(I)=G+j(I)D$, $j(I)\in\mathbb Z_{\ge0}$. For all legal $K<L$,

```math
x_K-x_L=4S_+(I(L)\setminus I(K))/D>0,\qquad
0<x_L\le m_{\mathrm{mech}}.
\tag{TRA-MCC.3}
```

[S105](tra-phase-rejection-results.md)
supplies the positive rational orbit, its common denominator, primitive
state distinctness after clearing that denominator, and

```math
X_t^{\mathrm{odd}}(L)<2^{L_t+1}m_{\mathrm{mech}},\qquad
X_j^{\mathrm{ph}}(L)<3\cdot2^{H(L)}m_{\mathrm{mech}}+\tfrac12.
\tag{TRA-MCC.4}
```

Rational congruences below are in the localization of $\mathbb Z$ at the
indicated modulus. All full-orbit denominators divide $D$, which is coprime
to six. Physical parity positions are zero-indexed. No orbit-minimum
rooting, verified-basin lower bound or prime-determinant hypothesis is assumed.

## TRA-S120 — MCC and minimal-zero reduction

**Status: proved.** On each row in the common context,

```math
\begin{aligned}
\mathrm{MCC}
&\iff \forall L\in\mathcal Z_{u,z},\ E(I(L))\ge D
\Longrightarrow\exists K<L:\ K\in\mathcal Z_{u,z}\\
&\iff \operatorname{MinPhase}_0\subseteq
\{L:E(I(L))<D\}\\
&\iff \forall L\in\mathcal Z_{u,z}\ \exists K\le L:
K\in\mathcal Z_{u,z},\ E(I(K))<D.
\tag{TRA-S120.1}
\end{aligned}
```

```math
\mathcal Z_{u,z}\cap\{L:E(I(L))<D\}=\varnothing
\Longrightarrow
\bigl(\mathrm{MCC}\iff\operatorname{MinPhase}_0=\varnothing
\iff\mathcal Z_{u,z}=\varnothing\bigr).
\tag{TRA-S120.2}
```

**Bound Result.** The exact available carry range for a zero parent is

```math
\begin{gathered}
\operatorname{RootWidth}_L=\lfloor m_{\mathrm{mech}}\rfloor-x_L,\qquad
j(I(L))=\left\lfloor\operatorname{RootWidth}_L/4\right\rfloor,\\
K<L,\quad K\in\mathcal Z_{u,z}
\Longrightarrow x_K=x_L+4m,\quad
1\le m\le j(I(L)),\quad S_+(I(L)\setminus I(K))=mD.
\tag{TRA-S120.3}
\end{gathered}
```

**Derivation.**
1. Exposure is monotone under containment: a retained nonempty subideal
   of $J\subseteq I$ is also a retained subideal of $I$, and the removed
   mass can only increase. Thus $E(J)\le E(I)$.
2. Every zero contains a minimal zero because the legal lattice is finite.
   MCC makes that minimum no-wrap. Conversely, a no-wrap zero contained in
   an exposed zero is a proper zero descendant. This proves S120.1;
   independent no-wrap exclusion gives S120.2.
3. The imported loss identity gives
   $m_{\mathrm{mech}}-x_L=4j(I)+4G/D$ with $0<G/D<1$.
   Taking integer parts proves the rung formula. Coprimality of $4,D$
   gives the integral mass carry and its range. The range is necessary;
   its integers are not asserted attained.

## TRA-S121 — First-crossing cofactor separation

**Bound Result. Status: proved.** Let $L\in\mathcal Z_{u,z}$ and let
$F\subsetneq I(L)$ be an inclusion-minimal upper filter with $S_+(F)\ge D$.
Assume $S_+(F)\ne D$ and $r_{\mathrm{cross}}=|\operatorname{Min}_\Gamma F|\ge2$.
Write $e=S_+(F)-D$, and define $I(K)=I(L)\setminus F$. Then

```math
\begin{gathered}
x_K=x_L+4+4e/D,\qquad 0<4e/D<4/(r_{\mathrm{cross}}-1),\\
\operatorname{Cof}_D(w(K))=\frac D{\gcd(D,e)}
\ge\frac De>r_{\mathrm{cross}}-1.
\tag{TRA-S121.1}
\end{gathered}
```

For each minimal cell $g_i$ of $F$, let $s_i=s_+(g_i)$,
$e_i^{\mathrm{rest}}=s_i-e$, and $I(K_i)=I(K)\cup\{g_i\}$. Then

```math
\begin{gathered}
0<e_i^{\mathrm{rest}}<D,\quad
x_{K_i}=x_L+4-4e_i^{\mathrm{rest}}/D,\quad
\operatorname{Cof}_D(w(K_i))=D/\gcd(D,e_i^{\mathrm{rest}}),\\
\max\bigl(\operatorname{Cof}_D(w(K)),
\operatorname{Cof}_D(w(K_1)),\ldots,
\operatorname{Cof}_D(w(K_{r_{\mathrm{cross}}})))\ge2r_{\mathrm{cross}}-1.
\tag{TRA-S121.2}
\end{gathered}
```

**Derivation.**
1. Minimality of the crossing gives $S_+(F)-s_i<D$, so $s_i>e$.
   Summing $s_i$ gives
   $(r_{\mathrm{cross}}-1)e+\sum_i e_i^{\mathrm{rest}}\le D$.
   This is the OAC-R5/R15 crossing budget. It gives $0<e<D/(r_{\mathrm{cross}}-1)$;
   all restoration deficits are strictly below $D$ since there are other
   positive terms. Restoring a minimal cell gives a legal ideal.
2. Apply TRA-MCC.3 and reduce its numerators modulo $D$. The parent is zero
   and $\gcd(4,D)=1$, giving the displayed cofactors. The budget makes at
   least one of $e,e_i^{\mathrm{rest}}$ at most $D/(2r_{\mathrm{cross}}-1)$,
   proving the maximum bound.

**Discussion.** These children are nonzero. If $D$ is prime, all their
cofactors equal $D$. No unbounded supply of crossing ranks is claimed.
The mass budget is imported; the zero-parent denominator conclusions are
its additional consequences.

## TRA-S122 — Early parity disagreement despite small real error

**Bound Result. Status: proved.** Add
$u\ge5$ and $1/2<z/u<2/3$ to the S121 hypotheses. Then

```math
\nu_2(e)\in\{0,1,2\},\qquad
\min\{j:\text{parities of }x_K\text{ and }x_L+4\text{ differ at }j\}
=2+\nu_2(e)\in\{2,3,4\}.
\tag{TRA-S122.1}
```

**Derivation.**
1. OAC-R13 gives $8\nmid S_+(F)-D$ on this strip, including exclusion of
   the unit carry. Hence $e>0$ and its valuation is at most two.
2. $x_K-(x_L+4)=4e/D$. While two odd-denominator rational states share
   their parity, the map multiplies their difference by $1/2$ or $3/2$.
   Its dyadic valuation drops by one at each shared bit. Their first
   disagreement is therefore exactly the initial valuation, proving S122.1.

**Discussion.** Real error tending to zero does not supply five-bit
agreement with this integer. This rejects that rounding premise, not the
zero parent or all possible higher-carry corrections.

## TRA-S123 — Fixed-boundary carry admission

**Status: proved necessary condition.** Under S121, require a corrected
zero descendant of $L$ to share $K$'s first $p\ge2$ physical bits and
its exact suffix containing $k_{\mathrm{tail}}\ge0$ odd departures. Put
$M_{\mathrm{carry}}=2^{p-2}3^{k_{\mathrm{tail}}}$. Its mass carry must satisfy

```math
m\equiv1+D^{-1}e\pmod{M_{\mathrm{carry}}},\qquad
1\le m\le j(I(L)).
\tag{TRA-S123.1}
```

On the S122 strip also $m\ge2$ and $m\not\equiv1\pmod8$.

**Derivation.**
1. A fixed prefix $P$ of length $p$ gives
   $2^pX_{\mathrm{after}}=3^{|P|_1}x+\rho(P)$, hence fixes $x$ modulo $2^p$.
   A fixed suffix $V$ of length $a$ and weight $k_{\mathrm{tail}}$ gives
   $2^ax=3^{k_{\mathrm{tail}}}X_{\mathrm{before}}+\rho(V)$, hence fixes
   $x$ modulo $3^{k_{\mathrm{tail}}}$. These statements hold for the full
   rational roots, not only integral roots.
2. The corrected root $x_L+4m$ is consequently congruent to
   $x_L+4+4e/D$ modulo $2^p3^{k_{\mathrm{tail}}}$. Divide by four and
   apply S120.3. The extra exclusions are OAC-R13.

**Discussion.** An admitted carry still requires a legal contained word
with numerator $(x_L+4m)D$. The congruence does not produce that word.

The [S98](tra-phase-minimal-results.md) cap supplies a separate all-phase
boundary obstruction. Retain its $\tau_c,b_c$, $v=u-\tau_c$ and
$L^{\mathrm{cap},c}_t=(U_t-c)_+$ for $t<u$, with terminal height zero.
When $2^{b_c}>m_{\mathrm{mech}}$, all descendants share the $b_c$-bit head
and lie in a phase-injective downset. For $b_c\ge2$, any crossing mass
$D+e$ there satisfies

```math
2^{b_c-2}\mid D+e,\qquad
S_+(F')=mD,\ m\ge1\Longrightarrow2^{b_c-2}\mid m
\Longrightarrow4m\ge2^{b_c}>m_{\mathrm{mech}}.
\tag{TRA-S123.2}
```

The last inequality is impossible for a proper descendant's root increase.
This follows directly from prefix divisibility of numerator differences;
it applies to nonzero parent phases as well. [S107](tra-phase-rejection-results.md)
independently rejects the cap at zero when $2^v\ge4m_{\mathrm{mech}}+1$.

## TRA-S124 — Global clean-window packing

**Bound Result. Status: proved.** Let $1\le k<u$ satisfy
$2^{\lfloor kn/u\rfloor}\ge2m_{\mathrm{mech}}$. Every zero satisfies

```math
\sigma(L)+k c_{\mathrm{supp}}(L)\ge u-k-1,\qquad
\sigma(L)\ge\operatorname{SuppFloor}_k
:=\left\lceil\frac{u}{k+1}\right\rceil-1.
\tag{TRA-S124.1}
```

**Derivation.**
1. Call a cyclic odd start clean if $L_t=\cdots=L_{t+k}=0$.
   Its next $k$ odd gaps are mechanical. Such mechanical blocks have at
   most $k+1$ values: the intercept $\{tz/u\}$ is cut by at most $k$
   thresholds. Their physical lengths are at least $\lfloor kn/u\rfloor$.
2. Two clean starts with equal blocks have distinct integral states below
   $2m_{\mathrm{mech}}$ by TRA-MCC.4 and coprime primitivity. Their transfer
   identities make the difference divisible by $2^{\lfloor kn/u\rfloor}$,
   impossible under the assumed threshold. There are at most $k+1$ clean
   starts in total.
3. $L=0$ is not a zero, and $L_0=0$ prevents full support. Thus the cyclic
   zero runs have lengths $G_1,\ldots,G_{c_{\mathrm{supp}}}$, and the clean
   count is $\sum_i(G_i-k)_+\ge u-\sigma-kc_{\mathrm{supp}}$.
   Comparing counts proves the first bound. Use $c_{\mathrm{supp}}\le\sigma$
   and integer rounding to prove the second.

## TRA-S125 — Support-forced exposure, no-wrap rejection and rung

**Bound Result. Status: proved.** Every legal $L$ with $\sigma(L)\ge2$ obeys

```math
\frac{E(I(L))}{D}>
\frac{\sigma(L)-1}{48(\Lambda_{n,u}-1)}.
\tag{TRA-S125.1}
```

For every nonzero legal bridge,

```math
m_{\mathrm{mech}}-x_L>
\frac{\sigma(L)}{12(\Lambda_{n,u}-1)}.
\tag{TRA-S125.2}
```

For $k$ as in S124,

```math
\operatorname{SuppFloor}_k-1\ge48(\Lambda_{n,u}-1)
\Longrightarrow
\mathcal Z_{u,z}\cap\{L:E(I(L))<D\}=\varnothing.
\tag{TRA-S125.3}
```

Every zero, whether or not S125.3 fires, satisfies

```math
j(I(L))\ge
\left\lfloor\frac{\operatorname{SuppFloor}_k}
{48(\Lambda_{n,u}-1)}\right\rfloor.
\tag{TRA-S125.4}
```

**Derivation.**
1. The mechanical weights satisfy
   $\omega_t=2^{m_t}3^{u-1-t}>3^u/6$ since $m_t>tn/u-1$ and
   $2^{n/u}>3$. Each supported coordinate contributes a first-level cell
   of mass $\omega_t/8>3^u/48$. Every minimal cell of the gap ideal lies
   on that first level. Subtracting the lightest minimal cell therefore
   leaves at least $\sigma-1$ such contributions, proving S125.1.
2. Summing all first-level contributions gives OAC-R17.1,
   $S_+(I)>\sigma3^u/48$. Apply the exact loss identity to obtain S125.2.
3. S124 and S125.1 prove S125.3; its hypothesis implies
   $\operatorname{SuppFloor}_k\ge2$. Combine S125.2 with
   $m_{\mathrm{mech}}-x_L=4j+4G/D$ and $0<G/D<1$ to obtain S125.4.
   On the rows of S125.3, S120.2 gives MCC equivalent to full-row exclusion.

**Bound Result. Cap corollary.** For the S123 cap with $v\ge2$,

```math
\frac{E(I(L^{\mathrm{cap},c}))}{D}>
\frac{v-1}{48(\Lambda_{n,u}-1)}.
\tag{TRA-S125.5}
```

Thus $\Lambda_{n,u}-1\le1/u$ and $v\ge\alpha u$ for a fixed $\alpha>0$
give an $\Omega(u^2)$ exposure lower bound. No matching upper bound follows.
For $v=1$ the cap is a singleton and $E=0$; the strict formula is not asserted.

## TRA-S126 — Height-one component rejection

**Bound Result. Status: proved.** Let $H(L)=1$, $c=c_{\mathrm{supp}}(L)$,
and $1\le\ell<n$. Then

```math
p_{w(L)}^{\mathrm{cyc}}(\ell)\le\ell+1+c(2\ell-1).
\tag{TRA-S126.1}
```

Consequently,

```math
2^\ell\ge6m_{\mathrm{mech}}+\tfrac12,\quad
n>\ell+1+c(2\ell-1)
\Longrightarrow L\notin\mathcal Z_{u,z}.
\tag{TRA-S126.2}
```

Equivalently, a height-one zero at this state threshold must satisfy

```math
c_{\mathrm{supp}}(L)\ge
\left\lceil\frac{n-\ell-1}{2\ell-1}\right\rceil.
\tag{TRA-S126.3}
```

**Derivation.**
1. Each height-one support interval shifts its block of one-positions left
   by one. Its entrance has $a_{t-1}=1$, so this deletes one mechanical
   zero at the entrance and inserts a zero at the exit. Away from these
   seams and inserted zeros, the resulting bits are contiguous mechanical
   bits. A deletion seam affects at most $\ell-1$ window starts and an
   inserted zero at most $\ell$. Overlapping exceptional sets only reduce
   this upper bound. There are at most $\ell+1$ mechanical cyclic factors,
   giving S126.1, including windows crossing the canonical cut.
2. At zero, TRA-MCC.4 bounds all distinct physical integer states strictly
   below $6m_{\mathrm{mech}}+1/2$. Two identical length-$\ell$ factors
   force their starting-state difference to be divisible by $2^\ell$.
   Thus the threshold requires $n$ distinct factors. Compare with S126.1
   and rearrange to obtain S126.2–3.

**Discussion.** No exposure or phase-minimality hypothesis is needed.
The result does not place all exposed minimal zeros in this rejected class.
For the conditional ceiling $m_{\mathrm{mech}}\le2^{20}$, $\ell=23$
suffices and the factor ceiling is $24+45c$: it rejects $c=1$ at $n=100$
and $c\le21$ at $n=1000$. These are parameter thresholds, not a census.
