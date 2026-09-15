# AOP D1--D2 Probe Round — Informational Compute Handoff

Date: 2026-08-12

Status: factual handoff only; contains no task, interpretation request,
proof-route choice, or strategic recommendation

Companion context: `ia-state-packet-12.md`,
`actual-orbit-packing-results.md`, and
`directions/actual-orbit-packing-directions-01.md`.

## Scope And Notation

For a coprime positive row with $u$ odd and $z$ even steps, put

```math
D=2^{u+z}-3^u>0.
```

An ordered excursion skeleton $\mathcal S$ determines a canonical bridge
$L_{\mathcal S}$ and exact Knight boundary obstruction

```math
q_{\mathcal S}
=Q_{L_{\mathcal S}}^{\mathrm K}(\gamma)\bmod D,
\qquad
g_{\mathcal S}=\gcd(D,q_{\mathcal S}),
\qquad
d_{\mathcal S}=D/g_{\mathcal S}.
```

Exact closure is $q_{\mathcal S}=0$, equivalently $d_{\mathcal S}=1$.
Vanishing only modulo a proper factor of $D$ is a projected closure condition
and does not itself recover a positive integer orbit.

The AOP D2 plateau--cylinder interface applies only to a completed
least-period coprime skeleton. Its temporal defect rank $r_{\mathrm{def}}$
and Knight plateau count $K_{\mathcal S}$ are distinct. The finite plateau
inequality is a preprocessing gate; D2 couples the Knight repayment chain to
the `AOP-R13`--`AOP-R14` cylinders of the same recovered actual orbit.

## Current AOP Round

### D1 run-tail probes

Round 01 exhaustively optimized all $309$ profiles in $24$ registered
triples. The proposed front-loaded unique optimizer failed on $9/24$ triples,
with no maximum ties. All six tested $x_{\min}>2^{71}$ triples with
$0\le u-r\le7$ retained the front-loaded unique maximizer.

Round 02 evaluated all $1{,}174$ profiles and $2{,}834$ legal one-box edges in
$48$ triples. Each exchange graph had one local maximum, equal to its unique
global maximum; best-improvement from the front-loaded profile reached it in
at most two steps. All eight registered $x_{\min}>2^{71}$ triples had
$B=(r,u-r)$ as maximizer for $u-r\in\{8,9\}$. These are finite probe
outcomes, not an optimizer theorem.

### D2 plateau--cylinder Audit 01

The audit generated $3{,}039$ primitive sparse-excess ordered skeletons on
$27$ coprime rows. Boundary support equaled the Knight plateau count on every
record, and direct affine divisibility agreed with the Knight-boundary test on
every record. The finite plateau inequality passed $2{,}996$ and rejected
$43$ skeletons.

Among $2{,}682$ actual-scale validation skeletons, the only ten rejections
were height-zero mechanical bridges with $K_{\mathcal S}=1$; every one of the
$2{,}672$ nonzero bridges passed. No skeleton was exactly integer-admissible,
so no object entered the actual-orbit cylinder stage.

### D2 residue-deficit Audit 02

The audit evaluated $14{,}309$ distinct cyclic skeletons on twelve rows: four
exhaustive discovery rows and eight fixed-seed actual-scale beam rows.

- Direct-affine/Knight-boundary mismatches: $0$.
- Plateau passes/rejections: $14{,}299/10$.
- Exact obstruction hits and positive completions: $0/0$.
- Validation candidates with $g_{\mathcal S}>1$: $936/14{,}187$.
- Strict validation improvements after seeding: $11$.

All $122$ exhaustive candidates had $g_{\mathcal S}=1$, making their deficit
landscape constant. The largest validation gcd was $6{,}529$ at
$(u,r_{\mathrm{def}},z)=(376,367,369)$. Two validation rows remained at gcd
$1$ on all $1{,}040$ evaluated candidates each. No object entered the
cylinder stage.

## Brief Historical $D$-Factor Record

