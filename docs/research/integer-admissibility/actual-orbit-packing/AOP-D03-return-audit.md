# AOP Direction-03 Post-Correction Return Audit

Date: 2026-08-13

Status: completed claim, data, notation, source, and promotion audit

Received snapshot:
[`snapshots/AOP-D03-return-20260813.txt`](./snapshots/AOP-D03-return-20260813.txt)

Attachment SHA-256:
`108013ae856f524467ff97dab2f473d945717e59bb9d553a5fbaf0a67b60a4d9`

Repository snapshot SHA-256:
`0b38b18cc80bb6f1fb63077803b48ce7a2b11f9d30cebfdd96e45cca091d46bd`

The repository snapshot differs from the attachment only by one normalized
terminal newline.

## 1. Claim Disposition

| Received claim | Audit status | Disposition |
|---|---|---|
| The optimizer profile is exactly the cyclic $\mathsf A=(1,1)$, $\mathsf B=(2,1)$ language with counts $a=2z-u$, $b=u-z$ | proved | `AOP-R25` |
| If $\gcd(a,b)=1$, the optimizer census is $z^{-1}\binom za$ | proved | `AOP-R25`; gives $12$ and $364$ on the audited rows |
| The optimizer adjacent-cylinder table is $(1\bmod24,43\bmod48,49\bmod72,139\bmod144)$ | proved from `AOP-R13.7`--`AOP-R13.9` | `AOP-R25` |
| Optimizer matching depends only on the transition-block count $\tau_{\mathrm{tr}}$ | proved | `AOP-R25`; at most $3$ and $5$ values on the audited rows |
| Unit-even-run matching depends only on the directed transition matrix $(N_{k\ell})$ | proved | `AOP-R25` |
| Bounded-cylinder greedy matching loses at most $Mr_{\mathrm{def}}^2/x_\star^2$ from the collision-free log product | proved | `AOP-R26` |
| Under $r_{\mathrm{def}}=\Theta(u)$ and $x_\star=\Theta(u/\varepsilon_{n,u})$, bounded-modulus loss is second order | proved under the displayed scaling | `AOP-R26.5`; no claim at unspecified $x_{\min}$ |
| Radius must grow logarithmically to reach the closest-row demand scale | already proved at the exact `AOP-R19.7` scope | no duplicate result |
| Every proper closest-row coefficient first hit has $K<u$ | proved | `AOP-R27` |
| A proper $K=u$ first hit is an all-even terminal tail with $e_{\mathrm{FH}}=(2^{\ell_{\mathrm{even}}}-1)x_{\min}$ | proved | `AOP-R27` |
| The corrected Laurent scale preserves eventual two-block exclusion | already proved in `AOP-R23` | no theorem change |
| Three-/four-block or $\tau_{\mathrm{tr}}=o(u/(\log u)^2)$ optimizer exclusion | conjectural | ledger and Direction-03 debt only |
| Critical-$x_\star$, joint profile--transition, first-hit, and three-block computations | proposed | no computation run and no probe outcome promoted |

## 2. Algebraic Verification

For $B^\star=(z,u-z,0,\ldots)$, the odd-run multiplicities are

```math
m_1^{\mathrm{run}}=z-(u-z)=2z-u=a,
\qquad
m_2^{\mathrm{run}}=u-z=b,
\qquad
m_k^{\mathrm{run}}=0\quad(k\ge3).
\tag{AOP-D03-AUD.1}
```

There are $z$ odd runs and $z$ even steps, hence every even-run length is
one. If $\gcd(a,b)=1$, every binary word with content $(a,b)$ is primitive,
so rotation orbits have size $z$ and

```math
\#\mathcal N_{a,b}^{\mathrm{prim}}=\frac1z\binom za.
\tag{AOP-D03-AUD.2}
```

Direct CRT substitution into `AOP-R13.7`--`AOP-R13.9` gives

```math
\begin{array}{c|c}
(k,\ell)&x_i^{\mathrm{loc}}\pmod{2^{\ell+2}3^k}\\ \hline
(1,1)&1\pmod{24}\\
(1,2)&43\pmod{48}\\
(2,1)&49\pmod{72}\\
(2,2)&139\pmod{144}.
\end{array}
\tag{AOP-D03-AUD.3}
```

