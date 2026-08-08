# Symbol Glossary

Status: working canonical glossary, started 2026-07-13. Prefer this file for
central symbols in new or revised non-archived research notes and explainers.
Archived documents may use older notation; do not rewrite archived originals
just to match this file.

This glossary is seeded from
`docs/explanations/integer-admissibility-explainer.md` and will need several
cleanup rounds. When introducing a new central symbol, check this file first and
add the symbol here if it is meant to persist beyond local scratch work.

For Integer Admissibility, the completed typed companion registry is
[`integer-admissibility/ia-canonical-symbol-glossary.md`](./integer-admissibility/ia-canonical-symbol-glossary.md),
with statement-level historical and RT/RE dispositions in the
[`Phase D audit`](./integer-admissibility/canonical-results-consolidation/canonical-historical-symbol-translation.md).
Historical source-local symbols listed below do not become global merely
because they appear in that audit.

## Usage Rules

- Reserve central symbols for one canonical meaning across current docs.
- Prefer descriptive operator names or calligraphic sets when a common letter is
  already overloaded.
- Use common variables such as `m`, `n`, `p`, `q`, `r`, `s`, `t`, `i`, `j`,
  `k`, `\alpha`, `\beta`, and `\epsilon` locally unless a document explicitly
  promotes them to a named object.
- Reserve bare $\varepsilon$ for total row excess and
  $\bar\varepsilon$ for normalized slope excess. Use $\epsilon$ only for a
  locally defined clearance, tolerance, or statistical parameter.
- Keep historical notation visible in cross-reference tables, but do not extend
  it into new canonical prose.
- For research notes under `docs/research/`, follow the math-formatting rules in
  `AGENTS.md`: `$...$` inline math and fenced ` ```math ``` ` display blocks.

## Reserved Central Symbols

