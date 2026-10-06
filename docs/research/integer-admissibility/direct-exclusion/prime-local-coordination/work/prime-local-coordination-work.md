# Prime-Local Coordination Work Ledger

Status: active append-only ledger  
Opened: 2026-07-18

## Seed Context

RE-R1--RE-R6 prove that obstruction, carry, monodromy, candidate Green
source, rooted numerator, and Knight evaluation realize one cyclic
$D$-torsion class.  Their distinguished representatives retain different
constraints, so the remaining problem is compatibility rather than a product
of independent filters.

Constrained-$\rho$ E1 verifies complementary-resultant nondivisibility for
all legal two-Knight caps through $n=60$ and exposes modulus-relevant
off-diagonal root switching.  This ledger develops the smallest exact dataset
and theorem ladder capable of deciding whether direct evaluation, one
resultant, a canonical prime selector, complementary deficiency, switch
incapacity, or a later representative join is the tractable obstruction.

## Entry 1: Program Opening And Minimum Dataset

**Status: accepted and implemented 2026-07-18; finite pilot pending.**

This exploration is separated from resonant extension.  The latter owns the
class-level master theorem; this workspace owns prime-local representative
coordination and any downstream hard-core joins.

The first unit of observation is one legal cap $Q_J$ and one prime power
$p^e\parallel D$.  With

```math
d_p=\min\{e,v_p(Q_J(\gamma))\},
\qquad
c_p=\min\{e,v_p(R_2),v_p(R_3)\},
```

the dataset records norm overcount $c_p-d_p$, resultant deficiency $e-c_p$,
and the exact-hit, clean-killer, partial-switch-killer, or switch-filled
category.  A cap companion row separately tests $D\mid R_2$, $D\mid R_3$,
and $D\mid\gcd(R_2,R_3)$, preventing the complementary route from hiding a
simpler one-resultant theorem.

`tools/probe_two_knight_prime_local.py` now implements bounded parallel
chunks with streaming cap CSV, prime-power CSV, switch JSONL, checkpoint JSON,
summary Markdown, and frequent progress output.  Its focused test validates
the factor/depth logic, declared early rows, and the known $(32,19)$ switch at
$p=11$.

The governing directions are
[`prime-local-coordination-directions.md`](./prime-local-coordination-directions.md).
No empirical or theorem claim is promoted by opening the program.

## Entry 2: Full E1 Prime-Local Refinement

**Status: exact finite round completed and promoted as PLC-E1 on 2026-07-18.**

The detached $n\le38$ pilot produced `40,614` cap rows, `94,055` prime-power
rows, and the first `5` switch witnesses.  It also suggested a simpler target:
neither single resultant was divisible by $D$ for any pilot cap.  Independent
whole-integer divisibility assertions were then added before the full run.

The complete same-domain run processed all `738,963` E1 caps and `2,064,674`
prime-power records.  It verifies at finite scope

```math
D\nmid R_2(Q_J)
\quad\text{and}\quad
D\nmid R_3(Q_J)
```

for every cap separately.  The prime records contain `2,023,198` clean
killers, `41,403` exact hits, `73` switch-filled records, and no
partial-switch killers.  Thus every known off-diagonal switch is locally
complete at its own prime power but harmless at candidate level because a
different prime power kills each single resultant.

The largest prime factor of $D$ is a shared killer in all but one cap.  The
exception is row $(37,21)$ with $J=[5,8]\sqcup[10,11]$: $719$ is an exact
hit, while $457$ is a clean killer.  This is a finite selector clue, not a
uniform theorem.

Canonical empirical scope, raw paths, and reproduction are recorded in
[`prime-local-coordination-emp-results.md`](./prime-local-coordination-emp-results.md).
The immediate theory target is now the algebraically simpler of the two
one-resultant nondivisibility statements.  Complementary-gcd and off-diagonal
incapacity remain fallbacks if both stronger formulations resist proof.

Validation confirms `738,963` cap rows, `2,064,674` prime-power rows, and an
exact key-for-key match between the new `73` switch witnesses and constrained
E1's witness ledger.  Focused tests, Ruff, math-notation checks, internal-link
checks, and diff hygiene all pass.

## Entry 3: Occam Contact Integration

**Status: accepted direction integration on 2026-07-18; no new prime-local
theorem or computation.**

The follow-up theory synthesis proposes a first-bridge-defect repayment
dichotomy: short repayment should create a bounded Knight or mixed-radix
circuit, while long or diffuse repayment should incur an excessive positive
Green cost. Its preliminary global carry-free observation and reciprocal
quarter-cylinder contact were audited and promoted as WU-R19--WU-R20.

This sharpens the role of the present workspace. PLC-E1's surviving
one-resultant statements are the best current concrete model for the short
arithmetic branch. The program should first seek a uniform one-resultant
theorem on the existing two-Knight circuit family, then determine which exact
first-defect localization hypotheses produce that family. It should not build
a general Green/carry feature join before such a localization theorem exists.

Off-diagonal incapacity remains useful only if the stronger one-resultant
route fails. Global carry-free also removes signed carry cancellation from
the final positive-cycle branch, so later coordinated escalation should join
prime-local arithmetic to bridge/Green, address, and reciprocal-cylinder data,
not to a putative nonzero final carry profile.

## Entry 4: Low-Complexity / One-Resultant Supersession

**Status: theory interpretation audited and adopted on 2026-07-18; Entry 3's
first-defect dichotomy demoted to one possible reduction lemma.**

The new theory interpretation correctly extracts PLC-E1's strongest program
signal: on bounded two-Knight complexity, each single norm projection already
excludes every tested cap. The minimal proof architecture is therefore to
force a general legal bridge into a low-complexity cap or local circuit and
then prove one-resultant nondivisibility. Root switching and complementary
norms are not part of the primary route.

The local-data audit corrects one proposed inference. Zero
partial-switch killers does not imply
$p^e\mid R_2\Longleftrightarrow p^e\mid R_3$. In fact, all `2,064,674`
records satisfy $a_p\le b_p$, with `18,108` strict records across `17,975`
caps. Exactly `17,499` records across `17,389` caps have $R_3$ full and $R_2$
deficient at $p^e$, while the reverse never occurs. Thus $R_2$, already the
canonical R54 resultant, is empirically the sharper projection.

The `73` shared norm-overcount records remain genuinely switch filled and no
shared partial-switch killer occurs. This is a possible local-algebra lemma
only if the $R_2$ theorem later requires it; it is not a duality theorem.

The accepted pathway and status split are preserved in
[`../snapshots/ia-low-complexity-one-resultant-reframe-2026-07-18.md`](../snapshots/ia-low-complexity-one-resultant-reframe-2026-07-18.md).
