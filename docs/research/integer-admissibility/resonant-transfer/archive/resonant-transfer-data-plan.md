# Resonant Transfer First-Round Data Plan

Status: accepted working specification  
Date: 2026-07-22

This plan fixes the domains and claim boundaries for RT-C1, RT-C2, RT-C7,
and RT-C8 before execution.  It separates exhaustive languages from targeted
falsification samples; no sampled dataset may support an absence claim.

## 1. Coprime Pin Data

RT-C1 and RT-C2 reuse the completed deterministic CBR-E2-derived population:

- 5,874 coprime positive-rational repayment circuits;
- all on closest rows in the recorded panel;
- 22 negative base-gap records;
- two signed-first-lift survivors, both on $(65,41)$; and
- no pin-perfect record.

This is the correct first-round scale for motif extraction because the task
derives additional exact local information from already classified records. A
larger random panel would add volume before the two observed radius-two
mechanisms are understood.  It is not an informative population for literal
RT-R7 descent depth: every record is already known to have nonintegral rational
repayment, and the completed pass accordingly rejects all of them at the
initial cap.  The population is not exhaustive over all legal bridges and
cannot support a uniform radius or no-acceptance claim.

## 2. Exhaustive Reduced Noncoprime Languages

For a reduced coprime row $(n_0,u_0)$, enumerate every endpoint-zero legal
bridge

```math
K=(0,K_1,\ldots,K_{u_0-1},0),
\qquad
0\le K_i\le2,
```

using the exact gap-legality condition.  The first-round reduced rows are:

| Reduced row | Raw height-two words | Purpose |
|---|---:|---|
| $(5,3)$ | $3^2=9$ | toy normalization and the packet's $(10,6)$ example |
| $(8,5)$ | $3^4=81$ | exhaustive nontrivial reduced language and wild $d=13$ interface |
| $(13,8)$ | $3^7=2,187$ | larger exhaustive normalization stress test |

Illegal words are rejected, and the retained count is recorded.  Exhaustivity
claims apply only to the displayed height cap and reduced rows.

## 3. Sheet Multiplicities

Use the exhaustive reduced dictionaries without enumerating the full Cartesian
power unless it remains small.

| Multiplicity | Full rows used first | Regime | Tuple policy |
|---:|---|---|---|
| $d=2$ | $(10,6)$, $(16,10)$, $(26,16)$ | tame; exact two-block sharpening | exhaustive ordered pairs where at most $10^5$ pairs result |
| $d=3$ | $(15,9)$, $(24,15)$ | tame small-sheet modes | exhaustive tuples only for the $(5,3)$ dictionary; otherwise single-block changes and deterministic pair interactions |
| $d=13$ | $(104,65)=13(8,5)$ | closest-row wild case with $13\mid D_0$ | no Cartesian enumeration; use the exhaustive 81-object local dictionary to build exact carry-graph transitions and targeted closed walks |

The $(104,65)$ row is valuable because it reaches a ramified sheet extension
without requiring enumeration of arbitrary length-65 bridges.  Any conclusion
there concerns the declared concatenated reduced-block language only.

## 4. RT-C8 Normalization Panel

The first normalization panel consists of:

1. every retained reduced bridge used as a repeated background;
2. every single-block replacement against the zero bridge and against each
   distinct reduced-loss baseline;
3. every ordered pair for the exhaustive $d=2$ domains within the cap above;
4. deterministic two-defect placements at separations representing each
   divisor class of $d$; and
5. the packet's $(10,6)$ toy row as a fixed regression case.

For each record retain the full temporal bridge, block bridges, reduced losses,
defect vector, sheet coordinates, both boundary components, weighted sheet
functionals, CRF-R48 value, and every normalization check.  The panel is for
discovering and falsifying the exact unit/reversal formula.  The final formula
must be proved symbolically before promotion.

## 5. Larger Samples

Larger sampled bridge spaces become meaningful only after RT-C8 fixes the
coordinate normalization and RT-C9 defines the legal decoration retained by a
state.  Their role is then to find counterexamples to proposed locality,
narrow-spectrum, or lift-image restrictions.

Sampling rules for that later stage:

- stratify by reduced row, $d$, tame/wild status, height, defect rank, and
  distance from repeated background;
- include deterministic single-defect and adjacent-carry constructions before
  random examples;
- retain the seed and the exact local dictionary from which blocks are drawn;
- report sampled findings only as sampled; and
- never infer omission of a cofactor class from a sample.

Thus no larger random noncoprime run belongs in the first round.

## 6. Second-Round RT-C9 Legal-Source Inventory

The next deterministic dataset retains full legal decorations rather than
only the RT-R8 normalization functional.  It consists of:

| Family | Scope | Unique sources |
|---|---|---:|
| $d=2$ | Every ordered pair from the height-two reduced dictionaries on $(5,3)$, $(8,5)$, and $(13,8)$ | 6,614 |
| $d=3$ | Full Cartesian language from the $(5,3)$ dictionary | 8 |
| $d=5$ | Every repeated background and unique single-block replacement from the $(8,5)$ dictionary; tame because $gcd(13,5)=1$ | 217 |
| $d=13$ | Every repeated background and unique single-block replacement from the $(8,5)$ dictionary; wild because $gcd(13,13)=13$ | 553 |