| Symbol | Canonical meaning | Scope | Notes |
|---|---|---|---|
| $(n,u)$ | Row | Cycle rows | Set of all ordered length-$n$ binary words with exactly $u$ ones; rotations remain distinct. |
| $z$ | Zero-step count | Cycle rows | $z=n-u$.  Do not reuse for a gap vector. |
| $D$ | Row denominator | Cycle equation | $D=2^n-3^u$; positive iff $u/n<1/\log_2 3$. |
| $\lambda_3$ | Critical Collatz slope | Cycle bounds | $\lambda_3=\log_2 3$.  Replaces ambiguous bare $\lambda$ in new cycle-bound prose. |
| $\Lambda_{n,u}$ | Row expansion ratio | IA / RLL | $\Lambda_{n,u}=2^n/3^u$.  Positive-denominator rows have $\Lambda_{n,u}>1$. |
| $\mathcal L_{n,u}$ | Logarithmic row separation | IA / linear forms | $\mathcal L_{n,u}=n\log2-u\log3=\log\Lambda_{n,u}$. Use $\mathcal L$ after fixing the row; do not use bare $\Lambda$ for this linear form. |
| $\varepsilon_{n,u}$ | Total row excess | Cycle bounds / IA | $n-u\lambda_3=\log_2\Lambda_{n,u}$. Bare $\varepsilon$ may be used after the row is fixed; the functional form $\varepsilon(n,u)$ is acceptable when the row arguments vary inside a theorem. |
| $\bar\varepsilon_{n,u}$ | Normalized slope excess | Cycle bounds | $n/u-\lambda_3=\varepsilon_{n,u}/u$. This is the exponent in the direct AB envelope $1/[3(2^{\bar\varepsilon_{n,u}}-1)]$; $\bar\varepsilon(n,u)$ is the accepted functional form. |
| $X_{\mathrm{known}}$ | Available verified-basin ceiling | Cycle exclusion | Largest imported starting-value threshold used by this repo; currently $X_{\mathrm{known}}=2^{71}$ from Barina. |
| $X_{\mathrm{IA}}$ | IA-required basin interface | IA strategy | Starting-value cutoff sufficient for the eventual IA obstruction. The primary target is currently $X_{\mathrm{IA}}=X_{\mathrm{known}}=2^{71}$; a smaller proved cutoff would be an optional strengthening. |
| $N_0$ | Uniform-obstruction onset | IA strategy | Optional threshold beyond which a proved algebraic obstruction applies. Do not posit a scale in advance; introduce it only if the theorem naturally begins above the imported cycle domain. |
| $\Delta_{\mathrm{rot}}$ | Root-competition loss | Canonical AB-rooted IA | $F_{r_{\mathrm{AB}}}-\rho_{\min}([\boldsymbol\gamma])\ge0$; the nonnegative complement to canonical rooted AB loss in the full minimum-coordinate loss. |
| $\boldsymbol\gamma=(\gamma_t)_t$ | Odd-step zero-gap word | AB minimax / constrained $\rho$ / RLL | $\gamma_t$ is the number of zero steps following odd step $t$. Historical results may use $g=(g_t)_t$; $g_j$ is now reserved for the closure gap. The bold vector is distinct from the scalar Knight unit $\gamma$. |
| $\mathscr H_j$ | Descent-compressed source | Signed cycle gaps | Brox's positive source rooted at the $j$th positive-gap site, defined locally by NDC-R10. A signed integer cycle requires $|D|\mid\mathscr H_j$ at one/every root. The script letter distinguishes it from bridge height $H$ and the additive run source $H_i$. |
| $\Psi_s$ | Signed descent-return map | Signed descent polygon | For theorem-local $s=\operatorname{sgn}(D)$, $\Psi_s(r)=\operatorname{odd}(3^{\nu_2(r+s)}\operatorname{odd}(r+s)-s)$ on post-descent odd magnitudes; the negative boundary $r=1$ is excluded. |
| $\operatorname{Ray}_s(p)$ | Signed tight-ray state | Signed descent polygon | $2^p-s$ for $p\ge1$. The historical workspace-local $R_s(p)$ is retired because $R_j$ is the canonical parity-cylinder residue and $R_s^{(\ell)}$ already denotes a source-local prefix sum. |
| $\operatorname{Ret}_s(p)$ | Tight-ray first-return exponent | Signed descent polygon | Partial function giving $q$ when the forward $\Psi_s$ orbit from $\operatorname{Ray}_s(p)$ first meets $\operatorname{Ray}_s(q)$; on the negative branch the boundary may occur first. Replaces the colliding workspace-local $\Phi_s$. |
| $E_i^{\mathrm{desc}}$ | Descent-polygon exponent | Signed descent polygon | $-uL_{\tau_i}-r_{\tau_i}$ at the $i$th positive-gap site; successive increments are $uh_i-zd_i$. The descriptive superscript distinguishes it from exceptional tiles and generic exponent variables. |
| $\operatorname{Bd}_{\mathrm{desc}}(L;Y)$ | Laurent descent boundary | Signed descent polygon | $\sum_tY^{-uL_t-r_t}(Y^{ug_t}-1)=(Y^z-1)\mathcal P_L(Y)$; it is the positive-gap boundary compression of the canonical lifted-height character, not a second obstruction. |
| $\operatorname{Poly}_{\mathrm{desc}}(L;X)$ | Positive sparse descent polynomial | Signed descent polygon | $\sum_{t:g_t>0}2^{\operatorname{ht}(L)-L_t}(2^{g_t}-1)X^{u-r_t}$; its Knight-unit evaluation is a unit multiple of $\operatorname{Bd}_{\mathrm{desc}}(L;\gamma)$. |
| $\mathfrak g_j$ | Mechanical support gap | ABC Layer 1 / Layer 2 | $\mathfrak g_j=q_{j+1}-q_j$ for mechanical support positions $q_j=\lfloor jn/u\rfloor$; equivalently the corresponding $\sigma$-increment in the Layer 2 handoff. Historical Layer 1/2 documents may use $g_j$. |
| $w$ | Rooted parity word / branch word | Words | Binary string with a chosen start. |
| $[w]$ | Necklace | Words | Cyclic equivalence class obtained by identifying rooted words that differ only by rotation. |
| $A_w$ | Physical cyclic branch operator | IA resonant-extension framework | $(A_wv)_j=2v_{j+1}-3^{w_j}v_j$ on physical phases.  ML-R4 proves its cyclic Smith form; RE-R1 and RE-R5 identify its obstruction/carry class and odd-phase elimination. |
| $\mathfrak o(w)$ | Cyclic obstruction class | IA resonant-extension framework | $[\mathbf w]\in\operatorname{coker}A_w$ from RE-R1. Use this notation rather than $[w]$, which is reserved for the necklace. |
| $\mathfrak c(w)$ | Invariant carry class | IA resonant-extension framework | $[\kappa]\in\operatorname{coker}A_w$ with $\mathfrak o(w)=-2^n\mathfrak c(w)$ in RE-R1.  Distinguish the class from the bounded canonical representative $\kappa$. |
| $M_w$ | Triangular branch monodromy | IA resonant-extension framework | $\left(\begin{smallmatrix}3^u&\rho(w)\\0&2^n\end{smallmatrix}\right)$.  RE-R2 proves integral filtered splitting iff $D\mid\rho(w)$. |
| $\mathfrak h_t$ | Lifted determinant height | IA resonant-extension framework | $nt-uj_t=r_t+uL_t$ at odd step $t$ by RE-R3; canonical replacement in new prose for the received transcript's overloaded $h_t$. |
| $\mathscr A_w(U,V)$ | Universal cyclic operator | IA resonant-extension audit | $(\mathscr A_w(U,V)v)_j=Uv_{j+1}-V^{w_j}v_j$.  Its exact relation to the proved odd-step Green operator remains an audit debt. |
| $\mathscr K_{n,u}$ | Coprime arithmetic quotient | IA resonant-extension framework | $\mathbb Z[Y,Y^{-1}]/(Y^u-2,Y^n-3)\cong\mathbb Z/D\mathbb Z$ by RE-R4 when $\gcd(n,u)=1$. |
| $\mathscr K_d$ | Twisted sheet Knight ring | IA resonant-transfer framework | For $d=\gcd(n,u)$ and a declared Bézout pair $cu_0+kz_0=1$, $\mathbb Z[S,S^{-1},Y]/(S^d-1,Y^{u_0}-2S^k)$. RT-R2 proves that multiplication by $h=2S^cY^{z_0}-3$ is the all-row Green operator in a unimodular temporal basis and has cyclic cokernel of order $D$. |
| $\Psi_d$ | All-row sheeted Knight transform | IA resonant-transfer framework | RT-R2's unimodular map from temporal odd-phase coordinates to $\mathscr K_d$; it retains the $d$ sheet fibers lost by scalar noncoprime Knight folding. |
| $\partial_d$ | Split two-component sheet boundary | IA resonant-transfer framework | $\partial_dV=((Y-1)V,(S-1)V)$. RT-R4 proves split exact reconstruction and simultaneous repayment equivalence; its signed components do not define independent positive cones. |
| $D_0$, $S_d$ | Reduced determinant and geometric cofactor | IA noncoprime resonant transfer | For $n=dn_0$, $u=du_0$, $D_0=2^{n_0}-3^{u_0}$ and $S_d=D/D_0$. RT-R6 identifies $S_d$ with the augmentation-zero sheet cokernel. |
| $G_d^{\mathrm{sh}}$, $\tau_{\mathrm{sh}}$ | Sheet degree group and pure-sheet torsion step | Signed descent noncoprime | $G_d^{\mathrm{sh}}=(\mathbb Z/d\mathbb Z)\times\mathbb Z$ and $\tau_{\mathrm{sh}}=(1,0)$. SDN-R1 uses the local positive degrees $\boldsymbol p=(-k,u_0)$ and $\boldsymbol q=(c,z_0)$ with $u_0\boldsymbol q-z_0\boldsymbol p=\tau_{\mathrm{sh}}$. |
| $\Gamma_d^{\mathrm{sh}}$, $\Delta_L^{\mathrm{sh}}$ | Torsion-sheet semigroup and legal-profile semimodule | Signed descent noncoprime | $\Gamma_d^{\mathrm{sh}}=\mathbb N\boldsymbol p+\mathbb N\boldsymbol q$; SDN-R1 identifies legal profiles with intermediate $\Gamma_d^{\mathrm{sh}}$-semimodules $\Delta_L^{\mathrm{sh}}$ in a finite ambient ray union. This is the faithful replacement for noncofinite $\langle u,z\rangle\subset\mathbb N$ when $d>1$. |
| $\operatorname{Core}_{\mathrm{desc}}^{(d)}(L;T)$ | Rank-$d$ scalar descent core | Signed descent noncoprime | SDN-R5's augmentation shadow: a sum of $d$ flat residue-transversal cores, with value $d$ at one and coefficients in $[-d,d]$. Its reduced-$D_0$ vanishing is necessary, not sufficient, for the full sheet obstruction. |
| $\mathcal T_d$ | Outer sheet-transfer operator | IA noncoprime resonant transfer | $(\mathcal T_d\mathbf r)_j=\mathsf U r_{j+1}-\mathsf V r_j$. RT-R9 writes every cofactor-admissible block-defect vector as $q\mathbf1+\mathcal T_d\mathbf r$ and derives its exact sheet work. |
| $\mathbf r^{\mathrm{sh}}$, $c_j^{\mathrm{sh}}$ | Integral sheet potential and sheet carry | IA noncoprime resonant transfer | RT-R9 gauge-normalizes the potential and defines $c_j^{\mathrm{sh}}=r_{j+1}^{\mathrm{sh}}-r_j^{\mathrm{sh}}$. The superscript distinguishes this carry from closure sources $\kappa_j$ and precision bits $c_j$. |
| $\chi_{\mathrm{sh}}(K)$ | Normalized reduced obstruction code | IA noncoprime resonant transfer | $[\mathsf U^{-1}\Delta_0(K)]_{D_0}$ in RT-R9. Under its explicit no-wrap hypothesis, centered differences decode the bounded sheet carry exactly. |
| $\Phi_{n,u,S}$ | Finite-exponent Knight relation map | IA resonant-extension framework | $\mathbb Z^S\to\mathbb Z/D\mathbb Z$, $(c_s)\mapsto\sum_{s\in S}c_s\gamma^s$, for an explicitly declared finite exponent set $S$.  Circuit and Graver questions belong to $\ker\Phi_{n,u,S}$; legal conformal generation remains open. |
| $\mathcal S_{n,u}$ | Integral arithmetic syzygy module | IA resonant-extension framework | Triples $(Q,A,B)$ with $Q=A(Y)(Y^u-2)+B(Y)(Y^n-3)$.  Legality is a separate condition on the $Q$-coordinate. |
| $\mathcal B_{\boldsymbol\gamma}$ | Odd-phase physical operator | IA resonant-extension framework | $(\mathcal B_{\boldsymbol\gamma}x)_i=2^{\gamma_i+1}x_{i+1}-3x_i$.  RE-R5 obtains it by integral elimination of physical zero phases. |
| $D_L$ | Diagonal bridge gauge | IA resonant-extension framework | $\operatorname{diag}(2^{L_i})$.  It conjugates $\mathcal B_{\boldsymbol\gamma}$ to $\mathcal G_a$ on the weighted lattice but is generally not unimodular on $\mathbb Z^u$. |
| $\Lambda_L$ | Weighted bridge lattice | IA resonant-extension framework | $D_L^{-1}\mathbb Z^u$ in RE-R5; the exact integral home of the bridge-gauged obstruction class.  Inclusion from $\mathbb Z^u$ induces an abstract cokernel isomorphism but does not preserve simple representatives. |
| $\mathcal G_a$ | Mechanical odd-phase Green operator | Canonical AB-rooted IA | $(\mathcal G_az)_i=2^{a_i+1}z_{i+1}-3z_i$.  R35 gives its positive Green response; RE-R5 supplies its standard/weighted-lattice relation to $A_w$. |
| $\mathfrak p_t(L)$ | Common-clock zero-prefix coordinate | IA Green-envelope shadowing | $U_t-L_t=\sum_{s<t}g_s(L)$ for a displayed legal bridge. It is nondecreasing from $0$ to $z$ and is distinct from the reserved suffix multiplier $P_t$. |
| $X_t^{\mathrm{clk}}(L)$ | Common-clock scaled odd state | IA Green-envelope shadowing | $2^{\mathfrak p_t(L)}x_t(L)$; GES-R1 gives $2X_{t+1}^{\mathrm{clk}}-3X_t^{\mathrm{clk}}=2^{\mathfrak p_t(L)}$. It is a scaled state, not a Green operator or the historical mechanical-response vector $Z$. |
| $\Phi_{\mathrm{cr}}(M,L)$ | Global Green-crossing flux | IA Green-envelope shadowing | The weighted sum $\sum_t2^t3^{u-1-t}f_t^{\mathrm{cr}}$ from GES-R4 for an oriented pair of decoded profiles. Divisibility by $D$ is conditional, not automatic. |
| $\mathbf m^{\mathrm{snap}}(L)$ | Nearest-lattice repayment shadow | IA adversarial pseudocycle | Coordinatewise nearest integer to $\boldsymbol\eta=(\mathsf A_a^{\mathrm{br}})^{-1}\mathbf v(L)$; uniqueness follows because the odd denominator $D$ forbids half-integer coordinates. |
| $\boldsymbol\xi^{\mathrm{snap}}(L)$ | Signed nearest-lattice error | IA adversarial pseudocycle | $\mathbf m^{\mathrm{snap}}-\boldsymbol\eta$. The typed symbol distinguishes this persistent vector from proof-local nearest-integer errors $\xi_j$. |
| $\mathbf q^{\mathrm{snap}}(L)$ | Nearest-lattice transfer residual | IA adversarial pseudocycle | $\mathsf A_a^{\mathrm{br}}\mathbf m^{\mathrm{snap}}-\mathbf v(L)=\mathsf A_a^{\mathrm{br}}\boldsymbol\xi^{\mathrm{snap}}$. APS-R1 bounds its coordinates by a fixed alphabet. It is neither the canonical physical carry $\kappa$ nor an OAC neutral legal filter. |
| $\mathfrak r_t^{\mathrm{snap}}(L)$ | Centered character residue of the nearest shadow | IA adversarial pseudocycle | $D(\eta_t-m_t^{\mathrm{snap}})=-D\xi_t^{\mathrm{snap}}\in(-D/2,D/2)$. Under valuation coherence, APS-R4 reads its first and last corrections exactly through $2$- and $3$-adic valuations. |
| $\delta_t^{\mathrm{snap}}(L)$ | Nearest-shadow valuation defect | IA adversarial pseudocycle | $\nu_2(m_t^{\mathrm{snap}})-(H-L_t)$. APS-R12 gives its exact residual-free transport; the superscript replaces the probe-local bare $\delta_t$. |
| $W_{\mathrm{coh}}(L)$, $R_{\mathrm{fail}}(L)$ | Valuation-coherent window length and failure covering radius | IA adversarial pseudocycle | Longest cyclic interval avoiding $\operatorname{supp}\boldsymbol\delta^{\mathrm{snap}}$ and maximum cyclic distance to that support. These are APS-R10 support diagnostics, not holonomies. |
| $\mathbf q^{\mathrm{top}}(J)$ | Inverse-top nearest-debt residual | IA adversarial pseudocycle | $\mathbf b^J-\mathsf A_a^{\mathrm{br}}\operatorname{nint}((\mathsf A_a^{\mathrm{br}})^{-1}\mathbf b^J)$; APS-R11 makes equality with $\mathbf q^{\mathrm{snap}}(K)$ equivalent to an exact parent lift. |
| $\mathbf c^{\mathrm{col}}$, $\mathbf s^{\mathrm{col}}$ | Snap-collision source and state | IA adversarial pseudocycle | $\mathbf c^{\mathrm{col}}=\mathbf e^J+2\mathbf q^{\mathrm{snap}}(K)$ and $\mathbf s^{\mathrm{col}}=(\mathsf A_a^{\mathrm{br}})^{-1}\mathbf c^{\mathrm{col}}$. Typed `col` distinguishes the vector state from scalar correction rank $s$. |
| $Y_{\mathrm{snap}}(n,u)$, $B_{\mathrm{snap}}(n,u)$, $B_{\mathrm{snap},3}(n,u)$ | Collision-state envelope and source-gap bounds | IA adversarial pseudocycle | $Y_{\mathrm{snap}}=1+2/[3(2^{\varepsilon_{n,u}/u}-1)]$, $B_{\mathrm{snap}}=\lceil\log_2Y_{\mathrm{snap}}\rceil$, and $B_{\mathrm{snap},3}=1+\lfloor\log_3Y_{\mathrm{snap}}\rfloor$. APS-R13 uses the binary zero-run bound; APS-R14 uses the ternary predecessor bound. The typed ternary symbol avoids OAC's $B_3(x)$. |
| $r_{\mathrm{snap}}(K)$ | Snap-residual rank | IA adversarial pseudocycle | $|\operatorname{supp}\mathbf q^{\mathrm{snap}}(K)|$; distinct from APS alternating-correction rank $s$ and OAC generator rank. |
| $\mu(K,J)$ | Parent phase minimax | IA adversarial pseudocycle | $\max_t|r_t^{\mathrm{near}}(K,J)|/D$; APS-R15 proves this is the parent bridge's ordinary nearest-lattice distance. |
| $L^{[h]}$, $\mathbf e^{[h]}$, $\mathbf q^{[h]}$, $\boldsymbol\xi^{[h]}$ | Canonical truncation tower | IA adversarial pseudocycle | Own-height bridge truncation, superlevel mask, snap residual, and nearest-lattice error at level $h$ from APS-R17. |
| $\Pi_{\mathbf e}(\boldsymbol\alpha)$, $\mathbf q^{\mathrm{par}}(\mathbf e)$ | Top parity projection and residual | IA adversarial pseudocycle | Nearest point to $\boldsymbol\alpha$ in $\mathbf e+2\mathbb Z^u$ and its bounded residual; APS-R18 identifies the residual with $\mathbf q^{\mathrm{top}}(J)$ for $\mathbf e=\mathbf e^J$. |
| $\Delta\mathbf q$, $\mathbf U^\sharp$ | Quantizer mismatch and integer pseudo-parent | IA adversarial pseudocycle | $\Delta\mathbf q=\mathbf q^{\mathrm{snap}}(K)-\mathbf q^{\mathrm{par}}(\mathbf e^J)$ and $\mathbf U^\sharp=2\mathbf m^{\mathrm{snap}}-\mathbf s^{\mathrm{par}}$; APS-R20 gives $\mathsf A\mathbf U^\sharp=\mathbf v^++2\Delta\mathbf q$. |
| $\mathbf r^{\mathrm{dep}}(L)$, $d_t^{\mathrm{clip}}$ | Parent-depth path and clipped-child source depth | IA adversarial pseudocycle | $r_t^{\mathrm{dep}}(L)=H-L_t$ and $d_t^{\mathrm{clip}}=(r_t^{\mathrm{dep}}-1)_+$ in APS-R23. Typed notation avoids collisions with rooted residues, ranks, and valuation depths. |
| $h_I$, $\boldsymbol\delta^\star$ | APS seam charge and abstract primitive seam | IA adversarial pseudocycle | APS-R20's integer endpoint/contraction charge on a zero-mismatch interval; APS-R21's fixed word $(1,-2,1,0,1)$ extended cyclically by zero. Neither notation asserts legal joint realization. |
| $B_{n,u}^{\mathrm{bin}}$, $G_{n,u}^{\mathrm{bin}}$ | Binary neutral-mask envelope and zero-gap bound | IA adversarial pseudocycle | $B_{n,u}^{\mathrm{bin}}=\lVert\mathsf A^{-1}\mathbf1\rVert_\infty$ and $G_{n,u}^{\mathrm{bin}}=\min\{\lfloor\log_2B_{n,u}^{\mathrm{bin}}\rfloor,\lfloor\log_3B_{n,u}^{\mathrm{bin}}\rfloor\}$ in APS-R19. |
| $X_t^{\mathrm{clk},\mathbb Q}(L)$ | Rational common-clock Green response | IA adversarial pseudocycle | $2^{U_t-H}\eta_t$ for $\boldsymbol\eta=(\mathsf A_a^{\mathrm{br}})^{-1}\mathbf v(L)$. On a positive integral repayment it equals GES's $X_t^{\mathrm{clk}}(L)$; the $\mathbb Q$ superscript marks its all-legal-profile extension. |
| $\alpha_{n,u}^{\mathrm{clk}}$, $r_{n,u}^{\mathrm{nr}}$ | Common-clock scaling base and near-resonant multiplier | IA adversarial pseudocycle | $\alpha_{n,u}^{\mathrm{clk}}=2^{z/u}$ and $r_{n,u}^{\mathrm{nr}}=3/(2\alpha_{n,u}^{\mathrm{clk}})=2^{-\varepsilon_{n,u}/u}$. Typed symbols avoid the sheet Bézout coefficient $c$ and generic local multipliers $r$. |
| $Y_t^{\mathrm{nr}}(L)$, $b_t^{\mathrm{nr}}(L)$ | Periodic near-resonant response and forcing | IA adversarial pseudocycle | $Y_t^{\mathrm{nr}}=(\alpha_{n,u}^{\mathrm{clk}})^{-t}X_t^{\mathrm{clk},\mathbb Q}$ and $b_t^{\mathrm{nr}}=2^{-1-z/u-L_t-\{tz/u\}}$; APS-R8 gives $Y_{t+1}^{\mathrm{nr}}-r_{n,u}^{\mathrm{nr}}Y_t^{\mathrm{nr}}=b_t^{\mathrm{nr}}$. |
| $\mathcal P_L(Y)$ | Coprime Knight Laurent section | Canonical AB-rooted IA | $\sum_tY^{-(r_t+uL_t)}$ from R47; integer admissibility is its vanishing at the Knight unit modulo $D$. |
| $H_r^{\mathrm K}(L)$ | Knight-order bridge height | Central bridge | $L_{\pi(r)}$ when $r_t=tz\bmod u$ and $\pi$ is the inverse permutation.  The superscript distinguishes this height profile from the ABC additive run source $H_i$. |
| $K(L)$, $M(L)$ | Knight plateau rank and bridge height | Central bridge | Number of maximal linear constant-height intervals of $H^{\mathrm K}(L)$ and $\max_rH_r^{\mathrm K}(L)$. |
| $M(n,u)$ | Fixed-row minimax ceiling | Cycle bounds / AB minimax | $\max_w\min_jX_j(w)$ on row $(n,u)$; the AB theorem identifies it with the mechanical row floor. Its two arguments distinguish it from bridge height $M(L)$. |
| $Q_L^\partial$ | Canonical boundary polynomial | Central bridge | $\partial_u\mathbf d(L)$ for the dyadic profile $d_r(L)=2^{M(L)-H_r^{\mathrm K}(L)}$.  It is the collision-free degree-$<u$ endpoint circuit attached to a coprime legal bridge. |
| $\mathcal V_L$ | Positive dense bridge representative | Central bridge | $\sum_{r=0}^{u-1}d_r(L)X^{u-1-r}$.  In $\mathbb Z[X]/(X^u-2)$, $Q_L^\partial=(X-1)\mathcal V_L$. |
| $j_k^{\mathrm{ch}}$, $N_k^{\mathrm{ch}}$, $D_k^{\mathrm{ch}}$ | Knight-chord step, exponent, and determinant | Central bridge | For $1\le k<u$, $j_k^{\mathrm{ch}}z\equiv k\pmod u$ with $1\le j_k^{\mathrm{ch}}<u$, $N_k^{\mathrm{ch}}=(nj_k^{\mathrm{ch}}-k)/u$, and $D_k^{\mathrm{ch}}=2^{N_k^{\mathrm{ch}}}-3^{j_k^{\mathrm{ch}}}$.  The superscript distinguishes these objects from carry sources $\kappa_j$, the row denominator $D$, and other local indexed quantities. |
| $\mathcal C_{\mathrm{span}}(L)$ | Contracted span matrix | Central bridge | CBR-R9's cyclic rank-$K$ matrix for $2^{\alpha_i}y_i-3^{m_{i+1}}y_{i+1}=q_{s_{i+1}}$. Its determinant is $D$ and its Smith form is $\operatorname{diag}(1,\ldots,1,D)$. |
| $s_i,m_i,\nu_i,\alpha_i,y_i$ | Contracted span data | Central bridge | Successive source position, temporal span length, accumulated zero-gap count, total binary exponent $m_i+\nu_i$, and primitive repayment amplitude in CBR-R9.  Use $\alpha_i$, not $A_i$, for the exponent. |
| $\sigma_i$ | Span-start Knight exponent | Central bridge | $r_{s_i}$, the exponent residue attached to the start of the $i$th contracted span. |
| $\mathbf N^{\mathrm{span}}$, $\Theta_0^{\mathrm{span}}$ | Span numerator vector and scalar obstruction | Central bridge | $\mathbf N^{\mathrm{span}}=\operatorname{adj}(\mathcal C_{\mathrm{span}})\mathbf q$ and CBR-R12's elimination numerator for its zeroth coordinate. The descriptive superscripts avoid collision with $N_k^{\mathrm{ch}}$ and the ordered-word determinant $\Omega(U,V)$. |
| $G_D(Q)$ | Distinguished repayment gcd | Central bridge / RBN | $\gcd(D,\operatorname{cont}[QW_2]_{X^u=2})$. For $p^e\parallel D$, $v_p(G_D)=d_p$, the distinguished Knight depth of RBN-R7.6b. |
| $\mathcal A_\alpha(L)$ | Weighted layer area | Central bridge | $\sum_r(1-2^{-H_r^{\mathrm K}(L)})\alpha^{u-1-r}$ with the locally declared $\alpha=2^{1/u}$; CBR-R13 pairs it exactly with positive span repayment. |
| $\mu_i$ | CRT-minimal span amplitude | Central bridge | Least positive representative satisfying the two adjacent dyadic/ternary amplitude pins in CBR-R14; every positive integral amplitude obeys $y_i\ge\mu_i$. |
| $\mathcal N_i^{\mathrm{pin}},t_i,d_i^{\mathrm{pin}}$ | Pin-lift modulus, correction, and defect | Central bridge | CBR-R16 writes $y_i=\mu_i+\mathcal N_i^{\mathrm{pin}}t_i$ with $\mathcal N_i^{\mathrm{pin}}=2^{\alpha_{i-1}}3^{m_{i+1}}$.  The integer defect $d_i^{\mathrm{pin}}$ measures whether adjacent CRT minima satisfy the contracted edge. |
| $\Phi_i^{\mathrm{span}},W_i^{\mathrm{lift}}$ | Oriented span cost and pin-lift cost | Central bridge | $\Phi_i^{\mathrm{span}}=\alpha^{\sigma_i}3^{m_i}(\Lambda_{n,u}^{m_i/u}-1)$ and $W_i^{\mathrm{lift}}=\mathcal N_i^{\mathrm{pin}}\Phi_i^{\mathrm{span}}$ in CBR-R16. |
| $\mathfrak G_0,\mathfrak L_1^{\mathrm{pin}}$ | Actual pin-base gap and first-lift lower bound | Central bridge | CBR-R16--CBR-R17's exact gap budget and signed zero-defect-block correction bound.  The fraktur $\mathfrak L$ avoids collision with the row ratio $\Lambda_{n,u}$ and bridge lattice $\Lambda_L$. |
| $\mathsf K_p$, $o_p^{\mathrm K}$ | Knight subgroup and order | Central bridge | $\mathsf K_p=\langle\overline\gamma_p\rangle=\langle2,3\rangle\subseteq\mathbb F_p^\times$ and $o_p^{\mathrm K}=\operatorname{ord}_p(\overline\gamma_p)$. These replace the packet-local $H_p,N_p$, which collide with historical interval and chord-exponent notation. |
| $\rho(w)$ | Translation numerator | Rooted branch composition | Unique integer satisfying $2^nT_w(x)=3^u x+\rho(w)$. |
| $\rho_j(w)$ | Phase-$j$ translation numerator | Cyclic profiles | Translation numerator of rotation rooted at phase $j$. |
| $(\rho_j(w))_j$ | Translation-numerator profile | Cyclic profiles | A necklace has this profile, not a single rotation-invariant $\rho$. |
| $\rho_{\min}(w)$, $\rho_{\min}([\boldsymbol\gamma])$ | Minimum rooted translation numerator | AB minimax / local ladder | $\min_j\rho_j(w)=\min_iF_i(\boldsymbol\gamma)=D\cdot m(w)$. The word and zero-gap necklace forms name the same rotation-invariant quantity. |
| $x_{\mathrm{cyc}}$ | Rational cycle coordinate | Cycle equation | $\rho(w)/D$ for the selected root. |
| $X_j$ | Fixed coordinate | Cyclic fixed-point profile | $\rho_j/D$. |
| $M_{n,u}^{\mathrm{orb}}$ | All-phase cycle-height ceiling | IA reciprocal-band round | $((3/2)^u(m_A+1))-1$ in RBN-R1; every phase of a hypothetical positive cycle is at most this value. Distinct from the mechanical trough numerator $M_{u,z}$. |
| $\beta_{\mathrm{rec}}$ | Reciprocal-band edge constant | IA reciprocal-band round | $\log_2(3/2)/\log_2 3=1-1/\log_2 3$ in RBN-R1. The limiting all-root reciprocal-band width is $1-2\beta_{\mathrm{rec}}$. |
| $\lambda_j^{\mathrm{cl}}$ | Phase closure mass | IA reciprocal-band round | $\log_2(1+1/(3X_j))$ on an odd phase and $0$ on an even phase. The superscript avoids the deprecated bare $\lambda$ notation for $\log_2 3$. |
| $\mathscr E_j(B)$ | Sliding closure mass | IA reciprocal-band round | Sum of $\lambda_s^{\mathrm{cl}}$ over the cyclic length-$B$ window rooted at $j$; RBN-R2 gives its complement, mean, derivative, and reciprocal-cylinder formulas. |
| $Q_J$ | Legal cap endpoint circuit | Canonical AB-rooted IA / RBN | R51's monic signed endpoint polynomial $X^{B_*}-(X-1)A_J(X)$ for a declared legal cap $\varnothing\ne J\subseteq\{1,\ldots,z-1\}$. A generic reduced circuit $Q$ need not arise from a cap. |
| $R_2(Q)$, $R_3(Q)$ | Dyadic and ternary resultant norms | IA reciprocal-band round | $\operatorname{Res}(Q,X^u-2)$ and $\operatorname{Res}(Q,X^n-3)$. These full norms include off-diagonal root contributions and are not synonyms for the distinguished Knight depth. |
| $B_Q$ | Integral repayment quotient | IA reciprocal-band round | Unique degree-$<u$ polynomial satisfying $Q\equiv(2X^z-3)B_Q\pmod{X^u-2}$ when $Q(\gamma)\equiv0\pmod D$; RBN-R7. |
| $C_Q$ | Dual integral repayment quotient | IA reciprocal-band round | Unique degree-$<n$ polynomial satisfying $Q\equiv(X^u-2)C_Q\pmod{X^n-3}$ under full admissibility. With RBN-R7's $W_3$, $DC_Q=-[QW_3]_{X^n=3}$. |
| $W_2$, $W_3$ | Repayment Green inverses | IA reciprocal-band round | Explicit geometric-series inverses giving $DB_Q=[QW_2]_{X^u=2}$ and the dual $DC_Q=-[QW_3]_{X^n=3}$ in RBN-R7. |
| $d_p$ | Distinguished Knight depth | IA reciprocal-band round | For $p^e\parallel D$, $d_p=\min\{e,v_p(Q(\gamma_p))\}$. RBN-R3's exact lift formulas additionally assume the tame coprime-row condition $p\nmid un$. |
| $a_p$, $b_p$ | Capped resultant depths | IA reciprocal-band round | $a_p=\min\{e,v_p(R_2(Q))\}$ and $b_p=\min\{e,v_p(R_3(Q))\}$. At tame primes $p\nmid un$, RBN-R3 gives $a_p=\min\{e,d_p+s_{2,p}\}$ and $b_p=\min\{e,d_p+s_{3,p}\}$. |
| $\operatorname{pos}(p)$ | Mechanical one-position | Constrained-$\rho$ singleton analysis | $\lfloor pn/u\rfloor$ for the $p$th one of the upper-Christoffel high word in R37--R38. The descriptive operator avoids collision with the prime-local depth $d_p$. |
| $s_Q$, $H_Q$ | Circuit support and coefficient height | IA reciprocal-band round | $s_Q=\#\{r:q_r\ne0\}$ and $H_Q=\max_r|q_r|$ for the reduced circuit $Q=\sum_rq_rX^r$. RBN-R8--RBN-R9 additionally require $3\nmid q_r$ for every nonzero coefficient; “primitive” alone is not a synonym for this coefficientwise condition. |
| $\ell_3(Q)$, $\ell_2(Q)$ | Repayment zero spans | IA reciprocal-band round | Longest cyclic zero-coefficient run in the Knight $3$-adic order or the dual $2$-adic order; RBN-R8--RBN-R9. |
| $\mathcal M(P)$ | Multiplicative Mahler measure | Polynomial/resultant bounds | Canonical notation for polynomial Mahler measure. Plain $M$ is reserved for minimax or height quantities such as $M(n,u)$ and $M(L)$. |
| $R_j$ | Cylinder residue | Integer supply | Canonical residue modulo $2^n$ for rooted word $w^{(j)}$. |
| $Q_j$ | Lift-zero return quality | Near-return screens | $+\infty$ when the least cylinder representative itself returns; large finite when it nearly returns. Not the general integral-cycle criterion when the fixed point has a positive lift. |
| $\mathfrak d_j$ | Integral-lift defect | IA return screens | Distance from $T_{w^{(j)}}(R_j)-R_j$ to $D\mathbb Z_{\ge0}$; zero exactly when the rooted rational fixed point is a positive integer. |
| $Q_j^{\mathrm{int}}$ | Integral-return quality | IA return screens | Scale-free closeness of the least-residue return displacement to $D\mathbb Z_{\ge0}$; $+\infty$ exactly on the integral fixed-point branch. |
| $Q_{\min}$ | Return-quality threshold | Near-return screens | Required lower bound on $Q_j$. |
| $g_j$ | Closure gap | Closure-gap recurrence | Normalized difference $(R_j-X_j)/H$. |
| $\kappa_j$ | Carry source | Closure-gap recurrence | Defined by $R_{j+1}=T_{w_j}(R_j)+\kappa_jH$ after rotation preserves only the next $n-1$ parity constraints; range $\{0,1\}$ on a zero branch and $\{-2,-1,0,1\}$ on a one branch. |
| $E_j$, $\mathfrak e_j$ | Integral closure error and normalized error | Wall unification | $E_j=DR_j-\rho_j$ and $\mathfrak e_j=E_j/2^n$.  The fraktur symbol is canonical for the normalized quantity; the historical wall-unification alias $e_j$ collided with the entry exponent and is deprecated. |
| $\xi_j$ | Local nearest-integer error | Wall unification R1 | Defined by $\upsilon_j=k_j+\xi_j$ with $k_j\in\mathbb Z_{\ge0}$ nearest. It is a local proof variable, not row excess. |
| $\upsilon_j$ | Normalized lift coordinate | Wall unification | $-g_j/2=(X_j-R_j)/2^n$; integral return is $\upsilon_j\in\mathbb Z_{\ge0}$ at every phase. A received overflow derivation called this $K_j$, but that symbol is already reserved for the closure error below. |
| $\widehat\kappa_t$ | Gap-compressed carry source | Wall unification | $\kappa_{j_t}+\sum_{r=1}^{\gamma_t}2^r\kappa_{j_t+r}$ across odd step $t$ and its following zero gap. It is the block aggregate of the one-step carry sources, not the RLL corridor indicator $C_t$. |
| $X_{\mathrm{lock}}^{\mathrm{exact}}(n,u)$ | Minimum-root locking threshold | Wall unification | $1/[3(2^{\mu_{n,u}}-1)]$, where $\mu_{n,u}=\min_{1\le t<u}(\lfloor tn/u\rfloor+1-t\log_2 3)/t$. |
| $\theta_{\mathrm{lock}}(n,u)$ | Row locking ratio | Wall unification | $X_{\mathrm{lock}}^{\mathrm{exact}}(n,u)/m_A(n,u)$; a cycle floor above this AB-normalized threshold forces its minimum root into the canonical maximum-walk channel. |
| $\chi_B$ | Mechanical Hensel carry quotient | Wall unification | $(M_{u,z}-DR_{\mathrm{AB}}(B))/2^B$; its $2$-adic valuation gives the continuation length of the mechanical address after depth $B$. |
| $C_B$ | Mechanical address continuation | Wall unification | $\tau_B-B=\min\{n-B,v_2(\chi_B)\}$, where $\tau_B$ is the last depth at which the mechanical cylinder residue remains equal to its depth-$B$ value. |
| $\mathscr E(U;R)$ | Partial closure budget | Wall unification | $\log_2(1+\rho(U)/(3^kR))$ for a declared prefix $U$ of weight $k$ and entrance $R$. Distinct by arguments from the sliding closure mass $\mathscr E_j(B)$. |
| $\delta_\lambda$ | Local Farey slope gap | ABC Layer 2 L2-R32 | $\lambda_*-\alpha>0$ for the declared rational slope $\alpha=k/m$. The subscript distinguishes it from determinant discrepancies and from total row excess $\varepsilon_{n,u}$. |
| $A(j,k)$ | Segment multiplier | Linear recurrence | Product of the local multipliers along a word segment. |
| $A_{\mathrm{cyc}}$ | One-period multiplier | Periodic recurrence | Full-period product $3^u/2^n$. |
| $G(j,k)$ | Green kernel | Profile response | Propagator from source step $k$ to response step $j$. |
| $m(w)$ | Word floor | Cyclic profile | $\min_j X_j(w)$. |
| $m_A$ | AB floor | AB baseline | Floor of the AB mechanical necklace. |
| $h_A(t)$ | Centered AB height | AB baseline | $X_t(\mathrm{AB})-m_A$. |
| $h_A^0(s)$ | Centered baseline height | ABC Layer 2 clearance algebra | $h_A^0(s)=x_s^0-m_A^0\ge0$, the baseline profile's clearance above its minimum at phase $s$; the superscript distinguishes the Layer 2 baseline from the general AB height $h_A(s)$. Historical Layer 2 results may use $g_s^0$. |
| $h_A^{\mathrm{cmp}}(t)$ | Comparison height | Parent-anchor endpoint algebra | $x_t-(1+\epsilon)m_A=h_A(t)-\epsilon m_A$, where $\epsilon>0$ is the local clearance-scale parameter, distinct from row excess $\varepsilon$. Earlier Layer 1/2 results may use $h_t$. |
| $H_i$ | Additive run source | ABC Layer 2 run recurrence | $H_i=6(1-(3/4)^{a_i})$ in $\phi_{i+1}=\Gamma_i\phi_i+H_i$; this source family is distinct from interval symbols. |
| $\widehat H_t$ | Reindexed additive run source | ABC Layer 2 contraction-gap algebra | $\widehat H_t=H_{i_h+t}$ after rooting the run skeleton at the reflected cut. Earlier results and work ledgers may use the local alias $h_t$. |
| $G_A^-(w)$ | Centered defect | AB Green / floor loss | Normalized maximum shortfall of the centered word profile below the centered AB profile. |
| $F_{\mathrm{eff}}(w)$ | Effective no-drop ceiling | Unbounded windows | Minimum of $\rho(w[:t])/(2^t-3^{u_t})$ over the declared positive-denominator prefix set; a one-sided ceiling, not a cycle floor. |
| $M_{u,z}$ | Mechanical trough numerator | Canonical AB-rooted IA | Translation numerator of the lower-mechanical AB word at its trough; $M_{u,z}=\rho_{\min}(w_A)=Dm_A$. |
| $A_i$ | Mechanical rooted numerator | Canonical AB-rooted IA | $F_i(a)$, the rooted translation numerator of the mechanical gap word at odd-step root $i$; used by R34--R36. |
| $\omega_t$ | Mechanical rooted-loss weight | Canonical AB-rooted IA | $\omega_t=2^{t+\lfloor tz/u\rfloor}3^{u-1-t}$; replaces the colliding local notation $c_t$. |
| $E_i^{(p)}$ | Transported singleton amplitude | Canonical AB-rooted IA | R34's exact numerator decrement at root $i\ne p$ for the legal singleton phase $p$. |
| $C_i^{(p)}$ | Singleton response contrast | Canonical AB-rooted IA | $E_i^{(p)}-(A_i-M_{u,z})$ in R34; its maximum is the singleton's total numerator loss. |
| $Z_i$ | Gauge-conjugated Green response | Canonical AB-rooted IA | In R35, $Z_i=A_i/D-2^{-L_i}F_i(\boldsymbol\gamma)/D$; it solves the fixed mechanical Green equation. |
| $Z_i^{(p)}$ | Singleton Green column | Canonical AB-rooted IA | Formal half-strength response $\frac12\mathcal G_a^{-1}e_p$ in R36. |
| $\widetilde F_i$ | Local-ladder shifted numerator | $\rho$ local ladder | $F_i-3^{u-1}$; the oriented-transfer criterion is $\widetilde F_q>2\min_i\widetilde F_i$. Distinct from the mechanical rooted numerator $A_i$. |
| $\eta_e^{\mathrm{band}}$ | First-loss band representative | Canonical AB-rooted IA | The residue $-r_0D^{-1}\pmod{2^e}$ in R17; distinguished from the mechanical increment $a_e$. |
| $\gamma$ | Knight Bézout monomial unit | Coprime singleton IA | In R38, $\gamma=2^q3^{-k}\pmod D$ for $qu-kn=1$, so $\gamma^u=2$ and $\gamma^n=3$ modulo $D$. |
| $\Delta_{\mathrm{AB}}^{\mathrm{root}}$ | Canonical rooted AB loss | Canonical AB-rooted IA | $M_{u,z}-F_r$ at a selected maximum-walk AB-floor root.  Do not use $\mathcal D_{\mathrm{AB}}$, which already denotes a defect set in selector-phase work. |
| $\beta_{\mathrm{basin}}$ | AB basin excess | Canonical AB-rooted IA | $1-2^{71}/m_A$ in R32; nonnegative on a hypothetical cycle row and used for its weighted-support budget. |
| $\gamma_{\text{AB}}$ | AB stability constant | Centered stability cell | Explainer notation for the constant called $C_{\text{AB}}$ in canonical proof notes; renamed here to avoid collision with the Collatz map $C$. |
| $\mathcal A_p$ | AB parent-anchor interval | Layer 2 / atlas | AB-derived parent-anchor admissibility interval. |
| $\mathcal M_p$ | Selector harmful-middle interval | Frozen selector-phase program | Canonical replacement for historical selector $H_p$. |
| $\mathcal C_i$ | Atlas obstruction cell | Generalized Layer 2 atlas | One obstruction cell in a future atlas. |
| $U_{\mathrm{par}}/V_{\mathrm{par}}$ | Determinant parent | Layer 1 parent-anchor construction | Parent numerator/denominator pair; avoids using capital $Q$ as denominator. |
| $Y_b$ | Selector entrance value | Selector/cap transport | Entrance coordinate fed into selector-phase cap tests. |
| $\mathcal C(W)=(R(W),H(W))$ | Mixed-radix cylinder pair | IA mechanical-suffix obstruction | $R(W)$ is the least binary entrance residue and $H(W)=T_W(R(W))$ is the least ternary endpoint representative. |
| $\Xi(U,V)$ | Cross-determinant prefix numerator | IA contact factorization | $\Xi(U,V)=2^BR(U)-3^kH(V)$ under the R25 no-lift factorization. |
| $\Omega(U,V)$ | Ordered fixed-point cross determinant | IA ordered Christoffel grammar | $\Omega(U,V)=D_V\rho_U-D_U\rho_V$; R28 gives its signed $2$–$3$ monomial recurrence. |

