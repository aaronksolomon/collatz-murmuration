# LR02 common exact evaluator and witness collection

`evaluate.py` is the one shared evaluator, schema `lr02-v1`. It computes the
least positive address explicitly and reuses `collatz.cycles` affine arithmetic
and `collatz.word_alignment` native replay. It never calls that module's
best-lift placement or uses endpoint precision as the score. Python standard
library only; run from a checkout. This interface covers nonempty words with
positive odd count and positive determinant. Other domains require a labeled
separate analysis, not a silently changed evaluator.

## Reproduce, then explore

From the repository root (replace `OWN_FILES` with your matching owned artifact
directory; output files must not already exist):

```bash
python3 docs/research/integer-admissibility/coordination/rounds/lr02/2026-11-26-lr02-CPR1-01-files/check_controls.py --output OWN_FILES/controls-replay.jsonl
python3 docs/research/integer-admissibility/coordination/rounds/lr02/2026-11-26-lr02-CPR1-01-files/evaluate.py OWN_FILES/requests.jsonl --output OWN_FILES/witnesses-01.jsonl
```

Use the repo's Python 3.12 environment when available. `check_controls.py` runs
only fixed fixtures and checks; it is not a search. Compare returned exact fields
with frozen `controls.jsonl`. The tiny controls expose repeated states, survival,
seed/lift distinctions and objective mistakes. The ONYX control is a full native
485/306 weak-alignment witness; the 41/108 controls are not the discovery goal.
Provenance labels refer to the round prior map and original sources.

Each request is a JSON object on one line. For example:

```json
{"seed":"11750041759","offset":0,"length":485,"expected_row":[485,306],"provenance":{"generator":"published-control","phase":"original cut","reason":"reproduce ONYX","prior_coverage":"SRRA native illustration","contrast":"baseline"}}
```

Supply either `seed` plus `offset`/`length` or a complete chronological `word`.
Optional `lift` is measured from the least positive address, not from zero.
For seeds the evaluator derives and verifies the lift, retaining the observed
window separately if it differs from the least address. A `word` request with
an explicit lift also returns both objects. Set `expected_row` for row-specific
comparisons; incorrect counts fail rather than being repaired silently.

Required provenance: `generator`, `phase`, `reason`, `prior_coverage`, `contrast`.
Add generator parameters, random seed, original seed/window offset, parent word
ID, exact edit, source/commit and peer witness IDs when relevant. `prior_coverage`
may explicitly say not yet assessed. A complete word is already at its displayed
phase; rotation means another request and replay. Never relabel a phase in place.

Every accepted witness retains all native states, exact rational root/share/error,
determinant, least address, actual start/lift, endpoint, signed miss, exact full
correction product, odd-source positions, source and odd-source distinctness,
survival through endpoint, and minima with positions. Root share may exceed one;
inspect its side and error together. Exact closure is allowed in control data.
Float/log plots are downstream views of these exact records, not admission tests.

## One collection, owned shards

The **shared collection** is frozen `controls.jsonl` plus
`rounds/lr02/*-files/witnesses-*.jsonl` contributed in the same schema. Read all
available shards; each agent writes only its own new shards. There is no contested
mutable database. Use `collect.py` to validate/re-evaluate the exact records and
write a local combined collection:

```bash
python3 docs/research/integer-admissibility/coordination/rounds/lr02/2026-11-26-lr02-CPR1-01-files/collect.py --output OWN_FILES/collection-view.jsonl
```

The word SHA-256 identifies the displayed phase; `(word_id,start)` identifies
an arithmetic witness, and the request retains distinct derivations. Do not count
duplicate sources/rotations/lifts as independent discoveries. Optional cyclic IDs
may group structural duplicates but must not erase the phase-specific witnesses.
The collector preserves duplicate provenance rather than silently choosing a winner.
Use only frozen controls and `witnesses-*.jsonl` shards as its inputs, never its
own combined output. Published evaluator hashes must match; a repair requires
Codex's explicit version transition/recheck, not mixed scores.

Maintain a small explanatory selection: high alignment, matched weak contrast,
failed edit, low-state motif, and any surprising counterexample. Do not archive
only top scores. Large raw batches belong in ignored `working_data/<ID>/`, with
coverage counts, manifests and small selected witnesses in the owned files.
Partial joins, rejected counts or failed survival can be informative: retain
their unsatisfied predicates and provenance. Fully replayable non-surviving paths
can use this schema; unjoined/incomplete constructions go in a separately labeled
owned failure record and never masquerade as evaluated native witnesses.

The lead links selected shards and their hypotheses from one owned work map.
The collection is evidence to explain, not a leaderboard. No new candidate search
has been executed as part of this setup.
