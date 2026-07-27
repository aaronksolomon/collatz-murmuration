# IA Live Symbol Coverage Matrix

Date: 2026-07-26

Status: complete coverage classification for all 62 live source results; theorem-text migration has not begun

## Purpose

This audit closes the symbol-review coverage gate without treating every proof-local index as a canonical object. Its machine-readable authority is [`canonical-live-symbol-coverage.csv`](./canonical-live-symbol-coverage.csv), whose rows are in the exact order of [`canonical-child-topology.csv`](./canonical-child-topology.csv).

Each live source result has one row. Every persistent object used by that result is assigned through a global bundle or an explicit family-local entry. Remaining names are classified as theorem-local or explicit expressions. Historical source aliases are recorded only to prevent accidental promotion; they are not additions to the live namespace.

## Disposition Classes

| Code | Meaning |
|---|---|
| `G` | Global canonical object defined in `proposed-live-canonical-symbols.md` and reusable across live families |
| `F` | Family-local object defined only inside its owning canonical family |
| `T/E` | Theorem-local abbreviation, proof variable, or direct expression that receives no persistent canonical name |
| `H` | Historical source alias excluded from live migration |

The matrix never promotes an object merely because it appears in one theorem. Ordinary summation indices, quantified integers, temporary sets, and proof-only coefficients belong to `T/E` even when they are displayed.

## Global Bundle Dictionary

The `global_bundles` column uses the following closed dictionary. A row imports only the members of a bundle that occur in that source result.

| Bundle | Proposal coverage | Persistent objects |
|---|---|---|
| `G0` | Coordinate, residue, and row conventions | fixed indices $j,t,r,s,i,h,p,e$; $[x]_m$; $\operatorname{cent}_m$; $(n,u,z)$; $d,n_0,u_0,z_0$; $D,\mathsf U,\mathsf V,D_{\mathrm{red}},D_{\mathrm{cof}}$; $\lambda_3,\varepsilon_{n,u},\Lambda_{n,u},\bar\varepsilon_{n,u}$ |
| `G1` | Words, physical coordinates, gaps, lifts, carries, and translation numerators | $w,[w]$; $\mathbf g$; $j_t$ and $R_j,X_j$ when physically indexed; $\upsilon_j$; $\kappa_j,\widehat\kappa_t$; $\rho(w),\rho_j(w),\rho(L),\rho_i(\mathbf g)$ |
| `G2` | Bridge geometry | $L,a,L_r^{\mathrm K},L^{[s]}$; $\operatorname{ht}(L)$; $\operatorname{Jump}_{\mathrm K}^{\mathrm{lin}}(L)$; $\operatorname{plat}_{\mathrm K}(L)$; $v_r(L),\mathcal V_L$; $\operatorname{Lat}(L)$; $\omega_t$; $\Delta_{\mathrm{mech}}^{\mathrm{root}}$; direct $\operatorname{diag}(2^L)$ |
| `G3` | Ambient algebra, transforms, forward transfers, and obstruction classes | $\mathscr K_d,\Psi_d,\mathscr K_1,\mathscr K_{n,u}$; $f_d,f_1,P_2$; the typed $\mathsf A$ transfer family; $\mathfrak o(w),\mathfrak c(w)$ |
| `G4` | Green and boundary architecture | $\mathsf G_a^{\mathrm{br}}$; $\partial^{\mathrm K},Q_L^{\mathrm K}$; $\partial_0^{\mathrm{sh}},\partial_1^{\mathrm{sh}}$; $L_J,Q_J^{\mathrm K},\widetilde Q_J^{\mathrm K}$ |
| `G5` | Coprime repayment architecture | $P_3,W^{(2)},W^{(3)}$; $\mathsf G_{f_1}^{(2)},\mathsf G_{P_2}^{(3)}$; $\beta_Q^{(2)},\beta_Q^{(3)}$ and their coefficient vectors; $\operatorname{Res}_2,\operatorname{Res}_3$ |
| `G6` | Prime-local and chord arithmetic | $\gamma,\gamma_{p^e},\overline\gamma_p$; $\langle\overline\gamma_p\rangle$ and its order; $v_{p,e}$; $\operatorname{depth}_p^{\mathrm K}$; $\widetilde\gamma_p^{(2)},\widetilde\gamma_p^{(3)}$; $u_k^{\mathrm{ch}},n_k^{\mathrm{ch}},D_k^{\mathrm{ch}}$ |
| `G7` | Contracted sources, spans, and pins | $\operatorname{Src}(Q),t_i^\star,r_i^\star,\ell_i,z_i,n_i^{\mathrm{sp}},y_i$; the shared matrix $\mathcal C_{\mathrm{span}}$; $\mathcal N_i^{\mathrm{pin}},\mu_i^{\mathrm{pin}},\tau_i^{\mathrm{pin}},\delta_i^{\mathrm{pin}}$ |
| `G8` | Area, cost, support, and complexity statistics | $\operatorname{area},\operatorname{budget},\operatorname{cost}_i^{\mathrm{sp}},\operatorname{cost}_i^{\mathrm{lift}},\operatorname{gap}_0^{\mathrm{pin}},\underline{\operatorname{cost}}_1^{\mathrm{pin}}$; $\operatorname{supp}(Q),\lVert Q\rVert_\infty,\mathcal Z_{\mathrm K},\mathcal Z_{\mathrm{dual}},\ell_\circ,\mathcal M$ |
| `G9` | Mechanical and imported row bounds | $m_{\mathrm{mech}}(n,u),\rho_{\mathrm{mech}}(n,u),\overline X_{\mathrm{orb}}(n,u),X_{\mathrm{known}}$ |

