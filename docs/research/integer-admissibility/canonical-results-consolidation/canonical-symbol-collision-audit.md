# IA Canonical Symbol Collision Audit

Date: 2026-07-25

Status: pre-adoption collision inventory; semantic decisions are recorded in `canonical-symbol-work.md`, the current review surface is `proposed-live-canonical-symbols.md`, and open review work is tracked in `canonical-symbol-review-todo.md`

## Current Disposition

Entries 1--20 of the symbol-work ledger resolve the first-order collision set and restrict migration to the 62 results in the nine live families. The object-definition-first proposal in [`proposed-live-canonical-symbols.md`](./proposed-live-canonical-symbols.md) supersedes the candidate recommendations below for review purposes.

The tables below remain useful as the lexical and semantic problem inventory, but they are not the current proposed namespace. In particular, later accepted decisions replace several early candidates, including `zgap` by $\mathbf g$, $D_0,S_d$ by $D_{\mathrm{red}},D_{\mathrm{cof}}$, and historical transfer/Green/Knight names by the typed structures recorded in the proposal.

The proposal's coverage audit exposed residual names in IA-R1, IA-R2, IA-R3, and IA-R6. They are now classified as family-local rather than global canonical objects because none crosses canonical-family boundaries. The IA-R3 sheet conventions are also closed: the potential is a gauge class represented by normalized `Pot` operators, carries are its invariant gradient, and reduced blocks inherit their exact root and forward orientation from the full bridge. No theorem migration begins until proposal coverage is reviewed.

## Source Boundary

The lexical pass extracted the exact Markdown sections for all 109 independently citable results using `stable-result-inventory.csv` and `independent-result-attachment-decisions.csv`. The raw counts are recorded in [`canonical-symbol-lexical-inventory.csv`](./canonical-symbol-lexical-inventory.csv). They identify candidate pressure points, not semantic collisions: a local index repeated in many statements is harmless if it never becomes a persistent object.

The reviewed collision set below also includes persistent notation already present in IA-R1--IA-R6. Historical-only and empirical notation is excluded.

## Evaluation Rule

A candidate is preferred when it is:

1. visually distinct in dense displayed algebra;
2. distinct when spoken aloud;
3. searchable as plain source text;
4. semantically suggestive without becoming verbose; and
5. compatible with an established mathematical convention.

Decorations are acceptable for coordinate realizations of the same object. They are not sufficient for unrelated meanings. Descriptive operators are preferred for index maps and derived scalar functions; fresh glyphs are preferred for recurrent algebraic state.

## Hard Semantic Collision Set

