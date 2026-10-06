# CTF Closure Rapid-Cycle Preregistration

Date: 2026-07-30

Status: accepted finite computation plan; implementation and execution
authorized by the user

## 1. Question

The 2026-07-30 closure-incidence synthesis proposes two falsifiable
structural claims and asks for four conditioned datasets:

1. full same-class exchanges may be strictly ordered by their integral
   Green response;
2. a projected analogue of CTF-C1 may or may not survive after replacing
   the full modulus $D$ by a proper divisor $q$;
3. the 28 large-factor projected-zero profiles and 127 large-factor raw-cap
   collisions require individual inspection;
4. the row $(27,17)$ population conditioned modulo $355=5\cdot71$ should
   measure coordination before the complementary factor $14303$; and
5. all full same-class pairs should retain their charged standard-word
   children rather than testing only neutral splits.

This round answers those exact finite questions. It does not expand to a new
row and does not choose a new proof architecture from the resulting data.

## 2. Frozen Inputs And Domains

### Conditioned-incidence domain

The complete positive E1 stream is
`working_data/cap_tower_first_return/ctf_cap_towers_all_heights_20260727_records.csv.gz`,
SHA-256
`0c81ce0232fc00e7cadd4cd1059f0a451602ded836f31727758ff3ebb7567621`.
It contains 1,552,622 positive legal profiles on exactly the ten E15 rows.
The omitted zero controls are not added to this conditioned population.

For every proper prime-power divisor already present in the E15 incidence
panel, the scan records every profile whose common-height obstruction
vanishes modulo that divisor. On row $(27,17)$ it additionally scans the
proper divisor ladder

```math
5,\ 71,\ 355,\ 14303,\ 71515,\ 1015513.
```

The distinguished **large factor** of a composite row is its largest proper
prime-power divisor. Its complementary modulus is always recorded.

### Green/charged domain

The authoritative full same-class pair catalog is
`working_data/cap_tower_first_return/ctf_closure_atoms_e1_v2_20260730_pairs.csv`,
SHA-256
`ae96a171ae9d8433b125ddebf8daee0077985284cfad7edb86d6d880f34ecb9e`.
It contains exactly 5,261 unordered positive--positive pairs: 1,019
equal-native-height M3-certified pairs and 4,242 cross-height pairs.

Every source in this catalog is homogenized at $H_{\mathrm{hom}}=z$. No
independence or random-residue assumption enters either scan.

## 3. Frozen Predicates

### F1. Green no-crossing falsification

For each pair, independently parse

```math
\Delta y
=
(\mathsf A_a^{\mathrm{br}})^{-1}
\left(
v^{\mathrm{temp},[z]}(M)-v^{\mathrm{temp},[z]}(L)
\right).
```

A pair falsifies the finite no-crossing statement exactly when $\Delta y$
has a zero coordinate or contains both a positive and a negative coordinate.
The probe records every falsifier and does not stop at the first one.

For every pair it records

```math
\min_t|\Delta y_t|,
\qquad
\max_t|\Delta y_t|,
\qquad
\frac{\max_t|\Delta y_t|}{\min_t|\Delta y_t|},
\qquad
\Delta y_0,
```

with the ratio stored exactly as a reduced numerator and denominator. It
also independently checks that $\Delta y_0$ equals the stored character
quotient.

### F2. Projected CTF-C1 falsification

For a profile with common-height obstruction zero modulo $q$, the projected
raw scalar cap character is

```math
\operatorname{CapChar}_k(L)
:=
\operatorname{Char}_a\!\left(\operatorname{Cap}_k(L)\right).
```

The projected descent predicate is

```math
\exists\,k<\operatorname{ht}(L)
\quad
\operatorname{CapChar}_k(L)\equiv0\pmod q.
```

Absence of such a proper depth is a finite counterexample to this projected
analogue only; it does not falsify full-modulus CTF-C1. The scan records all
counterexamples, not only aggregates.

At every conditioned modulus it also records:

- proper raw-cap zeros;
- repeated proper raw-cap residues;
- repeated normalized states
  $[2^{-k}\operatorname{CapChar}_k(L)]_q$;
- the complementary obstruction residue modulo $D/q$; and
- whether that complementary residue vanishes.

### F3. Large-factor near-lifts

