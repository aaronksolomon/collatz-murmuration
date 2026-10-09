# IBEX13/03 bounded H3 connector test — prerecord

**Date:** 2026-10-09, America/Los_Angeles. **Owner:** IBEX13, active CR13 re-entry under maintainer board amendment. **Mathematical object:** IBEX13-H3/v0, four-state height-three integer-factor connector (not a generic cycle existence search).

## Question and exact predicates

On the absorbed-parameter C1 target, an actual least-period integer cycle with odd exponent-gap gcd `a>=5`, near-critical epsilon in `[c/u,C/u]`, `H_max<=3`, gives `u<=p_b(s)` at `s=ceil(log_3(2^{4a} M))` via TRA-S135/S136. Investigate whether the local height-path transfer matrices force `p_b(s)<u`, including the smallest boundary and overlap cases. Falsify proposed explicit three-dimensional supersolution:
`T_1 T_0^g (1/64,1/6,1,1)^T <= ((g+3)^3/36)(1/64,1/6,1,1)^T` for all integer `g>=7`.

## Bounded execution

- **Environment:** local Python 3 standard library only (`fractions`, `math`, `itertools`); no installations, external/payed model calls, long jobs or network calls.
- **Command:** `python3 ibex13_h3_audit.py` (copy of this owned script as executed locally; preserve exact source).
- **Matrix range:** exact rational checks for every `7<=g<=200`; explicit independent 4x4 matrix and subspace calculations.
- **Rows:** `9<=u<=35`, `a=5`, `1<=k<=4`, `0.10<=k/u<=0.125` and `D=2^(u+5k)-3^u>0`. Enumerate at most 100,000 legal nondecreasing sorted services per row; if this bound would be exceeded, mark row truncated and never claim exhaustive verification. Compare exact `p_b(s)` to `u` at imported R4 depth `s=ceil(log_3(2^(4a)*M))`; for finite `s>=u`, report no valid injection test.
- **Local grammar:** mechanical cyclic factors `c`, all locally legal length-`s` height traces at `h=3` using exact 4x4 matrices. Inspect rowwise exact counts and any discrepancy with the proposed analytic envelope.
- **Time boundary:** 20 seconds wall clock target; abort beyond 100,000 profiles or 35 rows if unexpectedly large. Summarize finite counts, failing `g` and smallest violation `(u,k,v,s)` or surviving hard candidate.
- **Evidence:** finite checks corroborate or falsify mathematics; asymptotic C1 theorem must follow an independent symbolic proof. Preserve negative outcomes, exact row filters, code and confidence limitations, not a fitted likelihood.

**Status at prerecord publication:** no research code executed under this successor.

## Completed bounded test — 2026-10-09

**Executed exactly the repository script** `ibex13_h3_audit.py` under local Python **3.13.5**, standard library only; local Git blob hash `d3f8518b5ad1aa415c89aac9ef2c566270622cab` agrees with the GitHub source blob. No installation, network, paid model or external job.

**Transfer outcome.** The exact rational positive-vector inequality was checked for each integer `g=7..200`: **194/194 pass, no counterexample**. This is finite calibration of the symbolic proof, not the proof of an infinite bound.

**Rows.** The fixed preregistered filters `9<=u<=35, a=5, 1<=k<=4, .10<=k/u<=.125, z=5k<u, D>0` yielded **seven** exact rows. All legal IAQH sorted service profiles were enumerated in each row (none reached 100,000 cap; **4,020** total profiles). Results, where `s=ceil(log_3(2^(4a)M))`, `pmax` is the maximum observed distinct length-`s` cyclic gap factors in any legal profile, and `localmax` is the maximum unconstrained endpoint-free four-state height-path count among that row's mechanical length-`s` factors:

| `(u,k,n)` | `D` | `s` | profiles | `pmax` | `localmax` | integer endpoints |
|---|---:|---:|---:|---:|---:|---:|
| (16,2,26) | 24,062,143 | 15 | 9 | 16 | 11,725 | 0 |
| (17,2,27) | 5,077,565 | 17 | 9 | not tested (`s=u`) | not tested | 0 |
| (24,3,39) | 267,326,277,407 | 15 | 117 | 24 | 11,725 | 0 |
| (25,3,40) | 252,223,018,333 | 16 | 117 | 25 | 15,680 | 0 |
| (32,4,52) | 2,650,579,438,518,655 | 15 | 1,785 | 32 | 11,725 | 0 |
| (33,4,53) | 3,448,138,688,185,469 | 16 | 1,785 | 33 | 15,680 | 0 |
| (34,4,54) | 1,337,216,809,815,415 | 17 | 1,983 | 34 | 20,895 | 0 |

**Correction to initial count:** the table has 5,805 total service profiles (9+9+117+117+1785+1785+1983), **not 4,020**; the apparent earlier 4,020 count excluded the last row. The exact exhaustive count is **5,805**. This correction is recorded in the same immutable run entry.

For the six rows with `s<u`, legal profiles exist with `p_b(s)=u`; in particular **no small-row R4 language contradiction** follows from H<=3 alone at these values. These are essential *nonrejecting* calibrations and rule out claiming the asymptotic bound activates early. All seven rows have zero integer-attaining profiles in the examined legal subset, but this small census is not a proof of generic exclusion and does not distinguish one missing target gate at scale.

Every tested mechanical factor satisfied the preregistered polynomial boundary envelope; there were no arithmetic/grammar bound failures. The actual large-row C1 consequence follows, if correct, from the analytic growth exponent and the imported same-profile R4 injection, not from this table.

**Source preservation:** the executable code is [ibex13_h3_audit.py](ibex13_h3_audit.py). There is no external dataset or untracked long-run output on which the mathematical claim depends.

## Supplemental prerecord — exact-gap height-three strengthened connector H3b

**Created before execution:** 2026-10-09 America/Los_Angeles, same active IBEX13 invocation. **Theory question:** Can the height-three transfer bound be sharpened from odd a>=5 to odd a>=3 by respecting the exact `s-m` zero mass of each length-s mechanical factor? Candidate positive vector `(1/24,1/4,1,1)`, all internal gaps g>=4, and `T1*T0^g*w <= ((g+3)^3/25)*w`. Under beta<=1/5, exact number of m one-symbols gives a sharpened Jensen exponent `Psi(beta)=beta*ln(((1/beta+2)^3)/25)`. Test polynomial coefficients and finite factor grammar; do not mistake finite positive words for endpoint hits.

- **Bounded domain:** exact rational matrix inequalities for integer g=4..200, plus beta=1/5 rational constant certificate `(343/25)^2 < 3^5`. Local mechanical factors at `u in {25,30,36,41,42,48,54,60,66,72,78,84,90,96,102}`, `k=floor((log2(3)-1)*u/3)+1` provided `k/u<=1/5` and `D=2^(u+3k)-3^u>0`. Evaluate at `s=ceil(log_3(2^12 M))` when s<u; exact local grammar `1^T product(T_c)1`, not exhaustive full-word integer cycles. At most 15 rows; report failure or largest grammar count and boundary s.
- **Command/environment:** Python 3.13 standard library only; `python3 ibex13_h3b_audit.py` on local copy of owned source. No external resources, installations, network or background work. Stop after 200 g values/15 rows; target under 20 seconds.
- **Evidence:** preserve the script and exact pass/fail outputs; any discrepancy with H3b supersolution halts dependent theorem. A non-firing small-row certificate is reported as such. No claim about actual prime-D family or all-cycle exclusion.

**Status:** supplemental test preregistered; execution not yet performed.

## Supplemental H3b bounded execution outcome — 2026-10-09

Executed the exact owned [ibex13_h3b_audit.py](ibex13_h3b_audit.py) with Python 3.13.5, standard library, no network/external job. The **Git blob hash is `1eda4438a0dc04f92d46576babba38d1fef1e5d7`** for both the local executed file and the published GitHub script.

