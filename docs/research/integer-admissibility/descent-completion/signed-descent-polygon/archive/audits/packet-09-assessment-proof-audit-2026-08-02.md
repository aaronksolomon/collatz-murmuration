# Packet 09 Assessment — Loss-Ladder Proof And Symbol Audit

Date: 2026-08-02

Status: completed claim, dependency, overlap, notation, and local-certificate
audit; raw probe artifacts are handled separately

Received source:
[`snapshots/packet-09-assessment-theory-return-2026-08-02.txt`](./snapshots/packet-09-assessment-theory-return-2026-08-02.txt)

SHA-256:
`fe3f6b9617db35b78fefe094e321e4f5a0c915073fbce080f26ab0838131016d`

## 1. Architectural Verdict

The return remains in the existing SDP/SDN coordinate and proof space. Its
central object is the SDP-R18f positive Frobenius mass, now resolved into an
exact arithmetic ladder. It does not introduce a second obstruction class,
a replacement semimodule, or a new workspace.

The return does materially sharpen the closure problem. On a positive row,
full-zero profiles occupy quotient rungs separated by four, their positive
loss masses are separated by $24D$, and a neutral child is exactly a
comparable lower full-zero rung. The former single neutral-filter debt thus
splits into:

1. higher-rung comparability; and
2. ground-rung exclusion.

The user accepted this split as the governing Direction 06 strategy. That is
a new strategy epoch inside the same architecture, not an architectural
reset. Packet 09 remains the pre-ladder state packet.

The sheet-specific claims belong in the existing
[`signed-descent-noncoprime`](../signed-descent-noncoprime/) workspace. The
received return is preserved here as one object, while named noncoprime
results retain the `SDN` namespace.

## 2. Claim Dispositions

| Received material | Disposition | Repository treatment |
|---|---|---|
| Loss expansion and $W_{+}(I(L))=6\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)$ | **Proved** | Promoted with the ladder theorem. |
| Mod-$4$ numerator class, $x_0(L)\equiv3\pmod4$, and exact $4D$ loss spacing | **Proved** | Promoted as the central coprime ladder. The received explanation of $U_1=0$ is simplified: it follows from $0<z<u$; the stronger positive-row slope is not needed for that step. |
| Every neutral filter has mass $24jD$ and endpoint jump $4j$ | **Proved** | Promoted. It sharpens SDP-R18f's coarser common factor $12$ to the exact universal factor $24$ on nonempty legal cells. |
| At most one rooted word on a rung | **Proved, overlapping** | Recorded as a ladder corollary. Fixed-row rooted-loss/numerator injectivity already appears in CRF-R5 and IA-R2.19. |
| Higher-rung level descent / ordered multiple hitting | **Open** | One conjectural interface in Direction 06; not a result-index entry. |
| Ground-rung exclusion | **Open** | The second lead Direction 06 interface; not a result-index entry. |
| $24D$ no-wrap bottom-gap restriction | **Proved** | Promoted after replacing the colliding received bottom-rank notation. |
| Minimal-gap loss formula and separation-excess gate | **Proved** | Promoted with a non-strict upper loss bound; the strict final necessary inequality remains valid. |
| Ground-rung bound $\varepsilon_{n,u}>\log_2(49/48)$ | **Proved** | Promoted. The very-large-$u$ consequence retains the imported verified-basin hypothesis. |
| Polynomial number of candidate rungs on a fixed row | **Proved after repair** | Promoted with the safe bound $1+(250/3)un^{13.3}$. The received display omitted an additive endpoint term. |
| Coprime area-one resultant argument | **Proved, with an exact local finite certificate** | Area one is the existing singleton family. The local rerun upgrades CRF-R44/CRF-R45 to a direct unconditional proof rather than creating a duplicate SDP theorem. |
| Noncoprime area-one exclusion | **Proved, overlapping** | Already CRF-R42 and IA-R3.29--IA-R3.30; no duplicate result. |
| Full-$D$ exclusion of the SDP-R18f.19 three-cell family | **Proved, with an exact local finite certificate** | The family was already covered basin-conditionally by CRF-R52. SDP-R18i records the sharper direct full-$D$ proof and preserves the geometry-only role of SDP-R18f.19. |
| General consecutive-interval resultant reduction | **Proved only for the displayed nonterminal orientation** | Substantially overlaps CRF-R50--CRF-R54. SDP-R18i records exactly the nonterminal gate. The received all-orientation finite-front claim overreaches because terminal intervals with received $m=0$ and length greater than one were not treated. |
| Full-sheet positive scalar lift | **Proved** | Promoted in the SDN results layer. Direct evaluation gives $\chi_D(\mathbf m_{\boldsymbol p})=2$ and $\chi_D(\mathbf m_{\boldsymbol q})=3/2$. |
| Reduced-ray mechanical-floor invariance and no-new-decoding lemma | **Proved** | Promoted in the SDN results layer. The reduced-front exclusion additionally imports IA-R7.3 and the verified basin. |
| Primitive noncoprime low-rung oscillation, received equations (43)--(45) | **Proved only on the endpoint-zero concatenated-block domain** | The return applied IA-R3.21 beyond its hypotheses. The restricted theorem is recorded; arbitrary torsion-sheet profiles with nonzero seam heights remain open. |
| Pure-seam weight and reduced-neutrality gate | **Proved** | Promoted as a necessary sheet gate. Mixed seam--interior cancellation remains open. |
| Interior-boundary-complexity dichotomy | **Strategic proposal** | Retained in the successor work ledger and Direction 06, not promoted as a theorem. |
| Signed negative all-rank branch | **Unaffected/open** | The positive ladder does not supply a negative monotone cone. |

