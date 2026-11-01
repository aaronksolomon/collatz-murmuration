# ONYX2/03 — preregistered fixed connected-pair control

Date: 2026-10-31 (America/Los_Angeles). Owner: ONYX2. Owning work: [ONYX2/03](../2026-10-31-sr02-ONYX2-03-work.md).
Status at registration: **not run**. Authority: active connected-demand/capacity invocation; bounded fixed-witness check only.

## Named question and exact domain

Does one explicitly constructed globally distinct assignment of 3859 local minima, joined into native two-excursion blocks with genuine incoming excursions, exceed the return-product demand on row (10456,6597) while a specified inter-block join is false?

This is a check of supplied arithmetic formulas, NOT an enumeration of eligible roots or an orbit/basin census. All generated states belong to the one fixed construction below; no replacement witness or larger horizon is searched on failure.

Use excursion maps A(x)=(3x+1)/4, word 10, and B(x)=(9x+5)/8, word 110. The skeleton class has 560 AA bundles, 1369 BB bundles and one singleton A, arranged in ANY cyclic bundle order. Its counts are 1121 A and 2738 B excursions, hence (n,u,r)=(10456,6597,3859). Boundary checks for BOTH predecessor types A,B will verify the local hypotheses for every bundle ordering without enumerating those orderings.

Threshold m_star=6u=39582. Fixed indices and assignments:

1. S is the first 560 integers s>=733 with s mod36 in {5,14,17,23,26,35}. Only enumerate the closed supplied interval 733<=s<=4100; fail if it supplies fewer than560. Each s assigns the AA starts 1+96s, 1+72s and endpoint 1+54s. The sorted S quarter maxima should be <=1600,2500,3300,4100.
2. T is the first1369 integers 39<=t<=2918 with 8 not dividing t, 9 not dividing t, and t mod3 !=2. Fail if fewer1369. Each t assigns BB starts -5+1152t,-5+1296t and endpoint -5+1458t.
3. The singleton A starts at 52825=1+24*2201 and ends at39619.

For every supplied bundle and both possible incoming types, invert that one incoming excursion and execute the resulting complete incoming-plus-bundle native shortcut word. Check exact parity, every state positive, every state prime to three, every state >=39582, and the predicted central minima/terminal endpoint. Count only central assigned minima for global all-different; different local histories are NOT required to agree or to be disjoint at their unassigned past/future occurrences.

Check the union of central minima has size3859; all bundle starts admit both adjacent-cylinder incoming residues; the singleton output39619 is absent from every possible next-bundle start. Thus that join fails for EVERY bundle ordering of these fixed pieces.

For the assigned A sources use factor(3x+1)/(3x); for B sources use(9x+5)/(9x). Form the exact product G and compare G>2^10456/3^6597 by cross multiplication. This tests a capacity upper-bound survivor, NOT equality G=Lambda, exact moment, original phase caps, or integer cyclic return.

Check the elementary analytic log lower bounds used in the proof: each quarter of140 AA pairs contributes more than 9/(8H) for H=1600,2500,3300,4100; their sum exceeds13/7500>1/604. Verify604*(2^10456-3^6597)<3^6597, which gives log Lambda<1/604. These are fixed integers/rationals, no floating logarithms as proof input.

## Command and ceilings

`python -u check_control.py`

Python standard library only; no installation/network/external model in the run. At most3368 S-index candidates,2880 T-index candidates,1930 bundles,3860 incoming/bundle histories and40000 native shortcut steps. Wall ceiling30 seconds, memory256MiB, evidence <=1MiB. Check elapsed time between bundles; persist and flush JSONL progress plus final JSON receipt. Exact product integers remain local; preserve SHA-256 hashes and bit lengths, not huge decimal dumps. Source formulas fully reconstruct them.

## Outcomes and preservation

- PASS: publish script, streamed events and compact receipt; the all-ordering theorem still depends on its analytic assignment/quantifier proof and independent semantic review.
- Native/congruence/collision/product failure: record exact supplied index, predicate and exception; withdraw only the affected candidate implication, preserve other analytic work, and do NOT scan for replacement roots.
- Timeout/error: retain partial events and code, report incomplete; no automatic increase in domain/resources.

The construction, its whole-row counts and local equations are the declared input. Preserve code and its hash, all index maxima/counts, distinctness and product results, exact comparison flags, native-step count, Python/platform and elapsed time. No independent numerical replay or reviewer acceptance is claimed by an author-run PASS.

## Completed outcome and preservation verification

The single author-run execution completed successfully under Python 3.13.5, elapsed 0.065551788 seconds. It checked the declared 3368 and 2880 index candidates, 1930 supplied bundles with both possible incoming types, 3860 genuine local histories and 30562 native shortcut steps. The 3859 assigned centers are distinct. The minimum state in the checked local histories is 39619, above the threshold 39582. The exact product and all stated native/height/residue guards passed; the distinguished singleton join is false. No earlier failed run, new search for replacement states, enlarged horizon or additional research execution preceded this receipt.

The output's scope remains a capacity witness, not exact product equality, a common connected orbit or an independent review. Entry 3's later fixed-depth extension is analytic and was not numerically tested by this run.

| Preserved file | Git blob verified by remote read-back | SHA-256 of original local bytes |
|---|---|---|
| [check_control.py](check_control.py) | `3350d585fe650ec96d4d113075094ce21dc93357` | `889252e8aeb14cd21d60aa74ac2fcfc7c7ccb724c64960d3294d968ee2fdba56` |
| [control-receipt.json](control-receipt.json) | `fa5f935760264cb5d9805798d50ce5dcb0b31cff` | `83598b496962e2f6f3048bd81394aca5d901533dfd00800ac72229ba651ca29c` |
| [control-events.jsonl](control-events.jsonl) | `1f78e219403e9fed41a0fe3c1910b98b3be3b65a` | `cbbb282c0ff3db8c3d3d959f054f1ad88d60d46ba6cd159849d57f846c8ad5d3` |

The registration itself was published at commit `3aa6c45a276cdd02112a9bebf249192bfb2ab1b0` before execution. The expected Git blobs were computed from the local file bytes and matched the remote returned SHAs. These are document/evidence integrity checks, not a second research replay.

## Replay without overwriting evidence

The script refuses to overwrite an existing receipt or event stream. Run an unchanged copy in an empty temporary directory:

```bash
replay_dir=$(mktemp -d)
cp check_control.py "$replay_dir/check_control.py"
python -u "$replay_dir/check_control.py"
```

Invoke from this files directory. Mathematical fields and exact integer hashes should match; timing, Python and platform strings may differ. The original evidence stays unchanged. A future replay is not claimed to have occurred here.
