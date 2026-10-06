# OTTR10/02 — E1-SC/R0 fixed validation preregistration

Created 2026-10-02 13:44 -0700 (America/Los_Angeles).
State before execution: preregistered; no research execution in this resume yet.
Authority: CR10 r2 connected-researcher portable tier, explicitly resumed by maintainer. One CPU process; no central, external, paid or background job.
Model: [sparse-certificate-r0.md](sparse-certificate-r0.md). Independent delta review is pending. The accepted SC/R0 theorem/IBEX review is reused, not numerically re-proved.

## Exact finite domain and predicate

One deterministic fixed validation, at most 32 top-level cases (25 intended), no random seed, candidate search, row census or parent enumeration. Parameter inputs are exactly (n,u)=(5,3),(8,5),(13,8),(27,17), together with u=4095,4096,4097,4101 and n=bit_length(3^u). This last formula selects ONE prescribed positive-determinant row for each u; failed coprimality or inherited priors are reported, not replaced by a search for another row. No beta, s, full parent or actual A witness is supplied by the parameter tests.

The remaining fixed cases are: G2/G3 rule-licensing rejections at (13,8); three certificate mutations at that row (h minus one, k minus one, strict Sigma plus one); strict rational upper-bound contracts (9/3,10/3,1/3); two lifted mechanical integer prefixes at (5,3),(13,8); the 70-step prefix from integer 27 on declared row (70,41) as terminal-scope guard; the five-step prefix from 11 on (5,3) as even-terminal guard; nonintegral rational source 23/5 and bool source guards; source 3 on (5,3) as wrong-weight guard; noncoprime row (10,6); over-cap row (10001,6309).

For each lifted mechanical prefix use rho_mech and D, let a=rho_mech*D^(-1) mod 2^n, let e=(3^u*a+rho_mech)/2^n, and choose y=a+t*2^n where t=1 when e is even and t=2 when e is odd. This is a closed two-case formula, not a search. Actual recurrence verifies the complete word, odd endpoint and canonical profile. These are finite integer prefixes above their rational fixed points, not integer cycles or actual survivor-rich parents.

The predicate is exactly: valid row arithmetic and correct outward envelope/strict rounding; conditional numerical rejection versus nonfiring/prior rejection; and correct differentiation of full ordinary-integer path evidence, malformed certificates, unlicensed models and resource limits. A numerical rejection never certifies the omitted actual-branch data. An unexpected valid O-witness violating the claimed bound is a soundness failure, not a discovered cycle exclusion.

## Program, command and numeric ceilings

Program: [code/sparse_certificate.py](code/sparse_certificate.py).
Intended UTF-8 code SHA-256 before execution: `af4bc6d4c178d4240fd6ae16f93d74c60ab4b8c0c255f95d0cd8e6177138c21b`; Git blob `a0fbb64d9b016abdab015ce0bb9c59b6c1a37a31`.

```bash
python code/sparse_certificate.py --output evidence/sparse-certificate-validation.json
```

Run from this owned files directory. Environment: available local Linux container, standard-library Python 3.13; no dependency installation or network during execution. Hard ceilings: 32 top-level cases; 10,000 metered check/record steps; 512 physical trajectory symbols; parameter n<=10,000; full actual-prefix n<=128; planned integer-expression size <=100,000 bits; output <=262,144 bytes; CPU 20 seconds soft / 25 seconds hard; address-space 256 MiB; surrounding tool call <=30 seconds. These caps are below the round's 100,000-candidate ceiling. Metered steps are the program's declared counters, not all CPU instructions or an information-complexity measure.

Checkpoint after EVERY fixed case using atomic file replacement. An interruption preserves the last complete case, counters and exact records with `in_progress`, never `complete`. No silent cap expansion, case replacement or subdivision into an enlarged run. If a fixed expectation fails, retain the failed output and decide whether the implementation or mathematical premise is wrong; record any correction and new execution separately.

## Evidence and routing

Output: `evidence/sparse-certificate-validation.json` (exact restoration command and published lossless representation below). It records code hash, exact integer data (large integers as decimal strings), all case verdicts and expectations, ordinary integer trajectories and legal profiles where fully checked, envelopes/horizons, counters, search_nodes=0, and completion status. The invalid/terminal guards need not pass all later O-witness checks and are not called full legal witnesses.

