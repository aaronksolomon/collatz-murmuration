# MAPLE7/02 fixed P2 native-capacity probe — preregistration

Date: 2026-10-25 (America/Los_Angeles).
Owner: continuing MAPLE7, explicitly resumed FR07 second wave.
Work: [MAPLE7/02 §§10–11](../2026-10-25-fr07-MAPLE7-02-work.md).
Initial state: **preregistered; no research execution yet**.
Noncoauthor predicate/coverage review: `/root/prefix_destination_review`,
ACCEPT with the empty-set and original-source-weight conventions below.

## 1. Authority and exact decision

The resumed FR07 contract permits bounded preregistered probes of a named
discriminator. This is ONE evaluation of the EXISTING ASH P2 incoming54
profile family on the fixed row. No extra elevated sites, history depth,
native orbit, numerical-root panel, selected length or row is introduced.
All licensed roots and16 heads remain covered by a coarse necessary
numerical envelope; their stronger requirements are not removed.

PINE's accepted phase-aware matching has at least5835 pairs, original
later weight greater than L_dagger=533372417/94080>5669, and EVERY pair
has gap below x/180000 and both native futures nonmechanical through65.
The decision is whether absolute integer decoding of the existing P2
dictionary proves a per-cell/height deletion allowance eta<=5. If so,
both past/future conditions remain on at least5830 pairs with ORIGINAL
later weight>5664. This would sharpen a necessary relation; it is not
an upper on its surviving rich-history complement.

The same dictionary's global original-profile weight is a secondary metric
for MAPLE's original exit-union deletion. It must not be treated as the
weight of unrelated sources whose images happen to be in that dictionary.

## 2. Frozen finite domain and predicate

Fixed constants:

    n = 217976794617
    u = 137528045312
    z = 80448749305
    incoming odd depth = 54
    elevated predecessor sites = 0, 1 or 2
    source heights = 0,...,9

The sorted distinct cuts are {(-z) mod u} union {(j*z) mod u:j=0,...,54}.
They form56 ordinary cells (left,right), with last right endpoint u.
The producer uses q=left+1 and computes incoming mechanical bits

    sigma[j] = floor((q-(53-j)*z)/u)-floor((q-(54-j)*z)/u), j=0,...,53.

The checker instead uses q=left and backward phase rotation. Right-continuity
covers the incoming factor at every cut too;55 distinct incoming factors
should occur over these56 cells. No extra cut or height multiplier is used.

In each cell enumerate ALL 1+54+binom(54,2)=1486 binary relative-height
profiles b[0:54] with at most2 ones, and append b[54]=0. Exactly
56*1486=83,216 cell/profile descriptions are considered. Set

    e[j] = 1 + sigma[j] + b[j] - b[j+1].

Reject an e[j]<1 or e[53]<2. The latter is the incoming reset marker.
For each remaining word, form E=sum(e) and the ordinary affine numerator C:

    C = sum(3**(53-j)*2**sum(e[:j]) for j=0,...,53)
    X = (inverse(2**E modulo 3**54)*C) modulo 3**54.

The actual low-source cap X<2**85<3**54 makes this least residue the absolute
ordinary integer. Retain only X==3 (mod4) and 2**71<X<2**85. Check
three-freeness as an invariant. No density or statistical inference is used.

For each cell c and h=0,...,9 count DISTINCT retained X satisfying

    2**(h+71) < X < 2**(h+76).

Call the count K[c,h]. Compute exact dyadic quantities

    eta_units512 = max(K[c,h]*2**(9-h))
    eta = eta_units512/512.

Every actual G at that cell/height has at most K such P2 vertices. An
incident endpoint-disjoint matching deletion costs at most K pairs and at
most K*2**(-h) original later-source weight. This is weak when K=0;
strictness is available when K>0. Do not assert0<0.

For global distinct-X union D, compute

    h_min(X) = max(0,bit_length(X)-76)
    global_weight_units512 = sum(2**(9-h_min(X)) for X in D).

