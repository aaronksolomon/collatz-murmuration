# AOP Direction-02 Return And Data Audit

Date: 2026-08-12

Status: completed verification and promotion audit

Received snapshot:
[`snapshots/AOP-D02-return-20260812.txt`](./snapshots/AOP-D02-return-20260812.txt)

Snapshot SHA-256:
`f2b32ddef6384bb7ae5376fb580b7a5fa980df0247abe6d74dd70687bc82099c`

## 1. Full-Data Verification

The independent verifier in `tools/verify_aop_dir02.py` does not import the
probe routines under audit. It reconstructs adjacent cylinders, candidate
sets, exact rational products, fast dispositions, assignment witnesses,
hashes, run-tail profiles, and stored structural counters. Its corrected
optimizer census uses exact feasible assignments and a $10^{-70}$-scaled
integer Hungarian upper certificate with a two-unit-per-edge directed
rounding guard.

The completed detached run verified:

| Item | Count | Failures |
|---|---:|---:|
| B0 source records | $3{,}204$ | $0$ |
| B1 exact records | $105$ | $0$ |
| Survivor witnesses | $1{,}650$ | $0$ |
| All source records | $4{,}959$ | $0$ |

Durable artifacts are the
[`verification summary`](../../../../working_data/actual-orbit-packing/dir02-verify-01/verify_summary.md),
[`per-record audit`](../../../../working_data/actual-orbit-packing/dir02-verify-01/verify_records.csv),
[`corrected optimizer census`](../../../../working_data/actual-orbit-packing/dir02-verify-01/verify_optimizer.csv),
[`checkpoint`](../../../../working_data/actual-orbit-packing/dir02-verify-01/verify_checkpoint.json),
and [`run log`](../../../../working_data/actual-orbit-packing/dir02-verify-01/verify.log).
The focused verifier tests contain four passing cases.

### 1.1 Reconciled bookkeeping error

The raw arithmetic dispositions and witnesses are correct. The narrative
scope label was not: Audits 02 and 04 generated fixed-rank positive
compositions, not only the unique `AOP-R15` run-tail optimizer.

```math
\begin{array}{c|c|c|c|c}
(u,z)&B^\star&\text{source optimizer rows}
&\text{exhaustive optimizer rows}&\text{optimizer survivors}\\ \hline
(17,10)&(10,7)&12&12&0\\
(29,17)&(17,12)&2&364&0
\end{array}
\tag{AOP-D02-AUD.1}
```

Every one of the $376$ corrected exhaustive optimizer skeletons is matching
excluded; none is unresolved. The Audit-04 maximum-margin survivor has

```math
(b_1,b_2,b_3,b_4)=(17,8,3,1),
\tag{AOP-D02-AUD.2}
```

not $(17,12)$. The factual compute return, multi-run summary, and frozen
preregistrations now carry explicit corrections. Original raw CSV rows remain
unchanged because their dispositions were verified.

### 1.2 Decimal diagnostic qualification

The source probes summed descriptive logarithmic margins under Python
Decimal's default $28$-digit context and then formatted more digits. The
independent recomputation therefore differs in the falsely displayed tail by
about $10^{-29}$. Exact rational product comparisons, classifications,
witnesses, and the corrected optimizer census do not depend on those decimal
tails.

## 2. Theory-Claim Audit

Notation was reconciled with the IA glossary: the received $\alpha$ becomes
$\lambda_3=\log_2 3$; the received first-hit $\sigma$ becomes
$s_{N,K}=N-K\lambda_3$ because $\sigma(L)$ is reserved; and the received
$A_K$ becomes $\mathcal M_K$.