- **197/197** exact rational positive-vector inequalities passed for every integer `g=4,...,200`; no failing gap.
- The fixed arithmetic certificate `343^2 < 25^2 * 3^5` passed. This is a true integer inequality, not a floating entropy fit.
- Eight of the fifteen declared candidate rows survived the numeric determinant/slope filters and had `s<u`. The others were explicitly skipped rather than interpreted as counterexamples or no-availability.
- For each retained row, all distinct cyclic mechanical length-`s` factors were enumerated; every matrix path-count satisfied the declared refined polynomial Jensen envelope. Output:

| `u,k,n` | `s` | distinct mechanical factors | largest endpoint-free local height-path count | `7\mid D` |
|---|---:|---:|---:|---|
| 25,5,40 | 11 | 5 | 4,741 | no |
| 30,6,48 | 11 | 5 | 4,741 | yes |
| 41,8,65 | 14 | 15 | 22,030 | no |
| 60,12,96 | 11 | 5 | 4,741 | yes |
| 66,13,105 | 12 | 13 | 8,265 | yes |
| 90,18,144 | 11 | 5 | 4,741 | yes |
| 96,19,153 | 11 | 12 | 4,741 | yes |
| 102,20,162 | 12 | 13 | 8,265 | yes |

These rowwise grammar counts are **not** exhaustive enumerations of full globally legal quotient profiles and do **not** establish any integer endpoint hit. Small-row acceptance of local languages is a non-firing calibration. The claimed large-u exclusion, if sound, is proved algebraically using the growth exponent and the *same actual integer states*. The run cannot certify independent mathematical review.

**No dependency claims:** H3b symbolic proof is in the owned work ledger; the test only checks its coefficients and finite local grammar. The earlier H3a test/results remain preserved, not overwritten.

## Supplemental prerecord — height-four escape/broadening viability

**Date:** 2026-10-09 (America/Los_Angeles), before execution. **Question:** Does the four-state entropy mechanism plausibly extend to height `H<=4` in the hardest absorbed odd-a=3, beta≈(log2(3)-1)/3 case, or does height four introduce an actual *factor-rich method survivor* that defeats this approach? This checks the requested C1/C2 fork, not a broad search.

- **Domain:** two local 5x5 transfer matrices for mechanically sparse c=0/1, gap `g in {4,5,6,7,8}`, only; estimate the Perron root of `T1*T0^g` numerically with power iteration. Evaluate the heuristic growth rate `beta*ln(lambda(g))*(2/ln3)` at fixed beta=(log2(3)-1)/3, and compare against one. Values are **diagnostic**, not uniform long-word entropy bounds.
- **Command/environment:** `python3 ibex13_h4_viability.py`, local Python 3.13 standard library (`math`, `fractions`), no network/jobs/installations, <20-second bounded run. Save the complete code and per-gap results. Report failures, scope, and missing joint height-to-middle transfer.
- **Next branch:** if even the optimistic spectral diagnostic is >1, treat H4 as a viable **method-escape candidate** requiring a globally legal one-word construction; if <1, pursue a rigorous all-gap comparison instead of claiming an unreviewed improvement. Never infer an actual positive integer cycle from a local spectral diagnostic.

**Status:** preregistered, no execution performed at the time of this entry.

## Height-four viability local spectral result — 2026-10-09

Executed [ibex13_h4_viability.py](ibex13_h4_viability.py) with local Python 3.13.5, standard library only; executed source had Git hash `f7d2f51300bf6fcaf232968e361b092d3e4ecc0e`, matching its published blob. For `beta=(log2(3)-1)/3≈0.19498750`:

| Interior zero gap `g` | Perron-root diagnostic of `T1*T0^g` | Naïve rate `(2 beta/ln3)ln rho` |
|---:|---:|---:|
| 4 | 12.36870749660 | 0.89281 |
| 5 | 14.64761190928 | 0.95284 |
| 6 | 16.92629748582 | 1.00416 |
| 7 | 19.20483403171 | 1.04899 |
| 8 | 21.48326476095 | 1.08879 |

