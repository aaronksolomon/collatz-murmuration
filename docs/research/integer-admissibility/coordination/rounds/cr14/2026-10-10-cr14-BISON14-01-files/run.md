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

## Recorded execution outcome (2026-10-10)

Source `two_seam_probe.py` was executed unchanged under Python (standard library; local source Git blob `7faf0e7e341f2ea87580cc0ec6f74e670588a2dc`, identical to published source). No external compute, installations or paid services.

```text
{'roots_up_to': 50000, 'fragment_count': 193627, 'unique_drift_buckets': 189304, 'bucket_cap': 12, 'stats': {'paired_records': 89, 'window_coprime_positive': 77, 'two_bad': 77, 'canonically_legal': 77, 'pairwise_distinct': 76, 'cap_fail': 70, 'cap_pass': 7, 'nondistinct': 1}}
```

The cap-passing count 7 is among **tested stored bucket pairs only**: 12 representatives per drift, and the program emits only its first 20 examples; do not call these exhaustive or independent rows. Notably the exact tested pair `A=175, r=9, T^r(A)=425` and `B=221, s=8, T^s(B)=91` has reciprocal drifts `17/7` and `7/17`; `u=17,n=27,D=5077565`. All 17 selected states are distinct, 15 indexed edges are true, and there is a canonical rotation with every physical phase cap satisfied. Details and independent integer-arithmetic proof are [B14-C1](../2026-10-10-cr14-BISON14-02-work.md).

**Falsified claim:** the restricted universal inference that a canonically legal/rooted, outgoing-valuation-correct, pairwise-distinct odd integer vector with product balance, physical caps, and at least `u-2` true indexed edges must have all `u` edges true. **Not falsified:** the genuine target retaining basin `>2^71`, full endpoint equality, every indexed edge, or an unavoidable occupied PIN; this example fails basin and endpoint and is not a Collatz cycle. A bounded count is not a high-row uniform method limit. The next discriminator is hard-basin transfer or a proven two-seam no-go, then broadening.