The total is 7,392 unique legal sources.  Each record retains the reduced
blocks, full legal bridge and parity word, rooted numerator, binary/ternary
cylinder pair, obstruction and augmentation classes, scalar and block defect,
sheet representative, and both signed sheet boundaries.  The $d=2$ and
displayed $d=3$ languages are exhaustive under the stated height cap.  The
$d=5$ and $d=13$ languages are exhaustive only within the repeated-background
plus single-replacement template.

This is the correct scale for RT-C9 because it crosses tame and wild splitting
regimes and supplies exact decorated states for RT-C10 without making a random
absence claim.  Larger Cartesian or sampled block languages should wait until
RT-C10 identifies which collisions, carry cycles, or lift-image classes need
targeted stress testing.

## 7. Conditioned RT-C6 And Collision-First RT-C10 Screens

The RT-C6 calibration uses 10,000 seeded, unique, primitive exact-height-two
legal bridges on $(485,306)$.  It tests transported RT-C1 signatures only
inside the positive-response population remaining after R5.  The sample is
large enough to determine that the coarse signature quotient is ubiquitous,
but its finite sampled boundary forbids any absence or uniform-radius claim.
Exact full-key matches remain separately identified.

The first RT-C10 enlargement is deterministic rather than sampled.  On
reduced row $(65,41)$ it enumerates every legal prefix in two declared
languages: height cap one through length 26 and height cap two through length
21.  It keys each prefix by endpoint height and scaled partial defect modulo
$2^M D_0$; a collision would certify two distinct complete legal bridges after
appending a common zero suffix.  No collision occurs among 944,784 and
1,534,626 prefixes, respectively.  Exactness applies to those prefix
languages and that sufficient completion construction only.  Further scale is
not warranted until the collision condition is structurally enlarged.

## 8. RT-R9 Decoder And RT-R10 Interval Hull

The RT-R9 decoder reuses all 7,392 RT-C9 sources without generating a new
language.  For each source it computes the exact height-dependent carry bound,
tests $4C_H^{\mathrm{sh}}<D_0$, decodes centered differences of
$\chi_{\mathrm{sh}}$, integrates the carry, and tests constancy of the
intercept vector.  The direct RT-R6 cofactor class is retained as an
independent equivalence check.

The RT-R10 interval hull reuses the complete 5,874-record CBR-E2 structural
population.  Base-positive records remain radius-zero classifications.  On
each of the 22 base-negative records it enumerates all proper cyclic intervals,
accumulates their simultaneous coordinate bounds through radius $K-1$, and
stops at the first exactly certified positive weighted gap.  The finite result
does not define a uniform radius outside this population.

## 9. RT-C17 Exact Legal-Loss Wall

The height-two wall scan covers every reduced closest positive row with
$2\le u_0\le306$.  A three-state dynamic program computes the exact maximum
legal loss, so this stage does not enumerate exponentially many bridges and
is exhaustive on the displayed domain.

The first exact crossing, $(23,14)$, is then enumerated completely.  Its 11,169
legal endpoint-zero bridges are indexed by exact loss, translated code, full
cylinder pair, endpoint states, and support endpoints.  Because the exact
short-carry bound is one, only translated-code differences of absolute value
at most two are paired; all such unordered pairs are retained as JSONL
certificates and passed through the exact RT-R9 decoder.  This two-stage scale
separates failure of the global wall from the much thinner arithmetic
near-collision language.

## 10. RT-C18 Complete Reduced-Code Fibers

The first enlargement after the wall crossing uses reduced rows $(27,17)$,
$(29,18)$, and $(31,19)$.  Their height-two languages contain 74,709,
209,034, and 567,693 legal bridges.  A legality-aware recursive generator
streams only accepted bridges rather than scanning raw interior words.

The pass retains every legal bridge and exact loss, every non-singleton code
fiber with cylinder decorations, and every unordered pair at centered code
distance at most $2C_2^{\mathrm{sh}}=6$.  The affine-potential search then
uses the complete defect dictionary to exhaust primitive heterogeneous cycles
through length 13.  The same protocol on three larger neighboring languages
tests whether code-fiber multiplicity persists with scale.  The length bound
is explicit: no absence claim applies to longer cycles.

## 11. RT-C19 Local Fiber-Equation Transfer

The complete RT-E5 fibers on $(27,17)$ have contiguous difference support of
length 13, 14, or 15.  The transfer probe therefore fixes one interval at a
time, enumerates every legal internal word for each globally completable pair
of boundary heights, and hashes the local loss numerator modulo $4D_0$.
A collision is promoted only after reconstruction with a common legal
exterior and direct verification of the full fiber equation.

On $(46,29)$ this reduces the declared exact search from 831,061,215 complete
bridges to 16,300,071 legal segment paths across 45 windows.  The scope is
deliberately limited to the support lengths observed at $(27,17)$; longer and
disconnected difference supports remain outside the dataset.

## 12. Post-Quantization Data Boundary

RT-R13 supersedes blind enlargement of the height-two fiber datasets as a
closure search. Rows $(27,17)$, $(29,18)$, $(31,19)$, $(34,21)$, and
$(46,29)$ all lie below the exact four-quantum wall. Their retained artifacts
remain valid reduced-code and local-spectrum data.

The first meaningful height-two closure dataset is now the reduced row
$(78,49)$. Its exact seam carries belong to $\{-4,0,4\}$, and RT-R14 bounds
where two adjacent distinct bridges may first diverge. A future dataset must
therefore enumerate the eligible lifted-cylinder states and deterministic
seam edges directly, stream all accepted states and pruning counters, and
carry an independent completeness check. No $(78,49)$ run has been started.