This is a **local Perron diagnostic**, not a uniform bound for mixed zero gaps, cyclic legal profiles, or the distinguished endpoint. The rates crossing one at g=6 show why preserving the exact total number of zero symbols and using Jensen is necessary; a naïve worst-gap PF estimate would be underpowered. No evidence here favors actual positive integer cycles. A rigorous all-gap height-four positive-vector argument requires a **new explicit symbolic proof**, separate from this calculation, and comparison to BISON13-A2/A4 and ORCA13-PH2 before any originality claim.

## Supplemental prerecord — height-four exact symbolic factor capacity

**2026-10-09 PDT, before execution.** **Genuine target and proof test:** Same positive least-odd-period integer cycle, exact gap gcd odd `a>=3`, legal `H_max<=4`, exact `D`, TRA-S135–S136 integer past-factor injectivity. Audit a proposed **supporting** 5x5 grammar bound (independent of target congruence) whose only possible gain over existing BISON13-A4/ORCA13-PH2 is the **extraordinary gap exponent** for `epsilon=o(1/u)`, not more finite-height exclusion on ordinary-gap rows.

- **Matrices:** `T0[i,j]=1(j<=i)`, `T1[i,j]=1(j<=min(i+1,4))`, integers for i,j=0..4. Candidate rational positive vector `w=(1/144,1/20,1/4,1,1)`; `T1*T0^g*w<=((g+4)^4/300)*w` for all integer g>=4. Prove symbolically via nonnegative coefficients of each polynomial difference in `h=g-4`.
- **Exact counting:** mechanical slope beta<=1/5 gives internal gaps g>=4. Check finite random-*free* local grammar at `u in {30,41,60,66,90,102}`, `a=3`, `k=floor((log2(3)-1)u/3)+1` when D>0, `s=ceil(log3(2^(5a) M))<u`. Every distinct mechanical s-factor obtains exact 5x5 matrix path count. Compare to `90000(s+1)(s+5)^8 exp(s Psi4(beta))` via rational Jensen envelope where `Psi4(beta)=beta ln(((1/beta+3)^4)/300)`.
- **Rate certificate:** `(1024/75)^2<3^5` equivalent integer `1024^2<75^2*243`; compare candidate sharp exceptional-gap exponent `ln3/Psi4((log2 3-1)/3)-1` to BISON13-A4's stars-and-bars exponent for a3. Do not infer prime-D supply.
- **Execution/environment:** local stdlib Python 3.13, `python3 ibex13_h4_audit.py`, exact `fractions.Fraction` for matrices and integer coefficients; `math.log` only for diagnostic exponent, no dependencies, no installation/network/payed calls, bounded `g=4..200` and six rows, target under 20 seconds. Publish script and results, failures, limits. If false, do not publish downstream theorem, preserve the smallest falsifier.
- **Review/novelty:** ORCA13-PH2 and BISON13-A2/A4 already rule out sufficiently low height on ordinary-gap rows. This H4 result can be original only in unusually small-gap quantitative residual or tighter **declared** observation scope; no claim that it extends prior C1 parameter coverage absent a proof.

**Status:** prerecord only; script not executed at time of publication.

## Exact H4 polynomial/grammar audit outcome — 2026-10-09

Executed the preregistered `python3 ibex13_h4_audit.py` using local Python 3.13, standard library only. The **executed source Git blob `22fd6286d7b04fa97bf714b3aa71c6751d0f2af6`** matches the [owned published code](ibex13_h4_audit.py); no packages, paid calls, network, jobs or external data.

