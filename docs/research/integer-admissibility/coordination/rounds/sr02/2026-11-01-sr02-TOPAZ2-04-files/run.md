# TOPAZ2/04 fixed short-fragment calibration — preregistration

Date: 2026-11-01. Status at initial publication: **registered, not executed**.
The continuing TOPAZ2 direction03 invocation and working board publication
`9c1a2076941252b5fd96b84406c212e5b8b580ec` supply task authority.

## Mathematical discriminator and exact domain

On the single fixed row `(n,u,z)=(10456,6597,3859)`, consider ANY circular
representation of the same native positive integer cycle by nonempty
arbitrary-phase fragments of `A=1110` or `B=10`. Its actual minimum is `m`.
This representation always exists (one-bit fragments suffice); no upper
fragment count, selected first-hit branch or global state cap is imposed.

The candidate proof uses the inherited correction demand
`E=log(2^10456/3^6597)`. A short fragment, of length `<32`, has correction
strictly below `gamma_m=log(1+38/(11m))`. Native forward admission for A and
backward admission for B imply that a fragment of length `>=32` has correction
strictly below `gamma_32=log(1+2/3^16)`. Let `s` count only short fragments
containing at least one odd source. Any zero-odd short fragment contributes
exactly zero and still consumes a source slot. The `s` nonempty lengths leave
at most `floor((10456-s)/32)` long fragments. Since the demand is positive,
at least one contributing fragment makes the summed bound strict. Thus

```math
E<s\log(1+38/(11m))+
\left\lfloor\frac{10456-s}{32}\right\rfloor\log(1+2/3^{16}).
```

The exact predicate tested is whether the exponential of the displayed upper
bound is at most `2^10456/3^6597`, in which case that count `s` is impossible.
The comparison uses integer powers and cross multiplication only. No
floating-point logarithm decides any result. For these eight fixed heights,
the relaxed upper bound increases strictly with `s`; binary search finds
the first count not excluded by this ONE inequality.

**Fixed inputs:** cutoff 32, and minimum heights
`605,2111,68059,100000,500000,930707,933143,960407`, exactly as recorded in
[short_carrier_inputs.json](short_carrier_inputs.json). These are adopted or
reviewed endpoint values plus two illustrative intermediate heights, not
a height census. The 2111 floor and selected QUARTZ caps remain research
candidates with their existing review status; the theorem itself uses only
the adopted `m>=605`. No extra row, cutoff, family, word or horizon is tested.

The fixed demand is displayed using four rational atanh-series terms with
the rigorous geometric tail. This display calculation does not determine
the counts.

## Code, command and resource limits

Primary executable: [verify_short_carriers.py](verify_short_carriers.py).
From the repository checkout, the complete command is:

```sh
timeout 25s python3 docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-04-files/verify_short_carriers.py > docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-04-files/short-carrier-result.json 2> docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-04-files/short-carrier-stderr.txt
```

Limits: one process, 15 CPU seconds soft / 20 hard, 25 seconds wall time,
256 MiB address space. Python standard library only; no installation,
network job, native trajectory, word enumeration, Lean or Lake operation.
An independent implementation may check this SAME fixed predicate and
eight heights within the same limits after its code is preserved; it may
use certified logarithm bounds or a direct linear scan of `0<=s<=10456`.
No enlargement is authorized by a null or failed result.

## Adverse outcomes, evidence and interpretation

Possible adverse outcomes include a coding/sign/phase error in the proposed
envelope, a failed monotonicity guard, a count no stronger than existing
fragment necessities, or a weak low-minimum result. Report those as found.
The first unexcluded count is only feasible for this scalar upper bound;
it is not an attained word, cycle, endpoint placement, or complete set of
fragment lengths. Even strong short-fragment demand does not give an
upper bound on the available number of such fragments and cannot alone
exclude the row.

Preserve this registration, input and code unchanged after the run, complete
stdout/stderr (including a failed run), exit status and compact hashes in
an evidence receipt. No output is discarded or automatically censored; any
timeout or memory failure ends the fixed run. Independent mathematical
review is distinct from numeric reproduction. Codex retains canonical
integration and promotion-critical verification.
