# Integer Admissibility Canonical Symbol Glossary

Date: 2026-07-25

Status: draft canonical symbol inventory; collision set reopened for distinct-base evaluation; final theorem numbers remain unassigned

This glossary governs new theorem-facing prose in `ia-canonical-results.md`. It is a canonical-meaning registry, not a provenance record. Historical aliases remain in [`symbol-glossary.md`](../symbol-glossary.md), source files, and the consolidation crosswalk.

Every symbol in the planned canonical spine must be either:

1. reserved below for one persistent meaning;
2. an explicitly scoped variant of a reserved symbol; or
3. a theorem-local variable defined in the statement where it occurs.

A symbol absent from this glossary is not thereby available for a new persistent meaning. Check the project-wide glossary first.

## Coordinate Order

The canonical coordinate order is

```math
\text{physical phase}
\longrightarrow
\text{odd phase}
\longrightarrow
\text{temporal bridge order}
\longrightarrow
\text{Knight or sheet order}.
```

Decorations are retained only when they distinguish coordinate realizations of the same kind of object, such as Knight-order height $H_r^{\mathrm K}$, sheet carry $c_j^{\mathrm{sh}}$, or the contracted-span numerator $\mathbf N^{\mathrm{span}}$. Unrelated objects do not become distinct merely by receiving semantic superscripts; they receive different base symbols or descriptive operators. No cyclic reversal, rerooting, or coordinate permutation is implicit.

## Shared Row, Word, And Cycle Scope

These definitions precede every result family.

| Symbol | Canonical meaning | Scope and coordinate | First defining family |
|---|---|---|---|
| $(n,u)$ | Row with length $n$ and one-count $u$ | Ordered rooted binary words; rotations remain distinct | Shared scope |
| $z$ | Zero-step count $n-u$ | Row scalar; never a gap vector | Shared scope |
| $d,n_0,u_0,z_0$ | Reduced-row data with $(n,u,z)=d(n_0,u_0,z_0)$ | Sheet decomposition | Shared scope |
| $D$ | Row denominator $2^n-3^u$ | Positive throughout the canonical IA domain | Shared scope |
| $\mathsf U,\mathsf V$ | Reduced powers $2^{n_0},3^{u_0}$ | Noncoprime sheet coordinates | Shared scope |
| $D_0,S_d$ | Reduced determinant $\mathsf U-\mathsf V$ and cofactor $D/D_0$ | Noncoprime sheet coordinates | Shared scope |
| $\lambda_3$ | Critical slope $\log_2 3$ | Row arithmetic | Shared scope |
| $\Lambda_{n,u}$ | Expansion ratio $2^n/3^u$ | Row arithmetic; never the logarithmic form | Shared scope |
| $\mathcal L_{n,u}$ | Logarithmic separation $n\log2-u\log3=\log\Lambda_{n,u}$ | Linear-form estimates | Shared scope |
| $\varepsilon_{n,u}$ | Total row excess $n-u\lambda_3$ | Row arithmetic | Shared scope |
| $\bar\varepsilon_{n,u}$ | Normalized excess $n/u-\lambda_3$ | Direct row-floor bounds | Direct row-floor family |
| $w$ | Rooted parity word | Physical or explicitly declared block coordinate | Shared scope |
| $[w]$ | Necklace of $w$ | Rotation class; never an obstruction class | Shared scope |
| $\boldsymbol\gamma=(\gamma_t)_t$ | Odd-step zero-gap word | Odd-phase temporal order | IA-R2 |
| $\rho(w),\rho_j(w)$ | Translation numerator and its phase-$j$ rotation | Physical rooted-word order | IA-R1 |
| $\rho_{\min}([\boldsymbol\gamma])$ | Minimum rooted translation numerator | Rotation invariant | IA-R2 |
| $x_{\mathrm{cyc}},X_j$ | Selected rational cycle coordinate and phase profile | Physical phase | IA-R1 |

## Stable IA-R1--IA-R6 Core

