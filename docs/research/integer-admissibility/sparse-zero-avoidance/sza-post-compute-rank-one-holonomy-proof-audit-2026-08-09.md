# SZA Post-Compute Rank-One Holonomy Proof Audit

Date: 2026-08-09

Status: complete; exact claims promoted as `SZA-R13`--`SZA-R16`; proposed
penultimate connector remains open

## 1. Audit Target And Provenance

This audit checks the post-Spikes-G--I theory return preserved byte-for-byte
as
[`post-compute-rank-one-holonomy-theory-return-2026-08-09.txt`](./snapshots/post-compute-rank-one-holonomy-theory-return-2026-08-09.txt).
The attachment and snapshot have SHA-256

```text
a0b3c207263d6ba1739a2794a5bf0933644a07d3bde5889822eba2e9b6ec545f
```

The audit uses `SZA-R7`, `SZA-R9`, `SZA-R11`, `CTF-R3`, `CTF-R3b`,
`CTF-R15a`, the exact rank distribution in State Packet 12, and the completed
G--I compute reports. The focused verification is
[`test_sza_post_compute_holonomy.py`](../../../../tests/test_sza_post_compute_holonomy.py).

## 2. Claim Disposition

| Received claim | Disposition | Audited scope |
|---|---|---|
| Exact canonical-cube multiplicity and inverse partition | **Proved** | `SZA-R13.1`--`R13.3`. |
| Exponential mean overlap at Collatz density | **Proved** | `SZA-R13.4`--`R13.6`; rules out bounded overlap for the complete canonical family. |
| Dual-seam frequency parameterization and bounded certificate count | **Proved** | `SZA-R14`; nonzero frequencies, fixed height, typed complement/seam bounds. |
| Proper-window congruences reduce from one global class | **Proved** | `SZA-R15.1`--`R15.3`. Root residue classes cannot be mutually incompatible. |
| Maximal all-window modulus and one-dimensional lift equation | **Proved** | `SZA-R15.4`--`R15.10`. |
| Ordinal $19{,}468$ has normalized window holonomy $4$ | **Verified finite certificate** | Included as compute support, not a standalone empirical or theoretical result. |
| Crossed two-arc concentration | **Proved** | `SZA-R16.1`--`R16.9`. |
| At most two exceptional roots | **Corrected and proved** | Requires $r\ge4$; rank three has three pairwise-overlapping adjacent pairs. |
| Conditional top-rank bound $r\le6$ | **Proved conditional** | Requires the imported positive-cycle bounds and, at every root, a positive common all-window candidate and rational closed amplitude both under the CTF cap, with nonzero holonomy. |
| Rank-five/rank-six height floors | **Proved conditional** | Exact constants replace the received $O(1)$. |
| Penultimate all-window connector | **Open** | Adopted as the next local direction; no theorem status. |
| APS seam, omitted-edge defect, and window scalar are literally one local coordinate | **Not promoted in that broad form** | `SZA-R11` and `SZA-R15` prove the unit/gcd relation needed here; a presentation-by-presentation APS identification was not supplied. |

## 3. Canonical-Cube Incidence Audit

For a legal vertex $V$, put

```math
\mathcal R(V)
:=
\{t\in\{1,\ldots,u-1\}:V_t>0,\ g_t(V)>0\}.
```

If $V=L+\mathbf1_S$ belongs to the canonical cube at $L$, then every
$t\in S$ has $V_t>0$. Moreover,

```math
g_t(V)=g_t(L)+\mathbf1_S(t)-\mathbf1_S(t+1)>0:
```

if $t+1\notin S$, the $t$ toggle contributes one; if $t+1\in S$, its
admissibility gives $g_t(L)>0$. Thus $S\subseteq\mathcal R(V)$.

Conversely, for $S\subseteq\mathcal R(V)$ and $L=V-\mathbf1_S$,

```math
g_t(L)=g_t(V)-\mathbf1_S(t)+\mathbf1_S(t+1)\ge0.
```

If $t\in S$, then

```math
g_{t-1}(L)
=g_{t-1}(V)-\mathbf1_S(t-1)+1>0,
```

so $t\in\mathcal A(L)$. Hence the containing bases are exactly
$V-\mathbf1_S$, $S\subseteq\mathcal R(V)$. This proves the multiplicity and
inverse-partition identities. Exhaustive checks passed on rows $(8,5)$,
$(11,7)$, and $(13,8)$ in $(n,u)$ coordinates.

The exact rank distribution gives the incidence sum. With
$\delta/n\to\rho$ and $u/n\to\theta$, the exponent of the weighted summand
is

```math
f_\theta(\rho)
=\theta H_2(\rho/\theta)
+(1-\theta)H_2(\rho/(1-\theta))
+\rho.
```

Its unique interior maximizer solves

```math
2(\theta-\rho)(1-\theta-\rho)=\rho^2,
```

hence $\rho=1-\sqrt{1-2\theta(1-\theta)}$. Subtracting the legal-language
entropy $H_2(\theta)$ and setting $\theta=1/\log_2 3$ gives
$\kappa_{\mathrm{cube}}=0.2512270195\ldots$. The focused numerical check
reproduced both the saddle and exponent to $5\times10^{-11}$ absolute error.