| Set | Unrelated persistent meanings in the planned spine | Alternatives evaluated | Recommended direction |
|---|---|---|---|
| $\lambda,\Lambda,\mathcal L$ | Critical slope, row ratio, logarithmic separation, local affine factors | Fresh Greek letters; scripted variants; descriptive `ratio`/`logsep` | Retain conventional $\lambda_3$, $\Lambda_{n,u}$, and $\mathcal L_{n,u}$; local affine factors must use another letter. These are visually and semantically distinct. |
| $\epsilon,\varepsilon$ | Total row excess, normalized excess, local clearance/tolerance | $\Delta_{\mathrm{row}}$; `excess`; bar normalization | Retain $\varepsilon_{n,u}$ and $\bar\varepsilon_{n,u}$ because they are the same quantity at two scales; reserve $\epsilon$ for local use only. |
| $\gamma,\boldsymbol\gamma,\gamma_t,\Gamma_i$ | Knight unit, zero-gap word, reindexed run multiplier, run multiplier | Bold/script variants; `gap`; $\Gamma$ | Retain scalar $\gamma$ and capital $\Gamma_i$; replace the zero-gap sequence by the descriptive map $\operatorname{zgap}_w(t)$; use $\widehat\Gamma_t$ only for rerooting the same run multiplier. |
| $q_j,Q$ | Mechanical wall position, run valley, triangular quotient, comparison coordinate, source/circuit coefficient | Superscripts; new Greek indices; descriptive operators | Use $\operatorname{wall}(j)$, $\operatorname{val}(i)$, and $\operatorname{tquo}(j)$. A comparison coordinate must use another local letter. |
| $H,h$ | Knight height, cylinder endpoint, run source, coefficient height, local caps | Superscripts; fraktur source; `height`/`end`/`src` | Use $\operatorname{kht}_L(r)$, $\operatorname{end}(W)$, $\operatorname{src}(i)$, and $\operatorname{ht}(Q)$. Bare $H,h$ remain local only. |
| $M,m$ | Bridge maximum height, row minimax, AB trough numerator, orbit ceiling, Mahler measure | Script variants; descriptive functions; translation-numerator notation | Use $\operatorname{bht}(L)$, $\operatorname{minimax}(n,u)$, $\rho_{\mathrm{AB,min}}$, $X_{\max}^{\mathrm{orb}}$, and conventional $\mathcal M(P)$. |
| $D,d$ | Row denominator, reduced determinant, chord determinant, Knight depth, positions/local divisors | Fraktur/script variants; `det`; `depth` | Retain related $D,D_0$; use $\operatorname{cdet}(k)$ and $\operatorname{depth}_p(Q)$ for unrelated chord and prime-depth objects. |
| $R,r$ | Cylinder entrance, response coordinate, resultant norms, residues and roots | Argument distinctions; `ent`; `Res` | Use $\operatorname{ent}(W)$ and conventional $\operatorname{Res}_2(Q),\operatorname{Res}_3(Q)$. Phase residues remain local unless they are instances of `ent`. |
| $\rho$ | Translation numerator and historical per-step expansion | Script variants; row-ratio root | Reserve $\rho$ for translation numerators; use $\Lambda_{n,u}^{1/u}$ for per-step expansion. |
| $A,a,\alpha$ | Generic cyclic coefficient, mechanical numerator, run product, span exponent, mechanical increment | Superscripts; `num`; `bexp`; $P_t$ | Keep generic $A_i$ local; use $\rho_i^{\mathrm{mech}}$ for the mechanical numerator, $P_t$ for run products, $\operatorname{bexp}(i)$ for span exponents, and $a_t$ only for the mechanical increment word. |
| $C,c$ | Local cyclic matrix, span matrix, cylinder continuation, atlas cell, carries | Calligraphic variants; `SpanMat`; `cont`; `cdepth` | Use $\operatorname{SpanMat}(L)$ and $\operatorname{cdepth}(B)$. Reject `cont` because it is already the polynomial-content operator throughout the repayment theory. Local matrices and carries stay local; no persistent atlas-cell symbol is needed in this spine. |
| $L,\Lambda_L,\mathcal L$ | Bridge vector, weighted bridge lattice, log separation, local lengths | Script variants; `Lat` | Retain bridge $L$ and $\mathcal L_{n,u}$; use $\operatorname{Lat}(L)$ for the lattice. Local lengths use $\ell$. |
| $N,n,\mathcal N$ | Row length, chord exponent, pin modulus, finite thresholds | Superscripts; `cexp`; `pmod` | Retain row $n$; use $\operatorname{cexp}(k)$ and $\operatorname{pmod}(i)$. |
| $K,\kappa$ | Plateau rank, carries, correction parameters, finite-state sets | Calligraphic variants; `rank`; `carry` | Use $\operatorname{prank}(L)$ for plateau rank. Retain $\kappa_j$ only for the established carry source; other correction parameters use local letters. |
| $S,s,\sigma$ | Sheet generator, cofactor, span exponent, damage mismatch, sets/indices | Script variants; `cof`; `sexp`; fresh Greek | Retain sheet generator $S$ and related cofactor $S_d$; use $\operatorname{sexp}(i)$ for span-start exponent and $\varsigma_t$ for centered damage. |
| $E,e,\eta$ | Closure error, entry exponent, transported amplitude, terminal residues | Fraktur variants; `err`; `entry`; established $\eta$ | Use $\operatorname{err}_j$ and $\operatorname{entry}_j$ if both persist in one family; retain $\eta_m^\pm$ for terminal residues and use a different base for transported singleton amplitude. |
| $Q$ | Generic circuit polynomial, canonical boundary polynomial, return quality, selector-inherited labels | Calligraphic variants; `bdry`; `qual` | Keep $Q$ generic/local; use $\operatorname{bdry}(L)$ and $\operatorname{qual}(j)$. Remove inherited selector label $r_Q$ in favor of a semantic selector residue name. |
| $\Phi$ | Finite relation map, span cost, local phases | Script variants; `rel`; `cost` | Use $\operatorname{rel}_{n,u,S}$ and $\operatorname{cost}(i)$. |
| $\Omega$ | Christoffel cross determinant, upper-contact endpoint, historical span obstruction | Script variants; `xdet`; `contact` | Use $\operatorname{xdet}(U,V)$ for the persistent cross determinant. Upper-contact endpoints are local; retain $\Theta_0^{\mathrm{span}}$ for the span obstruction. |
| $P/Q$ | Determinant parent fraction versus generic polynomials and quality symbols | Scripted letters; semantic numerator/denominator names | Retain $U_{\mathrm{par}}/V_{\mathrm{par}}$; do not revive $P/Q$ as a persistent parent pair. |

## Decoration Cases That Remain Valid

These are not unrelated-symbol collisions:

- $D_0$ is the reduced instance of row determinant $D$.
- $\widehat\Gamma_t$ is a rerooted instance of the run multiplier $\Gamma_i$.
- $\eta_m^\pm$ is the signed representative of the same terminal residue $\eta_m$.
- $c_j^{\mathrm{sh}}$ is a carry explicitly transported into sheet coordinates.
- bold vector notation remains valid when boldness denotes a vector of the same scalar quantity, but it does not rescue an unrelated semantic reuse.

## Next Audit Pass

For each recommendation:

1. search the project-wide glossary and all 12 live source files for prior central use;
2. reject a fresh glyph if it already has another persistent mathematical meaning;
3. add the accepted canonical term and its historical source aliases to the crosswalk;
4. update the canonical glossary only after the replacement set is internally complete; and
5. migrate theorem prose in a separate mechanical pass with exact reference checks.