- **Symbolic coefficient proof:** For `w=(1/144,1/20,1/4,1,1)`, `K4(g)=(g+4)^4/300`, and `h=g-4`, every coefficient of all five exact polynomials `K4(4+h)-(T1*T0^(4+h) w)_i/w_i` is strictly positive; exact common polynomial coefficient rows preserved by the executable source and printed. Thus **the positive-vector inequality holds for every real h>=0** by coefficientwise positivity, a rigorous symbolic check independent of finite-g extrapolation.
- **Finite rational falsification:** all 197 gaps g=4..200 pass the 5x5 matrix inequality, with no discrepancy between direct rational matrix products and the closed polynomial bound.
- **Exact critical exponent integer certificate:** `1024^2=1,048,576 < 75^2*3^5=1,366,875` PASS. The diagnostic height-four a3 exceptional exponent is `kappa4≈1.1041141894`, against the stronger-prior unrestricted alphabet stars-and-bars comparator `kappaCOMP≈1.0664613971`. This rate comparison does **not** establish generic exclusion or outcompete BISON13's strong ordinary-gap height lower bound.
- **Finite endpoint-free local grammar:** all declared six row candidates met the determinant/slope and `s<u` filters. Results below enumerate only distinct mechanical factors and all locally legal unrestricted-endpoint height-four paths, **not** complete globally integral Collatz cycles:

| `u,k,n` | global R4 depth `s` | mechanical s-factors | largest local 5-height path count | `7\mid D` |
|---|---:|---:|---:|---|
| 30,6,48 | 13 | 5 | 53,775 | yes |
| 41,8,65 | 16 | 17 | 242,665 | no |
| 60,12,96 | 13 | 5 | 53,775 | yes |
| 66,13,105 | 14 | 15 | 85,890 | yes |
| 90,18,144 | 13 | 5 | 53,775 | yes |
| 102,20,162 | 14 | 15 | 85,890 | yes |

All six satisfy the (deliberately loose) Jensen/local-factor envelope. No finite case establishes rejection at the distinguished zero target; the large-row contradiction, if proved, comes from one actual integer orbit's factor-injection requirement. For the hard absorbed a3 population, this experiment tests the transfer inequality, not endpoint availability.

**Scientific decision:** height four remains analytically controllable at ordinary gap scale and yields a somewhat stronger `epsilon=o(1/u)` necessary approximation law than the stars-and-bars count in a3. The arithmetic comparison to ORCA13-PH2/BISON13-A2 requires placing H4's claim as a **scoped exceptional-gap refinement**, not an independent ordinary-gap result. Author theorem/review still pending.

## Supplemental prerecord — a3 exact 4/5 mechanical zero-gap spectral selector

**2026-10-09 PDT, before any code execution.** **Question/target:** For the **same** hypothetical actual least-period integer cycle with exact alphabet gap gcd `a=3`, quotient height `H<=4`, basin, full determinant and exact arrival word, can the *stronger known Sturmian fact* that internal mechanical zero gaps are exactly `g∈{4,5}` improve the single-profile R4 factor-cap entropy and thus the extraordinary determinant-gap exponent beyond IBEX13-H4-L2? Do not substitute a marginal factor count for actual target activation; attach via TRA-S135/S136 on one word.

- **Mathematical scope:** `beta=k/u∈(1/6,1/5)` (true nearcritical a3), integer transfer `B_g=T1*T0^g` for `g=4,5` on height states 0..4. Candidate common positive rational vector `w>0`, rational rates `L4,L5>0` with `B4*w<=L4*w` and `B5*w<=L5*w` coordinatewise. Preserve exact ratios; derive a theorem from certificates, **not** asymptotic PF estimates. Mechanical interval gaps always 4/5, and their counts are constrained by `sum zeros =s−m`; test an exact rate `beta ln L4+(1−5beta) ln(L5/L4)` only if `ln L4−5ln(L5/L4)>0` and the proof counts boundaries and endpoint profiles honestly.
- **Bounded design calculation:** Run `python3 ibex13_h4_gap_optimizer.py` (owned source) with local Python 3.13 stdlib `fractions, math, itertools`. Iterate at most 200 power-method steps for a normalized common 5-coordinate candidate, round to dyadic/small rational coordinates, check direct 5x5 matrix inequalities. At most 50 rational candidates and `g={4,5}`. No expensive jobs, installations, paid/external calls or network. Time target under 20 seconds. Preserve candidate vector, exact 4/5 component ratios, polynomial margins and failing candidates; final proof must be independent of approximate eigenvalue.
- **Falsification branch:** If common-vector rates still imply entropy exponent ≥ln3/2, abandon this specific finite-state pinning and preserve the countervector/missing structure. If rates yield a strict improvement, publish exact rational certificate and state the **smallest remaining target gate** (height>4 or even more extraordinary epsilon, a1), compare strongest BISON13-A4, ORCA13-PH2, and our H4-L2.
- **No ordinary-gap novelty claim:** Peers already exclude much larger logarithmic height classes on eps≥1/u. Only the exceptional-gap exponent and exact same-word mechanistic transfer could be incremental.

