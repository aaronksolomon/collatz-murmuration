# Symbol Glossary

Status: working canonical glossary, started 2026-07-13. Prefer this file for
central symbols in new or revised non-archived research notes and explainers.
Archived documents may use older notation; do not rewrite archived originals
just to match this file.

This glossary is seeded from
`docs/explanations/integer-admissibility-explainer.md` and will need several
cleanup rounds. When introducing a new central symbol, check this file first and
add the symbol here if it is meant to persist beyond local scratch work.

## Usage Rules

- Reserve central symbols for one canonical meaning across current docs.
- Prefer descriptive operator names or calligraphic sets when a common letter is
  already overloaded.
- Use common variables such as `m`, `n`, `p`, `q`, `r`, `s`, `t`, `i`, `j`,
  `k`, `\alpha`, `\beta`, and `\varepsilon` locally unless a document explicitly
  promotes them to a named object.
- Keep historical notation visible in cross-reference tables, but do not extend
  it into new canonical prose.
- For research notes under `docs/research/`, follow the math-formatting rules in
  `AGENTS.md`: `$...$` inline math and fenced ` ```math ``` ` display blocks.

## Reserved Central Symbols

| Symbol | Canonical meaning | Scope | Notes |
|---|---|---|---|
| $(n,u)$ | Row | Cycle rows | Set of all ordered length-$n$ binary words with exactly $u$ ones; rotations remain distinct. |
| $D$ | Row denominator | Cycle equation | $D=2^n-3^u$; positive iff $u/n<1/\log_2 3$. |
| $w$ | Rooted parity word / branch word | Words | Binary string with a chosen start. |
| $[w]$ | Necklace | Words | Cyclic equivalence class obtained by identifying rooted words that differ only by rotation. |
| $\rho(w)$ | Translation numerator | Rooted branch composition | Unique integer satisfying $2^nT_w(x)=3^u x+\rho(w)$. |
| $\rho_j(w)$ | Phase-$j$ translation numerator | Cyclic profiles | Translation numerator of rotation rooted at phase $j$. |
| $(\rho_j(w))_j$ | Translation-numerator profile | Cyclic profiles | A necklace has this profile, not a single rotation-invariant $\rho$. |
| $\rho_{\min}(w)$ | Minimum rooted translation numerator | AB minimax / local ladder | $\min_j\rho_j(w)=D\cdot m(w)$. |
| $x_{\mathrm{cyc}}$ | Rational cycle coordinate | Cycle equation | $\rho(w)/D$ for the selected root. |
| $X_j$ | Fixed coordinate | Cyclic fixed-point profile | $\rho_j/D$. |
| $R_j$ | Cylinder residue | Integer supply | Canonical residue modulo $2^n$ for rooted word $w^{(j)}$. |
| $Q_j$ | Return quality | Near-return screens | $+\infty$ for exact return; large finite for close near-return. |
| $Q_{\min}$ | Return-quality threshold | Near-return screens | Required lower bound on $Q_j$. |
| $g_j$ | Closure gap | Closure-gap recurrence | Normalized difference $(R_j-X_j)/H$. |
| $\kappa_j$ | Carry source | Closure-gap recurrence | Defined by $R_{j+1}=T_{w_j}(R_j)+\kappa_jH$ after rotation preserves only the next $n-1$ parity constraints; range $\{0,1\}$ on a zero branch and $\{-2,-1,0,1\}$ on a one branch. |
| $A(j,k)$ | Segment multiplier | Linear recurrence | Product of the local multipliers along a word segment. |
| $A_{\mathrm{cyc}}$ | One-period multiplier | Periodic recurrence | Full-period product $3^u/2^n$. |
| $G(j,k)$ | Green kernel | Profile response | Propagator from source step $k$ to response step $j$. |
| $m(w)$ | Word floor | Cyclic profile | $\min_j X_j(w)$. |
| $m_A$ | AB floor | AB baseline | Floor of the AB mechanical necklace. |
| $h_A(t)$ | Centered AB height | AB baseline | $X_t(\mathrm{AB})-m_A$. |
| $G_A^-(w)$ | Centered defect | AB Green / floor loss | Normalized maximum shortfall of the centered word profile below the centered AB profile. |
| $\gamma_{\text{AB}}$ | AB stability constant | Centered stability cell | Explainer notation for the constant called $C_{\text{AB}}$ in canonical proof notes; renamed here to avoid collision with the Collatz map $C$. |
| $\mathcal A_p$ | AB parent-anchor interval | Layer 2 / atlas | AB-derived parent-anchor admissibility interval. |
| $\mathcal M_p$ | Selector harmful-middle interval | Frozen selector-phase program | Canonical replacement for historical selector $H_p$. |
| $\mathcal C_i$ | Atlas obstruction cell | Generalized Layer 2 atlas | One obstruction cell in a future atlas. |
| $U_{\mathrm{par}}/V_{\mathrm{par}}$ | Determinant parent | Layer 1 parent-anchor construction | Parent numerator/denominator pair; avoids using capital $Q$ as denominator. |
| $Y_b$ | Selector entrance value | Selector/cap transport | Entrance coordinate fed into selector-phase cap tests. |

## Reusable / Local Symbols

These symbols are intentionally not globally reserved. They may be used locally
when the surrounding text defines them clearly.

| Symbol | Typical local uses | Avoid using for |
|---|---|---|
| $m,n$ | Counts, row length, indices | New unrelated central invariants when a more descriptive symbol is available. |
| $p,q,r,s,t$ | Local phases, residues, quotients, suffix counters | Project-wide named objects without a descriptive subscript. |
| $\alpha,\beta$ | Local interval endpoints, slopes, fractional parameters | Determinant parent notation or other central concepts. |
| $\varepsilon$ | Local small parameter | Defect tolerance in the selector/AB-fence context; prefer $\sigma$ there. |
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
| $Q_j$ | Return quality | $\log_2(\min(R_j,T_j(R_j))/|T_j(R_j)-R_j|)$. |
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
| $\phi$ | Phase | Fractional part of $\log_2 P_t$. |
| $Y_b$ | Entrance value | Selector/cap entrance coordinate. |
| $I_p$ | Centered active cell | $[\alpha_p,\beta_p]\cap\mathbb Z$. |
| $W_p$ | Active-cell width | $\beta_p-\alpha_p+1$. |
| $\mathcal M_p$ | Selector harmful-middle interval | Frozen selector-phase Cap-3 interval. |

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