| historical program | exact finite/sampled scope | factual outcome |
|---|---|---|
| Fixed-row $\rho\bmod D$ panels, `ER1` | 14 exact anchor rows; 136-row adaptive sample; 230-row long-range sample | No reproducible special zero-residue signal. On eleven applicable exact rows, $0.895\le R_{\mathrm{CF}}\le1.008$; the adaptive occupancy error was $0.00301696\ldots$. |
| High-epoch gcd panel | $267{,}343$ records at $(n,u)=(10{,}000,6{,}309)$ across five word families | Nontrivial-gcd rates were $2.052\%$--$2.205\%$, near the $1/47$ registered comparison; $23$ records absorbed $9{,}277$; no meaningful family separation was reported. |
| Central-bridge deficit panels, including `CBR-E1` | $72{,}168$ exhaustive small bridges plus $16{,}022$ anchor and $142{,}770$ broad-grid sampled bridges | Used the same exact $D/\gcd(D,Q(\gamma))$ deficit as Audit 02. Nontrivial-gcd counts were $4{,}663$, $57$, and $7{,}492$; exact closure hits were $0$ in all panels. |
| High-floor/factor-targeted shells | exact rows $(18,11),(20,12),(23,14),(24,15)$ and sampled factors $53,929$ on larger rows | Factor-hit counts stayed near registered $1/q$ comparisons. Structured shells produced higher-floor representatives of rare hits but no reported factor bias or full closure. |
| Factor-conditioned low-height panel | $144{,}000$ height-one-or-two bridges on 24 rows selected by the part of $D$ supported on primes at most $10{,}000$ | After CBR-R5/R7, only four positive responses had nontrivial gcd: $6{,}791$ once and $2{,}593$ three times. Full closure hits: $0$. |
| Proper-factor cap incidence, `CTF-E16` | all $1{,}552{,}622$ positive profiles in ten complete finite languages; thirteen proper prime-power panels | $74{,}943$ projected-zero records; $39{,}316$ were $q$-cap-primitive. All $28$ largest-factor projected zeros retained nonzero complementary obstruction; no full lift was found. |

`ER1`, `CBR-E1`, and `CTF-E16` retain their recorded empirical statuses.
The factor-targeted shell runs are supporting historical probe outcomes, not
theorems.

## Combined Compute Boundary

The AOP round adds a D1-controlled sparse-excess population, ordered-excursion
moves, the finite plateau gate, and a reserved actual-orbit cylinder gate.
Before exact closure, Audit 02 nevertheless uses the same fixed-row cyclic
deficit as the historical central-bridge and factor-absorption work.

No current AOP probe produced an integral completed skeleton. The computation
therefore did not instantiate the AOP-only coupling between a recovered orbit
and its temporal cylinders. Historical proper-factor zeros likewise supplied
neither full closure nor a general descent to a smaller neutral object.

```math
\begin{gathered}
\text{controlled D1 profile outcomes},\\
\text{validated bridge/Knight/affine interfaces},\\
\text{row-dependent proper-factor absorption},\\
\text{no completed AOP skeleton},\\
\text{no exercised plateau--actual-orbit incompatibility},\\
\text{no uniform D2 deficit or cycle exclusion}.
\end{gathered}
```

## Principal Artifacts

- Current returns: `2026-08-11-aop-d1-run-tail-round-01-compute-return.md`,
  `2026-08-11-aop-d1-run-tail-round-02-compute-return.md`,
  `2026-08-12-aop-d2-plateau-cylinder-audit-01-compute-return.md`, and
  `2026-08-12-aop-d2-residue-deficit-audit-02-compute-return.md`.
- Historical deficit summary:
  `working_data/central_bridge_falsification/admissibility_deficit_multi_run_summary.md`.
- Historical factor-conditioned bridge summary:
  `working_data/central_bridge/cbr_r7_low_height_multi_run_summary.md`.
- Historical factor-targeted record:
  `docs/research/surveys/near-neutral-trajectories.md`, Step 7A.
- Empirical statements: `docs/research/empirical-result-index.md`, `ER1`, and
  `cap-tower-first-return-emp-results.md`, `CTF-E16`.