| Symbol | Canonical meaning | Scope and coordinate | First defining family |
|---|---|---|---|
| $A_w$ | Physical cyclic branch operator | Physical phase | IA-R1 |
| $\mathfrak o(w),\mathfrak c(w)$ | Cyclic obstruction class and invariant carry class | Cokernel of $A_w$; distinct from representatives | IA-R1 |
| $M_w$ | Triangular branch monodromy | Rooted word | IA-R1 |
| $\mathscr K_d$ | Twisted sheet Knight ring | Sheet order | IA-R1 |
| $h$ | Transfer element $2S^cY^{z_0}-3$ | Local only after the Bézout pair $(c,k)$ is fixed | IA-R1 |
| $\Psi_d$ | Temporal-to-sheet unimodular transform | Temporal bridge order to sheet order | IA-R1 |
| $\mathscr K_{n,u}$ | Coprime Knight quotient | Coprime Knight order | IA-R1 |
| $\mathcal B_{\boldsymbol\gamma}$ | Odd-phase physical operator | Odd-phase temporal order | IA-R1 |
| $L=(L_t)$ | Legal canonical bridge height vector | Temporal bridge order | IA-R2 |
| $a=(a_t)$ | Mechanical increment word | Odd-phase temporal order | IA-R2 |
| $\mathcal G_a$ | Mechanical odd-phase Green operator | Temporal bridge order | IA-R2 |
| $D_L,\Lambda_L$ | Diagonal bridge gauge and weighted bridge lattice | Bridge-gauge interface | IA-R2 |
| $\mathfrak h_t$ | Lifted determinant height $nt-uj_t$ | Temporal bridge order | IA-R2 |
| $H_r^{\mathrm K}(L)$ | Knight-order bridge height | Knight order; superscript required | IA-R2 |
| $K(L),M(L)$ | Knight plateau rank and maximum bridge height | Knight order | IA-R2 |
| $\partial_d$ | Split sheet boundary | Sheet order | IA-R2 |
| $Q_L^\partial,\mathcal V_L$ | Canonical boundary polynomial and dense bridge representative | Knight polynomial order | IA-R2 |
| $\mathcal P_L(Y)$ | Coprime Knight Laurent section | Coprime Knight order | IA-R2 |
| $\mathcal T_d$ | Outer sheet-transfer operator | Sheet index order | IA-R3 |
| $\mathbf r^{\mathrm{sh}},c_j^{\mathrm{sh}}$ | Integral sheet potential and sheet carry | Sheet index order; superscript required | IA-R3 |
| $\chi_{\mathrm{sh}}(K)$ | Normalized reduced obstruction code | Reduced-block sheet coordinate | IA-R3 |
| $B_Q,C_Q$ | Dyadic and ternary integral repayment quotients | Polynomial quotient coordinates | IA-R3 |
| $W_2,W_3$ | Repayment Green inverses | Polynomial quotient coordinates | IA-R3 |
| $Q_J$ | Legal cap endpoint circuit | Declared legal cap $J$ | IA-R3 |
| $R_2(Q),R_3(Q)$ | Dyadic and ternary resultant norms | Polynomial arithmetic | IA-R3 |
| $\mathcal C_{\mathrm{span}}(L)$ | Contracted span matrix | Contracted source order | IA-R5 |
| $s_i,m_i,\nu_i,\alpha_i,y_i$ | Contracted span position, temporal length, zero count, binary exponent, and amplitude | Contracted source order | IA-R5 |
| $\sigma_i$ | Span-start Knight exponent | Contracted source order to Knight order | IA-R5 |
| $\mathbf N^{\mathrm{span}},\Theta_0^{\mathrm{span}}$ | Span numerator vector and scalar obstruction | Contracted span circuit | IA-R5 |
| $\mu_i$ | CRT-minimal positive span amplitude | Contracted source order | IA-R5 |
| $\mathcal N_i^{\mathrm{pin}},t_i,d_i^{\mathrm{pin}}$ | Pin modulus, lift correction, and pin defect | Contracted source order | IA-R5 |
| $\Phi_i^{\mathrm{span}},W_i^{\mathrm{lift}}$ | Oriented span cost and pin-lift cost | Contracted source order | IA-R5 |
| $\mathfrak G_0,\mathfrak L_1^{\mathrm{pin}}$ | Actual pin-base gap and first-lift lower bound | Span-pin budget | IA-R5 |
| $j_k^{\mathrm{ch}},N_k^{\mathrm{ch}},\mathfrak D_k$ | Knight-chord step, exponent, and determinant | Coprime Knight order; the fraktur determinant is distinct from row denominator $D$ | IA-R6 |
| $G_D(Q)$ | Distinguished repayment gcd | Prime-local repayment | IA-R6 |
| $d_p$ | Distinguished Knight depth at $p$ | Prime-local repayment; never a position | IA-R6 |
| $a_p,b_p$ | Capped dyadic and ternary resultant depths | Prime-local repayment | IA-R6 |
| $\mathsf K_p,o_p^{\mathrm K}$ | Knight subgroup and its order | Finite-field Knight coordinate | IA-R6 |
| $\overline\gamma_p$ | Knight unit modulo $p$ | Finite-field Knight coordinate | IA-R6 |

