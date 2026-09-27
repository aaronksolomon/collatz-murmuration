# Mechanical arrangement, endpoint determinacy and common-histogram coupling

Date: 2026-09-26. Status: Canonical; proved results, with certificate support as identified below.
Primary provenance: BEAR2 MA1–MA5; WOLF3 TS1 ingredient; RABT3 QB1–QB2; ORCA3 OC6.
Independent review: HAWK2/07, ORCA3/02, OTTR3/06, IBEX3/02 and REX1/02 at their stated scopes.


This file follows the [results standard](../../../../results-file-standard.md).

## Common Result Context

The domain and all original mean/root/tuple gates are those of the
[frozen CR03-R1 comparator](RR-screened-carrier-model.md), importing
[CR03-R0](RR-saturated-carrier-model.md) unchanged. Work on the positive
coprime core: $n>u>0$, $\gcd(n,u)=1$, $D=2^n-3^u>0$,
$m_t=\lfloor nt/u\rfloor$, $a_t=m_{t+1}-m_t-1$.
A record $\theta$ fixes the legal height profiles $L$, maximum $H$, histogram,
original rises and anchors $A$, and terminal stratum. One distribution on
complete profiles supplies $y_t=\mathbb E\,2^{-L_t}$ and the periodic response
$2^{1+a_t}v_{t+1}=3v_t+y_t$. At a support-pinned height $h_t$ write
$X_t=2^{h_t}v_t$; integrality is required at original anchors and
must be certified before propagation at any other phase. The root is $x=v_0$;
$\rho(L)$ denotes the deterministic numerator, so a deterministic zero at
root $x$ means $\rho(L)=Dx$. No support atom inherits the mean root.


Use frozen CR03-R1 on the positive coprime core with one common source $y$, one Green response, one original integer root and original tuple. Put
```math
\lambda=n/u,\qquad
M_\theta(x)=\min\{m_{\rm mech},(2^n/3^u)x\}.
\tag{RR-R51-context-eq1}
```
All tested integer windows consist of whole profile-by-profile fixed corridors with original integer endpoints as licensed by [RR-R48](RR-rigidity-results.md)/[RR-R49](RR-integer-island-results.md). No hidden-state distinctness or separate source is introduced.

## RR-R51.1 — admission slope and mechanical language

**Status: Proved.**

**Bound Result.**

Every R1 admission satisfies
```math
x\ge7,\qquad \log_2 3<\lambda<5/3.
\tag{RR-R51.1-eq1}
```

The root $x=3$ is rejected by the frozen phase-one successor rule. Reversing the mechanical Green sum gives
```math
m_{\rm mech}(\lambda)
=
\sum_{s=1}^{\infty}3^{s-1}2^{-\lceil\lambda s\rceil}.
\tag{RR-R51.1-eq2}
```
At $\lambda=5/3$, each three-term block sums to $23/32$ and successive blocks have ratio $27/32$, hence $m_{\rm mech}\le23/5<7$. Since $x\le m_{\rm mech}$, $\lambda<5/3$.

Consequently the cyclic mechanical increment word has no factor 111:
```math
a_t+a_{t+1}+a_{t+2}\le2.
\tag{RR-R51.1-eq3}
```

## RR-R51.2 — mechanically restricted short-link capacity

**Status: Proved.**

**Bound Result.**

List original rises cyclically. A short level link is a pair of consecutive rises at the same base with temporal spacing $e\in\{2,3,4,5\}$. Such a complete link is fixed within the supplied R1 witness and carries its actual integer trajectory.

Let $T(q,h)$ be original rise starts of base at most $h$ whose whole $q$-edge window lies in short level links. Put $N=|T(q,h)|$,
```math
r=19/11,\qquad
F_{\rm mech}(q)=(q+6)r^{q+4},\qquad
\ell=\lfloor q\lambda\rfloor-1.
\tag{RR-R51.2-eq1}
```
For $q\ge2$, $q+5<u$,
```math
\ell\ge1,\quad
2^\ell\ge2^{h+1}M_\theta(x)
\quad\Longrightarrow\quad
N\le F_{\rm mech}(q).
\tag{RR-R51.2}
```

At every first-passage node at least one of candidate next-rise distances 2,3,4 is mechanically unavailable by RR-R51.1. With child weights $(e-1)r^{-e}$,
```math
2r^{-3}+3r^{-4}+4r^{-5}<1.
\tag{RR-R51.2-eq3}
```
Thus a fixed mechanical factor has at most $r^{q+4}$ decorated short-link coverings, and there are at most $q+6$ factors. The modulus premise and RR-R49's same-source state bound force distinct original starts to use distinct codes.

## RR-R51.3 — exact forward exceptional-link obligation

**Status: Proved.**

**Bound Result.**

Call every non-short-level rise link exceptional. For an exceptional link $j$ with base at most $h$, let $\sigma_j(q)$ count its starting rise and preceding starts connected to it only by short level links whose cumulative forward distance is strictly less than $q$.

