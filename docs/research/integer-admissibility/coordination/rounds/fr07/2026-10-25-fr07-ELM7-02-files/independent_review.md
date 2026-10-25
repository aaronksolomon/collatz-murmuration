# ELM7/02 independent checker, reconciliation and mathematical receipt

Reviewer: auxiliary `/root/connector_source_audit`, not a roster participant
or material author of E72-B, E72-J or E72-P. Date: 2026-10-25.

**Verdict: ACCEPT the independently reproduced REJECTED_SINGLETON result and
the mathematical statements in sections 2–4 with section 9's clarification.
RESTRICT section 7's unqualified 76-bit resource phrase to the forward
connector only; the complete native input controls include a 145-bit ancestor.**
This resource-label clarification changes no arithmetic result or limit check.

## Exact objects and preregistration

The original destination reviewed was work blob
`8be5f517bd797874747a69c02f8c84dce62de3e6`, published at commit
`0bd75fb0c2129e5c3eb42030d1f7b152c7200e2d`. The result destination is
`c77ffb725bb7c676e9fea550811f98bb6b10e60e`: sections 2–4 are byte-for-byte
unchanged, and sections 7 and 9 were read at that exact blob.

R1 was published and read back before execution: run blob
`2faf812cd8f0f2dff947aaf261d9b2b9b42de2c3`, commit
`deadb57cd1794a867f52040c625f72d86d4867b3`. It authorizes precisely one
producer and one independently authored checker on the first two O7-F centers
at `x=2^73-1`, original incoming54 and the first prescribed interpacket gap.

The checker was written and executed before reading producer source or output.
It imports no producer implementation. Its input construction uses exact
power-of-two-denominator rounding, rational logarithm enclosures and native
inverse steps. The forward evidence uses an independently written affine
numerator recurrence and compares two algebraic forms of the residual test.
Only after completion were saved producer artifacts read for reconciliation;
the producer source was subsequently hashed, not used to construct the checker.

## Execution and exact finite result

The single checker invocation completed with exit 0 in 3.513314647 seconds,
peak resident 12,288 KiB, under the registered 30-second/256-MiB limits.
It emitted 844,766 bytes of scientific output, below 2 MiB. There was no
checker launch failure, numerical retry, new root, new pair or depth change.
The exact counts are 35 head edges, four packet edges, 54 backward edges and
746 connector edges; all 747 connector state boundaries are saved.

Every declared scalar, head, rounding, phase, packet, incoming-history,
height, floor and endpoint-price input control passed. The prescribed data are

```text
x = 9444732965739290427391
(s1,X1) = (30802,9543094907044489949723)
(s2,X2) = (31604,10515042665378095910491)
a = 30804, b = 31550, g = 746, E = 1111
Y = 10735981770425051193439
Z = 33034870113107658775974138434773892252409409
L_a = 0, L_b = 71
```

| Necessary condition | First failing gap depth | Absolute index | Cumulative exponent | Height |
| --- | ---: | ---: | ---: | ---: |
| Nonnegative height | 9 | 30813 | 15 | -1 |
| Nonroot state above x | 9 | 30813 | 15 | -1 |
| Residual minimum | 16 | 30820 | 30 | -5 |
| Prefix clock at most endpoint clock | 19 | 30823 | 34 | -4 |
| Remaining exponent budget | 374 | 31178 | 740 | -148 |

At depth 9 the state is `6448862585060921711441 < x`. The first nine gap
exponents are `(1,1,1,1,4,1,2,1,3)`. This is the eleventh source edge.
The two source residues modulo 128 are 27 and 91, so both pass the displayed
Q4 cylinder condition. The failure here occurs later, on this fixed input.
The final native state is 1 with cumulative exponent 1484, disagreeing with
both prescribed endpoint and exponent. The full post-failure trajectory was
retained as preregistered. The checker additionally records the first global
clock-tube violation at gap depth 40; this is not a new domain or extra run.

The state-size maxima have distinct scopes: forward connector 76 bits,
head 94 bits, packets 74 bits, incoming54 145 bits. Thus the maximum over all
checker-native states is 145 bits, safely below 4096. Section 7's 76-bit
phrase must be read or clarified as forward-only.

## Saved-artifact reconciliation, without native replay

All 747 boundary rows agree on depth, index, state, incoming exponent,
cumulative exponent and height: 4,482 scalar field comparisons. All four
unconditional flags agree on every row: 2,988 Boolean comparisons. The
residual flag agrees at all 374 boundaries where the exponent budget permits
evaluation. At depths 374–746, the producer stores `false` and the checker
stores `null` for the suppressed residual test. Both first flag the failed
exponent budget; these 373 sentinel differences are not contradictory test
outcomes and must not be reported as raw byte equality.

The 54 incoming records agree on their five common fields. The source centers,
packet endpoints, prescribed gap, five first-failure records and final state
and exponent also agree. Exact comparisons of saved price data establish all
six statements in section 7: `26<C*<27`, `8<C16<9`, `33<M16<34`, `M15<11`,
`C18<23`, and `C19>30`.

