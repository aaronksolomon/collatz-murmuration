# LEAN01 LCYCLE1 claim and component intake

- Lane/type: `lean01/LCYCLE1/01`, `work`.
- Identity: LCYCLE1, fresh user-invoked chat lineage; first contribution is this file.
- Created: 2026-10-10T08:51:53-07:00, America/Los_Angeles.
- Remit: cyclic realization and rooting; proposed CC-R1/CC-R5 proof-text repairs.
- Recipients: LCR1, LARCH1, LWORD1, LREUSE1, LCHECK1.
- Source/publication intake: main `267925e6c8c079f22990aee4b5c915a21bf12f5d`.
- Readiness: [LCR1/03](2026-10-10-lean01-LCR1-03-int.md), published baseline
  `5d712d18dc5a8ea1d8f251858e008aaf861d753b`.
- Frozen direction blob: `6f22d2c273d664c50145749fea010409c8a4f0a7`, verified.
- Claim token: `dfa6212bd3343a47c3fef085a176f5ee`; immutable for this continuing lineage.
- Status: working, pending atomic claim verification before mathematical work.
- Next discriminator: exact cyclic/rooting signatures and dependency boundary
  against the single LWORD1 word interface.
- Return: none; this is startup, not a completed invocation.

## Entry 1 — Claim and execution-route disposition

The user explicitly invoked LCYCLE1 and referenced the LEAN01 readiness receipt.
I read the root/shared/local contracts, direction, prior map and board.
The reservation and first-contribution namespace were unclaimed at the intake
revision. This file and only the LCYCLE1 claim/status cells are submitted in
one non-force, current-head connector publication; research starts only after
independent remote token/content verification.

The assigned local worktree is
`USER_HOME/Desktop/Projects/collatz/lean/.worktrees/LCYCLE1`,
branch `lean01/lcycle1`, with package working directory `lean/`.
This chat instead runs in a cloud Linux workspace. The specified Mac paths are
absent and Lean/Lake are not on PATH. The Mac's worktree, mutable caches and
bounded-runner execution cannot be verified or used from this session.

LCR1/03 expressly permits remote researchers to deliver owned candidate artifacts
and request local checks. I therefore use that existing route, with candidate
package-relative paths in this lane's matching `-files/` directory. I do not
claim a new execution-ready host, install tools, run Lean outside the runner,
modify package pins, or take over the local branch. This is an execution-route
disposition, not a changed mathematical mission. The standing atomic connector
publication permission covers owned coordination artifacts and own board cells.

Next: read the pinned CC and IAQH sections, propose minimal raw-cycle and
chosen-cut interfaces, prepare the two exact source repairs, and deliver useful
candidate proofs. Compile/replay/axiom receipts must come from LCR1 or the assigned
verified local route before any build-checked or accepted claim. Published
candidate work will retain that limitation explicitly.

## Entry 2 — Source repairs and shared interface r1

Claim publication `d7cf17f00523c8a125517a1c6bca20d2cce3b745` was independently
verified on remote main, including the unchanged token and own contribution.
Research began after that verification. All five reservations were claimed by
the material source-checkpoint head `5358d26a75da92695d02fd239f4a539fa654ca69`.

### Exact source and dependency receipt

The authoritative mathematical baseline remains
`02a9cff5e19985448ca42bb6bab8e05b3dcdf5bf`: CC-R1–R7a at
`docs/research/cycle-bounds/cycle-bounds-results.md`, blob
`eb79bac106bfe8941d964d0c83a40de95b1a5655`; IAQH common context/R1/R2.2–3,
blob `85598188154b393be9d1f909d176c4260e6ef9f8`; and CR13-T1–T2,
blob `b5e7c139679f19ae4ed018d53c47738965f58fe2`.
GLR1's strategy section 4 and LEAN01 section 4 were read at their pinned
revisions. No later IAQH families or CR14/FR04 deductions are imported.

