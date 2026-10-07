# OTTER12 private independent audit — PUMA12/06 RUN1 and ALD3

## Receipt and source scope

- Auditor: private noncoauthor helper supporting the owned OTTER12 task; no
  separate researcher identity, claim, or remote write.
- New source: `otter-peer-puma6.md`, PUMA12/06, read at
  `main@587841f51a82d4246abd8830dcafcf65350bf2b6`, blob
  `d2214a8e88b928175fa6412b72d681a9fab16a80`.
- Exact foundation read: repository
  `docs/research/integer-admissibility/shared-research/tractable-row-atlas/results/TRA-all-row-structure-results.md`,
  common context and TRA-S135; local `otter-tra-source.md`, blob
  `d08d6c0501acbdd5aec8fb136771edced1faca82` at the same pinned main.
- Exact strongest-prior read: repository
  `docs/research/integer-admissibility/direct-exclusion/constrained-rho-families/results/CRF-seam-run-results.md`,
  common context and CRF-R65; local `otter-crf-run-source.md`, blob
  `3ce4c2dabca92c2ed8474883ec6ad8fe804b20c7` at the same pinned main.
- Method: analytic proof audit and narrowly targeted source reads only.
  No new research scan, enumeration, or numerical execution.

**Disposition:** accept P12-RUN.2–.12 on their stated genuine integer,
binary, nontrivial domain, conditional on the imported TRA-S135 state
ceiling and its CC-R11 determinant bound. Repair the literal strict height
inequality at index zero in P12-RUN.8. This repair does not weaken any run
length or run-count conclusion. ALD3 is an accepted local countermodel,
with the cyclic and global-capacity limitations stated below.

## 1. Domain and canonical zero-height selector

Let a nontrivial least-period positive odd integer cycle satisfy


```math
2^{e_t}X_{t+1}=3X_t+1,\qquad e_t\in\{1,2\}.
```


Both symbols occur. An all-one word has no positive periodic solution;
an all-two periodic solution is the fixed point 1. Thus, writing
$n=u+z$, we have $0<z<u$, and every state of the nontrivial integer
cycle exceeds 1. Its maximal cyclic runs have the form
$1^{B_i}2^{C_i}$, with $B_i,C_i\ge1$.

The exact TRA common context supplies


```math
a_t=\left\lfloor\frac{(t+1)z}{u}\right\rfloor-
\left\lfloor\frac{tz}{u}\right\rfloor\in\{0,1\},
\qquad e_t-1=a_t+L_t-L_{t+1},
\quad L_t\ge0,\quad L_0=L_u=0.
```


On a one-run, $L_{t+1}-L_t=a_t\ge0$. On a two-run,
$L_{t+1}-L_t=a_t-1\le0$. Consequently, any zero in a one-run can
be traced backward to its start, and any zero in a two-run can be traced
forward to the next one-run start. Nonnegativity keeps each traced
height zero.

There is also a direct canonical-cut check. Since $a_0=0$,
$e_0-1=-L_1\ge0$ implies $e_0=1$, $L_1=0$. Since
$a_{u-1}=1$,
$e_{u-1}-1=1+L_{u-1}\le1$ implies $e_{u-1}=2$,
$L_{u-1}=0$. Thus the canonical cut itself is already the start of a
maximal one-run at height zero. No unlicensed re-rooting of the mechanical
scale is needed.

Write $\lambda_i$ for the height at the start of $1^{B_i}$, and
$\mu_i$ for the height at the start of its following $2^{C_i}$.
Index the canonical run pair by zero. Then
$\lambda_0=\lambda_r=0$, with all indices interpreted cyclically.

## 2. Exact dyadic shells: P12-RUN.2 and .3

Across an exponent-one step,


```math
2(X_{t+1}+1)=3(X_t+1).
```


At the exit state of a maximal one-run, the outgoing exponent is two.
That state is $1\pmod8$, so its value plus 1 has dyadic valuation 1.
Pulling the valuation back through $B_i$ one-steps gives


```math
v_2(X_{\mathrm{start}}+1)=B_i+1.
```


Across an exponent-two step,


```math
4(X_{t+1}-1)=3(X_t-1).
```


At the exit state of a maximal two-run, the outgoing exponent is one.
That state is $3\pmod4$, so its value minus 1 has dyadic valuation 1.
Pulling back through $C_i$ two-steps gives


```math
v_2(X_{\mathrm{start}}-1)=2C_i+1.
```


Both identities are correct. The nontrivial positive integer premise
ensures $X-1>0$, so the subsequent positive-integer divisibility
inequality is legitimate. As in the earlier OAK scope audit, the valuation
identities themselves also hold for appropriate odd rational orbits;
the next Archimedean extraction uses integrality.

## 3. Strict run caps and height propagation: P12-RUN.4–.7

TRA-S135 states, without a coprimality restriction,


```math
0<X_t<2^{L_t+1}M,\qquad
M<\frac{1000}{3}u n^{13.3}.
```


Put $K=\log_2(M+1)>0$. At a one-run start, integrality gives


```math
2^{B_i+1}\le X+1<2^{\lambda_i+1}(M+1),
```


and hence $B_i<\lambda_i+K$. At a two-run start,


```math
2^{2C_i+1}\le X-1<2^{\mu_i+1}M,
```


and therefore


```math
C_i<\frac{\mu_i+\log_2M}{2}
<\frac{\mu_i+K}{2}.
```


Across the one-run,


```math
0\le\mu_i-\lambda_i=\sum a_t\le B_i,
```


so $\mu_i<2\lambda_i+K$. Across the following two-run the height
does not increase, giving