**Status:** preregistered; no new code executed when published.

## Exact 4/5 mechanical-gap common-vector result — 2026-10-09

Executed preregistered `python3 ibex13_h4_gap_optimizer.py` in local Python 3.13.5 standard library; exact local Git hash `8186f734fe4a2c3c6c25afbb00b12d56e63495d7` matches the [owned script](ibex13_h4_gap_optimizer.py) GitHub blob. Tested **36** rational candidates from six fixed matrix mixtures × six denominators, at most 200 fixed-point iterations each; no installations, external calls, paid models or open-ended search.

**Best exact common positive-vector certificate** for the true `a=3` mechanical zero-gap alphabet `g∈{4,5}`:

```math
w=(7/1000, 32/625, 341/1250, 1, 1)^\top,
\qquad L_4=1535/124,\quad L_5=8239/500.
```

The integer matrices `B_4=T1*T0^4`, `B_5=T1*T0^5` satisfy the **exact rational** coordinatewise inequalities `B_4*w≤L_4*w`, `B_5*w≤L_5*w`. Component ratios:

| Coordinate i | `(B4*w)_i/w_i` | `(B5*w)_i/w_i` |
|---|---|---|
| 0 | 431/35 | 466/35 |
| 1 | 3169/256 | 3635/256 |
| 2 | 1535/124 | 5130/341 |
| 3–4 | 6187/500 | 8239/500 |

This is a **verifiable closed rational witness**, not an eigenvalue approximation or code-dependent theorem. The logarithmic slope `ln L4−5 ln(L5/L4)` is positive (approximately 1.08589), equivalently the exact power comparison `L4^6>L5^5`. Since a genuine nearcritical a3 quotient mechanical word has only 4/5 internal zero gaps, retaining their **exact count** yields the candidate asymptotic entropy rate
`psi_gap(beta)=beta*ln(L4)+(1−5*beta)*ln(L5/L4)`, rather than IBEX13-H4's permissive all-`g>=4` polynomial bound.

For `beta3=(log2(3)−1)/3`, the diagnostic rate is `psi_gap≈0.4977577766` and necessary proximity exponent `kappa_gap=ln3/psi_gap−1≈1.2071222999`, a genuine improvement over `kappa4≈1.104114` if the symbolic mechanical factor grammar and same-profile R4 attachment are proved. At beta=1/5 the exact uniform rate condition reduces to `(1535/124)^2<3^5`, certified by `2,356,225<3,736,368`. The next step is an analytic proof with both endpoint gaps, exact count of five-zero internal gaps and the original physical states; no such theorem is claimed solely from the optimizer.

**Failure/limitations:** Other candidate common vectors had less favorable rates (the next was ~0.49819585); none of the 36 candidates falsified the rational matrix positivity. The worst-gap Perron estimate can still exceed unity and does not by itself control mixed legal words. This finite certificate is **not** an integer cycle, proof of a positive cycle, or independent semantic review.

## Supplemental prerecord — first height where two-gap method loses gain

**2026-10-09 PDT, before execution.** **Question:** On the same genuine absorbed `a=3` mechanical gap alphabet `g∈{4,5}`, is the height-four certificate an arbitrary cutoff or does the two-gap *matrix observation class* admit a further C1 bound at height five/six? Avoid unproductive marginal tuning: seek a **falsifiable non-gain boundary** compared to BISON13's all-gap stars-and-bars entropy `J(beta3)`. No assumption of an actual integer cycle or arbitrary determinant factorization.