## Reusable / Local Symbols

These symbols are intentionally not globally reserved. They may be used locally
when the surrounding text defines them clearly.

| Symbol | Typical local uses | Avoid using for |
|---|---|---|
| $m,n$ | Counts, row length, indices | New unrelated central invariants when a more descriptive symbol is available. |
| $p,q,r,s,t$ | Local phases, residues, quotients, suffix counters | Project-wide named objects without a descriptive subscript. |
| $\alpha,\beta$ | Local interval endpoints, slopes, fractional parameters | Determinant parent notation or other central concepts. |
| $\epsilon$ | Local small parameter | Clearance, defect tolerance, or statistical error after explicit definition. Do not use it for row excess; prefer $\sigma$ for selector/AB-fence defect tolerance. |
| $r_{u,z}$, $\alpha_{u,z}$ | Required loss residue and its normalization | Keep local to constrained-$\rho$ unless later theory makes them project-wide. |
| $W[p,q)$ | Mechanical weight sum on an interval | Keep local to constrained-$\rho$ token formulas unless later theory promotes it. |
| $r_s=r_2(s)$ | Unique suffix-cylinder residue for a locally declared suffix $s$ | Do not confuse with a cyclic root index. |
| $h_s$ | Root obtained by closing the suffix residue through $s$ | Keep local to the R18 contact-cut setup. |
| $C_B^*$ | Unique prefix numerator required at contact cut $B$ | Keep local to the R18 contact-cut setup. |
| $K_B$ | Pinned prefix-completion residual $A-C_B^*$ | Keep local to constrained-$\rho$ R18–R19. |
| $\omega_t^{(k)}$ | Prefix-local mechanical rooted-loss weight | $2^{t+\lfloor tz/u\rfloor}3^{k-1-t}$ in R19. |
| $B_k,\ell_k,m_k$ | Mechanical contact cut, suffix length, and suffix one-count | $B_k=\lfloor kn/u\rfloor$, $\ell_k=n-B_k$, $m_k=u-k$ in R20–R22. |
| $r_k=r_2(s_k)$ | Binary cylinder residue of the $k$-th mechanical suffix | Distinct from a cyclic root index. |
| $h_k$ | Dual ternary endpoint $T_{s_k}(r_k)$ | Its base-$3$ digits are the R20 carries $q_i$. |
| $q_k$ | Dual ternary carry digit | R20 digit in $\{0,1,2\}$; do not confuse with triangular quotients $q_j$. |
| $c_k,t_k$ | Cap-induced ternary depth and terminal phase | $c_k=\lceil B_k/\log_2 3\rceil$, $t_k=u-c_k$ in R21–R22. |
| $a,b$ | Binary and ternary cylinder lift quotients | Local R24 composition parameters for $W=UV$; always define the factorization before use. |
| $c(U,V)$ | One-digit boundary coefficient | Local R31 coefficient in $R(V)-H(V)=c(U,V)3^{u_U-1}$; its residue class is fixed, but its sign is not. |
| $P$ | Local products or historical numerator notation | Parent denominator or return quality. |
| $Q$ | Return quality family $Q_j$ | Parent denominators, selector entrances, or generic quotients. |
| $H$ | Normalizing scale such as $H=2^{n-1}$ | Parent-anchor or harmful-middle intervals. |