```math
\lambda_{i+1}\le\mu_i<2\lambda_i+K.
```


Combining the two strict inequalities for $C_i$ and $\mu_i$
gives $C_i<\lambda_i+K$. Every displayed cap remains strict,
including when $i=0$.

## 4. Literal endpoint repair and accepted P12-RUN.8–.9

The source prints


```math
\lambda_i<(2^i-1)K
```


immediately after anchoring $\lambda_0=0$. This is false at
$i=0$, where it reads $0<0$. Replace that sentence with:

> Induction gives $\lambda_0=0$ and
> $\lambda_i<(2^i-1)K$ for $1\le i<r$. Equivalently,
> $\lambda_i\le(2^i-1)K$ for $0\le i<r$, with strictness
> whenever $i\ge1$. In either form,
> $B_i<2^iK$ and $C_i<2^iK$ for every $0\le i<r$.

The base run caps are strict because $B_0,C_0<K$, directly from the
previous section. Thus the source's summed conclusion is unchanged:


```math
u=\sum_{i=0}^{r-1}(B_i+C_i)
<2K(2^r-1),
\qquad
r>\log_2\left(1+\frac{u}{2K}\right).
```


## 5. Analytic constants: P12-RUN.10–.12

Since $n<2u$, and $u\ge1$,


```math
M+1
<\frac{1000}{3}2^{13.3}u^{14.3}+1
\le\left(\frac{1000}{3}2^{14}+1\right)u^{14.3}
<2^{23}u^{14.3}.
```


Therefore $K<14.3\log_2u+23$, exactly as claimed. Let
$A(u)=14.3\log_2u+23$. For $u\ge10^6$,


```math
\frac{d}{du}\frac{u}{A(u)}
=\frac{A(u)-14.3/\ln2}{A(u)^2}>0.
```


For example, $\ln2>1/2$ and $u\ge2$ already make the numerator
larger than $37.3-28.6>0$. At the onset,
$\log_2(10^6)<20$, so $A(10^6)<309$. If $r\le10$,
the source's bound would require


```math
10^6<2\cdot309\,(2^{10}-1)
=618\cdot1023=632214,
```


which is false. Monotonicity of $u/A(u)$ propagates this contradiction
to all $u\ge10^6$. Thus **$r\ge11$** is analytically certified
without a numerical calculation or scan.

The source's additional decimal statement “exceeds 10.66” is also correct
and can be checked by elementary inequalities. Since
$(127/80)^3>4$, $\ln2>2/3$, and $e^x>1+x$,


```math
2^{0.66}=\frac{2^{2/3}}{2^{1/150}}
<\frac{127}{80}\frac{225}{226}.
```


It follows that


```math
2^{10.66}<\frac{182880}{113}<1619
<1+\frac{10^6}{618}
<1+\frac{10^6}{2A(10^6)}.
```


Here the two rational comparisons use
$1619\cdot113=182947>182880$ and
$1618\cdot618=999924<10^6$. This checks the decimal claim without
floating-point execution; the integer conclusion needs only the earlier,
simpler argument.

## 6. Strongest-prior comparison, precisely scoped

The read CRF-R65 statement assumes the binary alphabet, $u\ge10^6$,
full integer admissibility, and CC-R11's determinant bound. It concludes
$r\ge7$, or at least fourteen maximal alternating exponent-value
runs. P12-RUN1, after the endpoint repair, strengthens that **uniform
run-count conclusion** on the shared domain to $r\ge11$, or at least
twenty-two alternating runs.

CRF-R65 also supplies simultaneous individual run caps and the row-specific
bound


```math
r>\frac{z\log4}{w\log(3/2)+\log(1000n^{13.3})}.
```


The present audit does not claim that P12-RUN1 dominates every such
row-specific estimate or absorbs the full remainder-contraction theorem.
It confirms the source's narrower comparison of the uniform onset floor.
TRA-S135's exact common context and scope explicitly allow arbitrary gcd,
so no coprimality premise needs adding to RUN1.

## 7. Narrow ALD3 local countermodel acceptance

For $k\ge2$, the source sets


```math
Z=11,\quad V=29,\quad
Y_k=11+2\cdot3^k,\quad U_k=7+4\cdot3^{k-1}.
```


Direct algebra gives
$3V+1=88=8Z$ and $3U_k+1=22+4\cdot3^k=2Y_k$.
All four displayed integers are positive, odd, and prime to 3. Because
the successors are odd, the incoming exponents are exactly 3 and 1.
Also $v_3(Y_k-Z)=v_3(2\cdot3^k)=k$.

This proves unbounded triadic valuation at a fixed 1-versus-3 mismatch in
these local integer recurrence data. It is an accepted obstruction to a
bound using only those local predicates. It supplies neither a genuine
cycle nor unbounded global $E_3$ on a family of closed cycles, and it
does not preserve a prescribed finite state ceiling or height window.
At $k=2$, $Y_2=V=29$; this harmless overlap violates no claim of
the source, which does not require all four entries to be distinct.

## 8. Final audit boundary

Accepted: RUN1 with the single index-zero text repair; its $r\ge11$
onset conclusion; the arbitrary-gcd use of TRA-S135; and ALD3 in its
explicitly local scope. The foundational determinant estimate is imported,
not re-proved here. No all-alphabet exclusion or finite-window capacity
theorem follows from this audit.

Root's subsequent two-sided cyclic height refinement is audited separately
in `otter12-two-sided-run-proof.md`; its stronger conclusion should not be
attributed to the one-sided PUMA source.
