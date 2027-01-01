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

## Run 1 · outcome

Complete at plan `24e6efb5bc84`, unchanged code. [Twelve checkpoints](evidence.jsonl) at `354406181dce` preserve all 33035 seed and multiplier pairs in aggregate and the three matrix tests. No period errors, arithmetic failures or discards.

| $p$ | Binomial units | Minimum | Minimizers | Minimum outside the orbit | Count there |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | none | 0 |
| 2 | 2 | 3 | 2 | none | 0 |
| 4 | 8 | 9 | 4 | 11 | 4 |
| 8 | 128 | 27 | 8 | 33 | 16 |
| 16 | 32768 | 81 | 16 | 95 | 16 |

The binomial tests all passed. The trinomial at 8 has minimum 29 on eight masks, with minimum 31 outside. Seed 1 itself breaks the binomial equality test there as expected.

**One failed prediction.** The first fixture uses $a=0,b=z$, hence $\beta^2=-z$. I predicted the sign for $\beta^2=z$. With the frozen $\mu=z-1$ the actual ratio is $(1-z)/z$ and the polynomial is $(2T^2+3T+2)^2$, exactly as returned. That fixture does **not** test the positive square-root relation of CYGNUS1/03. The other two polynomials matched. All three norm and membership predictions held, including power-order index 3 and failed membership in the middle case. Keep the original result and check the source tower separately.

## Run 2 · independent norm test, fixed plan

Number rings, pointwise multipliers, uniform branch law. [towers.cjs](towers.cjs) at `5dc5a133ac0ac201584a500afd96e3c64b5b5893`. No dependencies, input changes or selection during the run.

```sh
node towers.cjs > quartics.jsonl
```

One connected JavaScript cell with the same function, integer range checks, one worker, 30 seconds checked per case, 256 MB budget. Stream and preserve every case as a JSON line, inspect the count of completed cases, retain partial evidence on failure. No external input. Compare both signs in the first example of run 1 and independently check the other two. Basis $1,z,\beta,z\beta$ and notation as above. The **source** case has $a=0,b=-z$ so $\beta^2=z$. The **negative** case has $a=0,b=z$ as in run 1.

Take all coefficient tuples $(i,j,k,l)$ in $[-2,2]^4$ with $i$ odd, 250 per case. Reduction at $\beta$ sends $z$ to zero in each example. Record all critical multipliers, their norm polynomials and whether they are in the power order. In the orders case this last test is $3\mid j+l$, by the basis calculation in the review. Also check the inadmissible $\mu=\beta^2$ separately as a critical but even control.

Compute $P(T)=N(T\beta^2-\mu)$ from two successive quadratic norms at $0,\pm1,\pm2$. If written $4T^4+A T^3+B T^2+C T+D$, all roots have modulus one precisely when $D=4$, $C=A$, and the roots of $4Z^2+A Z+B-8$ are real and in $[-2,2]$, by $Z=T+1/T$. Test discriminant, vertex and endpoint signs inclusively.

**Predictions.** Exactly the two signs of $z-1$ in each tower, of $z-1+2\beta$ in the orders case, of $-1-z-\beta$ in CM. Only the orders pair should fail power membership. For $\mu=z-1$ expect $(2T^2-3T+2)^2$ in source and $(2T^2+3T+2)^2$ in negative. All four even controls should give $4(T-1)^4$. Report any mismatch and investigate the calculation or proposed classification. An arithmetic or time failure prevents a complete conclusion for affected cases. No exclusions or substitutions. This is a finite check of specific orders, not a test over all number fields.

## Run 2 · outcome

Complete at plan `85ad826f603e`, unchanged source, one execution. [Four checkpoints](quartics.jsonl) at `5f0e19ceea23`, 1000 odd cases and four even controls. Two critical odd tuples per example, precisely the predicted pairs. Only the orders pair failed power membership. The coefficient of $T$ at $\mu=z-1$ was $-12$ for the source relation and $12$ for the negative relation. This recovers the intended source test and confirms the reason for the run 1 discrepancy. The even controls were all critical with polynomial $4(T-1)^4$, and none is an admissible multiplier. No failed checks or exclusions. The finite boxes alone do not rule out additional multipliers.