Then
```math
N
=
R_{\le h}
-
\sum_{j\ {\rm exceptional},\,b_j\le h}\sigma_j(q),
\qquad
\sigma_j(q)\le\lceil q/2\rceil.
\tag{RR-R51.3-eq1}
```
Combining with RR-R51.2,
```math
\boxed{
\sum_{j\ {\rm exceptional},\,b_j\le h}\sigma_j(q)
\ge
R_{\le h}-F_{\rm mech}(q).
}
\tag{RR-R51.3}
```
The classes are defined by the unique first future exception; exceptions behind a start receive no charge.

## RR-R51.4 — compulsory long links in the height-one quadratic sector

**Status: Proved.**

**Bound Result.**

Fix $C>0$. On sufficiently large global-height-one R1 records with
```math
m_{\rm mech}\le Cu^2,
\tag{RR-R51.4-eq1}
```
choose the horizon
```math
q_C(u)=\max\{2,\min\{q\ge1:3^q\ge8Cu^2\}\}.
\tag{RR-R51.4a}
```

Then, uniformly in root, tuple and source,
```math
L_6
\ge
\frac{R-F_{\rm mech}(q_C)}{\lceil q_C/2\rceil},
\qquad
r_{\rm ex}
\ge
\frac{R-F_{\rm mech}(q_C)}{\lceil q_C/2\rceil}-4
=
\Omega(u/\log u),
\tag{RR-R51.4}
```
where $L_6$ counts rise spacings at least six and $r_{\rm ex}$ is the conservative exchange rank of RR-R48.