| Received claim | Audit status | Disposition |
|---|---|---|
| Fixed-radius adjacent-cylinder matching eventually survives on the $\mathsf A/\mathsf B$ optimizer family | proved after scope repair | `AOP-R19`; valid for each fixed linear threshold $x_\star=cu$, not a refutation of `AOP-R16` at an unknown actual $x_{\min}$ |
| Radius must grow as $\Omega(\!\log(1/\varepsilon))$ when moduli grow at most exponentially | proved as a necessary scale condition for the same independent-progression relaxation | `AOP-R19` |
| Exact recurrence coupling telescopes the product back to closure | proved; overlaps the full-cycle product but adds an exact segment identity | `AOP-R20` |
| Mechanical first-hit numerator envelope and equality case | proved | `AOP-R21` |
| Five-phase maximum $319/81$ and bound $(319K+344)/1215$ | proved and independently recalculated at all five rotation breakpoints | `AOP-R21` |
| Mechanical-defect stability | proved | `AOP-R21` |
| Complementary-return bound and $x_{\min}$-free tiny-lift interval | proved after strictness repair | `AOP-R21`; $\Delta\le\mathcal B$ generally and $\Delta<\mathcal B$ when $K<u$ |
| Closest-row record implies coefficient first return | proved | `AOP-R22` |
| Two-block $\mathsf A/\mathsf B$ numerator and divisibility | proved and independently expanded | `AOP-R23` |
| All sufficiently large closest-row two-block words are excluded | proved using the existing Laurent specialization | `AOP-R23`; the received “polynomially small” description is corrected to $\exp[-O((\log u)^2)]$ |
| Projective cocycle and adjacent-swap identities | proved | `AOP-R24` |
| Every fixed number of $\mathsf A/\mathsf B$ blocks is eventually excluded | conjectural | Direction 03 debt; not promoted as proved |
| Alternation count is $\Omega(u/\log u)$ | conditional on an unproved logarithmic maximum-block theorem | Direction 03 interface only |

The $\mathsf A=10$, $\mathsf B=110$ alphabet, its forced counts, and the
upper-mechanical rational-floor optimizer already occur in `AB-R4`--`AB-R8`.
The promoted AOP claims do not duplicate that reduction: `AOP-R19` adds the
independent-cylinder barrier, `AOP-R23` adds concentrated two-block
divisibility, and `AOP-R24` adds the projective and swap identities.

## 3. Independent Algebra Checks

For $\beta_3:=\lambda_3-1$, the five possible breakpoints of
$x\mapsto\sum_{r=0}^4 2^{-\{x+r\beta_3\}}$ give respectively

```math
\frac{319}{81},\quad
\frac{421}{108},\quad
\frac{557}{144},\quad
\frac{367}{96},\quad
\frac{485}{128}.
\tag{AOP-D02-AUD.3}
```

The maximum is $319/81$. Direct affine composition gives

```math
\mathsf B\!\circ\!\mathsf A(x)
-\mathsf A\!\circ\!\mathsf B(x)=\frac3{16},
\tag{AOP-D02-AUD.4}
```

and the two-block fixed-point numerator reduces modulo
$D=2^{2a+3b}-3^{a+2b}$ to

```math
6\cdot3^a(9^b-8^b).
\tag{AOP-D02-AUD.5}
```

The completion inequality was also rederived from the nonnegative affine
remainder of the complementary segment; its intersection with the mechanical
endpoint bound occurs at

```math
x_{\min}=\frac{\mathcal M_K}{2^{\varepsilon_{n,u}}-1},
\tag{AOP-D02-AUD.6}
```

which yields the promoted scale-free displacement bound.

The received return treated the complementary affine remainder as always
positive. If the first crossing occurs after all $u$ odd steps, the remaining
suffix is all-even and that remainder is zero. Accordingly, `AOP-R21` records
$\Delta\le\mathcal B_{K;n,u}$ in general and the received strict inequality
only when $K<u$. Every proper first hit on a closest positive row has $K<u$,
so strictness holds on that central branch.

## 4. Literature Boundary

The received return cites Rozier and Terracol's coefficient-stopping
terminology from arXiv:2502.00948v4. The current arXiv record is v5, dated
2026-05-17, with journal reference *Discrete Mathematics* **349** (2026),
115167. Definition 1.2 defines stopping and coefficient stopping times and
records the coefficient-stopping-time conjecture. It is used for terminology
and comparison only; no promoted AOP theorem imports a result from that
paper.

## 5. Promotion Boundary

The corrected exhaustive optimizer census remains supporting computation:
it is exact but covers two small linear-scale rows and does not discharge a
closure-critical finite obligation or establish a major standalone bound.
It therefore remains in `working_data/` and the ledger rather than an
empirical- or theoretical-results file.

The symbolic claims listed as `AOP-R19`--`AOP-R24` are promoted. Direction 03
accepts the architectural shift, freezes Direction 02, and retains all
unproved fixed-block and growing-complexity statements as explicit debts.
