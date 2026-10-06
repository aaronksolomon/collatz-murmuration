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


## Outcome 1 — exact-repayment fixed-parent candidate fails

Executed the preregistered fixed bridge before evaluating weaker gates. Checker SHA-256:
`79ad39af7393dc34b9ee3aa6a0d0fff35c3e973d8350c8831147eeded0e47291`.

The row/bridge invariants are
[
a=(0,1,0,1,1),quad g=(0,0,0,1,2),quad
M=1,quad m_{\rm mech}=319/13,quad \Lambda=256/243.
]
In Knight order, (pi=(0,2,4,1,3)), (L^{\rm K}=(0,1,1,0,1)), and
(mathcal V_L=(1,2,1,1,2)) in coefficient order (X^0,ldots,X^4).
For the first source shift,
[
R_1=(X-1)mathcal V_L=(3,-1,1,0,-1)
quad	ext{in }mathbb Q[X]/(X^5-2).
]
Solving
[
(2X^3-3)B_{R_1}=R_1pmod{X^5-2}
]
gives
[
B_{R_1}=rac1{13}(111,103,93,74,73),
]
so it is not integral. The natural carrier that pins this full parent and also imposes raw integral repayment is already empty by existing closure-level data, independently of the entrance label. The 12 preregistered odd formal roots (1,3,ldots,23) therefore need not be scored against weaker gates in that object.

This is a carrier-design failure, not a new exclusion result: raw full-repayment integrality belongs to the global integer-admissibility content being relaxed, so using it as a baseline would make nonvacuity circular unless an integer parent were already known.

## Follow-up preregistration — R0 outer-relaxation feasibility

**Preregistered:** 2026-09-30 09:50 -07:00.  
**Source head:** `1d54a964ed5d32a14f285b60c5ca04553a9aa5c3`.

Freeze the fixed-extension outer baseline for the same hand-check bridge, but omit the target-defining raw repayment-integrality/closing identity and retain its exported necessary inequalities. This follows KITE-D7-C: all retained fields bind to one full extension (L), one root (x), and one phase system; omitted closure data only widen the feasible set.

Test the odd integer entrance domain
[
1le x<m_{\rm mech}=319/13.
]
This bound is theorem-licensed for any nonzero zero parent by CBR-Z.3 and positive weighted deficit, so the finite candidates are (x=1,3,ldots,23); it is not an empirical truncation.

For each candidate evaluate on the same fixed (L): CBR-R20 original and dense-support root-feedback gates; reviewed ORCA-O1/KITE-D7-E; CBR-R25 repair capacity; CBR-R28 source-shift nonvanishing summaries and root floors using exact rational repayment coefficients only for exported valuations; CBR-R29 factor uniqueness; CBR-R32 ordered repair/surcharge feasibility; CBR-R33 clean-window support; and accepted P5/IBEX-I8 exact outgoing-gap factor multiplicity.

Stop at the first surviving (x) and print gate margins sufficient to hand-check it. Raw repayment integrality and the exact closing identity remain omitted outward relaxations; no RR survivor/incidence theorem or new forcing demand is added.

**Limits:** one row, one bridge, 12 entrances, (k,p<u=5), (0le Hle M=1), exact Fraction/integer arithmetic. One local Python process; no installation, network, paid call, or external worker. Outcome is only R0 baseline nonvacuity or exact prior failure; E3 remains unlaunched.


## Outcome 2 — R0 outer baseline is nonempty

Executed the follow-up exactly within the preregistered domain. Checker SHA-256:
`f9e10ef83e0a7c0404b65424f627d2571fe0a498a14ab3852873d671d3944e34`.
Compact certificate: [r0-certificate.json](2026-09-30-cr08-LYNX8-01-files/r0-certificate.json).

Ascending odd entrances: (x=1) fails R20/O1, R25, R32 and P5; (x=3) fails R25 and R32; (x=5) is the first survivor and passes every retained R0 gate.

At (x=5),
[
Y=1280/243,qquad B=5120/243.
]
R25 capacity is (6ge5). R28's four source summaries are
((s_p,H_p,E_p,K_p,T_p)=(4,3,0,2,5),(4,2,0,2,5),(2,3,0,3,4),(4,3,0,2,5));
the largest root floor is (729/1024<5). R29 fires only at (k=4), where
(p_g(4)=5=u). R32 has (Q=(2,2,2)), (P=(1,0,0)), (W=(2,2,2)),
(H_{\max}=0) and score (6ge5). R33 has (N_+=3,k_Y=2).
The tight P5 repetition has multiplicity/cap (2/2).
R20/O1's nontrivial deficit margin is (254/13>81/104).
CBR-R26 also passes because (K_s=2) gives left side (8), while its right
side is (>4\Lambda x=5120/243>8).

This is prior-feasibility of an **outer relaxation**, not orbit realization.
Raw repayment integrality and exact closure remain explicit outward omissions;
RR survivor/cycle populations are not supplied. E3 remains unlaunched.
