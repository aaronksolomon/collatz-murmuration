# BI01 · GCR6/02 · Verification record

Wave 10, 2026-12-31. [Review](../2026-12-31-bi01-GCR6-02-rev.md). One bounded exact run under the BI01 standing allowance.

## Run 1 · fixed plan

[Program](review.cjs) at `e5ab45d5b2de510c8e6913edd72d6aa6ab563d32`, no changes or dependencies. Reproduction from this directory using Node.js and only small integers.

```sh
node review.cjs > evidence.jsonl
```

One connected JavaScript cell, equivalent invocation of the same function with each emitted object recorded as one JSON line. Persist and stream each completed case and every 8192 units for length 16. Check progress by the number of cases and units in the saved event sequence. Preserve all completed events in [evidence.jsonl](evidence.jsonl), including partial results on failure. Limit one worker, 60 seconds checked at checkpoints, 256 MB budget, 33035 seed and multiplier pairs across all lengths and two multipliers, three fixed quartics, no external inputs. The largest matrix is four by four. Masks occupy at most 16 bits, determinants use small integer operations with integer checks. No sampling or continuation.

### Function field · pointwise

Enumerate every odd mask from 1 through $2^p-1$ at $p=1,2,4,8,16$ for $1+x$ and $p=8$ for $1+x+x^2$. Each step XORs the appropriate left shifts with the row then truncates. Compare direct weights over $0\le t<p$, including the starting mask, with membership in the orbit of 1 computed separately. Bit $j$ represents $x^j$. Predict period $p$, binomial minimum $3^{\log_2 p}$ and equality precisely on those $p$ masks. Additional test for $p\ge4$ predicts a minimum off that orbit greater by exactly $p-2$. For the trinomial expect period 8 and minimum 29, so the binomial equality test should fail. Record minimum, multiplicity and first seed globally and off the orbit, first period error and first lower-bound or equality mismatch. Null means no such observation.

### Number rings · fixed uniform-law examples

Use basis $1,z,\beta,z\beta$ with $z^2=sz+t$, $\beta^2=a\beta-b$. Each test checks the index-two condition, the numerator norm, the determinant polynomial of $T\beta^2-\mu$ acting by multiplication, and membership by Cramer's rule. Coefficients are in increasing degree. The quotient check solves $\beta w=\mu-1$ in the displayed basis. The power check solves for $\mu$ in $1,\beta,\beta^2,\beta^3$. The absolute determinant of this basis is the order index.

| Case | $(s,t)$ | $a,b$ | $\mu$ | Expected polynomial | Index |
|---|---|---|---|---|---:|
| tower | $(1,-2)$ | $0,z$ | $z-1$ | $(2T^2-3T+2)^2$ | 1 |
| orders | $(1,-2)$ | $z-2,z$ | $z-1+2\beta$ | $(2T^2+3T+2)^2$ | 3 |
| CM | $(0,2)$ | $1,2+z$ | $-1-z-\beta$ | $4T^4+4T^3+T^2+4T+4$ | 1 |

Expect norms 2 and 4, integral $w$ in every displayed basis, but failure of power-basis membership in the middle case only. No claim that the larger order is maximal is needed. The integer comparisons $(2,3)$ and $(2,4)$ are direct scalar checks in the review.

**Decision rule.** Report each discrepancy. A failing binomial minimum or orbit test would challenge the quoted conclusion. A failing gap or quartic prediction challenges that addition only. Reject a calculation with an arithmetic, period or basis error as evidence for that case. Incomplete coverage gives no exhaustive conclusion. No discards, changed parameters or replacement cases.