For a cyclic binary word with transition-block count $\tau_{\mathrm{tr}}$,

```math
(N_{\mathsf{AA}},N_{\mathsf{AB}},N_{\mathsf{BA}},N_{\mathsf{BB}})
=(a-\tau_{\mathrm{tr}},\tau_{\mathrm{tr}},
\tau_{\mathrm{tr}},b-\tau_{\mathrm{tr}}).
\tag{AOP-D03-AUD.4}
```

The weighted candidate-progression multiset is therefore fixed by
$(a,b,\tau_{\mathrm{tr}},x_\star)$. The same argument with arbitrary odd
lengths and unit even runs
is fixed by $(N_{k\ell})$.

For the bounded-cylinder lemma, greedy assignment among the first
$r_{\mathrm{def}}$ candidates yields
$x_\star\le y_i<x_\star+Mr_{\mathrm{def}}$. With
$f_i(x)=\log(1+c_i/x)$,

```math
|f_i'(x)|=\frac{c_i}{x(x+c_i)}\le x_\star^{-2}\qquad(x\ge x_\star),
\tag{AOP-D03-AUD.5}
```

so summation gives the exact `AOP-R26.2` loss. This is a lower bound on the
independent matching relaxation, not on a recurrence-coupled orbit.

For a proper first hit with $K=u$, one has
$N=\lceil u\lambda_3\rceil$ and an all-even suffix of length
$\ell_{\mathrm{even}}=n-N\ge1$. Exact return gives

```math
\frac{x_{\min}+e_{\mathrm{FH}}}{2^{\ell_{\mathrm{even}}}}=x_{\min}
\Longleftrightarrow
e_{\mathrm{FH}}=(2^{\ell_{\mathrm{even}}}-1)x_{\min}.
\tag{AOP-D03-AUD.6}
```

On a closest row $\ell_{\mathrm{even}}=0$, so $K=u$ implies $N=n$ and
cannot be proper.

## 3. Data And Executable Verification

The prior full-data verification remains unchanged: all $4{,}959$ source
records and $1{,}650$ witnesses passed, and all $12+364$ optimizer necklaces
were matching-excluded at $x_\star=6u$.

Two new focused regression tests independently verify:

1. the four CRT residues in AOP-D03-AUD.3; and
2. collapse of all $12$ and $364$ optimizer words to exactly $3$ and $5$
   transition-count signatures.

Focused command:

`./.venv/bin/pytest tests/test_verify_aop_dir02.py -v`

Terminal result: `6 passed`.

These checks validate the exact compression and prior data interpretation;
they do not promote the finite matching census to an empirical result.

## 4. Notation And Source Boundary

The return's mangled plain-text `Lift*K` and `\mathcal B*{K;n,u}` are
normalized to the established symbols
$\operatorname{Lift}_K(w)$ and $\mathcal B_{K;n,u}$. Received uses of $X$,
$\Delta$, and $\delta$ are normalized in the live AOP layer to the typed
$x_\star$, $x_{\min}$, $e_{\mathrm{FH}}$, and $r_{\mathrm{def}}$ symbols.

The Rozier--Terracol record was rechecked on 2026-08-13 against the primary
arXiv record: arXiv:2502.00948v5, revised 2026-05-17, journal reference
*Discrete Mathematics* **349** (2026), 115167. Its role remains terminology
and comparison only; no AOP result imports a theorem from it.

## 5. Integration Boundary

Promoted results: `AOP-R25`--`AOP-R27`.

Direction 03 retains first-hit small lift and complementary return as its
primary general route. Matching is corrected from a blanket terminal-route
dismissal to scale-aware, transition-compressed preprocessing. The proposed
critical-scale and joint profile--transition computations remain recorded but
unauthorized until separately accepted. No empirical result, IA-wide strategy
change, or State Packet revision is made in this pass.

## 6. Validation Record

- attachment/snapshot comparison: identical through all $18{,}420$ attachment
  bytes; repository snapshot has one normalized terminal newline;
- focused verifier tests: passed (`6/6`);
- Ruff check on the focused verifier and tests: passed;
- AOP results equation tags: unique (`144/144`);
- canonical math-format checks on all touched AOP and index documents: passed;
- trailing-whitespace/diff check: passed.

No full repository test suite was run; the repository policy limits this
documentation-and-focused-verifier change to its directly affected test file.
