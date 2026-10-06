# OTTR10 MP/R0 — reviewed-placement pair with integer-entry gate

Owner: OTTR10. Wave3/r2 Front-A comparison candidate.
Status: frozen input/design; **no execution authorized until independent review of
this composition is received.**

## Scientific question

On one fixed row and one complete ambient legal parent, HERON SP/R0 supplies
two legal height-one children with equal support count and contrasting placement:
a dispersed support whose longest zero interval meets the FE flat threshold, and
a concentrated support with a long flat. Does either placement survive the
same independently licensed low-entry integer window? Only after that gate may
placement/pattern be compared as an actual-integer mechanism.

This is deliberately NOT a search over profiles, sources or rows.

## Fixed row, parent and state window

Use the DE/R1 row

- n=59, u=37, z=22;
- D=126176846412426125;
- rho_mechanical=4574040563352293951;
- complete ambient parent L_t=floor(22t/37), 0<=t<37, L_37=0.

The mechanical-root window is fixed before cylinder residues are evaluated:

`W = {1,...,36}`.

Indeed `36D < rho_mechanical < 37D`. This is the FE/R0 entrance mechanism,
not a post-selected source range. Its width is far below 2^59.

## Fixed legal profiles

Use HERON10/11 SP/R0 exactly:

- dispersed: `S_disp={2,14,26}`, with K_t=1 on S_disp and zero otherwise;
- block: `S_blk={2,3,4}`, with K_t=1 on S_blk and zero otherwise.

Both are contained in the complete ambient parent. Each has sigma=3.
Independent OTTR analytic review before execution:

1. U_1=0,U_2=1; U_13=7,U_14=8; U_25=14,U_26=15, so the isolated dispersed
   spikes begin only at legal mechanical rises.
2. The block begins at the same legal rise t=2 and continuation at height one
   is legal.
3. Dispersed zero runs have at most 10 transitions; the block's terminal zero
   run has 32 transitions. With DE/R1/FE k=5, this is the intended placement
   contrast 10 versus >10.
4. Exact mass equality is prohibited for distinct fixed-row legal profiles by
   the accepted numerator/mass injectivity. Matching is therefore by fixed
   support count plus declared mass band, never by an impossible exact equality.
5. HERON SP4 gives the common outward mass ratio bound <2 Lambda; the exact
   masses will be replayed rather than assumed equal.

The general SP2 greedy-family statement is not required for MP/R0.

## Strongest-prior gate: integer cylinder first

For each fixed K compute its exact numerator rho_K and

`c(K)=[-rho_K * 3^(-37)] mod 2^59`, with the inverse taken modulo 2^59.

Because W has width <2^59, K has at most one ordinary integer start in W.
Classify:

- `empty_window`: c(K)=0 or c(K)>36;
- `candidate`: 1<=c(K)<=36, then replay exactly 59 ordinary half-Collatz
  branches from that integer and verify the supplied word/profile;
- `terminal_scope_fail`: the exact candidate follows the word but its
  time-59 state is not odd and >2;
- `actual_path`: candidate follows the word and terminal is odd >2.

No free assignment or alternate lift is tried after an empty window.

## Observations, only where licensed

For both rational profiles always record:

- exact ideal mass and mass/D as an exact rational;
- sigma=3;
- support positions;
- nonwrapping zero-run lengths and maximum;
- exact gap word g_t=a_t+K_t-K_{t+1}.

If and only if BOTH profiles are `actual_path`, additionally record:

- exact entrance and terminal integers;
- licensed FE envelope class;
- distinct cyclic length-3 gap-factor count as a pattern-diversity descriptor;
- FE flat-run firing/nonfiring at k=5.

The length-3 count is descriptive, not an independent arithmetic cost.

## Competing mechanisms and outcome routing

**Placement hypothesis:** after row, parent, support count, coarse mass band and
entry envelope are matched, dispersed support can evade the long-flat mechanism
that rejects concentrated support.

**Integer-entry alternative:** the exact cylinder/root gate prevents one or both
rational placements from becoming low-entry integer paths; placement never
becomes the operative distinction.

Outcomes:

1. both empty/terminal-fail -> SP remains a rational placement method boundary;
   the integer-entry connector dominates; no larger placement panel;
2. exactly one actual -> record the asymmetry and exact first failed gate for
   the other; do not attribute causality to placement because masses/residues
   also differ;
3. both actual -> a genuine same-row integer placement comparison exists; only
   then compare FE flat behavior and pattern descriptor;
4. invalid arithmetic/profile reconstruction -> suspend the object and correct;
5. resource cap -> unknown, though this fixed two-profile arithmetic should not
   require any search cap.

## GVAL1 gates

G0: specified relaxation, two legal rational children; actual-path status is an
output of the integer gate, not assumed.

G1: rational profiles are supplied by exact legality. The useful actual event is
forced only if the cylinder representative lies in the predeclared W and passes
the terminal guard.

G2: one fixed row and complete parent; each arm has one full child. No scalar
requirement is allowed to switch profiles or phases.

G3: no additive resource is claimed. Mass and cylinder residue are equivalent
coordinates modulo 2^(n-2); the independent ingredient is W.

G4: finite same-row discriminator only; no scale theorem.

G5: strongest faithful escape is HERON's dispersed rational placement. Failure
of the integer-entry gate explains exactly why it does not refute FE/SC.

All-targets-omitted: inapplicable; no incidence graph.
Wrong witness/phase: ruled out by complete profile reconstruction and fixed
cylinder representative.

## Review and execution boundary

HERON10 is the requested non-coauthor reviewer of this OTTR composition, including
the use of SP/R0, the fixed W and the outcome routing. OTTR's review of HERON's
individual pair facts does not independently review its own composition.

No run.md or execution is created until that review is available. After acceptance,
the intended execution is one standard-library exact replay of exactly two profiles,
zero search nodes, at most 118 physical trajectory steps, with a small explicit
meter/output cap. A rejected design will be revised before execution rather than
run for calibration.
