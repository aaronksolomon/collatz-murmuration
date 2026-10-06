# Compensated Exchange Return Audit

Date: 2026-09-08

Status: symbolic verification and integration as `TRA-S21`–`TRA-S26`.
No computation, numerical bounding or strategy reconciliation.

## Source And Scope

The received “Synchronization requires compensated ternary exchanges” is
preserved byte-for-byte in
[2026-09-08-exchange-return.txt](./snapshots/2026-09-08-exchange-return.txt),
SHA-256 `f39420397350339318e1df56c0f1edc6f1e2c201fd2a81ac8194c01c198ddeeb`.

[TRA-S12](./tra-sync-results.md#tra-s12-positive-integer-prehistories-of-a-pinned-component)
already proves the hidden congruence, affine entrance, positivity and closure
identity used in received equations (1)–(5). `TRA-S15`–`TRA-S16` supply
terminal order and window convexity; `TRA-S19`–`TRA-S20` supply the local
switches. The new content is their context-sensitive composition, valuation
restrictions, circuit decomposition and chart counterfamily. All promoted
proofs are elementary and internal; no external parity-cylinder citation is
needed as a new premise.

## Disposition

| Received claim | Integrated status |
|---|---|
| Theorems 1–2: isolated context cost and additive compensated law | `TRA-S21`, proved with the full prior and rational-versus-actual entrance typing explicit. The exact target equality remains stronger than modular admission. |
| Corollaries 2.1–2.3: distinct-depth disclosure, unit-block obstruction, lowest-depth cancellation | `TRA-S22`, proved. Fiber counts refer to the full product chart before physical restrictions. Lowest-depth cancellation is only necessary. |
| Theorem 3: excursion circuit factorization | `TRA-S23`, proved under excursion-splice closure. Ordered endpoints give a monotone path preserving two-sided windows. |
| Canonical-prior splice closure | Proved for a fixed canonical maximum-walk root on the coprime row, with no extra nonlocal prior restriction. Prefix counts of every splice equal one of the original counts at each offset. |
| Two-excursion example | `TRA-S24`, exact symbolic chart example; no realized proper hard carrier is claimed. |
| Theorem 4: circuit arity | `TRA-S25`, exact finite-group theorem, with denominator depth retained. This is not a numerical row-exclusion estimate. |
| Theorem 5: sharp counterfamily at fixed surplus | `TRA-S26`, proved for unrestricted binary charts and compatible positive integer terminals. Both the exceptional domain and outside-chart bypass limitation are explicit. |
| A splitting theorem would control the frontier | Retain as an open proposal in the work ledger. Even bounded-arity monotone reachability alone bounds neither frontier cardinality nor search complexity and does not decide target membership. |
| Proposed SC2 run on 23 carriers | Not run. The historical panel is already target-excluded; it could test finite exchange geometry but is not an unresolved hard-carrier frame. |

## Proof Checks And Corrections

For $PW_i^0H_{\mathrm{tail}}\mapsto PW_i^1H_{\mathrm{tail}}$, the full
numerator difference has factor $2^{|P|}3^{|H_{\mathrm{tail}}|_1}$.
Dividing by $3^U$ therefore yields precisely the claimed past cost
$2^{|P|}3^{-|P|_1}$. Equal compositions make the disjoint changes additive.
All denominators are powers of three, so valuation at least the surplus is
equivalent to membership in the integer subgroup specified in the source.

A difference of chart choices has coefficients with signs in $\{-1,1\}$;
a unique least valuation cannot cancel. Unit local gaps have effective
valuation minus the preceding one-count, and those counts strictly increase
across nontrivial disjoint blocks. Neither argument extends to arbitrary
overlaps without a new decomposition.

Minimal zero-sum subset removal leaves a zero-sum complement. Prior closure
must hold for the intermediate splices. Under incoming order each excursion
replacement delays the same globally numbered ones; `TRA-S15` applies to
actual integer histories only after `TRA-S21` gives membership.

The two-block numerators follow directly from one-positions and concatenation;
they are analytic evaluations, not a probe outcome. For the sharp family,
the elementary lifting map preserves three-adic difference valuations and
therefore permutes every finite residue ring. The stronger modulus ensures
both exact denominator depth and exact total valuation. Baseline-compatible
positive terminals exist by invertibility of $2^N$ modulo $3^U$; the
backward induction of `TRA-S12` proves positivity of both endpoints.
No claim about a common critical observation is inferred from mere equality
of their terminal congruence.

The counterfamily excludes bounded circuit arity only within its declared
chart. It does not establish bypass resistance in the whole carrier or
joint canonical, critical-prefix and state-window compatibility. Likewise,
a positive SC2 answer would establish finite monotone reachability, not
compression, a small frontier or exclusion of the distinguished target.

## Canonical Symbol Reconciliation

| Received notation | Integrated notation |
|---|---|
| $\mathscr H,\eta_H,Z_j(H),K,\preceq$ | $\operatorname{Hidden}_\tau,\operatorname{PreIn}_H(x_*),\operatorname{PreState}_{H,j}(x_*),\widetilde H,\preceq_{\mathrm{in}}$ |
| $B,v,\Omega,\sigma$ | $B_Q$, local $\operatorname{Surp}=B_Q-A$, $\operatorname{Prior}_\tau$, existing $\operatorname{CloseNum}_Q(x_*)$ congruence |
| $B_i^0,B_i^1,a_i,b_i$ | Binary words $W_i^0,W_i^1$, descriptive $\operatorname{Len}_i,\operatorname{Ones}_i$ |
| $\gamma_i,c_i,\lambda_i$ | $\operatorname{LocGap}_i,\operatorname{Exch}_i,\operatorname{Eff}_i$ |
| prefix difference $\Delta_j$ | $\operatorname{Bal}_j(H,\widetilde H)$ |
| denominator depth $s$, cleared $C_i$, modulus $M$ | $\operatorname{DenDepth}$, $\operatorname{Clr}_i$, explicit $3^{\operatorname{DenDepth}+\operatorname{Surp}}$ |
| construction $s,h_i,t_i,F_r$ | local integer $k$, lengths $\ell_i$, local integers $b_i$, $\operatorname{Lift}_e$ with valuation depth $e$ |

These are local descriptive operators; the global glossary is unchanged.
No sheet-index $s$, Knight-rank $r$, support $\sigma$, or slope-family
$\lambda$ is repurposed. The source snapshot retains its original notation.

## Compute Proposal Boundary

The [existing finite report](./compute-returns/TRA-finite-01.md#hidden-window-and-conditioned-envelope-audit)
and ledger Entries 22–23 already record 23 proper initial prefix survivors:
22 fail the unconditioned target envelope, and the last fails after two
forward parity bits. Window-valid hidden histories can still exist: their
totals are 42 on $(21,13)$ and zero on $(22,13)$. No exact window-family
hull contains its forward exit. These are distinct predicates; target
exclusion does not imply every hidden family is empty.

SC2 could be evaluated as finite exchange geometry on those retained sets,
but neither that run nor a new hard-carrier frame is authorized by receipt
of this theory proposal. The proposed whole-carrier witness requirement,
non-firing branches and unresolved legality/window transfer are preserved
in the work ledger. No strategy, packet, navigation or manuscript is updated.

## Document Validation

The received source and snapshot are byte-identical with the recorded hash.
All six result groups and `TRA-S23a` are indexed; the results file has 101
unique displayed equation tags. New links, math fences and whitespace were
checked, as was the sequential ledger through Entry 27. `git diff --check`
passed. No numerical search or test suite was run.
