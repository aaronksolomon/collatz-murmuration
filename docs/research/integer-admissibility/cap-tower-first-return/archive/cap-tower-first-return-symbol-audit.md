# Cap-Tower First-Return Symbol Audit

Date: 2026-07-27

Status: complete for the first `CTF-R1`--`CTF-R4` promotion; wall-return
extension audited 2026-07-27

## Governing Rule

The canonical registry is
[`ia-canonical-symbol-glossary.md`](../ia-canonical-symbol-glossary.md).
Because the cap-tower notation is currently used in one results family only,
new notation remains family-local unless it is an existing canonical object.
No addition to the global canonical glossary is warranted in this promotion.

## Collision And Replacement Table

| Received notation | Disposition | Canonical or CTF notation | Reason |
|---|---|---|---|
| $\mathsf A$ | Replace | $\mathsf A_a^{\mathrm{br}}$ | The canonical transfer operator must retain its bridge and mechanical-increment type. |
| $\Phi(q)$ | Replace | $\operatorname{Char}_a(q)$ | The weighted mechanical character already has canonical notation. |
| $M$ | Replace | $H:=\operatorname{ht}(L)$ | Bridge height is canonically an operator; $H$ is only a theorem-local abbreviation. |
| $d_t=2^{M-L_t}$ | Replace | $v_t^{\mathrm{temp}}(L):=2^{H-L_t}$ | Bare $d$ is the sheet divisor, while $v_r(L)$ is the canonical dyadic bridge profile in Knight order. The superscript makes temporal order explicit. |
| $U$ | Replace | $\eta=(\eta_t)_t$ | This is the positive dense temporal repayment used by IA-R3.35; bare $U$ would visually collide with $\mathsf U=2^{n_0}$. |
| $J_h$ as a temporal layer | Replace | $\mathbf1_{\{L\ge h\}}$ | Canonical $J_h$ denotes the Knight-ordered superlevel support. Direct indicator notation prevents a temporal/Knight type collision. |
| $K_r$ | Replace | $\{t:H-L_t=r\}$ | $K$ has historical plateau-count use and $r$ is the canonical Knight-rank index. The set is short enough to write explicitly. |
| $S_k$ | Replace | $\operatorname{Cap}_k(L)$ | Capital $S$ is the canonical sheet coordinate. `Cap` states the new family-local semantic type. |
| $E^{(h)}=\mathsf A^{-1}s^{(h)}$ | Replace | $\xi^{(h)}$ | $E_j$ has established physical-defect use; $\xi^{(h)}$ is a theorem-local Green response. |
| $e$ | Refine | $e^{\mathrm{top}}:=\mathbf1_{\{L=H\}}$ | The decoration prevents confusion with the prime-power depth index $e$. |
| $b$ | Refine | $b^{\mathrm{top}}$ | This is specifically the IA-R3.42 top-peel boundary debt. |
| $q$ for the combined peel | Refine | $q^{\mathrm{peel}}$ | Lowercase $q_t$ is the general temporal source; the decoration identifies the derived source. |
| $p_i$ for top entrances | Replace | $t_i^{\mathrm{top}}$ | The letter $p$ is reserved for rational primes; $t$ is the canonical temporal phase. |
| $r$ for cap length | Replace | $\ell$ | The letter $r$ is reserved for Knight rank. Here $\ell$ is explicitly local to one cap interval. |
| $Q_i$ for a contracted scalar source | Replace | $q_i^{\mathrm{FR}}$ | Persistent capital $Q$ is reserved for source or boundary polynomials; the first-return source is an integer scalar. |
| $C_h$ | Replace | $\operatorname{comp}_{\mathrm{temp}}(h)$ | The descriptive operator records that components are measured in temporal order, not by ordinary Knight intervals. |
| $C$ for first-return rank | Replace | $m_{\mathrm{top}}$ | A locally declared integer $m$ is permitted and identifies the top-component count. |
| $[S_k]$ | Replace | $[\operatorname{Cap}_k(L)]$ in $\operatorname{coker}\mathsf A_a^{\mathrm{br}}$ | The ambient obstruction group is written explicitly at first use. |

## Accepted Family-Local Symbols

Only the following new names persist within the CTF family:

```math
\operatorname{Cap}_k(L)
:=
\sum_{r=0}^k
2^r\mathbf1_{\{H-L=r\}},
\qquad
0\le k\le H,
```

and

