# TRA-Root-01 — Projected Root Coverage

Date: 2026-09-06

Status: preregistered; user-authorized continuation via TRA-03 C3/C0.
TRA-S6 establishes the coarser primitive and its soundness before this run.

## Domain And Observation

The same pinned 9,690 and 22,610 canonical necklaces on $(21,13,8)$ and
$(22,13,9)$, with every rotation: 700,910 rooted words. Observe only the
first-critical type $(k,A)$ and its two residues $(r_2,r_3)$ of TRA-S6.
No triple, arc numerator or additional root is observed. The exact carrier
key is $(k,A,p,[\rho(s)]_{3^{u-A}})$, with $w=ps$, $|p|=k$.
Check equivalence with $(k,A,r_2,r_3)$ in both directions.

Form carriers over the complete rooted population. Apply the CRT window
$[1,V]$ and then windows at every decoded prefix state, including its exit,
with $V=807,312$ respectively. Record properness as multiple necklaces
and canonical phases, separately from the number of integer-state candidates.
Apply the same arithmetic to nonproper classes as reconstruction controls.
The complete hidden suffix and endpoint occupancy are replay data only.

## Checks, Outcomes And Successors

Replay the source hash and canonical maps. Check all previous proper G2
certificates against their projected root carriers, including the correct
physical rotation. A lost rejection or lost properness invalidates the run.
Known proper and relaxed-window controls are tested separately.

Stream every membership, every class decision, full proper carrier and
every state-surviving class, per-necklace coverage flags and row counts.
Preserve the largest proper carrier, maximum state survivor count and first
new prefix rejection. Terminal branches:

- Increased but incomplete proper coverage: exact uncovered necklaces and
  all their root dispositions; C3 information boundary or C2 on proper
  survivors, not a new automatic row enlargement.
- Proper state survivors: full physical carrier and integer progression;
  C2 may test paired root observations after declaring common-root transport.
- Complete proper rejecting coverage: finite existential family cover;
  C2 still owes observable selection and C3 uniform transport.
- Only nonproper surviving/rejecting roots on a necklace: exact decoders;
  C4 asks whether transcript refinement already explains the policy boundary.
- Invalid replay or resource cap: smallest mismatch or exact incomplete
  frontier; no whole-row inference.

## Operations

Source and SHA-256 are those locked in `TRA-cover-01.md`. Also pin the
completed coverage proper-carrier stream and checkpoint before using it.
Tool: `tools/probe_tra_root.py`; test: `tests/test_probe_tra_root.py`;
wrapper: `tools/run_tra_root.zsh`; session: `tra_root_01`.
Launch: `screen -dmS tra_root_01 /bin/zsh tools/run_tra_root.zsh`.
Status: `screen -ls tra_root_01`, prefix checkpoint and log.
Outputs: `working_data/tractable-row-atlas/TRA-root-01-*`.
No seed. Caps: 180 seconds, 3 GiB RSS, 384 MiB new data. Flush and report
every 1.5 seconds. Exclusive-create outputs and signal-safe partial records.
Use the shared operational manifest and consolidated finite report.
