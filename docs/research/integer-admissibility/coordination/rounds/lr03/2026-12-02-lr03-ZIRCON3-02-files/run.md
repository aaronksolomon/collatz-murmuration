# ZIRCON3/02 bounded fixed-fixture run — preregistration

**Preregistered 2026-12-02 (America/Los_Angeles), before execution.** ZIRCON3 adopts the fixed cases, limits and adverse outcomes below. Internal helper `arithmetic_exploration` prepared the verifier; root checked its scope and added the exact critical-dominance check for the first fixture. No fixture has been run. Python 3.12.16; standard library only. The matching work file contains the hand proofs.

Probe SHA256 at registration: `d232a11048f57066a83f862d3ce7fcefa22e3f42b2f3185439ae066181ae4dfe`. No research search or new generator is authorized by this registration.

## Question and exact inputs

Test three candidate transfers on one complete native object: whether a nonzero
path-compatible arithmetic derivative supplies a nondegenerate boundary
derivative; whether restricting support to boundary primes preserves native
reset compatibility; and whether adding native equations necessarily makes
the least eligible norm smaller. The intended adverse outcome is an exact
construction failure, not a counterexample to the uniform raw-alignment target.

There are exactly three fixed cases, embedded in `probe.py`:

1. Shortcut seed 19, offset 0, length 5, row (5,3), actual states
   19,29,44,22,11,17 and word 11001. Its actual middle is 44,22,11, word 00.
   The exact boundary data are J=2, k=2, r=1, h=1, L=1, A=5, B=3, e=1,
   G=1, (P,Q,E)=(10,9,1). The actual entrance is least address 19, lift zero;
   all six observed states are distinct and above two. R=31/95 and delta=64/95.
   The middle has zero odd sources and does not satisfy the asymptotic
   long-middle/radical-deficit conjunction. This is an algebraic discriminator.
2. Shortcut seed 29, offset 0, length 10, row (10,5), actual states
   29,44,22,11,17,26,13,20,10,5,8 and word 1001101001. The actual middle
   is word 00110100, with odd sources 11,17,13. Its boundary data are
   J=1,k=1,r=1,h=0,L=1,A=15,B=3,e=21,G=3 and (P,Q,E)=(10,3,7).
   It survives above two with distinct states, least address29/lift0,
   R=1145/22649 and C=8192/7047. The exact inequality
   (16/15)^3>C verifies critical single-visit dominance. It remains a finite
   weak-alignment control, not an asymptotic radical-deficit family.
3. The scalar Pasten source control 1+108=109, with prime coordinates 2,3,109.
   This is not a native trajectory or a new result.

No sampling, random seed, candidate generation, factorization, lattice-vector
enumeration, census, or external service is used. Fixed factorizations are
supplied in code and checked by multiplication. Integer kernels are certified
by explicit primitive vectors and nonzero minors; the minimal-norm claims use
the displayed algebraic arguments, not a finite search.

## Frozen evaluator and evidence

Use the unchanged LR02 CPR1 `evaluate.py`, SHA-256
`944deb66f85f934c7971078c83d565894c86ad144fb3be6d585a58d7862c19ae`.
The code aborts on mismatch. It calls `evaluate_request` exactly twice and
preserves each complete `lr02-v1` record, including both least and
observed/lifted fields. Each request is retained verbatim inside its record.

Owned outputs are created exclusively, never overwritten:

- `witnesses-01.jsonl`: two unchanged evaluator records for the native cases;
- `lattice-certificates.json`: exact boundary, ordinary-step and shifted-reset
  rows, primitive kernel/minor certificates, support projection and translation
  failures, and both scalar controls;
- `verification.json`: status, source/code hashes, counters, environment,
  resource ceiling and failure details.

Partial native evidence remains if a downstream check fails. Progress is flushed
after each of the three fixed cases. The code contains no import-time computation.

## Limits and command

Three fixed cases, two native evaluator requests, 15 native steps/17 cuts,
15 seconds wall time and 128 KiB artifact output. Standard library only;
no package installation. The three stdout progress lines are small and fixed.

From the repository root, after this run record and the verifier are published:

```bash
python docs/research/integer-admissibility/coordination/rounds/lr03/2026-12-02-lr03-ZIRCON3-02-files/probe.py
```