```math
\operatorname{comp}_{\mathrm{temp}}(h)
:=
\text{the number of cyclic temporal components of }\{t:L_t\ge h\}.
```

The first is the weighted source exposed by deleting the superlevel layer
$h=H-k$. The second is a statistic, not a new coordinate system.

All other symbols are canonical imports or theorem-local abbreviations.

## Audit Conclusion

The proposed theory requires no new global base glyph, ring coordinate,
carry family, or Green operator. In particular, reusing $S$, $d$, $J_h$,
$p$, $r$, or capital $Q$ would obscure types already fixed by the canonical
glossary. The CTF results file must use the replacements above from its first
line.

## Wall-Return Extension

The second theory return is preserved at
[`snapshots/cap-tower-wall-assessment-theory-return-2026-07-27.txt`](snapshots/cap-tower-wall-assessment-theory-return-2026-07-27.txt).
Its wall package overlaps the canonical cylinder, loss, and closure-error
families and therefore does not justify new global base symbols.

| Received notation | Disposition | Canonical or CTF notation | Reason |
|---|---|---|---|
| $m_t=\lfloor tn/u\rfloor$ | Replace | $\operatorname{pos}(t)$ | The canonical mechanical one-position operator already records this exponent; $m_i$ is contracted span length in the live IA vocabulary. |
| $\rho_\star$ | Replace | $\rho_{\mathrm{mech}}(n,u)$ | This is exactly the canonical rooted mechanical translation numerator. |
| $\Delta(L)$ | Replace | $\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)$ | The rooted mechanical loss is already canonical and row-parametric. |
| $R(L),H(L)$ | Replace | $\operatorname{ent}(w(L)),\operatorname{end}(w(L))$ | The historical cylinder pair $(R(W),H(W))$ is retired. $H$ is also a CTF-local bridge-height abbreviation. |
| $W(L)=R(L)-H(L)$ | Replace | $\mathfrak e_0(L)$ | This is the selected-root normalized closure error $E_0(L)/2^n$, not a new obstruction coordinate. |
| $\mathcal C(L)$ | Replace | $\operatorname{WallCost}(L)$ if retained locally | Bare $\mathcal C$ has cylinder and contracted-circuit uses. The quantity is equivalently $\rho_{\mathrm{mech}}(n,u)+E_0(L)$. |
| $R_P$ | Replace | $\operatorname{ent}(P)$ | A rooted binary prefix already has a canonical least cylinder entrance. |
| $k_P$ | Replace | $\ell_P^{\mathrm{cyl}}$ | The integer is a prefix-cylinder lift, not the canonical physical carry $\kappa$ or fixed-point lift $\upsilon$. |
| $\Delta_P$ | Refine | $\Delta_{\mathrm{forced}}(P)$ | Promotion requires an exact definition of which bridge cells a physical prefix forces. |
| $\mathcal C_P,S_P$ | Replace | $\operatorname{WallCost}(P),\operatorname{WallSlack}(P)$ | Descriptive operators avoid the overloaded $C/S$ bases. |
| $B_{\mathrm{wall}}$ | Retain family-local | $B_{\mathrm{wall}}(n,u)$ | The row arguments and window meaning should be explicit at first use. |
| $S_k$ for ordered minimum weights | Replace | $\operatorname{MinWt}_\omega(k)$ | $S$ is the sheet coordinate and the received $S_k$ also conflicts with the retired cap-source name. |
| $\Lambda_M$ | Replace | $\operatorname{LossLB}(H;n,u)$ | $\Lambda_{n,u}$ is row expansion and historical $\Lambda_L$ is a bridge lattice; neither is a loss lower bound. |
| $\kappa_{\mathrm{wall}}$ | Replace | $\ell_{\mathrm{wall}}$ | $\kappa$ is reserved for physical carry. |
| $W_s$ | Replace | $\mathfrak e_{\mathrm{red}}^{[s]}$ | The reduced-block wall is again a normalized closure error, with its sheet and reduced-row scope explicit. |
| $L_-,U_+$ | Replace | $x_{\mathrm{in}}^{\mathrm{lb}},x_{\mathrm{out}}^{\mathrm{ub}}$ | Bare $L$ is the legal bridge; descriptive bounds prevent a type collision. |

The generic circuit scalars $A_i,B_i,Q_i,x_i$ and a locally declared prefix
$P$ remain theorem-local. No wall-return symbol is added to the canonical
glossary before the prefix-forced loss and reduced-block root conventions are
formally fixed.
