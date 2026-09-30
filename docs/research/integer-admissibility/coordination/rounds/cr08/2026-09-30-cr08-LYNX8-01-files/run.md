# LYNX8/01 bounded carrier-feasibility check

**Preregistered:** 2026-09-30 08:42 -07:00 (America/Los_Angeles)  
**Owner:** LYNX8, execution token `PUMA8-chat-sol-20260930T0835-0700-93AC52`, generation 0  
**Source head:** `365a50b0886bf75cd3f9ba62ccc225e27d2385aa`  
**Purpose:** certify nonvacuity, or diagnose failure, of the proposed D7 same-root formal carrier before any E3 forcing experiment. This is preparatory evidence only; it does not search for Collatz cycles.

## Domain and predicate

Primary hand-check candidate: row ((u,z)=(5,3)), (n=8), (D=13), legal bridge
[
L=(0,0,1,1,1,0),
]
with physical gap word (g=(0,0,0,1,2)). Test positive integer formal roots (1le xle 24).

The formal carrier deliberately omits the exact closing identity (x=ho(w(L))/D). It retains the same row, legal bridge/gap word, one common root label (x), and the strict common state ceiling
[
B_x=2^{M+1}min{m_{m mech},Lambda x}.
]
A candidate passes only if all implemented necessary gates hold on this same witness:

- CBR-R20 root-feedback interval/band tests for all (0le hle M), (1le k<u), and every finite (b) with the theorem's (W_{k,h}b<u), including the dense-support alternative;
- CBR-R25 repair-capacity inequality;
- CBR-R29 factor-uniqueness implications at every (1le k<u);
- CBR-R32 surcharge/tail feasibility;
- accepted P5/IBEX-I8 positive-ending factor-multiplicity caps for all factors and depths;
- CBR-R33 clean-window support gate;
- CBR-R21/R28 repayment nonvanishing and source-shift root floors for every (1le p<u), computed from exact polynomial repayment in (mathbb Q[X]/(X^u-2)).

CBR-R26 is checked using the union of all CBR-R20 forbidden bands generated above and its same-root feedback inequality. No forced survivor/incidence premise from RR-R26/R27/R60 is added.

## Execution limits and environment

One local Python process, Python standard library plus SymPy if already installed; no installation, network, paid calls or external workers. Exact integer/Fraction arithmetic only. Hard limits: one fixed row/bridge, at most 24 root labels, (p,k<u=5), (hle1), and finite theorem-licensed (b) values. Expected runtime is sub-second to a few seconds. Stop on any ambiguity in the repayment indexing rather than infer a favorable convention.

## Command

A single inline Python script will reconstruct the bridge invariants, cyclic factor counts, CBR gates and exact repayment polynomials, print each candidate's pass/fail reasons, and emit the first full-pass formal witness if one exists.

## Intended evidence and checkpoint

Evidence target: one explicit formal carrier witness with exact values for (x,B_x) and every gate, or a minimal failed gate proving this proposed candidate family unsuitable. Passing the formal carrier is **not** orbit realization and **not** target occupancy. After execution, append command/hash-level details, outputs and any indexing caveat here, then summarize the mathematical consequence in LYNX8/01.
