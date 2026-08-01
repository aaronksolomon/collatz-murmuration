# Signed Descent Unification Proof Audit

Date: 2026-07-31

Status: claim, proof, overlap, and symbol audit complete

Received unification attachment SHA-256:
`2373b34f80fb0423651919c83882a7685a4990d83ca74f25e685b4440b81aeb4`

Promoted theorem layer:
[`signed-descent-unification-results.md`](./signed-descent-unification-results.md)

## 1. Audit Boundary

The received response was checked against NDC-R1--NDC-R10b,
CTF-R1--CTF-R19a, CRF-R47--CRF-R50, CBR-R2, IA-R6.0, CC-R11, IA-R9.0,
and both canonical symbol glossaries. Elementary identities were rederived
from the displayed operators. No empirical or long-running computation was
used.

## 2. Claim Disposition

| Received claim | Audited disposition | Repository action |
|---|---|---|
| Signed localized-versus-actual top peel | Proved after fixing the omitted minus sign in the rendered background identity | SDU-R1 |
| $-17$ cap-primitive cone countermodel | Already proved exactly | NDC-R6b; imported interpretation only |
| Signed descent-return map | Proved as an exact first-return conjugacy for positive-gap cycles | SDU-R2 |
| Brox quotient dictionary and low-quotient hierarchy | Quotient dictionary already NDC-R10; finite odd-quotient reduction is immediate | Imported consequence, not a second result |
| Positive tight-boundary local cases | Algebraically correct; not needed for the promoted common core | Work-level retained, no named result |
| Descent product and perigee bound | Proved, with the negative logarithm bounded by $x/(1-x)$ rather than by $x$ | SDU-R6 |
| Determinant-ballot root and proper CRT | Proved after orienting negative edges so the cyclic determinant is $|D|$ | SDU-R6 |
| Dual discrete-log lifts | Proved with least-positive residue conventions and explicit $h\ge3$ scope for the binary order | SDU-R5 |
| Descent--Knight--character equivalence | Proved; the received dense `\mathcal S_L` is exactly canonical `\mathcal P_L` | SDU-R3 |
| Complete primitive negative height-zero classification | Proved, including noncoprime proper-power and $|D|=1$ branches | SDU-R4 |
| Sign-uniform shifted exceptional circuit | Already contained in NDC-R8--NDC-R10 and CTF-R19 after orientation | No duplicate promotion |
| Descent polygon | Proved as the exponent support of the SDU-R3 boundary | SDU-R3 |
| Positive cycle has at least $41$ descents | Proved from Brox, CC-R11, and IA-R9.0 with the endpoint and derivative checked | SDU-R8 |
| Sparse positive descent polynomial and two resultants | Proved as necessary coprime-row gates | SDU-R7 |
| Negative no-nine standard run and negative coarea bounds | Plausible consequences of NDC-R7/NDC-R9, but not required for this promotion | Deferred to a dedicated negative CTF audit if needed |
| Signed atomic classification and rank-three common-norm theorem | New conjectural program, not established | Workspace directions only |

## 3. Symbol Reconciliation

| Received notation | Disposition |
|---|---|
| $\epsilon=\operatorname{sgn}(D)$ | Replaced by the descriptive local $s:=\operatorname{sgn}(D)$; bare $\varepsilon$ remains reserved for row excess |
| $\sigma$ for determinant sign and for coarea slack | Not extended; use $s$ locally and `\operatorname{slack}_{\mathrm{co}}(L)` globally |
| $\varpi$ for the Knight unit | Replaced by canonical $\gamma$ |
| $\mathcal S_L$ for the dense height sum | Identified with canonical $\mathcal P_L$; no alias created |
| $\mathcal P_L$ for the sparse boundary | Replaced by `\operatorname{Bd}_{\mathrm{desc}}(L;Y)` to avoid collision with canonical $\mathcal P_L$ |
| $F_L$ for the positive sparse polynomial | Replaced by `\operatorname{Poly}_{\mathrm{desc}}(L;X)`; historical $F(L)$ belongs to the translation-numerator family |
| $H$ for both bridge height and a Brox source | Bridge height remains $H=\operatorname{ht}(L)$; Brox source remains script `\mathscr H_i` |
| $M_j$ | Retained locally for NDC-R10's positive odd source quotient only |
| $\delta$ | Retained locally for positive-gap/descent count, consistent with NDC-R10; CTF theorem-facing prose uses `r_{\mathrm{def}}(L)` |

The only new cross-workspace symbols promoted to the canonical glossary are
the descriptive descent-boundary operator, descent polynomial, descent
polygon vertex, and signed return map.

## 4. Verification Notes

The key exponent check in SDU-R3 is

```math
E_{i+1}^{\mathrm{desc}}-E_i^{\mathrm{desc}}
=uh_i-zd_i,
```

which makes the Brox monomial sequence differ from the descent boundary by
one explicit power of the Knight unit. The bridge-character exponent reduces
to

```math
uH+n(u-1)-uL_t-r_t.
```

The positive descent floor uses

```math
A_{40}
=
\frac{\log_2 3-1}{(\log_2 3)^{40}-1}
>5.833\times10^{-9}.
```

At the least allowed integer $u=137{,}500{,}000{,}001$, the left side of
the necessary Brox/CC inequality exceeds $802$, while its right side is
below $521$; the difference is increasing thereafter.
