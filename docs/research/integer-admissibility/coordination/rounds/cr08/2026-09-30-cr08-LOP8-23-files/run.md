# LOP8/23 — bounded low-binary signature check

Preregistered: 2026-09-30 13:06 -0700. Owner: LOP8.
Authority: maintainer authorizes ongoing in-round local probes; standing
bounded connected-round permission. Baseline: `8695cd2a`, canonical RR-R61.
No network or paid models.

## Discriminator and exact domain

For each (u,z) in {(8,5),(11,7),(13,8),(17,10)} and K in {4,5,6},
enumerate order ideals of the induced OAC cell set A_2<K. For each parent
projection containing the three RR-R61 seam cells, enumerate all contained
child projections and compute the allowed source residues modulo 2^K from
D^(-1)(S(parent)-S(child)). Empty and unchanged child projections are
allowed: this is an outward residue test for proper nonempty filters.

Test the RR-R61 saturated source labels at R=2,4 modulo8, 2<=R<=2^K+4,
and q=6 modulo8 with 0<=q<2^K. q is a residue representative; actual q
may be larger. The scalar relation q=floor(Q/D), full masses, response
attainment, zero/minimality and balanced overlap are deliberately omitted.
This isolates what the low-binary signature alone can enforce.

No randomness. At most 12 row/depth cases, at most 16 low cells per case
(hard stop if exceeded), at most 2^16 masks per case, 30-second internal
wall-clock cap. Expected duration below five seconds. No continuation or
widening is authorized by this record.

Controls: verify coprime positive strip, integral cell weights, downward
closure, child containment, and that every allowed source residue is in
RR-R61's parent-seam3 set modulo8. Stream/flush one complete case before
proceeding. Preserve partial JSONL on failure.

Outcomes: a signature rejecting the forced labels supplies only a conditional
parent-signature obstruction; surviving signatures supply exact residue
countercontrols and motivate full-mass/overlap analysis. A full lift of all
seam3 residues shows that this refinement alone cannot reject arbitrary
inventory size for that row/signature. No-hit does not generalize to other
rows or depths. No outcome is an integer-cycle certificate.

## Execution and evidence

Code: `seam_lift.py`; launch: `launch.sh`.
Interpreter: repository `.venv/bin/python`, Python 3.12.4; standard library.
Session: `lop8-cr08-l23-seam`.
Command: `screen -dmS lop8-cr08-l23-seam /bin/zsh docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-30-cr08-LOP8-23-files/launch.sh`.
Raw output: `working_data/lop8-cr08/l23-seam-lift/cases.jsonl`.
Summary: same directory, `summary.json`; log: `run.log`.
Status check: inspect `summary.json` and `run.log`; `screen -ls` if incomplete.
This file is the sole operational record. Raw outputs are local/ignored;
the exact code and compact summary will be committed after review.

## Outcome — 2026-09-30 13:11 -0700

Status: completed, all 12 registered cases; approximately 0.014 seconds in
the Python process. The first sandboxed screen command returned without a
session or any output; the identical detached launch with the necessary
local screen permission completed. No failed research rows or partial output
preceded the successful run. Code before successful execution was factored
and formatted only; executed blob `cfa741d32b816d10f9fc66db3b105ecf5b558fbd`.
Focused Ruff check/format passed.

All four rows have a mod16 parent signature realizing the full lift of
the mod8 seam set. None has a full lift at modulus32 or64. In each modulus32
case, exactly two of four parent projections pass at least one tested
saturated inventory; the only surviving R values are 2 and4. At modulus64,
some small inventories still survive; the higher-slope rows have four
surviving parent projections, while (17,10) has one.

Tracked evidence: `summary.json` preserves the complete case summary;
`mod32-example.json` preserves one row's exact cells, weights, parent
projections, source images and passing residue pairs. All 12 detailed records
and the log are local under the output path above. `seam_lift.py` reproduces
the registered domain; use a fresh output directory or preserve the existing
outputs before a separately authorized rerun, because the script opens them
exclusively.

These are finite residue-image findings, not full-mass, response or integer
cycle results. The uniform seven-cell modulus32 structure has a separate
analytic derivation under independent review in LOP8/23; this finite run is
supporting evidence rather than its proof.