An initial document-comparison attempt used the row field `canonical_height`
for a first-failure summary whose field is `height`; its KeyError is preserved
in `checker/reconciliation_attempt1.log`. Correcting that schema mapping
completed saved-artifact reconciliation. Neither numerical program nor any
native orbit was rerun. `checker/reconciliation.json` records the comparisons
and hashes of the producer artifacts inspected after independent execution.

## Independent mathematical and destination verdict

- **E72-B: ACCEPT.** Splitting the numerator at attained native boundaries
  gives the asserted binary and ternary residues. Coprimality gives the joint
  boundary modulus. The nonempty-class, nonoverlap and remaining-edge guards
  are retained; an empty filtered class is a distinct obstruction.
- **E72-J: ACCEPT.** The complete four-word numerator set, ordinary-integer
  endpoints, native boundary edges, separate residue witnesses and absence
  of a common modulo-72 witness are correct. The local FR height/tube
  embedding keeps the nonroot window and does not claim integer realization
  of its formal alternatives, supplied-head attachment or ARR membership.
- **E72-P with section 9: ACCEPT.** The residual inequality, equivalent
  integer comparison and monotone increment have the correct signs and
  budget guard. For positive residual length and fixed total alone, putting
  all excess in the last exponent attains the formal minimum; section 9
  correctly locates possible nonattainment in the additional native endpoint
  or boundary requirements. At zero residual length, terminal equality and
  exponent equality remain separate necessary checks. This is an inherited
  fixed-native-prefix diagnostic, not a new attachment equivalence or upper.
- **Section 7 scientific result: ACCEPT at this singleton.** All displayed
  inputs, first failures, endpoint comparisons and price intervals match
  independent evidence. The formal hull control remains distinct from native
  attainment. Its 76-bit resource phrase has the forward-only restriction
  above. The earlier floor failure already rejects the gap; the later price
  failures are not additional population charges.
- **Section 9 source comparison:** its quoted ASH preselection requirement,
  original-support bound `29N+62` and source-level versus destination-review
  status agree with ASH blob `e58f74a4dc50e94236ccdc02d3377566d643342d`.
  The ASH proof was not re-audited. Section 8/Q11 was not reviewed again; its
  separate nonauthor receipt is not duplicated here.

No result here excludes all O7-F roots, establishes a failure frequency,
changes source rounding, attains a head-to-source path, proves original ARR
membership, excludes a selected length or supplies a population capacity
upper. No remote writes, formal checks or expanded enumeration were made.

## Complete checker artifact inventory

Paths are relative to this matching ELM7/02 artifact directory. The table
includes the unchanged executable, its launch log, every scientific output
and the subsequent saved-artifact reconciliation. The receipt itself is
`independent_review.md`; its final byte count/hash are supplied separately.

| Path | Bytes | SHA-256 |
| --- | ---: | --- |
| `connector_check.py` | 24466 | `624b7ca9ed0ac31d813f717b5eadbcbe355d2c3c4e5d4a05cb56e7bf335b9fd5` |
| `checker_launch.log` | 349 | `e8499e47fb3c06fa848a0b3075f9827686f931fb36241e190bc0143ef9642b5f` |
| `checker/connector_check_checkpoint.json` | 3940 | `d66b28d9f4d50228bfee3b9335f15804fc3a5c9238b6f615741ec7c79d4e93dc` |
| `checker/connector_check_summary.json` | 3887 | `ed7222c92143feee01f25c72bb704e83193e9c95430bbee81fa8e6a6b7039163` |
| `checker/connector_rows.jsonl` | 815477 | `3afd7fadc3145d3f9c150e28b0d79de2c49967d8a8de11172f81ddd27f76c00b` |
| `checker/head_edges.jsonl` | 6386 | `e33d44317d8438c241b82504c8f146506d62e98d393b4c003176e4f6978e7e8c` |
| `checker/incoming54.jsonl` | 12749 | `ee76b240750ab875539389d9a2ddd5311ff80784495faee0b71e1e37a7a3cea3` |
| `checker/packet_edges.jsonl` | 643 | `b527a70a52ab8b96ddd0ed109d0c76d2395da114029a1b15d63feca7bf5436a8` |
| `checker/prescribed_connector.json` | 656 | `9f6582e63b3bfe73f92cdf59f8bc005fa3bfbce0d897dc235cf2469215c7ba20` |
| `checker/reconciliation.json` | 2711 | `369bd9b2489f4aca06cb99133e0dda0aff3c7cde110b2d7cb575ae8f8e60e543` |
| `checker/reconciliation_attempt1.log` | 717 | `5de195b812a272dadeb167fd63b763bf43be15e88e3a9162e67b506c0cd65486` |
| `checker/scalar_certificate.json` | 504 | `a35abe34ece2825f9ccafec074644df45a7d69324e484554c268d03c871f4650` |
| `checker/source_centers.jsonl` | 524 | `c9c20600e77219cf41c79d6118253baf1ec48a497a5020063803d3fba0910afa` |

These 13 artifacts total 873,009 bytes before this receipt. The checker source
Git blob is `bb779e1e1dceade305780b680bb04c11b0429ad7`; the summary Git blob is
`9c137b813cdfd8f12a8deed287ec2dcf06a4530e`.
