# CCA Theory-Return Audit

Date: 2026-08-14

Status: complete claim, notation, overlap, and promotion audit

## Source And Containment

The received GPT theory return is preserved verbatim at
[CCA-theory-return-20260814.txt](./snapshots/CCA-theory-return-20260814.txt),
SHA-256
`86ae2339c3694fbde06d5367e8477eab14b8987631df29d9bf3caaad0c482b99`.
It was produced from the earlier exact split-cover compute handoff.

The return warrants a new workspace. The tractability-boundary workspace
remains the broad source for whole-language and resultant reductions. The new
center is the special row $z=u-1$, where a bounded positive endpoint lift
closes every actual zero and leaves a diagonal-free cyclotomic cofactor
problem with an exact arithmetic decoder.

## Symbol Reconciliation

| Received notation | Integrated notation | Disposition |
|---|---|---|
| $B_L$ as a scalar | $\mathcal B_u(L)$ | Required repair: $B_L(Y)$ already denotes the descent-boundary polynomial in live source results. |
| $h_r=L_{u-r}$ | $h_r=L_{u-r}=L_r^{\mathrm K}$ on this row | Exact row specialization of canonical Knight order. |
| $P_L,Q_L$ | $\mathscr P_{2,L},\mathscr P_{3,L}$ | Avoids collision with the canonical boundary polynomial $Q_L^{\mathrm K}$ and types the two binomial sides. |
| $d_r$ as tree outdegree | $\delta_r$ | Avoids collision with the canonical sheet divisor $d$. |
| $m,k$ | retained theorem-locally | Permitted local integers in the canonical glossary. |
| $\Omega_2,\Omega_3,\Omega_\cap$ | retained theorem-locally | New only inside the CCA result family. |

## Claim Audit

| Received section | Audit status | Integrated disposition |
|---|---|---|
| Complete $z=u-1$ exclusion | **Proved.** The lift identity, positivity, parity, mod-$3$ class, $<4D$ bound, and $u=3$ base case all check. | `CCA-R1` |
| Bounded-multiple separator | **Proved.** Abstract finite-quotient lemma. | `CCA-R2` |
| Plane-tree language and near-kernel recurrence | **Proved.** The reversed bridge inequalities give the Łukasiewicz partial sums exactly. | `CCA-R3` |
| Diagonal-free resultants | **Proved for squarefree $D$.** The received support argument is correct after the product repair below. | `CCA-R4` |
| Twisted-kernel interpretation | **Proved.** It is the rootwise form of `CCA-R4.8`, not a separate obstruction theorem. | subresult of `CCA-R4` |
| Two-adic injectivity and exact extrema | **Proved.** Strictly ordered two-adic exponents make residual decoding unique. | `CCA-R5` |
| Finite signature levels | **Proved for squarefree complete paired covers.** Upper endpoint changed from strict to weak because the received text did not separately exclude equality at $\mathcal B_{\max}$. | `CCA-R6` |
| Generalized Collatz decoder | **Proved after exposing the residual positivity, valuation-budget, final-residual, and height-legality checks required for the converse.** | `CCA-R7` |
| Single-$5$ theorem | **Proved under its stated squarefree and exact-single-off hypotheses.** | `CCA-R8` |
| Cyclotomic factor-mass model | **Heuristic.** Degree costs are exact; independence and predicted counts are not. | work ledger only |
| Signature-first procedure | **Exact consequence** of `CCA-R5`--`CCA-R7`; no separate result code needed. | results consequence and work ledger |
| Targeted $u=16$ counts | **Independently reproduced exactly**, but finite and below the theorem-promotion threshold. | supporting verification in work ledger |
| No multi-prime split synchronization | **Open.** | `CCA-O.1` and work-ledger debt |

## Material Repairs And Qualifications

1. The squarefree paired-support identity is

   ```math
   H_{\mathrm{pair}}^{\mathrm{Ap}}(L)
   =\gcd\!\left(D,\mathcal B_u(L)\Omega_\cap(L)\right),
   ```

   not a three-way gcd. Prime support is the union of diagonal and off-root
   support, so multiplication is essential.
2. The general quotient interval now has
   $k\le m\mathcal B_{\max}/D$. The strict inequality used later for the
   single-$5$ theorem follows independently from
   $\mathcal B_{\max}<13D/5$ and remains valid.
3. The odd-part recurrence is a necessary endpoint test by itself. Exact
   reconstruction additionally requires positive residuals, the valuation
   budget, final cancellation, and legal heights; these are explicit in
   `CCA-R7`.
4. The statement that the single-$5$ theorem disposes of the $u=11$ and
   $u=15$ candidates without checking other primes is too broad. It applies
   after their observed signature is known to have off-prime set exactly
   $\{5\}$.
5. The remaining resultant conjecture is not needed for row exclusion:
   `CCA-R1` has already closed the actual endpoint on every $z=u-1$ row. It is
   retained as a sharp method-level false-cover problem.

## Overlap Review

- `TB-R5` and `TB-R6` are imported foundations. `CCA-R4` is a strict
  specialization that removes the distinguished root canonically; it does not
  duplicate their all-row statements.
- `SDP-R18.5`--`SDP-R18.9` already supply the legal Apéry correspondence and
  rational-Catalan count. `CCA-R3` adds the row-specific plane-tree coordinates
  and integral seam recurrence.
- Existing CBR/APS results use $z=u-1$ as counterexample or calibration
  families, but no current result found in the repository excludes every
  legal endpoint on this infinite row family.
- The map $\tau_m$ is theorem-local and derived from the CCA residual decoder;
  it is not asserted to be the original Collatz map or a new general orbit
  equivalence.

## Independent Exact Checks

The cyclotomic gcds from the received return were reproduced exactly:

```math
\Omega_\cap=119\ (u=10),
\qquad
\Omega_\cap=125\ (u=11),
```

and the six displayed $u=15$ near-complete profiles give

```math
5,\ 5,\ 35,\ 5,\ 5,\ 5.
```

The targeted $u=16$ decoder was also reproduced:

```math
m=11801:quad2930\to46\to0,
\qquad
m=178327:quad44279\to786\to0.
```

The $46$ decoded profiles all have signature `11801:0|178327:D`; the $786$
all have `11801:D|178327:0`. These checks support the exact reductions but are
not promoted as empirical or theoretical results.

## Promotion Decision

Promote `CCA-R1`--`CCA-R8` and index them as proved under their displayed
hypotheses. Preserve the cyclotomic degree heuristic, proposed multi-prime
dynamic program, and finite checks only in the work/audit layer. Do not update
Packet 12.3, IA Direction 10, the canonical debt matrix, or other strategy
documents in this integration pass.