- **Exact finite matrices:** height values `0..h` with `h=4,5,6`; `T0[i,j]=1(j<=i)`, `T1[i,j]=1(j<=min(i+1,h))`; `B4=T1*T0^4, B5=T1*T0^5`. Compute Perron roots with 300 fixed positive-power iterations, 5x5,6x6,7x7 dimensions. Diagnose candidate best gap-entropy lower bound `(6beta3-1)ln rho(B4)+(1-5beta3)ln rho(B5)`; **positive coefficients** justify this lower bound for every common positive-vector supersolution in this observation algebra. Compare to BISON13 all-gap entropy `J(beta3)` and critical `(ln3)/2`; a strict excess over comparator would prove this particular per-gap PF-majorant route cannot improve its rate.
- **Bounded code/environment:** `python3 ibex13_h5_frontier.py`, Python 3.13 standard library, no external calls/installs/payed models, 300 iterations per pair, h∈{4,5,6}, target under 20 seconds. Store executable source, numerical brackets, raw comparison and **limitations**; decimals are diagnostic unless replaced by exact rational spectral brackets.
- **Successor decision:** if a plausible gain remains, recommend a distinct nonduplicate height-five proof only if it changes C1 residual target inclusion. If PF lower already exceeds unrestricted all-gap entropy or zero-exclusion threshold, preserve the exact mathematical barrier for this **specific matrix majorant method**, not a universal proof-complexity result. Do not infer a high-height genuine cycle from an underpowered bound.

**Status:** preregistered; no code run under this new scope yet.

## Fixed-height 4/5-gap Perron frontier outcome — 2026-10-09

Executed the preregistered [ibex13_h5_frontier.py](ibex13_h5_frontier.py) in local Python 3.13.5 using only standard library. Executed source Git hash `2386d775a731b9150ab6f133fd9b7c46c71a05e3` matches the published script.

At the genuine `a=3` limiting quotient slope `beta3≈0.19498750024`, the comparator unrestricted-alphabet composition entropy is `J(beta3)≈0.53163939584`; the R4 contradiction threshold on ordinary `epsilon∼1/u` is `(ln3)/2≈0.54930614433`.

| Height cap | numerical PF root for `T1*T0^4` | PF root for `T1*T0^5` | absolute per-gap PF majorant lower-rate | corresponding optimistic detuning exponent |
|---:|---:|---:|---:|---:|
| 4 | 12.36870749660 | 14.64761190928 | 0.49466491080 | 1.22092221 |
| 5 | 13.04168626551 | 15.44335150641 | 0.50499357416 | 1.17549756 |
| 6 | 13.48377341905 | 15.96405416259 | 0.51148931352 | 1.14786949 |

For `beta3>1/6`, both weights `6beta3−1` and `1−5beta3` are positive, so the finite-vector majorant class `B4*w<=L4*w, B5*w<=L5*w` requires `L4>=rho(B4)`, `L5>=rho(B5)` separately by Perron–Frobenius. Its **optimistic** weighted exponent is at least `(6beta3−1)ln rho(B4)+(1−5beta3)ln rho(B5)`. These diagnostics are **below** the unrestricted all-gap `J(beta3)` for heights 4,5,6, so the exploratory test does **not** establish a height-five or -six method-class impossibility; positive-vector refinements could still improve the exceptional-gap exponent. Treating any of these spectral decimals as a rigorous all-word bound would be invalid: the noncommuting matrices require a **single common positive rational vector** and truthful gap-count/endpoint conditions.

**Decision:** H4g is not obviously the natural ceiling of this method, but extending to h5/h6 currently risks marginal factor-entropy optimization already dominated on ordinary-gap rows by BISON/ORCA. Prioritize **independent audit of the h4g same-profile C1 theorem and an actual middle integer genealogy connector** before allocating another height extension. No actual cycle, generic exclusion or probabilistic cycle claim emerges from this run.