## Deprecated / Historical Notation

| Historical symbol | Canonical replacement | Where seen | Notes |
|---|---|---|---|
| $P/Q$ | $U_{\mathrm{par}}/V_{\mathrm{par}}$ | Older Layer 1 / parent-anchor prose | Keeps capital $Q$ available for return quality. |
| $Q_b$ | $Y_b$ | Selector-phase cap notes | Entrance value, not a quality score or denominator. |
| $H_p$ for AB parent-anchor interval | $\mathcal A_p$ | AB mechanical / Layer 2 prose | Parent-anchor admissibility interval. |
| $H_p$ for selector harmful middle | $\mathcal M_p$ | Frozen selector-phase notes | Harmful-middle interval. |
| $\mathcal H_i$ | $\mathcal C_i$ | Atlas sketches | Use cell notation for atlas objects. |
| bare $\lambda$ for both $\log_2 3$ and $2^n/3^u$ | $\lambda_3$ and $\Lambda_{n,u}$ | Cycle bounds / IA / RLL | Historical files use both meanings; new canonical prose must distinguish them. |
| $\epsilon=n-u\lambda_3$ | $\varepsilon_{n,u}$ | Wall-unification and word-floor results before the 2026-07-19 audit | Bare $\epsilon$ is now reserved for explicitly local parameters. |
| $\varepsilon_j$ for WU nearest-integer error | $\xi_j$ | WU-R1 before the 2026-07-19 audit | Keeps the $\varepsilon$ base exclusively for total row excess in live theorem-facing prose. |
| $d_p=\lfloor pn/u\rfloor$ for a mechanical one-position | $\operatorname{pos}(p)$ | Constrained-$\rho$ R37--R38 before the 2026-07-19 audit | Keeps $d_p$ exclusively for the distinguished prime-local Knight depth. |
| $\varepsilon=\lambda_*-\alpha$ | $\delta_\lambda$ | ABC Layer 2 L2-R32 before the 2026-07-19 audit | Distinguishes the local Farey slope gap from total row excess. |
| $a_t,b_t$ for selector affine transport | $a_t^{\mathrm{tr}},b_t^{\mathrm{tr}}$ | SP-R30--SP-R31 before the 2026-07-19 audit | Avoids collision with SP-R25--SP-R26 lower residues and RBN's $a_p,b_p$ depths. |
| $\varepsilon(n,u)=n/u-\lambda_3$ | $\bar\varepsilon_{n,u}$ | Cycle-bound results before the 2026-07-19 audit | Separates normalized slope excess from total row excess. |
| $M(Q)$ for polynomial Mahler measure | $\mathcal M(Q)$ | Singleton/resultant and word-floor results before the 2026-07-19 audit | Keeps $M(n,u)$ and $M(L)$ available for minimax and bridge-height quantities. Archived documents and append-only work ledgers retain the historical notation. |
| $c_t$ for mechanical AB weights | $\omega_t$ | Early constrained-$\rho$ notes | $c_j$ is reserved for precision bits in integer-supply work. |
| $g=(g_t)_t$ for an odd-step zero-gap word | $\boldsymbol\gamma=(\gamma_t)_t$ | AB minimax / constrained $\rho$ / RLL results before the 2026-07-17 repair | Keeps $g_j$ exclusively available for the closure gap $(R_j-X_j)/H$. Archived documents and earlier work-ledger entries retain the historical form. |
| $R(g)$ or $R(\boldsymbol\gamma)$ for the minimum rooted numerator | $\rho_{\min}([\boldsymbol\gamma])$ | Constrained-$\rho$ / RLL results before the 2026-07-17 repair | Keeps $R_j$ and $R(W)$ exclusively available for parity-cylinder residues. Archived documents and earlier work-ledger entries retain the historical form. |
| $g_j$ for the Beatty/Sturmian support gap $q_{j+1}-q_j$ | $\mathfrak g_j$ | ABC Layer 1/2 results before the 2026-07-17 repair | Keeps plain $g_j$ exclusively available for the closure gap $(R_j-X_j)/H$. Archived documents and earlier work-ledger entries retain the historical form. |
| $g_s^0=x_s^0-m_A^0$ for baseline clearance | $h_A^0(s)$ | ABC Layer 2 results before the 2026-07-17 repair | The quantity is a centered baseline height, not a closure gap or support gap. Archived documents and earlier work-ledger entries retain the historical form. |
| $h_t=x_t-(1+\epsilon)m_A$ for parent-anchor comparison height | $h_A^{\mathrm{cmp}}(t)$ | ABC Layer 1/2 results before the 2026-07-17 repair | Places the quantity in the canonical AB height family and distinguishes it from other local height sequences. Archived documents and earlier work-ledger entries retain the historical form. |
| $h_t=H_{i_h+t}$ for the reindexed run source | $\widehat H_t=H_{i_h+t}$ | ABC Layer 2 contraction-gap algebra before the 2026-07-17 repair | Keeps lowercase $h$ for centered heights and uppercase $H$ for additive run sources. Archived documents and earlier work-ledger entries retain the historical form. |
| $\mathcal D_{\mathrm{AB}}$ for rooted loss | $\Delta_{\mathrm{AB}}^{\mathrm{root}}$ | 2026-07-14 synthesis and early ledger entries | $\mathcal D_{\mathrm{AB}}(f,C_{\mathrm{AB}})$ already names a defect set in selector-phase work. |
| $A_i=F_i-3^{u-1}$ for local-ladder slack | $\widetilde F_i=F_i-3^{u-1}$ | Current and historical RLL documents | Keeps $A_i$ for the mechanical rooted numerator used by R34--R36. Earlier work ledgers, archives, and snapshots retain $A_i$. |
| $\rho=2^{n/u}/3$ for per-step row expansion | $\Lambda_{n,u}^{1/u}$ | Span–pin theory return | Keeps $\rho(w)$ for the translation numerator and uses the existing row-ratio family. |
| $\mathcal C_L$ for the contracted span matrix | $\mathcal C_{\mathrm{span}}(L)$ | Span–pin theory return | Avoids collision with atlas cells and the packet's later boundary polynomial use. |
| $A_i$ for a contracted binary exponent | $\alpha_i$ | Span–pin theory return | $A_i$ is the canonical mechanical rooted numerator; CBR-R9 already uses $\alpha_i$. |
| $H_p,N_p$ for the Knight subgroup and its order | $\mathsf K_p,o_p^{\mathrm K}$ | Span–pin theory return | Avoids historical interval uses of $H_p$ and confusion with $N_k^{\mathrm{ch}}$. |
| $\Omega_0(q)$ for the scalar span obstruction | $\Theta_0^{\mathrm{span}}(\mathbf q)$ | Span–pin theory return | Keeps $\Omega(U,V)$ for the ordered fixed-point cross determinant. |
| $N_i,d_i,\Phi_i,W_i,\Lambda_1$ for pin-lift data | $\mathcal N_i^{\mathrm{pin}},d_i^{\mathrm{pin}},\Phi_i^{\mathrm{span}},W_i^{\mathrm{lift}},\mathfrak L_1^{\mathrm{pin}}$ | Pin-lift theory return | Distinguishes the new correction circuit from chord numerators, generic divisors and defects, and the canonical $\Lambda$ row/lattice families. |
| $a_e\equiv-r_0D^{-1}\pmod{2^e}$ in R17 | $\eta_e^{\mathrm{band}}\equiv-r_0D^{-1}\pmod{2^e}$ | Earlier constrained-$\rho$ results and prompts | Avoids collision with the mechanical increment sequence $(a_t)_t$. |
| $X_{\mathrm{ver}}$ used for both the available and required basin bounds | $X_{\mathrm{known}}$ and $X_{\mathrm{IA}}$ | Early 2026-07-14 strategy notes | Separate the imported verification ceiling from the cutoff sufficient for IA closure. |
| `affine accumulator` | translation numerator | Older rho/cycle explainers | Keep `rooted cycle numerator` only in cycle-equation context. |
| `cycle numerator` as primary name | translation numerator | Older rho/cycle explainers | Accept `rooted cycle numerator` as contextual. |
| `cocycle condition` for closure | periodic closure-gap recurrence | Older Step 3 notes | The explainer uses elementary recurrence language; reserve cocycle language for specialist research contexts. |