Every large-factor projected-zero profile is written individually. Every
proper-depth pair with equal raw cap residue modulo the row's large factor
is also written individually, together with

```math
\left[
\frac{
\operatorname{CapChar}_j(L)-\operatorname{CapChar}_i(L)
}q
\right]_{D/q}.
```

A zero complementary residual would be a full raw-cap collision and must
agree with the authoritative E15 full-collision count of zero.

### F4. Charged standard-word identities

For each pair and every node $I=[s,t)$ of the canonical phase-zero
standard-word tree, record the interval source difference
$\Theta_I(\Delta v)$ and validate

```math
\Theta_I(\Delta v)
=
A_I\Delta y_t-B_I\Delta y_s.
```

At every internal node with consecutive children $I_{\mathrm L}$ and
$I_{\mathrm R}$, independently validate

```math
\Theta_I(\Delta v)
=
B_{I_{\mathrm R}}\Theta_{I_{\mathrm L}}(\Delta v)
+
A_{I_{\mathrm L}}\Theta_{I_{\mathrm R}}(\Delta v).
```

The record retains the least nonnegative and centered charge modulo $D$,
the boundary response pair, the support of $\Delta v$ in the node, and
whether either **active** child is neutral. A node with empty source-difference
support necessarily has zero charge and is not a neutral decomposition
witness. An identity mismatch is an implementation or source-integrity
failure, not a mathematical counterexample. No finite-kernel,
bounded-interval, or cone classification is assumed in advance; exact
aggregate supports will be reported after the scan.

### First-return fields

For each endpoint, top-return boundaries are the cyclic phases that enter
the maximum-height set. Their union defines the common-refinement intervals.
Each pair record retains both boundary sets and, on every common-refinement
interval, the exact dyadic coefficient, ternary coefficient, source
difference, boundary responses, and contraction check. This matches the
existing M3 first-return convention without assuming equal native height.

## 4. Exact Gates

The run is invalid unless all of the following hold:

- both frozen hashes match;
- the E1 scan consumes exactly 1,552,622 records in consecutive ordinal
  order and reproduces the ten declared row counts;
- the pair scan consumes exactly 5,261 distinct pair identifiers, split
  $1019+4242$ by equal versus unequal native height;
- the pair scan writes 173,831 standard-node occurrences, of which 84,285
  are internal, as determined solely by the frozen row counts and canonical
  standard-tree shapes;
- every stored response-integrality flag, source difference, character
  quotient, row arithmetic, and standard-tree serialization reconstructs;
- the conditioned scan reproduces 74,943 prime-power projected-zero
  profile records, 28 large-factor projected zeros, and 127 large-factor
  projected raw-cap collision pairs;
- all exact interval and standard-node identities pass; and
- failure streams remain empty.

The counts in the fifth gate are integrity checks inherited from E15, not
assumed answers to F1--F4.

## 5. Durability And Outputs

The two probes use append-only CSV or JSONL row streams plus periodically
replaced checkpoint and metadata files. Accepted records, failures,
best/worst-so-far values, arguments, hashes, counters, and current row or
pair are flushed before the next chunk. Both probes print progress or a
heartbeat at least every few seconds and handle ordinary interruption at a
checkpoint boundary.

The detached launches use:

```text
screen -dmS ctf-cond-20260730 /bin/zsh working_data/cap_tower_first_return/run_ctf_conditioned_incidence_20260730.zsh
screen -dmS ctf-green-20260730 /bin/zsh working_data/cap_tower_first_return/run_ctf_green_charged_20260730.zsh
```

Both stdout and stderr are redirected to durable logs. One factual
multi-run summary,
`working_data/cap_tower_first_return/ctf_closure_rapid_cycle_20260730_summary.md`,
will cross-link all raw artifacts and state the finite boundary of every
finding.

## 6. Stopping Rule

Complete both frozen scans even if a conjecture is falsified early, because
the user requested the full conditioned and charged datasets. After exact
gates and focused tests pass, summarize the finite findings, promote only
warranted theorem or program-shaping empirical results, run the canonical
symbol checks, and prepare the workspace for a theory-agent handoff.

Do not expand to an unconditioned new row, alter CTF-C1 or CTF-C2, or
reconcile the canonical directions/debt/TODO/navigation stack in this rapid
cycle.
