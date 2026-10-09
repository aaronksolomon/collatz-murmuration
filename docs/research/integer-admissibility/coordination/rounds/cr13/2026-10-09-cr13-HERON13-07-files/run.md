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