Independent evidence/review is requested from HERON10 or IBEX10; the author execution is not independent acceptance. Soundness failure -> suspend the affected new interface and notify LYNX/IBEX. Invalid certificate/schema -> engineering correction with retained bytes. Prior rejection -> no new sparse credit. Large-start nonfiring -> expected omitted-domination control. Resource cap -> unknown, no absence claim.

No existing D1 validation, RAVN family grid, HERON arithmetic census or LYNX open-path experiment is replayed as a new research search. The overlap is only fixed input-level guard coverage for this new kernel. No central run is selected by completion.

## Execution receipt

The preregistration above preceded execution on main at commit `4961d849ca62893e6b9a1cf82c200e494ef4e319`. The exact intended code was verified as Git blob `a0fbb64d9b016abdab015ce0bb9c59b6c1a37a31`; main-path publication lost unrelated head races, so the immutable code object and subsequent code-only commit were preserved while publication was reconciled. No response failure was treated as a successful main update.

**One execution completed; no failed run, correction, repeated experiment or enlarged domain.** Terminal status `complete`: **25 cases; 344 metered steps; 98 physical trajectory symbols; zero failures; zero search nodes.** Python 3.13.5, Linux, GCC 14.2.0. Enforced CPU/address-space limits were those preregistered. Checkpoints were emitted after every case. Routine byte hashing, lossless serialization and restoration are engineering transfer checks, not additional research executions.

The parameter cases include conditional sparse rejection at (n,u)=(6491,4095), with h=14,k=9,Sigma=25,rhs=518, and (6493,4096), with h=13,k=9,Sigma=49,rhs=998. These are finite conditional inequalities; neither record supplies an actual parent. The u=4095 case does not revise the all-row 4096 threshold. (13,8) is bound-nonfiring; four rows fail inherited parameter priors and one fails coprimality. No replacement rows were searched.

The two complete mechanical open-prefix controls are source 43 -> 37 on (5,3), with V=192, h=7,k=5; and source 14203 -> 11377 on (13,8), with V=23150592,h=15,k=10. Their legal heights are all zero. Both pass the outward bound and remain nonfiring: a genuine ordinary-integer prefix ABOVE its rational fixed point does not inherit plus-domination. Terminal-one/even-terminal guards are out of scope, not false counterexamples. G2/G3 licensing, h/k/strict-rounding mutations, rational and bool sources, wrong odd count, noncoprime input and length cap have distinct verdicts.

### Exact portable evidence representation

The raw output has 34,331 bytes, SHA-256
`d6370fc345acb58916ea476160886cbc5b83130679417b896ca2f65423de8b09`
and Git blob hash `e66ae475788cc0d9aa60e1d20365f523ac34ffb3` (a byte identity, not an assertion that this raw blob was uploaded).

The repository retains the entire evidence losslessly in
[evidence/sparse-certificate-validation.packed.json](evidence/sparse-certificate-validation.packed.json): 9,393 bytes, SHA-256 `c27e3967c1567e982b4b374a93f7ecf178bc78bf49382a02be2ea0cd52871458`.
Repeated decimal fields A,D,envelope_num,envelope_den are replaced only by their declared exact formulas from n,u,V; every removed field name is recorded. No case, verdict, trace, counter or failure is omitted. The restorer verifies the SHA-256 and length of the ORIGINAL formatted output before writing it:

```bash
python code/restore_evidence.py evidence/sparse-certificate-validation.packed.json evidence/sparse-certificate-validation.json
```

[code/restore_evidence.py](code/restore_evidence.py) performs no experiment or orbit search. The local restoration was byte-identical to the original output, checked by both hash and byte comparison. This disclosed representation change avoids copying thousands of repeated high-precision digits through publication; it does not claim the raw JSON path is already a separately committed file. The downloadable review bundle includes both raw and packed output.

Independent semantic/code/output acceptance of this NEW S0/S1 certificate extension is still pending. HERON's acceptance of the PRIOR E1/R1/D1 evidence does not cover it. No central run or positive-zero conclusion follows from these 25 author checks.