IA-R4 introduces no additional persistent symbols: its generic cyclic coefficients, CRT residues, digit corrections, intervals, and finite-window bounds are theorem-local roles governed by the local-role table below.

## New Families And Standalone Results

The family keys remain unnumbered. They are the stable semantic owners until final `IA-R*` assignment.

| Symbol | Canonical meaning | Scope and coordinate | First defining family |
|---|---|---|---|
| $M(n,u)$ | Fixed-row minimax ceiling | All rooted words on row $(n,u)$ | `new-family:direct-row-floor-bounds` |
| $M_{u,z}$ | Mechanical trough numerator $Dm_A$ | Canonical AB root | `new-family:direct-row-floor-bounds` |
| $m(w),m_A$ | Word floor and AB mechanical floor | Physical phase profile | `new-family:direct-row-floor-bounds` |
| $X_{\mathrm{known}}$ | Imported verified-basin ceiling | External finite verification interface | `new-standalone:external-cycle-length-bound` |
| $\mathcal C(W)=(\operatorname{ent}(W),\operatorname{end}(W))$ | Mixed-radix cylinder pair | Binary entrance and ternary endpoint coordinates | `new-family:rho-cylinder-christoffel` |
| $\Xi(U,V)$ | Cross-determinant prefix numerator | Contact factorization | `new-family:rho-cylinder-christoffel` |
| $\Omega(U,V)$ | Ordered fixed-point cross determinant | Ordered Christoffel word pair | `new-family:rho-cylinder-christoffel` |
| $\eta_e^{\mathrm{band}}$ | First-loss band representative | Dyadic arithmetic band | `new-family:rho-cylinder-christoffel` |
| $\chi_B,C_B$ | Mechanical Hensel carry quotient and continuation length | Binary cylinder depth $B$ | `new-family:rho-cylinder-christoffel` |
| $\mathscr E(U;R)$ | Partial closure budget | Declared prefix $U$ and entrance $R$ | `new-family:rho-cylinder-christoffel` |
| $\operatorname{wall}(j)$ | Mechanical wall/support position $\lfloor jn/u\rfloor$ | Sturmian support order | `new-family:sturmian-determinant` |
| $\mathfrak g_j$ | Mechanical support gap $\operatorname{wall}(j+1)-\operatorname{wall}(j)$ | Sturmian support order | `new-family:sturmian-determinant` |
| $U_{\mathrm{par}}/V_{\mathrm{par}}$ | Determinant parent | Parent-anchor coordinate | `new-family:sturmian-determinant` |
| $\delta_\lambda$ | Local Farey slope gap | Declared rational approximation | `new-family:sturmian-determinant` |
| $h_A(t),h_A^0(t),h_A^{\mathrm{cmp}}(t)$ | AB height, baseline clearance, and comparison height | Physical phase | `new-family:sturmian-determinant` |
| $\varsigma_t$ | Centered-damage profile mismatch | Physical phase | `new-family:centered-damage-reset` |
| $G_A^-(w)$ | Centered AB defect | Physical phase profile | `new-family:centered-damage-reset` |
| $\operatorname{val}(i)$ | Physical phase of the $i$th run-skeleton valley | Run order to physical phase | `new-family:run-skeleton-endpoint-clearance` |
| $\psi_i$ | Shifted positive valley coordinate | Run order | `new-family:run-skeleton-endpoint-clearance` |
| $\Gamma_i,\mathfrak s_i$ | Run-pair multiplier and additive source | Run order | `new-family:run-skeleton-endpoint-clearance` |
| $\widehat\Gamma_t,\widehat{\mathfrak s}_t$ | Reindexed run multiplier and source | Same run objects after rooting at the declared cut | `new-family:run-skeleton-endpoint-clearance` |
| $s_Q,H_Q$ | Circuit support and coefficient height | Reduced repayment polynomial | `new-family:boundary-complexity-exclusion` |
| $\ell_3(Q),\ell_2(Q)$ | Repayment zero spans | Knight and dual polynomial order respectively | `new-family:boundary-complexity-exclusion` |
| $\mathcal M(P)$ | Multiplicative Mahler measure | Polynomial arithmetic | `new-family:boundary-complexity-exclusion` |
| $I_p,W_p$ | Centered selector active cell and width | Selector phase $p$ | `new-family:selector-terminal-arithmetic` |
| $\mathcal M_p$ | Selector harmful-middle interval | Selector phase $p$ | `new-family:selector-terminal-arithmetic` |
| $\Pi_p$ | Selector odd modulus $3^{o_p}$ | Selector phase $p$ | `new-family:selector-terminal-arithmetic` |
| $r_Q,\tau_p$ | Selector residue and backward offset | Selector phase $p$ | `new-family:selector-terminal-arithmetic` |
| $\eta_m,\eta_m^\pm$ | Unsigned and signed terminal residues | Dyadic terminal depth $m$ | `new-family:selector-terminal-arithmetic` |
| $a_t^{\mathrm{tr}},b_t^{\mathrm{tr}}$ | Selector transport coefficients | Selector transport order | `new-family:selector-terminal-arithmetic` |

