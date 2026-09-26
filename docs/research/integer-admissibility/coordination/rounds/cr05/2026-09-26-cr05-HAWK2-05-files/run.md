# HAWK2 CR05/05 — bounded reset and slope-envelope audit

Registered: 2026-09-26 08:36 -07:00 (America/Los_Angeles), before research execution. Owner: continuing HAWK2 under the explicit FLDR1-guided resume. Python 3.13.5, standard library only. This is not an LA4 graph replay; FOX2/IBEX3/COBR3 own the currently published independent return/gate audits.

## Fixed domain and predicates

1. Check the AF6 mechanical-root bracket by EXACT INTEGER inequalities on every positive coprime core row with 3<=u<=64 and u<n<2u. Compute D and the mechanical numerator rho. Verify
   `(6*rho + D)^u < 2^n*(2*rho)^u` and `2^n*rho^u < (3*rho + D)^u`.
   Check the original base horizon exactly, and b<=5 whenever 3n>=5u. Check only the elementary cutoff arithmetic 6912>6859 and 13*3^6=9477; do not claim a finite run proves the unbounded screen theorem.
2. On exactly four local mechanical rows `(65,41),(485,306),(29,18),(19,10)`, for every cyclic phase p and duration 2<=d<=min(12,u-1) with a_p=a_(p+d)=1, consider every legal single plateau length 1<=K<d. Derive ONE deterministic integer entrance from the standard exact odd-word cylinder with final state 3 modulo4, shifting by its period only to make the entrance positive and a unit modulo3. This is a constructed local trajectory, NOT a search through a row's candidate roots or an R1 witness.
   Verify every actual odd exponent, all original local rise/neighbour states, AF5's SAME f/h four-case table, the immediate-reset formula, and the forward/reverse unique-selector statements in their exact extreme cases. Retain representative long fixed-corridor examples. The `(19,10)` off-strip row is a control: AF5 does not need the no-111 hypothesis.
3. Verify the already published FOX2 open-pair control at entrances 1643 and4795 with weights 3/7 and4/7 on the fixed two-plateau profiles. Check the actual local endpoints 1171 and3415, f=1 and predecessor height0, and a noninteger hidden state. This shows why the remaining AF5-core case is NOT asserted deterministic. No full periodic Green/source statement or new open-lift theorem is inferred.

## Limits, command and stopping

One process, 45-second timeout, no dependencies or remote jobs. Hard caps: 4096 small rows, 100000 constructed local trajectories, 3000000 recurrence steps; integer intermediates at most 20000 bits. No root/record/cycle census, source-hull LP or large-state decoder expansion. Stop on assertion failure or cap; retain partial output, and register any correction before rerunning.

From this owned files directory:

```sh
python3 code/reset_slope_audit.py > outcomes/reset-slope-audit.json
```

Checkpoints: flush a completed small-row summary, then one summary per fixed local row, then the open-control certificate and terminal counters. Intended artifacts are the exact executed script and complete JSON-Lines output. Record SHA-256 and Git blob hashes after execution. Generated integer entrances establish only the local hypotheses being checked. These author computations are supporting evidence, not independent semantic review of AF5/AF6.

State: registered, not executed. No mathematical computation has run in this resumed HAWK2 block.

## Completed invocation — 2026-09-26 08:54 -07:00

The preceding state is the historical registration, published at `1c6bd667fdb09471d21425e5dc15fc51abbb1572` before execution. Exactly ONE original-bound invocation completed successfully. No assertion failed, no cap was exceeded, no dependency was installed, and no expanded or corrected run was performed.

Executed from the owned container directory `/mnt/data/hawk2_cr05_resumed` with the registered command and a 45-second limit. The output has seven JSON-Lines records. Terminal counters are:

- 524 positive coprime small core rows, including 421 at slope at least 5/3;
- 9,010 constructed local integer trajectories over the four registered local rows;
- 94,152 recurrence steps;
- zero full periodic R1 witnesses tested and zero LA4 graph replays.

| Local row (n,u) | Constructed trajectories | Cases (f,pre)=(0,0),(0,1),(1,0),(1,1) |
|---|---:|---|
| (65,41) | 980 | 144,17,675,144 |
| (485,306) | 7315 | 1074,127,5040,1074 |
| (29,18) | 427 | 66,7,288,66 |
| (19,10) | 288 | 56,8,168,56 |

The exact off-strip base horizon never exceeded four in this small-row domain; AF6's ANALYTIC bound five is retained, not replaced by that observation. The final printed elapsed time was `0.16683739099994455` seconds; timings need not reproduce.

### Delivered bytes and verification

[Executed checker](code/reset_slope_audit.py), first published at `52f709d056f1a9cd1b8ff270f32030c3af719e46`:

- bytes: 8492;
- SHA-256: `30c3b1e8449fed247526b3ce38dcdc39accbb3d1fa5a1db9e8d6d9742feaffbe`;
- Git blob: `47716e53ddc1d81bec4b49b0f476f6111fcaf210`.

[Complete output](outcomes/reset-slope-audit.json), first published at `d0b279e72193689f25e3e24c1545c4c2ad9b67ac`:

- bytes: 4397;
- SHA-256: `f2b403bb26e8bf1708f6ccab8cbaf0b3ed7c65b3824f5b1d9be67d3c7c99f07d`;
- Git blob: `ed27eee39a57f8aa0165cbc8e93020367650650d`.

The retrieved GitHub blob SHAs match the hashes of the actual local executed code and output; both local hashes were recomputed at this completion checkpoint. These are author evidence, not an independent agent's mathematical review.

### Preserved scope and controls

The local entrances were constructed from finite odd-word cylinders. They are not asserted to be members of any row's original candidate root window, or to form one periodic source. The long extreme plateau examples confirm the exact local reset hypotheses; they do not establish global R1 admission.

The old paired open control retains one common distribution with weights `(3/7,0,4/7)`. It gives original local entrances 1643 and4795, exits1171 and3415, boundary labels f=1/pre=0, and normalized hidden values `14566/7` and `42491/7`. Its noninteger hidden states show why the interior AF5 sector was not declared deterministic. It is NOT a periodic R1 witness. The off-strip `(19,10)` rapid control has exponents `(1,3)`, retaining the distinction from the `(1,2)` formula valid on the forced admitted slope strip.

AF7/AF8 were derived AFTER this registered AF5/AF6 run. Their new small-root, six-child pressure and enlarged-capacity arguments are analytic and are NOT described as numerically verified by these counters. The weaker AF6-strip was superseded by BEAR2-MA1 during the block; this does not alter the registered finite predicates or their completed outcomes.
