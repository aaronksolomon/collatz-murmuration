# TIGR7/02 bounded legal-filter countercarrier probe

**Preregistered:** 2026-09-30 12:49 -07:00  
**Owner:** TIGR7  
**Source cutoff:** \`aeed7b9606c4d3bb227b9ad8eeb5ce186767e267\`  
**Purpose:** test the r8 discriminator after C20–C22. Search only for a small **formal legal-filter countercarrier** on the exact nested-seam Arm-B branch; do not search for Collatz cycles and do not infer actual survivor attainment.

## Domain / predicate

- Coprime positive rows with \(5\le u\le16\), \(u/2<z<2u/3\), \(n=u+z\), \(D=2^n-3^u>1\).
- Enumerate normalized legal profiles exactly by the bridge inequalities; per-row cap 200,000 profiles.
- Require parent seam \(h=3\).
- Test transition depths \(2\le b<n\), \(Q=2^{n+b-2}\), \(q_*=\lfloor Q/D\rfloor\equiv6\pmod8\).
- Compute exact exposure from proper nonempty contained legal children.
- Retain only the C20 branch: \(Q\le E_L<2Q\), \(R=m_*-q_*\in\{2,4\}\), \(A=\lfloor(E_L-Q)/D\rfloor=R\).
- Require literal legal upper filters at **all** C20 seam-saturated source labels:
  - plus masses \(Dm+Q\) for \(m\in[1,R]\cap\{0,2,4,7\}\pmod8\);
  - minus masses \(Dm-Q\) for \(m\in[q_*+1,q_*+R]\cap\{0,2,4,7\}\pmod8\).
- For \(R=4\), verify C7 nonneutrality for every \(1\times1\) and \(2\times2\) balanced selection; for \(R=2\), every \(1\times1\) selection.
- A hit is only a legal/filter-mass compatibility witness. It is **not** an integer zero, an RR response survivor, or E3 evidence.

## Command / limits / environment

Tracked code: \`code/seam_countercarrier.py\`.

Intended command:

\`\`\`bash
python3 code/seam_countercarrier.py
\`\`\`

Limits: \(u\le16\); at most 200,000 legal profiles per row; at most 5,000 child-choice Cartesian products per parent; stop after 20 hits. No dependency installation, network, paid service, random sampling, or external model call.

## Intended evidence

- **HIT:** exact parent/profile/filter data showing seam/OAC mass geometry and all C7 balanced nonneutrality can coexist in the outward legal-filter relaxation; this would be a method countercarrier, not target realization.
- **NO HIT:** finite diagnostic only. It would not exclude the branch beyond \(u\le16\), and would motivate analytic obstruction before any larger run.

## Outcome

Pending execution.

## Operational retry — 2026-09-30 12:49 -07:00

The first execution of the tracked script was automatically interrupted after
the execution limit before producing a JSON result. It generated no usable
research output. The bottleneck was the implementation's repeated all-profile
child scan for every parent.

The retry keeps **exactly the same scientific domain, predicates, row/profile
caps, 5,000-choice cap and 20-hit stop rule**. The only change is an equivalent
indexing optimization:

- exposure \(E_L\) is computed as parent mass minus the least-mass proper
  nonzero contained child, exactly the maximum removed-filter mass;
- exact target filters are found by indexing legal profiles by child mass and
  then checking containment.

No row, parent, target mass, C7 test, or evidence interpretation is added or
removed. Updated tracked code remains `code/seam_countercarrier.py`.

Retry command remains:

```bash
python3 code/seam_countercarrier.py
```

Retry outcome pending.

## Retry outcome — 2026-09-30 12:49 -07:00

The optimized retry completed under the unchanged preregistration.

Exact terminal counters:

```text
eligible rows checked: 5
seam-h=3 parent/depth cases tested after q_* mod 8 screen: 40,338
parents satisfying the full C20 scalar/exposure branch: 0
skipped rows: 0
countercarrier hits: 0
```

Compact saved result: `results/seam_countercarrier-summary.json`.

**Disposition: finite BASELINE_EMPTY_OR_UNSOUND-style diagnostic for this
small front, not an overlap exclusion.** The run never reached a parent
satisfying the exact C20 branch, so C7 balanced nonneutrality was not the
cause of emptiness. No claim is made beyond the preregistered `u <= 16`
domain, and the search will not be enlarged merely to seek a hit.