**Proof.** Import the independently reviewed BF5 population estimate
$R>n/32$ for all sufficiently large records in this same fixed-$C$ sector
([source and derivation](../../../coordination/rounds/cr05/2026-09-25-cr05-BEAR2-01-files/results/escape-forcing.md#3-bf5--all-height-one-admitted-records-require-many-exceptional-spacings)).
This input is **Imported proved**: for height one, the effective physical
low-height count is $N_1=n$. The already imposed R1 entropy gate gives
$n\le(2L+1)2^{L\operatorname{EditEnt}(R/n)}$, with
$L=b+1\le2\log_2u+O_C(1)$ and $b$ as in RR-SCR.1.
If $R/n\le1/32$, monotonicity of the imported entropy and
$\operatorname{EditEnt}(1/32)<7/16$ make the right side
$O_C((\log u)u^{7/8})=o(u)$, contradicting $n>u$.
At height one all rise bases are zero and exceptions are precisely the
$L_6$ long links. Since $2^{\lfloor q\lambda\rfloor-1}>3^q/4$,
the chosen horizon meets RR-R51.2's modulus premise. Also
$F_{\rm mech}(q_C)=O_C((\log u)u^{2\log r/\log3})=o(u)$ since $r^2<3$.
Thus eventually $F_{\rm mech}\le n/64$. RR-R51.3 gives the first bound.
At most three long-rise intervals contain an extra original anchor from
$\{0,1,u-1\}$. Hence the conservative residual graph has at least
$k\ge L_6-3$ nonconstant height-one corridors. It is $K_{k,2}$, with
rank $(k-1)_+$, so $L_6\le r_{\rm ex}+4$. This proves the second bound,
uniformly over the root, tuple and source.

**Discussion.** Thus dense spacing-two returns cannot replace the long-link/rank branch in this sector. The result does not say those long corridors actually mix.

## RR-R51.5 — pooled two-sided capacity inside long short-link components

**Status: Proved.**

**Bound Result.**

Delete exceptional links and take maximal short-link components. Let $Z(q,h)$ be all original rise valleys of base at most $h$ lying in a component of temporal span at least $q$; put
```math
N_{\rm comp}(q,h)=|Z(q,h)|,
\qquad
G(q)=5(q+5)(q+6)(19/11)^{q+4}.
\tag{RR-R51.5-eq1}
```
For $q\ge2$, $q+5<u$,
```math
\boxed{
3^q\ge2^{h+2}M_\theta(x)
\Longrightarrow
N_{\rm comp}(q,h)\le G(q).
}
\tag{RR-R51.5}
```

For each selected center choose a complete valley-to-valley interval inside its component of duration $D\in[q,q+4]$, retaining the center split $p$. Matching past exponent words force divisibility by $3^p$; matching future words force divisibility by $2^{E_+}$. These coprime divisors multiply at the same original center, and the scale exceeds the available state interval.

Exact-duration short-link coding contributes at most $5r^{q+4}$, the padded mechanical context at most $q+6$, and the center split at most $q+5$. Distinct centers therefore require distinct codes.

This is the accepted MA5 composition; the broader weighted TS2–TS4 variants are not independently promoted here.

## RR-R51.6 — same-root short-gap endpoint and tuple determinacy

**Status: Proved.**

**Bound Result.**

Let $p<q$ be consecutive original rises at the same base, with $d=q-p$. The supported local profile is one plateau of length $K\in\{1,\ldots,d-1\}$. Original SUC at the first rise and PRE at the next rise split the support into high- and low-predecessor branches.

Let $b$ be the common base height. Write $r=2^b v_p$ for the supplied original rise state and set
$f=3+a_{p+1}-\nu_2(9r+5)$, the height at $p+2$ relative to base $b$.
Original SUC rejects unless $f\in\{0,1\}$.
For $f=0$, only $K=1$ remains and the endpoint is fixed.
For $f=1$, only $K\ge2$ remains; $d=2$ is impossible and $d=3$
has just $K=2$. For $d\ge4$, the local affine reference responses
$S_K(r)$ lie in an interval of width
```math
W=S_2(r)-S_{d-1}(r)
=\frac12\sum_{i=p+3}^{q-1}\frac{3^{q-1-i}}{2^{m_q-m_i}}
<\frac{d-3}{3}.
\tag{RR-R51.6a}
```
Here $S_K$ starts the linear recurrence at the actual left state with
the specified local plateau; it does not assign hidden integrality to a mixed
branch. The width estimate uses
$m_q-m_i\ge\lfloor\lambda(q-i)\rfloor>(q-i)\log_2 3-1$.
PRE separates $K=d-1$ (high predecessor) from $K\le d-2$ (low predecessor).
The low endpoints are $11,35\bmod36$ when $a_{q-1}=0$, and
$19,31\bmod36$ when $a_{q-1}=1$, hence are separated by at least 12.
On the high branch the entire plateau is fixed, so RR-R49 licenses
integer hidden states. Its endpoint is $19\bmod36$ in the first case
and $11$ or $23\bmod36$ in the second (use the final two integer edges
and the absence of adjacent mechanical zeros). Since $S_K$ decreases
strictly with $K$, every low endpoint is ABOVE the high endpoint, by at
least 16 in the first case and 8 in the second. The strict width below
8 for $d\le27$ therefore rules out two endpoints.

Hence for every
```math
2\le d\le27
\tag{RR-R51.6b}
```
there is at most one possible next original rise state, independently of root magnitude, base height or global maximum height.

Consequently, for a fixed height-one record/root whose non-wrapping consecutive rise gaps are all at most 27, there is at most one complete original integer tuple. The wrapping gap need not satisfy the bound because its root and terminal ports are already fixed. The fixed root determines the initial nonincreasing corridor; the unique rise-to-rise transitions then determine all original ports, and the terminal port is root-pinned. Tuple uniqueness does not imply source existence or determinism.

## RR-R51.7 — endpoint-conditioned common-histogram occupancy

**Status: Proved.**

**Bound Result.**

For a root-pinned height-one periodic path, partition the source into fixed blocks and free plateau corridors $j$. Let $I_j$ be the allowed plateau lengths and $C_j(K)$ the endpoint innovation coefficient. The actual endpoint states fix
```math
\mu_j=\mathbb E C_j(K_j).
\tag{RR-R51.7-eq1}
```
Define
```math
[H_j^-(\mu_j),H_j^+(\mu_j)]
=
\left\{
\mathbb E K_j:
\mathbb E C_j(K_j)=\mu_j,\ K_j\in I_j
\right\}.
\tag{RR-R51.7-eq2}
```
Each interval endpoint is attained by a singleton or two-point local support: the local probability polytope has the normalization and one moment equality, so each extreme point has at most two positive coordinates.

If every support profile has high-cell count $c_1$, then necessarily
```math
\boxed{
c_1
\in
c_{\rm fix}
+
\left[
\sum_jH_j^-,
\sum_jH_j^+
\right].
}
\tag{RR-R51.7}
```
This follows by taking expectations of the same fixed histogram; no independence across corridors is assumed. An integer-free summed interval rejects every common-histogram lift of the path. Conversely, an integral expected count is only a necessary first-moment condition, not a fixed-histogram coupling theorem.

## Scope

RR-R51 provides reusable necessary structure, not a covering exclusion. Its strongest unconditional population statement is still the displayed height-one, quadratic-mechanical-root sector. Endpoint uniqueness fixes original integer ports, not the common source. Common-histogram occupancy is necessary but not sufficient. Higher heights, larger mechanical-root scales and exact periodic source compatibility remain open.

## Source map

- [MA1–MA4](../../../coordination/rounds/cr05/2026-09-26-cr05-BEAR2-04-work.md), [MA5 and two-sided composition](../../../coordination/rounds/cr05/2026-09-26-cr05-BEAR2-05-work.md); [HAWK2 independent review](../../../coordination/rounds/cr05/2026-09-26-cr05-HAWK2-07-rev.md).
- [QB1–QB2](../../../coordination/rounds/cr05/2026-09-26-cr05-RABT3-03-work.md); [OC6](../../../coordination/rounds/cr05/2026-09-26-cr05-ORCA3-02-files/results/terminal-collars-and-occupancy.md).
- [REX1 verification, prior mapping and pruning](../../../coordination/rounds/cr05/2026-09-26-cr05-REX1-02-rev.md), source cutoff `7762f9bd`; canonical draft intake `8af14818`.
