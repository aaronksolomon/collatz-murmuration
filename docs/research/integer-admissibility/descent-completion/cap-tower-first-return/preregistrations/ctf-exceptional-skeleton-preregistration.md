# CTF Exceptional-Skeleton Preregistration

Date: 2026-07-30

Status: accepted finite computation plan; implementation and execution
authorized by the user

Governing proof audit:
[`ctf-exceptional-skeleton-proof-audit.md`](./ctf-exceptional-skeleton-proof-audit.md)

## 1. Question

The exact finite round asks whether the newly audited exceptional-skeleton
identities survive independent reconstruction on the complete existing E1
profile corpus, and what finite geometry remains after standard
$(8,9,5)$ arcs are removed.

This is a counterexample-first audit of ES-A1--ES-A10. It does not search a
new row, infer an all-row theorem from finite data, or choose the next proof
architecture.

## 2. Frozen Inputs

### Complete profile corpus

The primary input is
`working_data/cap_tower_first_return/ctf_cap_towers_all_heights_20260727_records.csv.gz`,
SHA-256
`0c81ce0232fc00e7cadd4cd1059f0a451602ded836f31727758ff3ebb7567621`.
It contains exactly 1,552,622 positive legal profiles on the ten E15 rows,
in consecutive ordinal and row-lexicographic order.

The zero controls are not added. Every bridge, raw cap sequence, native
source class, height, legality inequality, and stored status flag is
independently reconstructed using the existing E15 validator before its
exceptional data are accepted.

### Existing Green-pair corpus

The secondary input is the authoritative E15 same-class catalog
`working_data/cap_tower_first_return/ctf_closure_atoms_e1_v2_20260730_pairs.csv`,
SHA-256
`ae96a171ae9d8433b125ddebf8daee0077985284cfad7edb86d6d880f34ecb9e`.
It contains exactly 5,261 pairs. This pass classifies the two endpoint
skeletons and cross-tabulates them with the already stored one-signed Green
response; it does not rerun the Green theorem predicates.

## 3. Exact Definitions

For each profile, compute

```math
H=\operatorname{ht}(L),
\qquad
c_h=\operatorname{comp}_{\mathrm{temp}}(h),
\qquad
m_{\mathrm{top}}=c_H,
```

```math
\operatorname{slack}_{\mathrm{co}}(L)
=
z+1-H-m_{\mathrm{top}},
```

and the CTF-R2 peeled source directly from

```math
q^{\mathrm{peel}}
=
\frac{v^{\mathrm{temp}}(L)+e^{\mathrm{top}}}{2}
+
e^{\mathrm{top}}
-
2^a e_{\mathrm{next}}^{\mathrm{top}}.
```

Every cyclic top-to-top interval is contracted independently. It is
**standard** exactly when its full reconstructed data are

```math
(A_i,B_i,q_i^{\mathrm{FR}})=(8,9,5)
```

with temporal increment word $10$ and height pattern
$H-1,H,H-1$. Every other arc is exceptional.

An exceptional transition is classified as:

- `cross_hminus1` when its two top components lie in different components
  of $J_{H-1}$; or
- `unused_one` otherwise, with the first contained phase satisfying
  $a_t=1$ and $L_{t+1}\le L_t$ stored as its charge witness.

For $H=1$, use $J_0=\mathbb Z/u\mathbb Z$ and $c_0=1$.

## 4. Falsification Predicates

### F1. Structural identities

A profile is a failure if any of the following occurs:

- $\operatorname{rise}(L)\ne\sum_{h=1}^Hc_h$;
- the two formulas for $\operatorname{slack}_{\mathrm{co}}(L)$ disagree or
  the slack is negative;
- an arc contraction fails its direct endpoint identity;
- a standard arc fails any part of its defining pattern;
- a same-$J_{H-1}$ exceptional arc has no unused-one charge;
- two such arcs reuse one charge phase;
- the cross-component or total exceptional bounds fail; or
- $e_{\mathrm{exc}}=0$ on a positive-$D$ profile.

Every mathematical falsifier is written immediately with the input ordinal,
bridge, arc, and reconstructed values. Input-integrity or implementation
failures use a separate failure stream.

