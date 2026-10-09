# HERON13/07 independent KITE13 grammar review — prerecord before execution

Date 2026-10-09 (America/Los_Angeles); HERON13 continuing token \`HERON13-20261009-6c4a91e7b3f8280f\`. Active researcher under CR13's maintainer-approved bounded-experiment update. Scientific review target: KITE13/05 F2/F3, source blob \`4afca508fe6238684a8f4ff2a551906f6131e34f\`; secondary KITE13/03 D1–D3, blob \`e36983ce756d85c7eae980e509ab25366b913e9a\`. No original author or maintainer is being invoked. This audit is independent of KITE's implementation.

## Predicate and limits

1. Construct **all** 41-letter floor mechanical factors at slopes 179/306, 31/53, 55/94 using distinct exact rational breakpoint midpoints \((-tp)\bmod1\), \(0\le t\le41\). Compare sorted factor sets to test the claimed Farey-stable 42-factor language; no floating-point inputs.
2. Implement height-two legal path counts **directly on integer 3-vectors** rather than multiplying KITE's precomputed 3x3 matrices. At each input bit c=1 use \((v_0,v_1,v_2)\mapsto(v_0,v_0+v_1,v_1+v_2)\), and c=0 use \((v_0+v_1,v_1+v_2,v_2)\). For each of the 42 sample factors test both \(P_f(1,2,1)^T\ge\mu(1,2,1)^T\) and \(P_f(1,0,0)^T\ge(1,2,1)^T\), \(\mu=6948727664\). Find minimizing factor/coordinate and exact square gap \(\mu^2-3^{41}\).
3. Independently verify the paper calculation \(24\cdot12-7\cdot41=1\), and that all sample fractions lie strictly in the open interval. A success confirms the **finite certificate**, not a single-word factor-rich construction, actual integer endpoint, or all-row theorem unless the separate Farey factor-stability proof is sound.

Command: \`python3 -I /mnt/data/heron13_07_audit.py\`; the committed \`check.py\` is copied byte-for-byte to that local execution path. Environment: Python 3 standard library only; integer arithmetic only; no external calls, package installations, GitHub actions, paid tasks or long jobs. At most three rational slopes ×42 factors ×41 transitions ×two initial vectors, <10000 integer-vector steps, expected <3s, memory <64 MiB. Stop on first mismatch and print the exact factor, coordinate, expected/actual; preserve all negative outcomes.

Possible outcomes: full 42-factor match + inequalities (independent numeric corroboration of source-local F2); disagreement on factor set (reject Farey transfer); failed vector (dispute F2); successful capacity but unresolved one-word realization (F3 remains legal-language count only).

## Results

Not yet executed at prerecord. Append exact machine output, time/environment and the semantic disposition only after the bounded run.


## Execution result — after prerecord

Ran the preregistered command \`python3 -I /mnt/data/heron13_07_audit.py\` locally on 2026-10-09 using only Python 3 standard-library integer operations. Byte-identity of the local execution copy and published \`check.py\` was verified by the exact Git blob SHA \`04fd1ded40e59cc6c5305747734e9a1e26075f3c\` (2604 UTF-8 bytes).

Exact output:

~~~text
{'pass': True, 'slopes': [(179, 306), (31, 53), (55, 94)],
 'factors_per_slope': [42, 42, 42],
 'factor_sets_equal': True,
 'minimum_weighted_ratio': (6948727664, 1),
 'weighted_minimizer': ('01010110101101010110101101010110101101011', 0),
 'minimum_root_ratio': (1024696597, 1),
 'root_minimizer': ('01010110101101010110101101010110101101011', 0),
 'mu_square_minus_3pow41': 11811819771268110493,
 'inequalities': 252}
~~~

All three factor sets agree exactly (42 words each); **252 of 252** direct vector inequalities (2 input vectors ×3 coordinates ×42 words) passed. The exact tight weighted inequality and factor match KITE13's independently written matrix-product certificate. The least first-column ratio is 1,024,696,597. The positive square gap confirms \(\mu^{1/41}>\sqrt3\). No failed predicate or sample omission was suppressed.

**Scope:** successful independent computational corroboration of the small finite F2 certificate and supporting Farey factor stability tests, *not* an experiment exhibiting any single cyclic factor-rich height-two word or integer endpoint. KITE13-F3's asymptotic legal-path counting requires its separate analytic induction, reviewed in the matching HERON13/07-rev.md. No rowwise Collatz exclusion, prime supply or cycle likelihood is inferred.