## 3. Proof Repairs And Scope Boundaries

### 3.1 Candidate-count endpoint

If $N$ positive integers congruent to $3$ modulo $4$ lie below the mechanical
floor, the largest is $4N-1$. The CC-R11/IA-R7.1 bound therefore gives

```math
N
<
\frac14
+
\frac{250}{3}un^{13.3}
<
1+
\frac{250}{3}un^{13.3},
```

not the endpoint-free strict inequality in the return.

### 3.2 Noncoprime oscillation scope

IA-R3.21 assumes the proved reduced-block decomposition domain

```math
L_0^{[s]}=L_{u_0}^{[s]}=0
\qquad(0\le s<d).
```

A general SDN-R1 torsion-sheet profile may have nonzero internal seam
heights. Hence the received oscillation-to-low-rung argument cannot be
asserted for every aperiodic sheet profile. Direction 06 retains the missing
extension as a named debt.

### 3.3 Existing low-area results

The legal one-cell family is exactly the singleton-bridge family. CRF-R42
already excludes the noncoprime branch, and CRF-R44--CRF-R45 exclude the
coprime/all-row branches. Their earlier proof imported the verified basin;
the completed local resultant certificate now supplies a direct
unconditional proof. This changes the dependency boundary of the conclusion
without creating a new mathematical family.

The SDP-R18f.19 support is one consecutive Knight interval, so CRF-R52
already excludes it under its basin hypothesis. The received direct
resultant certificate is recorded in SDP-R18i as an independent full-$D$
calibration.

### 3.4 Local certificate

The exact repository rerun completed with:

```math
\begin{array}{rcl}
\text{coprime positive rows through }u=488&=&30{,}112,\\
\text{legal singleton profiles}&=&7{,}741{,}675,\\
\text{singleton full-}D\text{ hits}&=&0,\\
\text{SDP-R18f.19 profiles for }8\le u\le494&=&487,\\
\text{three-cell full-}D\text{ hits}&=&0.
\end{array}
```

The same exact-integer tool certifies the analytic cutoffs $u=489$, $u=189$,
and $u=495$, including predecessor failures and the required monotone tails.
The returned terminal value $190$ was sufficient but nonminimal. See
[`tools/probe_sdp_low_area_full_d.py`](../../../../tools/probe_sdp_low_area_full_d.py)
and the completed
[`working_data` summary](../../../../working_data/signed_descent_polygon/low_area_full_d_u488_family494_20260802_summary.md).

## 4. Canonical Symbol Reconciliation

| Received notation | Canonical treatment | Reason |
|---|---|---|
| $\Delta(L)$ | $\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)$ | Avoids collision with the semimodule $\Delta_L$ and preserves the row type. |
| $x_\star$ | $X_\star(n,u)$ | Typed as the top admissible quotient below the mechanical floor. |
| $R_4$ | $W_{\mathrm{ground}}(n,u)/6$; persist only $W_{\mathrm{ground}}$ | Avoids the canonical cylinder-residue $R_j$ family and the existing row residue $R_{u,z}^{+}$. |
| bare rung $k$ | $\operatorname{lev}_{4D}(L)$ | Avoids the Bézout coefficient $k$, cap levels, and other local indices. |
| $\mathcal K_{n,u}$ | $\operatorname{Rung}_D(n,u)$ | Avoids near-collision with the arithmetic Knight quotient $\mathscr K_{n,u}$. |
| $r(I)$ | $b_{\min}(I)$ | Avoids Knight residue/rank notation. |
| $\Delta(F)$ | $W_{+}(F)/6$ | A filter is not a bridge profile; the received expression was type-unsafe. |
| bare $U,V$ | $\mathsf U,\mathsf V$ | Required sheet-block notation. |
| $D_0,S_d$ in new typed statements | $D_{\mathrm{red}},D_{\mathrm{cof}}$ | Matches the canonical IA registry; historical SDN aliases remain readable. |
| $\varepsilon,\varepsilon_0$ together | $\varepsilon_{n,u},\varepsilon_{n_0,u_0}$ | Makes full and reduced row excess explicit. |
| sheet $\operatorname{wt}_{+},W_{+}$ | $\operatorname{wt}_{+}^{\mathrm{sh}},W_{+}^{\mathrm{sh}}$ | Distinguishes the torsion-sheet type while restricting to the coprime weights at $d=1$. |
| reduced targets $N_{0,k},N_{d,k}$ | $\rho_{\mathrm{red},j}^{\mathrm{tar}},\rho_{\mathrm{full},j}^{\mathrm{tar}}$ | Avoids the reserved threshold $N_0$ and the Bézout/rung collision. |
| seam $w_\ell$ | $\operatorname{wt}_{\mathrm{seam}}(\ell)$ | Keeps $w$ for rooted words. |

The received `$[\ldots]$` pseudo-displays and copied alignment bars are raw
transcription artifacts. The promoted files use fenced math and canonical
multiplication notation.

## 5. Result And Strategy Boundary

The promoted theorem layer proves a deterministic, polynomial-width rung
model on each row. It does not prove that a decoded rung exists, that a
higher rung contains a comparable lower rung, or that the ground rung is
absent.

Direction 06 therefore governs the next phase:

```math
\text{higher-rung comparability}
\quad+\quad
\text{ground-rung exclusion}
\quad+\quad
\text{sheet no-new-level rigidity}.
```

CTF-CF41 remains a stronger cap-specific sufficient theorem. Packet 09 is
not retroactively edited; a later task-neutral handoff should be Packet 10.