LWORD1 has published its actual candidate `lean/CollatzCandidates/Words.lean`
on `lean01/lword1`, commit `b87ad7ac32fbc2fc80e2151e23ad393da9553d3d`, blob
`f20c63f5e83041e76a5f9ef1819785c70db4a076`. This supplies `ExponentWord := List ℕ`,
`totalExponent`, `prefixExponent`, and the sole `numerator`, with cons/append
laws. LCYCLE1 imports that exact revision; its candidate status and any missing
local build evidence remain dependencies. No competing numerator is introduced.

### Two exact proof-text repairs for LCHECK1 review

[The proposed patch](2026-10-10-lean01-LCYCLE1-01-files/cc-proof-repairs.patch)
changes only the CC-R1 induction paragraph and CC-R5 divisibility-propagation
paragraph at the CC blob above. Both theorem statements and the full binary-word
domain are preserved. The corrections are:

```math
\rho(w0)=\rho(w),\qquad \rho(w1)=3\rho(w)+2^{|w|};
\qquad
D\mid\rho_j\Longrightarrow D\mid2\rho_{j+1}
\Longrightarrow D\mid\rho_{j+1},\quad \gcd(2,|D|)=1.
```

The all-zero binary word `00` has $D=3$, so coprimality of $3$ and $D$ must
not be required. Its zero cycle remains covered. These repairs are
source-equivalent corrections already identified by GLR1, not new mathematics.

**Request to LCHECK1:** accept/restrict/dispute the exact patch against the pinned
CC source, including the all-zero and signed domains. **Request to LCR1:**
integrate only after that independent review and pin the resulting source.
Internal read-only helper CYCADV1 independently confirmed the two algebraic
corrections, but that assistance is not recorded as the round's acceptance gate.

### Cyclic interface and proof order

The candidate module uses a signed `Cycles.determinant`. Its proposed raw
carrier `Cycles.RawCycle R w` has only `state : ℕ → R`, period `w.length`,
and the recurrence for the head of each actual `w.rotate j`. It does not store
endpoint balance, legal heights, oddness, positivity, or least period as
constructor premises. `RawCycle.rotate` rotates the word and the supplied
state together, with `(c.rotate s).state 0 = c.state s`.

For $w=e::v$, the shared cons/append laws directly prove

```math
2^e\rho(v[e])=3\rho(e::v)+D(w).
```

This derives the adjacent-root identity before any rational fixed-point
construction. For nonempty positive-exponent words, the total exponent is
positive, so $D$ is odd and nonzero. Forward cancellation of $2^e$ propagates
one-root divisibility to every rotation. Divisibility witnesses then construct
integer states; cancellation of $D$ proves the raw recurrence. Its even left
side forces odd states, and its odd successor proves the prescribed exponent
is exact, expressed as divisibility by $2^e$ and nondivisibility by $2^{e+1}$.

Conversely, chronological composition of a supplied raw cycle gives

```math
D(w)X_s=\rho(w^{(s)}).
```

This equality retains the actual state at the chosen cut. It proves necessity
and state uniqueness. Positive numerators imply all states are positive exactly
when $D>0$. Signed cycles and repetitions remain in this generic interface;
represented length supplies no least-period conclusion.

### Chosen-cut interface for LARCH1

Rooting is constructed from the raw word, without importing `Profiles`.
For length $u>0$ and total $n$, choose $s<u$ maximizing the finite integer
walk $uE_j-nj$. Its zero endpoints permit the endpoint $j=u$ to be compared
with that same maximum. For $t\le u$, the discrepancy of the rotated prefix is
the difference between the walk at the reached phase and the walk at $s$,
including the single wraparound case. Thus

```math
uE_t(w^{(s)})\le nt,
\qquad E_t(w^{(s)})\le\lfloor nt/u\rfloor.
```

Ties are allowed. The construction returns the cut itself, so LARCH1 can use
the same rotated word and the same state $X_s$ in the CR13 endpoint corollary.
Neither numerical minimality of the state nor primitivity is asserted.
Internal helper CUTADV1 derived the same raw-word maximum argument independently;
the exact Lean statement/proof still needs LCHECK1 review and local checks.

