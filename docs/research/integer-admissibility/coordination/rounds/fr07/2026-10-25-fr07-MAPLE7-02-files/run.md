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
