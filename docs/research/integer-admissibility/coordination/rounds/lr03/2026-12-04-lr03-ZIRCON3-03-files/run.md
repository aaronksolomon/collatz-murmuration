# ZIRCON3/03 pre-execution fixed-control registration

Registered on 2026-12-04 (America/Los_Angeles), before execution. It fixes two native observations, their expected outcomes, the executable and its limits. The matching wave-3 note supplies the mathematical arguments. Internal helper `arithmetic_exploration` prepared the controls.

## Inputs and dispositions

1. **Shortcut seed 255, offset 0, length 20, actual lift 0, row (20,11).** MICA3/02 §7 supplies the entrance 255 and the adverse proposed minimum 31. The observed path takes eight odd steps to 6560. Its middle word `00000100100` reaches 29 at cut 19, followed by the terminal odd step to 44. Its middle odd sources are 205 and 77. Its primitive signed boundary is (256,45,211). Set the only nonzero prime weights to ψ(5)=1, ψ(211)=−9. The predicted derivatives at the three legs are (0,9,−9), with W(Q,E)=−2304. At every middle even source x, the signed defect is D(x+2)−D(x+1). In chronological order the nine values should be (0,0,0,0,0,62,−31,0,12). Their denominators are x+2. The signed normalized sum should be 157/780. The expected affine middle has (coefficient, offset, denominator)=(9,352,2048), shifted offset 2391. The actual full-path correction is below (88/87)^3. For the prior 31-proxy, its two fixed boundary runs leave multiplicative correction slack strictly between 1 and 616/615. The first middle odd source 205 already consumes 616/615. Actual first arrival at 29 before 31 independently defeats the proposed minimum. The proxy supplies a scalar comparison inside this case. It adds no evaluator request.

2. **Shortcut seed 15395, offset 0, length 12, actual lift 3, row (12,4).** The least positive address 3107 ends at 62. The observed lift ends at 305. The actual odd cuts including the endpoint are 15395,23093,2165,203,305, at positions 0,1,6,11,12. The three multiples of 5 give two consecutive returns among odd states, with words `110000` and `100001`. Both have length 6, weight 2 and numerators 5 and 35. One ordinal odd position moves from 1 to 5, counting from zero. The numerator difference is 30=2(2^4−1), where 2 has exact order 4 modulo 5. The even states between odd cuts remain present in the evaluator record and can themselves be multiples of 5. This positive control tests the conditional order deduction. Its prime 5 already divides both observed boundaries. It supplies no fresh-prime example or retained-family claim.

Both observations must be complete native joins with distinct sources, survival above two and positive determinant. A mismatch invalidates its specific hand calculation. There is no candidate generation, sampling, fitting, factorization, order search, external service or adaptive successor. The only prime valuations evaluated belong to the two fixed derivative coordinates. The second order check uses the two preregistered powers 2² and 2⁴ modulo 5.

## Executable and resource bounds

The bundled `probe.py` has SHA-256 `6bc3f7a72b57b3c7e10f48ab624d5acd93b5c4b1ca3b4934e357d3cc5373930b`. It imports the unchanged LR02 CPR1 `evaluate_request` only after checking evaluator SHA-256 `944deb66f85f934c7971078c83d565894c86ad144fb3be6d585a58d7862c19ae`, and requires the `lr02-v1` schema. Both inputs, inclusive of explicit lift and contrast provenance, are embedded in the code and retained in their output records.

Use Python 3.10 or newer on the repository's Linux runner. The script uses standard-library modules and the frozen evaluator's existing repository dependencies. From the repository root, set the path to the published verifier and run it once after registration and read-back:

```bash
python -B docs/research/integer-admissibility/coordination/rounds/lr03/2026-12-04-lr03-ZIRCON3-03-files/probe.py --repo .
```

The exclusive output paths are siblings of the script. The registered limits are 2 evaluator requests, 32 observed transitions, 34 observed cuts, 15 seconds wall time and 128 KiB total evidence files. The evaluator's native least-address replay is part of each call. Each native record is flushed before its downstream assertions, and successful case progress is flushed to stdout.

| Output | Contents |
|---|---|
| `witnesses-01.jsonl` | One unchanged complete evaluator record per request, in the order above. The zero-lift record retains its null alternate field. The lift-three record includes both complete replays. |
| `certificates.json` | The two ordered exact finite certificates, including all nine signed reset defects and both consecutive odd-state return words. |
| `verification.json` | Status, failure message if any, counters, limits, code and evaluator hashes, runtime and elapsed time. |

Existing output files stop execution. On failure, preserve the partial results and record the necessary correction before authorizing any replacement run. A passing run checks the finite examples and leaves the asymptotic occurrence and raw-alignment questions open.

## Observed outcome

Both registered cases passed on their first execution. The runner used Python 3.12.16, two evaluator requests, 32 observed transitions and 34 observed cuts in 0.021 seconds. The three evidence files total 7,439 bytes. The full witnesses retain the parity words and exact raw shares, including the separate least-address replay for the nonzero lift. All nine signed defects at entrance 255 and both prime-return numerators at entrance 15395 matched registration. No domain changes or retries were needed.

Registration commit `c8c66651749d990fcb853b2f8423d956f298a364` and executable commit `420dcc0053313271f15899fedcb3bd32bff559b8` were read back before execution. [Full witnesses](witnesses-01.jsonl) · [Exact certificates](certificates.json) · [Execution record](verification.json).