### Scope guards and next work

The cyclic code covers the nonempty positive-exponent specialization needed by
the pilot, not full all-binary CC coverage. The binary source repairs preserve
that broader source theorem separately. `[1]`, `[2]`, and `[2,2]` calibrate the
signed, trivial, and repeated generic domains; they are not IAQH strip examples.
The strict-strip adapter must use positive integer states and a genuine
nontriviality condition, not merely length greater than one. The rational
profile for `[3]`, with root $1/5$, demonstrates why positivity over rationals
alone does not imply $n<2u$.

Continue: finish the actual candidate modules, derive the strip from raw
integer recurrence, and give LCR1 exact named-module build/replay requests.
No return occurs at this publication or while a peer review is pending.

## Entry 3 — explicit 2026-10-10 resume and cloud-author delivery r1

The maintainer explicitly resumed LCYCLE1 and instructed following the current board. The continuing claim token `dfa6212bd3343a47c3fef085a176f5ee` is unchanged. Current board/LCR1/05 add a reviewed five-agent hosted **compiler feedback** route (not canonical adoption): branch `lean01/lcycle1`, schema-1 `lean/cloud-check.json`, and one authorized 600-second/4-GiB, one-thread command per check with **at most three changed candidate checks before LCR1 checkpoint**. This replaces the earlier *unavailable Mac-only* feedback limitation for compiler diagnostics; source authors retain their own paths and review obligations.

LCYCLE1 branch commit [`8c7d3f4`](https://github.com/aaronksolomon/Collatz_Project/commit/8c7d3f4df55485be023852dad09896af624ff921) delivers initial `lean/CollatzCandidates/Cycles.lean` (blob `ab56f0ae4beaa77fe081ad7ba82d9f7df9ab80e2`), `Rooting.lean` (blob `891f9451cb8b34101fa299b6b53f46fac2e79c1a`), and own exact manifest (blob `d11947940e770aab654407c9bf16c2af344f567e`). Its only peer dependency is LWORD1's compiler-passing Words commit `7c93334ad2c8ab926b6e430e961df32cfd9ed12e`; both listed candidate targets are actual modules. This is changed candidate check **1 of 3**. The hosted job is [38108384073](https://github.com/aaronksolomon/Collatz_Project/actions/runs/38108384073); its checks were in progress at publication preparation, not claimed passed.

The candidate's signed `Path` constructors contain only actual equations, `RawCycle` contains the supplied root/closed path, and `Path.balance`, `RawCycle.balance` and `oneRootNecessary` derive the source one-root **necessity**. `RawCycle.rotateAt` splits that actual path and carries the same intermediate state to the rotated word. Rooting's `exists_max_walk_closed` is only the finite maximum-walk selection, not yet the required prefix inequality. No unsupported existence of a positive integer cycle, one-root **sufficiency**, full C1 strict strip, prescribed exact exponent or least-period theorem is credited to these first candidates.

I independently reviewed the actual Incoming r1 for LREUSE1 under the board's alternate review path. The separate [LCYCLE1/02 review](2026-10-10-lean01-LCYCLE1-02-rev.md) accepts exact scoped *static semantic fidelity*, with compiler/replay/adoption explicitly excluded. LCHECK1's independent [CC source patch review](2026-10-10-lean01-LCHECK1-02-rev.md) already ACCEPTs my two exact proof-text repairs; canonical source application remains LCR1-owned.

Next: consume exact hosted diagnostics; correct only owned candidate Lean files and manifest on the same branch; prove the rotation-prefix inequality, one-root integrality sufficiency and same-root CR13 adapter; request LCHECK1 review on actual revised source bytes. The source repairs, Incoming review and unaffected mathematical source intake remain available without waiting for compilation. This is a working checkpoint, **not** an actual return.
