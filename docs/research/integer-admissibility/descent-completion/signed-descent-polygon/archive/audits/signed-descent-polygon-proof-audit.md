# Signed Descent Polygon Proof Audit

Date: 2026-07-31

Status: claim, proof, overlap, and symbol audit complete

Received unification attachment SHA-256:
`2373b34f80fb0423651919c83882a7685a4990d83ca74f25e685b4440b81aeb4`

Promoted theorem layer:
[`signed-descent-polygon-results.md`](./signed-descent-polygon-results.md)

## 1. Audit Boundary

The received response was checked against NDC-R1--NDC-R10b,
CTF-R1--CTF-R19a, CRF-R47--CRF-R50, CBR-R2, IA-R6.0, CC-R11, IA-R9.0,
and both canonical symbol glossaries. Elementary identities were rederived
from the displayed operators. No empirical or long-running computation was
used.

Within this IA workspace, the newer IA registry controls when the two
glossaries differ. In particular, this file uses $Q_L^{\mathrm K}$; the
project-wide glossary still records the historical $Q_L^\partial$ spelling,
so that registry mismatch remains explicitly reported rather than silently
mixed here.

## 2. Claim Disposition

| Received claim | Audited disposition | Repository action |
|---|---|---|
| Signed localized-versus-actual top peel | Proved after fixing the omitted minus sign in the rendered background identity | SDP-R1 |
| $-17$ cap-primitive cone countermodel | Already proved exactly | NDC-R6b; imported interpretation only |
| Signed descent-return map | Proved as an exact first-return conjugacy for positive-gap cycles | SDP-R2 |
| Brox quotient dictionary and low-quotient hierarchy | Quotient dictionary already NDC-R10; finite odd-quotient reduction is immediate | Imported consequence, not a second result |
| Positive tight-boundary local cases | Algebraically correct; not needed for the promoted common core | Work-level retained, no named result |
| Descent product and perigee bound | Proved, with the negative logarithm bounded by $x/(1-x)$ rather than by $x$ | SDP-R6 |
| Determinant-ballot root and proper CRT | Proved after orienting negative edges so the cyclic determinant is $|D|$ | SDP-R6 |
| Dual discrete-log lifts | Proved with least-positive residue conventions and explicit $h\ge3$ scope for the binary order | SDP-R5 |
| Descent--Knight--character equivalence | Proved; the received dense `\mathcal S_L` is exactly canonical `\mathcal P_L` | SDP-R3 |
| Complete primitive negative height-zero classification | Proved, including noncoprime proper-power and $|D|=1$ branches | SDP-R4 |
| Sign-uniform shifted exceptional circuit | Already contained in NDC-R8--NDC-R10 and CTF-R19 after orientation | No duplicate promotion |
| Descent polygon | Proved as the exponent support of the SDP-R3 boundary | SDP-R3 |
| Positive cycle has at least $41$ descents | Proved from Brox, CC-R11, and IA-R9.0 with the endpoint and derivative checked | SDP-R8 |
| Sparse positive descent polynomial and two resultants | Proved as necessary coprime-row gates | SDP-R7 |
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
| $Q:=\lvert D\rvert$ for the signed modulus | Removed from current results and new ledger entries; write $\lvert D\rvert$ explicitly because capital $Q$ is reserved for circuit polynomials and return quality |
| $A_i,B_i,c_i$ for return coefficients | Replaced by the family-local $\mathfrak a_i^\Psi,\mathfrak b_i^\Psi,\mathfrak s_i^\Psi$; R6's oriented balance circuit uses the separate `bal` superscript |
| $R_i,Y_i$ in the ballot circuit | Replaced by the explicitly related $W_i^{\mathrm{ret}}$ and $W_i^{\mathrm{bal}}$ families |
| Brox $A_\delta$ and CC-R10 $c_1$ | Replaced locally by $\operatorname{sav}_{\mathrm{Brox}}(\delta)$ and $\operatorname{exp}_{\mathrm{CC}}$ |
| $S_{\mathrm L/\mathrm R},R_{\mathrm L/\mathrm R},L_{\mathrm{CRT}},G$ in the rank-three lift | Replaced by descriptive `coef`, `rhs`, $\mathcal N_{\mathrm{CRT}}^\Psi$, and $\operatorname{cont}_{\mathrm{src}}$ notation |
| $C_p,A_p$ in the tight-ray equations | Replaced by $\operatorname{quo}_1(p)$ and $\operatorname{pre}_2(p)$ |
| Bare $C$ in the ray-merger proof | Replaced by the local descriptive factor $\operatorname{merge}_-(k)$; bare $C$ remains the Collatz map |
| Scalar $a=\nu_2(p)$ in the tight-ray proofs | Removed; write $\nu_2(p)$ explicitly because $a=(a_t)_t$ is the canonical mechanical word |
| NDC-R10 $h_i,d_i$ | Retained as exact imported source-local defect data; the canonical positive-CTF crosswalk is $h_i^{\mathrm{def}},d_i^{\mathrm{def}}$ |

The only new cross-workspace symbols promoted to the canonical glossary are
the descriptive descent-boundary operator, descent polynomial, descent
polygon vertex, signed return map, tight-ray state, and tight-ray first-return
exponent.

## 4. Verification Notes

The key exponent check in SDP-R3 is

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
\operatorname{sav}_{\mathrm{Brox}}(40)
=
\frac{\log_2 3-1}{(\log_2 3)^{40}-1}
>5.833\times10^{-9}.
```

At the least allowed integer $u=137{,}500{,}000{,}001$, the left side of
the necessary Brox/CC inequality exceeds $802$, while its right side is
below $521$; the difference is increasing thereafter.