## Family-Local Dictionary

| Code | Scope | Objects |
|---|---|---|
| `F1` | IA-R1 | $\operatorname{Mon}(w)$ only if repeated; otherwise display its triangular matrix |
| `F2` | IA-R2 | $\operatorname{Laur}(L;Y)$ only if repeated; $\operatorname{Cyl}(W)=(\operatorname{ent}(W),\operatorname{end}(W))$ only in RBN-R1; the lifted determinant-height identity remains explicit |
| `F3` | IA-R3 | $W_{\mathrm{in}},W_{\mathrm{out}},W$; normalized sheet potentials and their invariant carry $\mathbf c^{\mathrm{sh}}$; $\chi_{\mathrm{sh}}(L^{[s]})$ |
| `F6` | IA-R6 | the contracted adjugate numerator vector and $\Theta_0^{\mathrm{span}}$ only where the prime-depth elimination is active |

## Coverage Result

The matrix contains exactly 62 distinct live source labels:

```math
2+32+9+5+3+5+5+1=62.
```

They cover the six closed `IA-R*` families that have addressable children, the two new live families, and the external-cycle-length standalone result. No `IAH` result occurs in the matrix.

The audit found one stale scope assignment rather than a new base-symbol need. The contracted matrix $\mathcal C_{\mathrm{span}}$ is used as the determinant/Smith interface in IA-R5 and again in the prime-depth obstruction of IA-R6, so it is a shared global object. Its adjugate numerator vector and $\Theta_0^{\mathrm{span}}$ remain IA-R6-local. The other omissions exposed by the second review were already repaired before this matrix was closed: $\mathscr K_d$, $\Psi_d$, $\mathfrak o(w)$, $\mathfrak c(w)$, $\kappa_j$, $\widehat\kappa_t$, and the RBN-R1-local exact cylinder pair.

## Boundary Of This Audit

This matrix classifies notation scope; it does not perform theorem migration. Exact equation labels, source-to-canonical replacement strings, and rendered-reference checks remain later migration work. A source alias listed under `historical_only` may remain in its existing results file until that separate migration begins.
