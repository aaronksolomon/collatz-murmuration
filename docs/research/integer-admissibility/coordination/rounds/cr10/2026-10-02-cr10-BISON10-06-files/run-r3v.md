# BISON10/06 run register — R3V two-prime certificate verifier

Preregistered 2026-10-02 13:39 -0700 before execution.
Owner: continuing BISON10. This is a bounded verification of the already completed R3 obstruction, not a second or enlarged cube search.

Input is the same exact R1 attachment, SHA-256
`7ef43976fef4f9418defa3b395e38a8b7d7cb1fc54f167af3f571c2f15d5c960`.
Fixed row/root and scaffold are unchanged.

## Predicate

For primes 10427 and 14029 only, compute for every phase and both delivered anchors the exact exponent
`v_p(y)-v_p(x)`, where y is the forced odd successor under the fixed scaffold.
Record the all-minus baseline and exactly those phases where switching minus->plus changes the exponent.

The verifier succeeds only if it reproduces:

- p=10427: baseline -2 and switch deltas
  `{4728:-1,7582:-1,7733:-1,7820:+1,12990:+1}`.
  With phase 4728 fixed plus, the best possible total remains -1, hence exact product forces phase 4728 **minus**.
- p=14029: baseline -3 and switch deltas
  `{4728:+1,4983:+1,10408:+1,12037:-1,12902:-1}`.
  With phase 4728 fixed minus, the best possible total remains -1, hence exact product forces phase 4728 **plus**.

Opposite forced values reject the fixed binary cube.

## Execution limits

Code: `code/two_prime_verify.py`.
Output: `results/r3v.json`.
Command:
```bash
python3 two_prime_verify.py \
  --input /mnt/data/bison10-session/files/results/r1/full-anchors-local.json \
  --output /mnt/data/bison10-session/files/results/r3v.json
```

One CPU, Python standard library, no network/dependency/randomness.
At most 62,404 anchor-prime phase records, zero search nodes, at most 5 seconds internal wall time.
No row/root/anchor enlargement. Failure of any registered equation marks the certificate invalid rather than changing the target.

This verifier certifies only the two-prime fixed-cube contradiction. It does not upgrade the result to TF/R0 or a row theorem.

## Execution receipt

Executed once after preregistration with local Git blob verified equal to published checker blob `9b896f88bfc2d5e10e04f0e17ec2297f4d0ac340`.
Terminal status: complete; 62,404 anchor-prime phase records; 0.024655 seconds; no search nodes.

The registered equations reproduced exactly. Prime 10427 permits zero only when phase 4728 is minus; prime 14029 permits zero only when the same phase is plus. Therefore no binary selection in the fixed R1 cube can satisfy exact product.

Published evidence: [r3v.json](results/r3v.json). This is an independent small replay of the larger R3 obstruction, not a new row search. The conclusion remains fixed-cube-only.
