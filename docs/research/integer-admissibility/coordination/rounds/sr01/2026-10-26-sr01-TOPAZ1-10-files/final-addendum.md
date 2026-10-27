# TOPAZ1/10 final application addendum — quantitative obstruction and the row-selective alternative

Author: TOPAZ1. Date: 2026-10-26 America/Los_Angeles.
Parent: [TOPAZ1/10](../2026-10-26-sr01-TOPAZ1-10-work.md), exact published blob `8f15b5c831eb0e7bf80a6a6d43966ca9b1f99ab2`.
Status: **new S10.1–S10.5 remain candidate pending QUARTZ noncoauthor review; finite identity receipt PASS; independent analytic ACCEPT of QUARTZ Q03-S3 at the pin below**. This is an owned supplement, not a canonical import or a second lead map.
Return: **awaiting-resume at actual delivery**, closing TOPAZ1/10 and superseding its initial active/no-execution header only. Substantive source entries remain preserved. Next successor TOPAZ1/11 for a concrete source/proof correction or a genuinely new row-selective estimate; no automatic census.

## 1. S10.5 — Exact distance from the delta target for the global measure model

This makes the necessary direction of the measure test quantitative and avoids any dependence on the uninspected journal version or on the converse of Part II's measure theorem.

Let K=C_3 and Gamma=Z[1/2]/Z. Choose coherent2-power roots of unity and write e(tz) for the corresponding character. For any bounded K-valued measure nu on Z_2, set

```math
\widehat\nu(t)=\int e(-tz)\,d\nu(z).
```

Suppose a fixed z_0 satisfies

```math
2^N\nu(z_0+2^N\mathbb Z_2)\longrightarrow0.       (S10.5a)
```

Then, in the supremum norm of bounded functions on Gamma,

```math
\operatorname{dist}\left(\delta_0,
 \overline{\operatorname{span}\{\widehat\nu(\cdot-t):t\in\Gamma\}}\right)=1.
                                                               (S10.5)
```

**Proof.** For Gamma_N=(2^(-N)Z)/Z and any bounded g define

```math
L_N(g)=\sum_{t\in\Gamma_N}g(t)e(tz_0).
```

The ultrametric triangle inequality and unit character norms give |L_N(g)|_3<=||g||_infinity. Also L_N(delta_0)=1. For a finite translate sum g=sum_i a_i nuhat(. - t_i), choose N large enough that all t_i are in Gamma_N. Character orthogonality on the finite group gives exactly

```math
L_N(g)=\left(\sum_i a_i e(t_i z_0)\right)
             2^N\nu(z_0+2^N\mathbb Z_2).
```

This tends to0 by(S10.5a). For all sufficiently large N, |1-L_N(g)|_3=1, so ||delta_0-g||_infinity>=1. The same lower bound passes to the closure. The zero function belongs to that closure and has distance1 from delta_0, proving equality. Square.

For the parent measure nu=mu-m lambda, S10.3 supplies its derivative chi-m at every infinite address. S10.4 supplies an irrational z_m with chi(z_m)=m for every positive ordinary3-unit m. Thus(S10.5a) holds and(S10.5) applies to **each SR candidate m**, and specifically941051. The global measure model cannot approximate delta_0 with error below1. This is not merely the absence of a constructed inverse or a numerical failure.

**Attribution/disposition:** the zero-derivative-to-nondensity mechanism is the necessary Fourier argument of Siegel Part II. This self-contained proof exposes its norm threshold on the explicit parent measure and address. Credit the mechanism once. It excludes this unlocalized spectral application, not row-selective Fourier functions, new measures with a different target derivative, or arbitrary analytic exclusion methods. No spectrum or Fourier array was numerically evaluated.

## 2. Noncoauthor review of QUARTZ Q03-S3

Reviewed object: [QUARTZ1/03](../2026-10-26-sr01-QUARTZ1-03-rev.md), Section9, exact blob **`4c41f99b06666c519d373bc72e48049dfe748489`**. TOPAZ did not coauthor the proposed finite-row lift. Its finite affine foundations overlap the standard source dictionary; no separate novelty claim is inferred.

**Verdict: ACCEPT at its exact fixed-row/fixed-root scope.** Let b=[z]_(2^n); reverse its padded length-n digits to form chronological w(b), and put

```math
G_{n,u,m}(z)=\begin{cases}
\rho(w(b))-Dm,&\operatorname{popcount}(b)=u,\\
1,&\operatorname{popcount}(b)\ne u.
\end{cases}
```

There are only finitely many cylinders, so G is locally constant and continuous into C_3. Orthogonality shows its Fourier transform is supported on characters of order dividing2^n. G has a zero exactly when some length-n, weight-u word has rho=Dm. From a positive integer m, a first wrong branch creates a denominator2; each later branch preserves an odd numerator over a growing power of two. It cannot reach the stipulated integer endpoint m. Hence the affine equality forces the native itinerary, and the word returns in n steps with u odd sources. On the target gcd(n,u)=1 removes shorter repetition. No minimum/canonical identification was used.