Use the connected platform's monitored execution equivalent and retain the
progress output. Do not rerun into existing output paths. A code/input correction
requires its own recorded reason and new output location or successor record.

## Dispositions

Expected adverse result: boundary-only minimum norm two; boundary-supported
shifted-path-compatible kernel zero; allowing the one internal shifted prime
gives a primitive generator of full norm 4832 and restricted boundary norm 500.
A nonzero ordinary-path internal vector restricts to zero and has zero boundary
Wronskian. These are exact failures of specified construction rules; they do not
exclude a different ordered-path construction or the asymptotic target.

For the second native fixture, the five shifted reset rows have primitive kernel
(33,96,199,417,780,1956), with the six coordinates ordered2,3,5,7,11,23.
The boundary row takes value50 on this generator, so the combined kernel is
zero; a nonzero6-by-6 determinant supplies a second certificate. Boundary-only
nondegenerate weights of norm one exist. This is a distinct failure at every
norm for that all-reset construction, including the allowed internal primes.

For the first fixture's cheap boundary vector (2,1,-2), positive reset defects
d(s+1)-d(s) are34 and80. Their exact normalized sum is
34/46+80/24=281/69; the code checks these constants for the wave-2 defect formula.

The scalar control should have nonzero kernel norm one with zero Wronskian,
but minimum nondegenerate norm 108. Any mismatch invalidates the associated
hand calculation and must be corrected before publication. A missing or altered
frozen evaluator blocks execution without replacing its semantics.

No larger search follows from either success or failure. The mathematical next
question is which additional source-dependent construction can retain boundary
nondegeneracy with a uniform norm exponent below the stated radical threshold,
without requiring the failed compatibility/support map.

Pre-execution correction: the first hand draft used an incorrect coefficient
for the prime two in d(24). The correct value is 36, since 24=2^3*3. The
correct primitive full kernel is (82,235,500,4832), with W=-1410. Earlier
unexecuted figures (82,139,212,2096) are withdrawn. No run output exists.

## Executed outcome — appended after the registered run

**Completed on 2026-12-02 (America/Los_Angeles).** The exact registration was
published at commit `6d77c269445d2bd8d8d5e4c9cfc76037e12987ae`, blob
`0e6036e7ae28e1fc7bd4b35aa60bbb75305d7394`, and read back before execution.
The verifier was published at `17c3d733bd18b8c7f764907b25b15bf4d3cb2727`,
blob `ceb23296ebd034fe16d8c1015e6a216739f45d33`. The command above ran once.

All three fixed cases passed. There were two unchanged-evaluator requests,
15 indexed native transitions and 17 indexed cuts. Both observed entrances
equal their least addresses, with lift zero; the complete records retain that
fact and the survival/repetition fields. No input was replaced or generated.

The corrected first kernel, projected norm 500, full norm 4832, Wronskian
-1410 and normalized defect 281/69 passed. The second reset kernel,
boundary residue 50, rank-five minor -41076 and combined determinant -1050
passed. The scalar norm-one degeneracy and least nondegenerate norm 108
also passed. The two exact critical-dominance inequalities passed.

Python 3.12.16; measured verifier time 0.023482947000047716 seconds;
9,586 total output bytes, below both registered caps. The frozen evaluator
hash and probe hash matched the registration. No follow-up execution or
expanded search was performed.

| Artifact | Bytes | SHA256 |
|---|---:|---|
| [witnesses-01.jsonl](witnesses-01.jsonl) | 3443 | `3302ff1be599e76fdaebe36438cfd5bfa56382d92b35760c5b524ac8d127d404` |
| [lattice-certificates.json](lattice-certificates.json) | 5295 | `00906fdcd5f819b691f455f2ea8882e0b4b135e31789d56ee9876aa6509d21a4` |
| [verification.json](verification.json) | 848 | `a01e9f5da759ed1324a41d08556c1a411328858cba6f9994f6517cc4dc8b5ff1` |

The evidence is a bounded verification of the specified algebraic failures.
It is not an asymptotic sample, a census, a proof of raw decay or an
unbounded native counterfamily. The analytic statements have independent
noncoauthor reviews in the matching work file; this run does not replace them.