### F2. Standard-run and low-rank arithmetic

For every profile, record every maximal standard-run length and check its
exact multiplier composition.

For rank one, record

```math
\widetilde q_E
=
q_E^{\mathrm{FR}}+5(A_E-B_E)
```

and its full residues modulo $D$ and $4D$. A positive
$4D$-divisible record is reconstructed as an exact candidate rather than
reported as a prime-local event.

For rank two, contract each exceptional arc with its following standard run,
form both elimination numerators in ES-A8, and record their residues modulo
$4D$. Again, only simultaneous full-$4D$ divisibility and positivity count
as a candidate skeleton.

The scan retains the full modulus throughout. Proper-factor projections are
outside this round.

### F3. Fixed-slack signatures

Record every profile and every top arc. Aggregate exact exceptional-block
signatures by row, $H$, $m_{\mathrm{top}}$,
$\operatorname{slack}_{\mathrm{co}}$, and $e_{\mathrm{exc}}$. Each arc row
retains its endpoints, length, dyadic exponent, ternary exponent, contracted
source, increment word, codistance word, standard flag, exceptional reason,
and charge phase.

### F4. Green-pair cross-tabulation

For all 5,261 E15 pairs, independently classify both endpoint skeletons and
record:

- the two slack and exceptional counts;
- the two exact skeleton signatures;
- whether the signatures agree;
- equal versus unequal native height; and
- the already stored oriented Green-response sign.

This is descriptive conditioned data, not a new Green pass.

## 5. Eligibility Boundary

ES-A1, ES-A5--ES-A10 contain positive-integral-repayment consequences.
The E15 corpus has no nonzero full-zero profile. The scan must therefore
distinguish:

- nonvacuous profile-only tests of the coarea and exceptional-arc
  identities;
- exact full-modulus rank-one/rank-two candidate pins; and
- ineligible orbit-amplitude predicates.

An empty eligible set is reported as vacuous, never as finite support for an
orbit-dependent conjecture.

## 6. Durability, Outputs, And Exact Gates

The probe writes append-only profile, arc, low-rank, and Green-pair CSV
streams; append-only event and failure JSONL streams; periodically replaced
checkpoint and metadata files; aggregate row and signature CSVs; and one
factual Markdown summary under `working_data/cap_tower_first_return/`.

It flushes accepted rows, failures, counters, current ordinal or pair, and
worst-so-far records at least every few seconds. Ordinary termination leaves
a usable partial stream.

The run is invalid unless:

- both input hashes match;
- exactly 1,552,622 consecutive profiles on the ten frozen rows validate;
- every top arc appears exactly once in the arc stream;
- every structural identity and charge predicate is evaluated and every
  falsifier is durably recorded;
- exactly 5,261 distinct Green pairs classify;
- all pair endpoint bridges validate against their row clocks; and
- the input-integrity and implementation-failure stream remains empty.

The detached launch must use:

```text
screen -dmS ctf-exc-skel-20260730 /bin/zsh working_data/cap_tower_first_return/run_ctf_exceptional_skeleton_20260730.zsh
```

Both stdout and stderr go to
`working_data/cap_tower_first_return/ctf_exceptional_skeleton_20260730.log`.

## 7. Stopping Rule

Complete the two frozen scans even if a structural counterexample appears,
so its incidence and exact boundary are known. A nonempty mathematical
falsifier stream rejects the corresponding claim but does not invalidate an
otherwise exact run. Stop after the exact gates and fixed-slack tables. A new
row, a proper-factor study, or a carry-atom enumeration requires a new
discriminator and preregistration.

## 8. Post-Run Sharpening

The frozen scan was launched against the weaker received bound. Inspection of
the completed data exposed a terminal-edge invariant that was then proved in
ES-A3--ES-A4:

```math
\operatorname{slack}_{\mathrm{co}}(L)\ge1,
\qquad
1\le e_{\mathrm{exc}}(L)
\le\operatorname{slack}_{\mathrm{co}}(L).
```

The stored fields suffice to test the sharper inequalities without changing
the computation. They have zero counterexamples on all 1,552,622 profiles.
This addendum records a post-run theorem audit; it does not represent the
stronger statement as preregistered.