The architectural standalones `new-standalone:universal-loss-bound-counterfamily` and `new-standalone:span-pin-counterexample-certificate` introduce no persistent symbols. Their exact quantified families and certificate fields remain theorem-local.

## Explicitly Local Roles

The following symbols may recur only after a statement defines their local role. Their reuse does not create a canonical identity.

| Local symbols | Permitted roles | Required qualification |
|---|---|---|
| $i,j,k,r,s,t,p,q$ | Indices, phases, residues, or local integers | State the index set or modulus |
| $A_i,B_i,A,B,C$ | Generic cyclic coefficients, products, or a local matrix | Do not identify them with $A_w$, mechanical numerators, or a canonical family object |
| $P,Q,U,V,W$ | Local polynomials, words, products, or potentials | Use the decorated canonical forms when the object persists beyond one statement |
| $x,y,v,\mathbf q,\boldsymbol\delta$ | Local coordinates, solutions, sources, or defects | Declare coordinate order |
| $\alpha,\beta,\epsilon,\eta,\kappa,\mu,\nu$ | Local constants or proof parameters | Bare $\epsilon$ is never row excess; bare $\kappa$ is never a persistent carry family |
| $I,J,E$ | Local intervals, cap sets, or sheet subsets | Define endpoints or ambient set |
| $L,M,N,H,K$ | Local bounds or finite parameters | Never replace $\mathcal L_{n,u}$, $M(L)$, $M(n,u)$, $H_r^{\mathrm K}$, or $K(L)$ |
| $\operatorname{tquo}(j)$ | Triangular parity-cylinder quotient | The descriptive operator is required in canonical prose |
| $R_j$ | Least binary cylinder residue of a rooted word | A phase-indexed instance of the entrance-residue family; do not use for generic responses |

## Provisional Collision Resolutions

The authoritative active evaluation is [`canonical-symbol-collision-audit.md`](./canonical-results-consolidation/canonical-symbol-collision-audit.md). The table below is provisional and must be replaced from that audit before this glossary is marked complete.