## Cycle Equation and Translation Numerators

| Symbol | Name | Meaning |
|---|---|---|
| $\rho(w)$ | Translation numerator | Additive term in $2^nT_w(x)=3^u x+\rho(w)$. |
| $\rho_j(w)$ | Phase-$j$ translation numerator | Translation numerator after rooting the cyclic word at phase $j$. |
| $(\rho_j(w))_j$ | Translation-numerator profile | Full cyclic family of root-dependent numerators. |
| $x_{\mathrm{cyc}}$ | Rational cycle coordinate | $\rho(w)/D$, the fixed point of the branch composition. |
| $\rho(w)$ in the cycle equation | Rooted cycle numerator | Contextual name for $\rho(w)$ as numerator of $x_{\mathrm{cyc}}$. |

## Rows, Words, Necklaces

| Symbol | Name | Meaning |
|---|---|---|
| $(n,u)$ | Row | All length-$n$ words with $u$ one-bits. |
| $w$ | Rooted word | Binary word with a chosen start. |
| $[w]$ | Necklace | Rotation class of rooted words. |
| AB | AB mechanical necklace | Upper mechanical arrangement of $A=10$ and $B=110$ blocks in the AB-supported positive-denominator strip. |

## Integer Supply and Closure

| Symbol | Name | Meaning |
|---|---|---|
| $R_j$ | Cylinder residue | Canonical integer residue modulo $2^n$ for rooted word $w^{(j)}$. |
| $\kappa_j$ | Carry source | Integer in $R_{j+1}=T_{w_j}(R_j)+\kappa_jH$; branch-dependent range $\{0,1\}$ for $w_j=0$ and $\{-2,-1,0,1\}$ for $w_j=1$. |
| $Q_j$ | Lift-zero return quality | $\log_2(\min(R_j,T_j(R_j))/|T_j(R_j)-R_j|)$; infinite only when the least representative itself returns. |
| $Q_j^{\mathrm{int}}$ | Integral-return quality | The analogous scale-free quality using distance of $T_j(R_j)-R_j$ to $D\mathbb Z_{\ge0}$. |
| $K_j$ | Closure error | Normalized return gap, $-2E_j/(2^n)^2$. |
| $e_j$ | Entry exponent | $\log_2 R_j$. |
| $c_j$ | Precision bits | $-\log_2 |K_j|$. |
| $\ell_j$ | Address bit | Bit $j$ of the triangular parity-cylinder residue. |
| $q_j$ | Triangular quotient | Derived integer whose suffix parity itinerary controls low entry. |

