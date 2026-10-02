# RAVN10/02 bounded exact nonvacuity probe

Preregistered 2026-10-02 12:44 -0700 (America/Los_Angeles), before mathematical execution. Owner: RAVN10; active CR10 r2 portable-tier authorization. This is not a central run, external dispatch, or CR09 census rerun.

## Question and evidence type

Does the deterministic legal profile family below contain one exact realization of the three/five target-filter model GL/R1 in [02 work](../2026-10-02-cr10-RAVN10-02-work.md)? A realization supplies nonvacuity for 01/C1 on that row, not an unbounded family, actual integer-cycle survivor, or population theorem. A miss rejects only this selected construction. The search is not used as proof of C0/C1/C2.

## Deterministic domain and predicate

For every integer 20 <= u <= 96, let n0=(3**u).bit_length() and test n in {n0,n0+1}, retaining only gcd(u,n-u)=1 and 1/2 < (n-u)/u < 2/3. Thus n <= 156; every retained determinant is positive. For each row use U_t=floor(t*(n-u)/u). For c in {0,1,2,4}, h in {1,2,4,8,16,u}, and p in the deduplicated sorted set {floor(u/2),floor(3u/4),u}, take

L_t=max(0,min(h,U_t-c)) for 0<t<p, and L_t=0 otherwise.

These profiles are legal by the increment bound on U_t; verify legality explicitly. Deduplicate identical profiles within each row. Empty profiles are skipped with a counter. This is one restricted capped/shifted/truncated profile family, not the full legal language.

For each parent and beta in {2,...,8}, compute exact S(I), bottom minimum mu, E=S(I)-mu, D, Q=2^(n+beta-2), (q,s)=divmod(Q,D), and R=floor(E/D)-q. If R is 2 or 4, test all model targets in order P2,N1,N2, then P4,N4 for R=4. Targets must be positive and at most E. Decode rho(parent)+4*target by the unique least-binary-exponent numerator algorithm; verify the resulting length-n, weight-u canonical legal child is nonempty and properly contained in this same parent. Do not assume C0's q/criticality conclusions as search filters; verify them on any completed witness. Preserve the greatest number of jointly decoded targets among up to sixteen diagnostic candidates.

Stop on the first complete witness or when the deterministic domain is exhausted, subject to the hard caps below. A complete witness is independently recomputed within the checker using direct column-cell weights and legality. This is mechanical verification, not independent mathematical review. Record rho(parent) modulo D so a nonzero phase is explicit; never assume or assert positive integer closure from legal decoding.

## Command, environment and ceilings

Code: [code/gl_nonvacuity.py](code/gl_nonvacuity.py).
Output: [outcomes/gl_nonvacuity.json](outcomes/gl_nonvacuity.json).
From this files directory:

```text
python code/gl_nonvacuity.py --output outcomes/gl_nonvacuity.json
```

Execution environment: Linux x86_64; CPython 3.13.5; standard library only; one CPU process; no new dependencies, network, paid services or model calls. Container copy under /mnt/data/ravn10-session/02-files. No shared checkout is changed.

Hard ceilings: 80,000 visited (parent,beta) candidates; 10,000 numerator-target decoding attempts; 100,000 decoder symbol steps; 20 seconds measured wall time; parent u <= 96, n <= 156, at most 10,000 cells in any direct witness check. The unsimplified domain has at most 77*2*4*6*3*7=77,616 parent-depth candidates; deduplication/row filters can only reduce this. The runtime host's smaller limit prevails. Counters also include rows, unique parents, exposure-window admissions, proper-child successes and full witnesses. No silent continuation or expanded second run.

Checkpoint policy: synchronous bounded run; test elapsed-time/resource counters at candidate and decoder boundaries. On a cap or unexpected exception, write the last counters and strongest diagnostic before ending. There is no unbounded search, parallel worker or idle polling. Deterministic ordering is ascending u,n,c,h,p,beta with duplicate profiles skipped.

## Outcome routing

Witness -> preserve exact parent, every child, target, direct weight checksum, root phase and scope; independently review before any promotion. Selected-family exhaustion -> keep terminal counts and first unsatisfied exact targets; no conclusion about all legal parents or unbounded GL/R1. Cap -> unresolved frontier at the saved candidate, not infeasibility. Source/proof contradiction -> preserve the exact witness and pause only affected candidate claims for independent audit. After the run append outcome, actual counters, code hash and delivered artifact locations here.

## Execution record

Not yet executed at preregistration. Artifact links above are reserved delivery paths; no output is asserted to exist yet.

### Run outcome — 2026-10-02 12:49 -0700

Code was published at `b7d4db7025be712a85c6c9b6865588fa5317fbc5` and its exact remote blob `49965eaa03a825b3623c347133be48a0cc81c946` matched the local file before execution. SHA-256: `f3866c02c03943e018ed98077f040d529f5a97aac11ce375a4c321aa66af8e14`.

Completed normally, selected family exhausted: 92 rows; 6,082 nonempty distinct legal parents; 42,574 parent/depth candidates; 999 exposure-rung admissions; 3,044 target decodings; 35,629 decoder symbol steps; zero proper target children; zero complete witnesses. Wall time 0.2450205109998933 seconds. No cap or exception occurred. The final retained row is (151,95,56); no admissible row at u=96 remained under the registered row filters. Failure counts are 553 target-hull misses, 3,038 nonpositive intermediate numerator remainders, four nonzero terminal remainders and two invalid one-position decodings.

The published JSON at `8dc3f146dac43a9795eef11488a19309a2bb8511` is compact-serialized without changing its data. The original indented runtime JSON has SHA-256 `b4dd5f536da8faf2cc51df4e9b7207af7a7e54830ff58681c4955a9d85442c50`; its byte formatting differs from the compact repository copy. Both contain the same counts, sixteen diagnostic parents and code hash. This outcome is not a proof over all parents and does not certify GL/R1 nonvacuity. No stronger family search is launched by the miss.

### Fixed implementation-control preregistration — 2026-10-02 12:50 -0700

Because the selected family supplied no attained target, check the implementation on two fully specified inputs before using its miss diagnostically. This is NOT a repeated family search, a new E1 experiment, or an independent theorem review.

On (n,u,z)=(8,5,3), fix U=(0,0,1,1,2,3), parent L=(0,0,1,1,2,0), child K=(0,0,1,0,0,0). Their exact numerators are 211 and 283; direct cell masses are 27 and 9, so the proper removed mass is 18 and 211+4*18=283. Decode 283 and require exact K, legality, containment and both independent cell sums. As a negative fixed input, decode numerator 1 at this same row/weight; positive legal words have at least the first numerator term 3^4=81, so it must fail. These are not GL/R1 target-family witnesses.

Command is a short Python import of the published code's Probe, decode, legal, numerator and cell_mass functions, applying exactly these two inputs and writing `outcomes/decoder_control.json`. Hard limit: two target attempts, ten total decoder symbol steps, one process, two seconds, no family loops or new dependencies. No parameter search or domain expansion. Mathematical expectations above are fixed before execution; append actual outcome afterward.
