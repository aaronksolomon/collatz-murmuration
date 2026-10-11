# BISON14/01 bounded two-seam product-balance probe — prerecord

Date: 2026-10-10 (America/Los_Angeles). Owner: BISON14.

**Purpose**: falsify or witness the precise claim "a product-balanced, positive odd, correct-outgoing-valuation cyclic vector with only two false indexed edges exists" on small rows. This is a local finite arithmetic search, not evidence of generic cycle exclusion.

**Domain / selection**:
- odd start roots `5 <= A,B <= 50000`, `3∤A,B`;
- two actual accelerated Collatz forward fragments of lengths `1 <= r,s <= 12`, all visited states and their outputs >1, odd and prime to 3;
- concatenate selected original odd states of the two fragments to form one **cyclic assigned vector**; only two join edges may be wrong; require both wrong and all other edges true;
- require `u=r+s<=24`, `u<n<2u`, `D=2^n-3^u>0`, `gcd(u,n-u)=1`, at least one canonical root rotation with `floor(t n/u)-E_t>=0`;
- require product equality *exactly*, tested via rational paired drifts `T^r(A)/A * T^s(B)/B=1`. Distinctness, phase caps and `min X>2^71` are recorded **separately**, not assumed for candidate discovery.

**Method / limits**: Python 3.11+, standard library only; build finite forward fragments by exact `3x+1` arithmetic; store up to 12 records per rational drift bucket in iteration order; join inverse-ratio buckets and test exact predicates; output at most 20 validated witnesses and candidate counters. Resource envelope: <= 25000 input odd roots, <= 300000 fragment calculations, <= 24-long rows; no open-ended search, external compute, installations or calls.

**Command / code**: `python 2026-10-10-cr14-BISON14-01-files/two_seam_probe.py` from `cr14/`. Local Python runtime is an execution-equivalent copy. Source retained in this owned files folder. Outcome to append here after execution, including any zeros/truncation and first omitted genuine gate.

**Falsifiers / cautions**: nonempty exact-product two-seam vectors defeat any universal "product+all-but-two edges forces indexed matching" assertion. An empty bounded search only closes its explicitly enumerated bounded domain, and the 12-record cap is selection-limited (not exhaustive for every pair). Even a valid witness is not a cycle: it contains two false indexed edges and may fail physical caps, basin and least-period constraints. No prime-family asymptotic inference.