Since actual h>=h_min(X), this is an outer dyadic bound on the P2 vertices'
OWN original weights, counted once. It is weak uniformly and strict if D
is nonempty. Applying it to sources mapping into P2 requires its separate
packet-factor or count argument. Actual root/head, outgoing, selection and
shared-trajectory predicates remain hypotheses; dropping them here enlarges
this necessary candidate relation. Decoding does not establish ARR or a cycle.

## 3. Source and review pins

| Source | Exact blob | Use |
|---|---|---|
| FR03 results | d8d37cefd34418db592c8c6b9101618cac0e3e46 | Absolute incoming54 decoder and original weights |
| FR04 results | 7a71a7c90c2973d10769afacb71fe3ffbb05c642 | Strict cells and sharp nonroot source octave |
| ASH7/02 | 231620f238b4d0219008736157d6deb544d0fa67 | Existing P2 family/native injection |
| PINE phase-aware destination | 799ffd94fd73f588de72fec63262860f96d5b778 | Entire small-gap matching |
| PINE phase-aware review | c05bb38c2b4826aa1d41c594a3a0d9e22a010ce8 | Exact ACCEPT at ca258c57a957629f096e71428ea1939049939668 |
| Current PINE source | 3a3c60cf63a1b733cd26d4faa81f27b62088c5d8 | Later positivity-only595 comparison, then candidate |
| MAPLE previous work | 34f86916a913850cf2f8b5dbb0388001a3c290c1 | Reviewed history/CQ/native-cluster/mean-repair context |

The native numerical outcome remains candidate evidence until independent
reconstruction and the assembled destination are reviewed. No later peer
revision is implicitly accepted by these pins.

## 4. Separate implementations and limits

Producer: [profile_capacity.py](profile_capacity.py), authored by auxiliary
`/root/native_capacity_alternative`. Checker:
[profile_capacity_check.py](profile_capacity_check.py), independently authored
by `/root/capacity_prior_audit`, which must not read/import/execute the producer.
Each source is published and read back before its respective scientific run.
The checker receives the output schema, not the producer algorithm.

From this owned artifact directory:

    python -S profile_capacity.py profile-capacity
    python -S profile_capacity_check.py profile-capacity --output profile-capacity-check/check.json

These positional CLI spellings were checked against both unexecuted sources
before preregistration publication; they correct the draft switches without
changing the domain, predicate or resource ceilings.

Any mechanical CLI spelling correction is recorded BEFORE execution and
cannot change the scientific domain or predicate. Each program receives a
45-second wall timeout,40-second CPU limit and256-MiB address-space limit.
A synchronous parent waits and preserves stdout, stderr, status and resource
report; no detached scientific worker. No installation, external/paid job,
Lean check or concurrent scientific run is authorized by this record.

The published [launch wrapper](launch_probe.py) implements those two commands
sequentially, using `python -S launch_probe.py producer` and, only after
producer exit0, `python -S launch_probe.py checker`. It does not import either
scientific source. It preserves exclusive launch logs and resource JSON,
refuses existing run destinations, applies CPU/address/file limits and the
wall timeout, and accounts for combined data/log/report output. Child failure
or timeout is preserved; it cannot trigger a retry.

Unexecuted source SHA256 pins at preregistration:

- Producer: `ff74640ce60052010928ae13c8102c36867d53ccc8f32b8b9bd4fa3602768254`.
- Independent checker: `142967740091513f746b16c028057bd0d3c42d650dbcd0d8f7113b7eef3c6a17`.

Fixed ceiling:83,216 profiles,56 cells,10 heights, at most83,216 candidate
entries before deduplication. Exact integer arithmetic only. No floating point,
whole-row powers2**n/3**u, native orbit continuation or enormous selected
population is generated. Output ceiling8MiB per run, including logs and
scientific tables. Counters and resource usage are recorded.

