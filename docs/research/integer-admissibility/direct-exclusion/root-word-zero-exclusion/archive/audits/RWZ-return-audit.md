# RWZ Theory-Return Audit

Date: 2026-08-19

Status: verified and integrated; `RWZ-R1`--`RWZ-R5` promoted; one proposed
neutral-filter theorem rejected; strategy reconciliation deferred

## Source, Novelty, And Scope

The audited source is the byte-exact follow-on theory return
[RWZ-return-20260819.txt](./snapshots/RWZ-return-20260819.txt), SHA-256
`6dcab23ae04b4a1b510d5826ac06a251a6571853ae1cd28b449baa33970f2ba9`.
The user supplied it after asking the external theory agent to push zero
exclusion from the current EIS structures. No separate repository prompt
artifact was supplied for that follow-on request.

Before import, the attachment hash and distinctive opening text were checked
against the repository. No prior copy or matching return was found. The
snapshot has the same 1,158 lines and SHA-256 digest as the attachment.

The audit checks exact algebra, imported hypotheses, theorem overlap, the
least-period boundary, numerical specialization, Frobenius-filter truncation,
and the canonical IA symbol registry. The promoted statements are in
[root-word-zero-exclusion-results.md](./root-word-zero-exclusion-results.md).

## Claim Disposition

| Received claim | Audit disposition | Destination |
|---|---|---|
| One-step rotation is an exact zero projector | **Proved.** The two integer rotation identities follow directly from concatenation, and the multiplier is a unit modulo odd $D$. | `RWZ-R1` |
| Rooted zero count is an $n$-multiple and equals the legal hit count times $n$ | **Already proved.** This is `EIS-R1.5`/`EIS-R14c.2`; imported into `RWZ-R1.3`, not promoted independently. | overlap note |
| Higher rotation formula | **Already proved.** This is `EIS-R1.2`; the received partial-divisibility interpretation is retained only as scope commentary. | overlap note |
| Coefficient-extracted affine trace identity | **Already proved.** The received formula is `AOP-R7`; the circulant observation does not add a coercive theorem. | imported foundation only |
| Maximum full-$D$ fiber below $n$ excludes zero | **Already proved.** This is `EIS-R14c.3`. | overlap note |
| Equal past run blocks force $3^s$ separation | **Proved.** Composition of the identical odd-step affine block and Euclid's lemma give the divisibility; least period supplies distinct states. | `RWZ-R2` |
| Low bridge height gives a narrow state window | **Proved under the intersection of `XRS-R12` and `CCA-R9` hypotheses.** The received wording was narrowed to that exact common domain. | `RWZ-R3.3` |
| Run-factor bounds from positive gaps and temporal changes | **Proved.** The first is a cyclic support cover; the second uses rational-mechanical factor complexity and a Hamming-window bound. | `RWZ-R3.5`--`RWZ-R3.6` |
| Defect-rank, change, support, rise, and coarea floors | **Proved.** Received $\delta$ is the canonical $r_{\mathrm{def}}$; received $\eta$ becomes $\operatorname{chg}(L)$. | `RWZ-R3.7`--`RWZ-R3.9` |
| Displayed-row $h=8$, $s=53$ numerical bounds | **Proved conditional on the existing basin import.** A new directed-rounding certificate reproduces the low-height ceiling, exact separation margin, all combinatorial floors, rung floor, and state ceiling. | `RWZ-R4` |
| General exact-height rank tradeoff | **Proved in the `XRS-R12`/`CCA-R9` common domain.** The lower bound is promoted with the required integral ceiling. | `RWZ-R5` |
| Exact strip mass for an arbitrary neutral upper filter | **Falsified as stated.** Received equation (39) is the ambient path envelope $E_{\mathrm{path}}(F)/24$, not the actual mass of a filter truncated by $I(L)$. Established `SDP-R18f.14` gives only $W_+(F)\le E_{\mathrm{path}}(F)$. | work ledger and open boundary only |
| Exact $2$-adic valuation, seam-depth bounds, generator cascade, and asymptotic principal-filter exclusion | **Unsupported.** These all depend on the false exact strip identity, so equations (41)--(47) are not promoted. | work ledger only |
| Conditioned block-language, affine positive-girth, and collision-to-containment routes | **Strategy proposals, not results.** They are preserved for the later user-requested direction reconciliation. | work ledger only |

## Neutral-Filter Failure In Detail

For generators in canonical Frobenius coordinates
$(a_1,b_1),\ldots,(a_k,b_k)$, the received strip sum is exactly the mass of
the union of the full ambient coordinate rectangles, scaled by $1/24$:

```math
\frac{E_{\mathrm{path}}(F)}{24}
=
\sum_{i=1}^{k}
2^{u-b_i-2}(2^{a_i}-2^{a_{i-1}})(3^{b_i}-2^{b_i}),
\qquad a_0:=0.
```

An upper filter in a legal ideal is instead a union of principal cones
$U_{I(L)}(c_i)$ truncated by the parent ideal. Its minimal generators do not
determine the missing cells above the parent boundary. Thus the established
relation is the envelope

```math
W_+(F)\le E_{\mathrm{path}}(F),
```

with equality only under an additional full-rectangle containment hypothesis.
Without termwise equality, the asserted unique minimum $2$-adic valuation and
all subsequent depth recurrences have no proved input.

This failure is also consistent with the prior EIS intake, which explicitly
restricted `EIS-R15` to ambient rectangles and warned that its formula does
not apply to arbitrary truncated principal filters.

## Symbol Reconciliation

| Received notation | Canonical integrated notation | Disposition |
|---|---|---|
| $R_D(r)$ | $N_{\rho,D}^{\mathrm{root}}(r)$ | Existing rooted endpoint multiplicity |
| $\operatorname{RotCol}_{n,u}$ | no new persistent symbol | Its exact value is $N_{\rho,D}^{\mathrm{root}}(0)$ |
| $\sigma w$ for rotation | $\operatorname{rot}(w)$ | Avoids collision with temporal support $\sigma(L)$ |
| $P_0,P_1$ | $\operatorname{Perm}(T_0),\operatorname{Perm}(T_1)$ | Existing `AOP-R7` notation |
| $\delta(L)=\#\{t:g_t>0\}$ | $r_{\mathrm{def}}(L)$ | Canonical positive-gap defect rank; bare $\delta$ is retired |
| $\eta(L)$ | $\operatorname{chg}(L)$ | Avoids the retired per-step expansion alias |
| $B_s(t)$ | $\operatorname{Past}_s(\mathbf g;t)$ | Makes direction and word type explicit |
| $p_g(s)$ | $p_{\mathbf g}(s)$ | Word-indexed cyclic factor complexity |
| $(p_i,q_i)$ | canonical $(a_i,b_i)$ | $p$ remains reserved for primes |
| generator count $b$ | $k$ | Avoids collision with Frobenius coordinate $b_i$ |
| $S_+(F)$ in equation (39) | $E_{\mathrm{path}}(F)/24$ | Correct object; not the truncated filter mass |

The maintained glossary now records the past-block, factor-complexity, and
temporal-change notation. The theory-index compact glossary is corrected to
use canonical $\mathbf g$ rather than its historical $\boldsymbol\gamma$
alias.

## Independent Numerical Certificate

[`tools/verify_rwz_bounds.py`](../../../../tools/verify_rwz_bounds.py) uses
384-bit MPFR arithmetic with outward rounding. It certifies

```text
Lambda - 1 in
[8.9865487086219626068977559542841589...e-13,
 8.9865487086219626068977559542841589...e-13]

CCA-R11.6 at h=8 in
[6183983785.60773263993673038305716449...,
 6183983785.60773263993673038305716450...]

low_8 ceiling       = 6183983786
separation margin   = 78211485708910263207475
defect-rank floor   = 116678940
change-count floor  = 116678939
support/rise floor  = 58339470
coarea floor        = 116678940
rung floor          = 1352472082896411196
state upper endpoint= 36792370770423408541086.9559809...
```

Reproduction:

```bash
uv run python tools/verify_rwz_bounds.py
uv run pytest tests/test_verify_rwz_bounds.py -v
```

The focused regression test passed. These calculations instantiate exact
analytic inequalities; they are not an empirical probe or finite
extrapolation.

The same focused test independently enumerates every fixed-weight word for
$2\le n\le10$ and verifies both branches of `RWZ-R1.1` and the zero-projector
equivalence. It also checks
$p_{\mathbf a}(s)\le s+1$ for every coprime mechanical word with
$2\le u\le25$ and $1\le s\le2u$. These are proof-audit regressions, not
promoted finite findings.

## Direction And Promotion Boundary

The return materially strengthens the zero-facing theorem layer and justifies
the dedicated RWZ workspace. It does not itself authorize a new IA direction
epoch. Per the user's request, IA Direction 12 and local EIS Direction 01 are
left unchanged for a later strategy reconciliation.

No state packet, debt matrix, root TODO, priorities file, empirical-results
file, or empirical-result index is changed. No probe is launched. The
conditioned-language and positive-girth proposals remain conjectural work,
and the neutral-filter cascade is explicitly blocked pending a valid
truncation-aware replacement.