## Shadow / Selector Phase

| Symbol | Name | Meaning |
|---|---|---|
| $\delta_B$ | Initial gap | $X_B-q_B$. |
| $P_t$ | Suffix multiplier | $3^{s_t}/2^t$, scaling the initial gap on a zero-address suffix. |
| $A_t^{\mathrm{hom}}$ | Whole-prefix homogeneous multiplier | $\prod_{m<t}a_{w_m}=3^{\sum_{m<t}w_m}/2^t$ in the global shadow identity.  The superscript is required because $A_i$ is the canonical mechanical rooted numerator. |
| $\phi$ | Phase | Fractional part of $\log_2 P_t$. |
| $Y_b$ | Entrance value | Selector/cap entrance coordinate. |
| $I_p$ | Centered active cell | $[\alpha_p,\beta_p]\cap\mathbb Z$. |
| $W_p$ | Active-cell width | $\beta_p-\alpha_p+1$. |
| $\mathcal M_p$ | Selector harmful-middle interval | Frozen selector-phase Cap-3 interval. |
| $\Pi_p$ | Selector odd modulus | $3^{o_p}$ for the declared selector phase $p$. |
| $r_Q$ | Selector residue class | $2^{-\ell_p}c_p\pmod{\Pi_p}$ in SP-R13; the subscript is a label inherited from the selector entrance, not a new polynomial $Q$. |
| $\tau_p$ | Backward selector offset | Least nonnegative residue $[\beta_p-r_Q]_{\Pi_p}$; SP-R13 reduces emptiness to $\tau_p\ge W_p$. |
| $\eta_m$, $\eta_m^{\pm}$ | Unsigned and signed terminal residues | In SP-R24, $\eta_m=[rD^{-1}]_{2^m}$ and $\eta_m^{\pm}\in(-2^{m-1},2^{m-1}]$ is its signed representative. |
| $a_t^{\mathrm{tr}}$, $b_t^{\mathrm{tr}}$ | Selector transport coefficients | $2^{\ell_t}/\Pi_t$ and $c_t/\Pi_t$ in SP-R30--SP-R31. The superscript separates them from terminal lower residues and prime-local resultant depths. |

## AB Minimax and Green Coordinates

| Symbol | Name | Meaning |
|---|---|---|
| $m(w)$ | Word floor | $\min_j X_j(w)$. |
| $m_A$ | AB floor | Floor of AB mechanical necklace. |
| $h_A(t)$ | Centered AB height | $X_t(\mathrm{AB})-m_A$. |
| $G_A^-(w)$ | Centered defect | Worst normalized shortfall below AB height profile. |
| $nG_A^-(w)$ | Normalized defect | AB stability-scale defect. |
| $A(j,k)$ | Segment multiplier | Product of local multipliers along a segment. |
| $A_{\mathrm{cyc}}$ | One-period multiplier | Full-period product $3^u/2^n$. |
| $G(j,k)$ | Green kernel | Linear response kernel for profile perturbations. |

## Layer 2 / Atlas

| Symbol | Name | Meaning |
|---|---|---|
| $U_{\mathrm{par}}/V_{\mathrm{par}}$ | Determinant parent | Parent numerator/denominator pair in parent-anchor construction. |
| $\mathcal A_p$ | AB parent-anchor interval | Layer 2 parent-anchor admissibility interval. |
| $\mathcal C_i$ | Atlas obstruction cell | One generalized Layer 2 obstruction cell. |