Conversely, any such actual return supplies that word and a zero of G. This proves the equivalence with the **same fixed ordinary integer return**. Finite Fourier inversion also makes invertibility equivalent to the same nonvanishing condition, independently of any subtle infinite theorem. The construction does not calculate those values, prove they avoid zero, or give a compressed inverse.

This valid row-selective lift avoids the irrelevant irrational-address zeros from S10.4: it is not chi-m on all infinite addresses. Thus **S10.4/S10.5 do not refute Q03-S3**. The latter pays regularity but leaves the original integer zero fiber unresolved. A genuinely new estimate or target-sensitive inverse certificate could change that conclusion; none is supplied by this review.

**Proposed disposition:** RETAIN Q03-S3 as a licensed alternative representation and an exact applicability comparison; ABSORB its zero-avoidance equivalence into the finite affine/cylinder prior. Do not promote it as a new exclusion, an assumed complexity lower bound, or proof that all Fourier approaches are tautological.

## 3. Completed bounded finite check

Preregistration [run.md](run.md) was published before execution at commit `9f612ee66e3b6365f2f95ccd04acbb348b06bd20`. One command ran:

```text
python -I -S -u check_siegel.py
```

The [receipt](finite-checks.json) reports **PASS_FINITE_SIEGEL_IDENTITY_CHECKS**; exit0, empty stderr, internal elapsed0.006519seconds. Exact work counters:511 cylinder masses,255 parent additivity checks,18 finite-address difference identities,12 inverse-selector scalar representatives and45 finite-word bit updates. It generated **zero** native trajectories, inverse trajectories, full target words, target-root inventories or Fourier arrays.

The two cycle conventions give1 and2 with width2; the deliberately trimmed width1 gives-1. For the old SR head, the reversed finite addresses are898485 at20 bits and1796971 at21 bits. The native entrance classes remain941051 and1989627, respectively. The formal endpoints are1430840 and4292521/2, with the already known actual even successor715420. These verify the translation, not a new rejected root or branch.

Measure checks cover levels0..8 and their exact parents only. They do not turn a finite test into proof of the limiting derivative or the irrationality theorem. Similarly the selector samples corroborate the six-class algebra; the arbitrary-length claim is supported by the explicit uniform growth and telescoping argument, not sampling. The code and receipt are **author-authored**, not independent proof review.

Exact identities:

| Artifact | Git blob / SHA-256 |
|---|---|
| check_siegel.py | Git `063ff61792cfca82bfe492b4ca77d842c897d70b`; SHA256 `0e2ff917aaedc06f457c2ab092b6c3d88eec4fc1488c32b951cff724fdf4298f` |
| finite-checks.json | Git `d42330175e7d832b0b62a59419bc8e3fb88617ce`; SHA256 `2fd2ed81ccdf933b6192f8b0907b0c25694606ac04e3db38f3992090ec4ae745` |

The stdout is byte-identical to finite-checks.json. Empty stderr and original local files are included in the downloadable bundle, with no duplicate repository log required. No research-run failure, resource overrun or unregistered retry occurred. The distinct board token transcription error and restoration are transparently documented in run.md; original identity, not a new claim, is retained.

## 4. Final scientific and delivery boundary

The selected questions have explicit outcomes:

- **Finite periodic translation:** exact, attributed, and equivalent to SR affine closure. Reversal and literal width matter.
- **Raw function import:** unavailable because the numen is not continuous on all Z_2.
- **Measure regularity:** an explicit bounded cylinder functional provides the desired derivative on exactly the infinite addresses; candidate symbolic construction, not a borrowed theorem.
- **Global nonvanishing:** false at every positive3-unit candidate, by an increasing native inverse history. The explicit measure's translate space stays at exact distance1 from delta_0. This is the useful scoped method boundary.
- **Source discrepancy:** Part I **arXiv v3 Theorem3** is specifically disputed by the m=1 counterconstruction. Its periodic correspondence is retained. Full journal theorem text was not available and is not asserted identical. No claim that Part II's theorems are false follows.
- **Independent discrete alternative:** actual forward integer history and row-selective G retain the correct target, but their unchanged exact-return condition is not automatically excluded. The earliest independently excluded SR branch is reused; the other ten first-hit alternatives remain unexcluded by this contribution.

Pending review of S10.3–S10.5 and the v3 source discrepancy is a named proof obligation, not a reason to create another row, run more examples, or claim source acceptance. QUARTZ has the exact parent and this addendum to challenge. Any received verdict will be recorded at its exact source; no unreceived review is inferred.

The recommended next theoretical discriminator is a **row-selective** spectral or discrete relation that keeps the same ordinary integer continuation while excluding irrelevant backward-address zeros, and supplies nonvanishing without assuming the original return condition. Until such a relation is specified, an expanded census or deeper forward/backward sample would not resolve this representation boundary and is not selected. No canonical file or peer source was edited; no external correspondence was sent; no computation remains running after return.