## 4. Dual-Seam Audit

`SZA-R9.5` and
$R_p^{(k_H)}\equiv k_H\omega_p\pmod D$ give

```math
k\equiv2^H3^\ell h_I^\vee\omega_p^{-1}\pmod D.
```

`SZA-R9.7` gives the received complement-length bound directly. For a
nonzero frequency the seam is nonzero, so fixed $H$, $p$, complement length
$s$, and signed $h_I^\vee$ determine at most one frequency. There are at most
$u(S+1)(2K)$ such certificates when $0\le s\le S\le u$ and
$0<|h_I^\vee|\le K$. The desired inverse implication from a large Fourier
contribution to such a certificate remains open.

## 5. Window-Collapse And Lift Audit

Root the full affine circuit at $i$. Reducing the full source $Q_i$ modulo a
forward dyadic block gives its forward source, while reducing after
multiplication by the appropriate unit modulo a backward ternary block gives
its backward source. The two `CTF-R3a` congruences are therefore precisely

```math
Dx\equiv Q_i\pmod{2^{P_i^+(b)}},
\qquad
Dx\equiv Q_i\pmod{3^{D_i^-(a)}}.
```

Coprimality yields

```math
Dx-Q_i\equiv0\pmod{M_i(a,b)}.
```

Thus every proper window is a reduction of the same root class. This removes
incompatible root-amplitude congruences as a possible mechanism; interval,
cap, positivity, reconstructed-chart, and complementary-defect conflicts
remain possible.

Taking the largest forward and backward radii separately in the least common
multiple gives

```math
\mathcal M_i
=2^{n-p_{i-2}-p_{i-1}}3^{u-d_i-d_{i+1}}.
```

Since $\gcd(D,\mathcal M_i)=1$, division by $\mathcal M_i$ preserves the gcd
with $D$. Writing the least representative $r_i$ of the common class gives
the exact affine lift

```math
Dx_i-Q_i=\mathcal M_i(h_i^{(0)}+Dk).
```

For ordinal $19{,}468$, the focused check recovered the three moduli
$2^3 3^5$, $2^6 3^5$, and $2^3 3^{13}$, their least common multiple
$102{,}036{,}672$, common representative $251$, holonomy $408{,}146{,}688$,
and normalized scalar $4$.

## 6. Crossed-Pair And Rank Audit

The crossed weights satisfy $\sum_jw_j^\times=2n-\varepsilon$ and give the
maximal modulus identity directly. If two exceptional adjacent pairs each
carry at least $S-\log_2Y$ and $\log_2Y<S/2$, they must intersect. For
$r\ge4$, a pairwise-intersecting family of cyclic adjacent pairs has size at
most two. For $r=3$, all three adjacent pairs intersect pairwise, so the
received unqualified count is false. When two pairs intersect, inclusion and
exclusion force their shared crossed weight to be at least
$S-2\log_2Y$.

If $x_i,Q_i/D\in(0,Y]$ and the holonomy is nonzero, then

```math
\mathcal M_i\le|Dx_i-Q_i|<DY.
```

Substitution of $D=2^{n-\varepsilon}(2^\varepsilon-1)$ proves the crossed-pair
lower bound and its cyclic sum. The CTF cap gives

```math
B_{n,u,H}^{\mathrm{hol}}
=H-1+
\log_2\frac{\sum_{j=0}^{u-1}2^{j\varepsilon/u}}
{3(2^{1/u}-1)},
```

and $\sum_j2^{j\varepsilon/u}\le u2^\varepsilon$ together with
$2^{1/u}-1>(\log2)/u$ proves the uniform upper bound.

For a hypothetical nontrivial positive cycle, the imported verified basin and
minimum-state inequality give

```math
0<\frac\varepsilon u
<\log_2\left(1+\frac{2^{-71}}3\right)
<\frac{2^{-71}}{3\log2},
```

while `IA-R9.0` gives $u>1.375\times10^{11}$. If $r\ge7$, `CTF-R3` gives
$H-1\le z-r$, so the rank inequality would require a negative value of

```math
(7-4\log_2 3)u+49-14\log_2u
+7\log_2(3\log2)-9\varepsilon.
```

At the first admissible integer $u=137{,}500{,}000{,}001$, its lower bound is
$90{,}770{,}624{,}142.4$, and its derivative remains positive. This is a
contradiction, proving $r\le6$ under the displayed all-root connector
hypotheses. The exact $r=6$ and $r=5$ height floors follow by solving the same
strict inequality for $B_{n,u,H}^{\mathrm{hol}}$ and using its cap bound.

## 7. Verification

Command:

```text
uv run pytest tests/test_sza_post_compute_holonomy.py -v
```

Outcome: `6 passed`.

No full test suite was run.

## 8. Open Boundary

The computation does not supply a terminal hit, a penultimate collision
state, or an all-root positive common-window connector. The conditional
rank-six theorem therefore does not yet apply to a height-minimal terminal
tower. The next local analytic debt is exactly that connector. If it holds,
the surviving nonzero-holonomy parent problem enters bounded top rank; if it
fails, the zero-component branch must be converted into a proper correction
or lower-height legal component.