The checker reconstructs sigma by backward phase rotation and the incoming
residue by successive ternary lifting of reverse equations, separately from
the producer's forward numerator and modular inverse. It compares all candidate
integer sets, all560 height counts, dyadic summaries and saved witnesses.
Two in-memory negative controls alter one saved candidate integer and one
saved count and must be detected; these do not generate additional native
trajectories or profile cases.

Syntax/UTF-8 checks, hashes and exact publication readback are document checks,
not scientific runs. After one successful producer and independent checker,
no duplicate optional scientific execution is planned. Environment failures
and exceptions are preserved; no scientific retry or enlarged limit is automatic.

## 5. Outcomes and preservation

- If eta<=5, assemble the same-G deletion at the ACTUAL computed bound,
  retaining original weights and both endpoint conditions. Do not call this
  a capacity upper on the surviving rich-history relation.
- If eta>5, report exact eta and every cell/height allowance. Use only the
  surviving demand justified by L_dagger-eta; no frequency extrapolation.
- If the intended remaining comparison is nonpositive, record that failure
  and retain the prior bounds. Do not enlarge depth, profile size, roots or row.
- If the dictionary is empty, record empty actual subsets with weak zero
  comparisons. If an assertion fails, preserve evidence/logs and hold affected
  conclusions pending diagnosis; do not silently discard a failing case.
- Preserve the complete candidate-set evidence, cell table, counts, exact
  summary, source hashes, launch logs, independent checker outputs and every
  discrepancy. A decoded representative does not by itself certify a cycle.

Completion of this fixed-domain discriminator leads to analytic assembly or
a separately chosen/preregistered question. It does not automatically authorize
a larger census and is not itself a return gate.

## 6. Execution receipts — append after the corresponding event

No research execution has occurred at initial preregistration publication.

### 6.1 Publication gate and the one producer

The initial preregistration was published at commit
`02f56314514db797fa75c357712f604f294f41a1`, blob
`7dd72b000844c778efd5db9cc9fd11e754e4301c`. The producer source was
published at `2ac9e2f9f0a90b60d63da44d7e26b874628733bc`, blob
`309370ceb343d7994fdcd1fff345985acf605282`; the checker source at
`e64acf6cb8583b4006b0486aee8280edd6c942a4`, blob
`ec2b233d4da5e37411e55519e7067d379a34321d`; the wrapper at
`0a0715377cb9b16c50ff84000d5b5449ab203c6f`, blob
`7a12d498ccd42ea8d2d3e11bf27f59958fe133ba`. All four remote contents
were read back and compared exactly with their unexecuted local sources.
The work checkpoint was `642580b9201a7be53ed0d0322b441bba44d85ab5`,
blob `b2d8897a580ee69ecab4caed38f00aaca9573c0c`; the next-direction
board update was `52de32bd4375a0da2e8bf7ae7e390bc9311ada53`.
The continuing claim token and immutable first link were retained.

The single producer started at2026-10-26T00:01:21.799005Z
(2026-10-25 America/Los_Angeles) and exited0. The synchronous wrapper
reported0.716923 seconds wall,0.695790 seconds child CPU and12160 KiB
maximum resident memory. Its combined data/log output before the small
launch report was266931 bytes; total output was below8MiB. The manifest
producer hash agrees with both the preregistered source and the wrapper's
independent source-byte hash. The output is COMPLETE, with no failure file.

Producer evidence:
[candidates](profile-capacity/candidates.jsonl),
[all56 cell tables](profile-capacity/cells.json),
[exact summary](profile-capacity/summary.json),
[data manifest](profile-capacity/manifest.json),
[launch/resources](producer-launch.json),
[stdout](producer-launch.stdout.txt), [stderr](producer-launch.stderr.txt).
The stderr file is intentionally empty and is preserved as such.

### 6.2 Independent reconstruction and preserved controls