| Collision | Canonical resolution |
|---|---|
| Bare $\lambda$ used for $\log_2 3$, $2^n/3^u$, and local affine factors | Use $\lambda_3$, $\Lambda_{n,u}$, and an explicitly local decorated factor respectively. |
| Bare $\Lambda$ used for the row ratio and logarithmic form | Use $\Lambda_{n,u}$ for the ratio and $\mathcal L_{n,u}$ for its logarithm. |
| $\epsilon$ or $\varepsilon$ used for normalized and total row excess | Use $\varepsilon_{n,u}$ for total excess, $\bar\varepsilon_{n,u}$ for normalized excess, and $\epsilon$ only locally. |
| $\gamma$ used as a scalar Knight unit, a zero-gap vector, and a run multiplier | Use scalar $\gamma$ only after a coprime Bézout definition, bold $\boldsymbol\gamma$ for the zero-gap word, and capital $\Gamma_i$ or $\widehat\Gamma_t$ for run multipliers. These are different base glyphs, not superscript variants. |
| $q_j$ used for a mechanical support position, run valley, triangular quotient, and local comparison coordinate | Use $\operatorname{wall}(j)$, $\operatorname{val}(i)$, and $\operatorname{tquo}(j)$. Comparison coordinates remain theorem-local and must use another letter when one of these objects occurs. |
| $H$ used for Knight height, cylinder endpoint, run source, and local caps | Retain $H_r^{\mathrm K}$ only because it is explicitly the bridge height in Knight coordinates; use $\operatorname{end}(W)$ for cylinder endpoints and $\mathfrak s_i$ for run sources. Bare $H$ is local only. |
| $M$ used for bridge height, row minimax, trough numerator, orbit ceiling, and Mahler measure | Use $M(L)$, $M(n,u)$, $M_{u,z}$, $M_{n,u}^{\mathrm{orb}}$, and $\mathcal M(P)$. |
| $A_i$ used for a mechanical rooted numerator, contracted exponent, and generic circuit coefficient | The canonical mechanical numerator retains $A_i$ only in its defining family; contracted exponents use $\alpha_i$; generic $A_i$ is explicitly local. |
| $C$ used for the Collatz map, a cyclic matrix, cylinder continuation, and atlas cells | Use $T$ for branch maps, local $C$ only inside a statement, $C_B$ for continuation, and $\mathcal C_i$ for atlas cells. |
| $D$ used for the row denominator and chord or local determinants | Reserve $D$ for $2^n-3^u$; use $\mathfrak D_k$ for the canonical chord determinant and another locally defined glyph for unrelated determinants. |
| $d_p$ used for mechanical positions and prime depth | Use $\operatorname{pos}(p)$ or $\operatorname{wall}(p)$ for positions and reserve $d_p$ for distinguished Knight depth. |
| $R$ and $H$ used for cylinder residues and endpoints beside unrelated responses and heights | Use $\operatorname{ent}(W)$ and $\operatorname{end}(W)$ for the persistent cylinder pair. Retain phase-indexed $R_j$ only as an established instance of the same entrance-residue concept. |
| $\rho$ used for translation numerators and a per-step expansion ratio | Reserve $\rho$ for translation numerators; use $\Lambda_{n,u}^{1/u}$ for per-step expansion. |
| $L$ used for a bridge, lattice, logarithmic separation, and local interval length | Use $L$ for the declared bridge, $\Lambda_L$ for its lattice, $\mathcal L_{n,u}$ for logarithmic separation, and decorate local lengths when ambiguity is possible. |

## Admission Rule

Before a final theorem or decimal child is numbered:

1. every persistent symbol in its statement must occur exactly once in the canonical tables above;
2. every other symbol must be defined locally with its coordinate order or domain;
3. no historical alias may be introduced into canonical prose;
4. a new persistent symbol requires a collision check against both this file and the project-wide glossary, and an unrelated collision must be resolved with a different base glyph or descriptive operator rather than a semantic superscript; and
5. a source theorem whose notation conflicts with this glossary is translated in provenance rather than copied verbatim.

The later equation-label migration and result-numbering pass may change labels, but it must not change these semantic symbol assignments without reopening this audit.