Only after producer exit0 and its source hash were inspected, the single
checker started at2026-10-26T00:01:40.936582Z. It exited0 with **ACCEPT**.
Its wrapper reported0.717643 seconds wall,0.691309 seconds child CPU and
15360 KiB maximum resident memory. Report/log output before the launch
report was2389 bytes; total output was below8MiB. The checker source hash
still equals the preregistered independent source. Neither implementation
was rerun, and no profile, source, root, orbit or horizon was added.

The checker reconstructed all83216 descriptions without reading or importing
the producer. It matched all3162 saved cell/source pairs, their witnesses,
all560 band counts, global deduplication, counters and dyadic quantities.
Changing one saved source by4 was rejected at witness binding; changing one
cell/height count by1 was rejected at the table comparison. Both in-memory
controls reused the one independently computed census.

Checker evidence:
[full independent verdict](profile-capacity-check/check.json),
[launch/resources](checker-launch.json),
[stdout](checker-launch.stdout.txt), [stderr](checker-launch.stderr.txt).
The checker correctly records that producer exit status and producer-source
hash verification are external main-run gates; it does not claim to have
read that source. The checker stderr is also intentionally empty.

### 6.3 Exact outcome and next analytic question

The completed partition of83216 descriptions is:

| Stage | Count |
|---|---:|
| Nonpositive incoming exponent |52328|
| Failed incoming reset marker |11968|
| Decoded source not3 modulo4 |14174|
| Outside strict global source band |1584|
| Retained cell/source descriptions |3162|

There are2897 distinct retained absolute integers globally. The exact
per-height maxima of K[c,h], for h=0,...,9, are
`[1,2,2,5,9,12,20,33,59,107]`. Consequently

    eta_units512 = 512
    eta = 1
    global_weight_units512 = 15413
    B_nat = 15413/512.

The global h_min counts are
`[5,3,10,22,55,102,206,369,756,1369]`. The normalized table SHA256 is
`f720e7dbfe114a0b597b33b39ffdf233a5fa7fe2da35ef8b40b558a956ad064b`.
The full data remain necessary for reproducibility; these summaries do not
replace the native decoding certificate.

The planned eta<=5 discriminator therefore succeeds at the stronger eta=1.
The analytic same-G consequence is at least5834 pairs and original later
weight greater than533278337/94080>5668, with EVERY retained pair still
small-gap and both endpoints outside C65 and P2. This numerical outcome
does not provide an upper on the rich complement. B_nat may replace the
original P2 source-weight deletion; target-P2 deletion still requires the
separate injective packet-factor argument. Both assembled transfers receive
their own noncoauthor review in the continuing work. No additional scientific
execution is selected or authorized automatically by this success.

### 6.4 Completed scientific and analytic review chain

The numerical certificate is independently ACCEPTED in
[native_capacity_certificate_review.md](native_capacity_certificate_review.md),
blob822858d121a0937107291e637f31d781241b5863. The separate
[post-probe transfer review](postprobe_transfer_review.md),
blobea07f5462393dbe14f00b4f65b88306318907d11, accepts the analytic
same-population transfers and their exact work destination at
ae4a1e26da8aa5269a55063faae2832264cb9e19.

The later [common-witness audit](common_witness_audit.md) records the
connected-history alternative, conditional address specialization and
independent exact destination review. Its final reviewed mathematical
work is commitdba5865f14684c563c093b0ac1706eb6e956f040,
workblob5b4ec5caa7d67c8b9437f4dc6589076936c444d0. The appended
root/source editorial clarification changes no mathematical result.
The original rich exit union now has the independently accepted lower
>1076944, with its stronger length-specific alternatives; the same
matching lower remains≥5834 and>533278337/94080. These are separate
populations, not additive supplies or upper bounds on their complements.

No further scientific execution occurred after the two recorded runs.
All saved data, scripts, logs and reports remain unchanged. Later work
used analytic proofs, source comparison, receipt review and document
checks only. The fixed domain is exhausted and preserved; no automatic
retry, source/root/depth extension or larger profile inventory is selected.
