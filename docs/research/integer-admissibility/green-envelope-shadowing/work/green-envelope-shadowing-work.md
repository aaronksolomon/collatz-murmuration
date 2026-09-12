# Green Envelope And Integer Shadowing Work Ledger

Date opened: 2026-08-04

Status: active append-only theory ledger

This workspace studies the dynamic compatibility layer between positive
Green response, legal bridge order, same-row integer profiles, and OAC carry
defects.  It is deliberately separate from Order-Apéry Carry: OAC supplies
the weighted ideal and defect data, while this ledger studies trajectory
envelopes, localized crossing flux, and integer shadowing.

The theorem-facing layer is
[`green-envelope-shadowing-results.md`](./green-envelope-shadowing-results.md),
the current local priorities are in
[`green-envelope-shadowing-directions.md`](./green-envelope-shadowing-directions.md),
and the initial overlap/proof disposition is
[`green-envelope-shadowing-proof-audit-2026-08-04.md`](./green-envelope-shadowing-proof-audit-2026-08-04.md).

## Seed Context

The canonical repository already contains:

1. the exact physical/odd/bridge transfer gauge and positive mechanical Green
   response (`IA-R2.0`);
2. arbitrary same-row Green comparison (`IA-R2.14`);
3. integral same-class coalescence and finite signed-digit coding
   (`CTF-R7`, `CTF-R12a`);
4. the legal bridge lattice (`CTF-R13`);
5. an open positive Green no-crossing interface; and
6. the OAC positive mass, first-crossing, seam, and defect-walk package.

This workspace does not duplicate those results.  Its initial question is
whether response sign crossings admit a legal envelope whose entire failure
of Collatz purity is concentrated in a sparse positive source flux, and
whether an OAC carry defect can be connected to that flux through an actual
integer pseudo-orbit.

## Entry 1: Green-Envelope Theory Push Audited And Promoted

**Status: completed 2026-08-04; new workspace opened and `GES-R1`--`GES-R6`
promoted.**

The received theory push is preserved byte-exactly at
[`snapshots/green-envelope-shadowing-theory-return-2026-08-04.txt`](./snapshots/green-envelope-shadowing-theory-return-2026-08-04.txt),
with SHA-256
`775c56f713fc1e78f4536b74ae41bc52caa1cc5bc6920d415b804d4f1470731e`.

The repository overlap audit found that the bridge gauge, Green inverse,
same-row comparison, same-class coalescence, legal lattice, and no-crossing
interface were already present.  They remain under their canonical IA/CTF
labels.  The genuinely distinct package begins with the common-clock
zero-prefix coordinate

```math
\mathfrak p_t(L)=U_t-L_t=\sum_{s<t}g_s(L)
```

and scaled state

```math
X_t^{\mathrm{clk}}(L)
=
2^{\mathfrak p_t(L)}x_t(L).
```

The verified results are:

1. `GES-R1`: the constant-coefficient common-clock recurrence and exact
   ordered terminal zero-pulse decomposition;
2. `GES-R2`: the integral comparison recurrence, nonvanishing, ratio
   contraction, and ordered signed interval-pulse forcing;
3. `GES-R3`: legality of the response-selected upper envelope and exact
   localization of every sign crossing into an odd source coefficient
   $c_t^{\mathrm{odd}}\ge3$;
4. `GES-R4`: the global flux identity and the conditional construction of a
   smaller-root decoded legal profile when $D\mid\Phi_{\mathrm{cr}}$;
5. `GES-R5`: strict quadratic source-energy dissipation under uncrossing; and
6. `GES-R6`: exact identification of OAC overshoot $e$ with the child word's
   one-period pseudo-orbit drift, including forced itinerary departure for a
   strict first crossing of corner rank at least five.

Three audit repairs prevent overstatement.

First, the common-clock coordinate is a conjugate normal form of the existing
IA-R2 transfer, not a newly discovered Green operator.  Second, neutral flux
produces a smaller rooted state but not a nested ideal child or lower OAC
rung; OAC rung orientation runs oppositely.  Third, high-corner itinerary
departure does not construct a same-row periodic comparator or prove later
rejoining, so the proposed shadowing-to-flux implication remains open.

The two exact open interfaces are recorded as:

- `GES-C1`, ordered-pulse integrality / Green no-crossing; and
- `GES-C2`, integral shadowing--flux completion.

The user explicitly chose to skip the proposed probes in favor of theory
development.  No ordered-pulse search, envelope-flux audit, or pseudo-orbit
divergence computation was launched in this round.

## Entry 2: Focused Dynamic Probe Series Completed

**Status: completed 2026-08-04; exact finite computation promoted as bounded
computer-assisted result `GES-R7`, with no theorem beyond the recorded
domains.**

The user subsequently activated all three computations proposed in the
theory return.  The implementation is
`tools/probe_ges_dynamic.py`, with focused coverage in
`tests/test_probe_ges_dynamic.py`.  It passed all three focused tests and the
repository linter before launch.

The successful detached session was `ges-dynamic-20260804r2`, launched by
`working_data/green_envelope_shadowing/run_ges_dynamic_20260804.zsh`.  Two
earlier sandboxed `screen` invocations exited before opening a log or writing
probe output; the successful run required a persistent out-of-sandbox screen
session.  The consolidated factual summary is
`working_data/green_envelope_shadowing/ges_dynamic_20260804_summary.md`, with
row statistics, qualifying collision rows, pseudo-orbit rows, streaming
events, checkpoint, and log under the same `ges_dynamic_20260804` prefix.

The ordered-pulse search exhaustively covered every positive-$D$ row with
$3\le u\le12$: 26 rows and 154,948 bounded monotone common-clock paths.  It
formed pairs only inside equal source-numerator residue buckets, then required
an integral response and $Y_0\in4\mathbb Z_{>0}$.  Exactly four abstract pairs
qualified, all on $(u,z)=(10,6)$; their root differences were $4,4,8,8$.
All four responses remained strictly positive.  There were no zero-contact
or mixed-sign `GES-C1` falsifiers.

The envelope audit translated all 5,261 frozen CTF same-class certificates
into the reconciled common-clock coordinate.  Together with the four abstract
pairs, all 5,265 response pairs were integral and in the displayed OPI scope;
1,019 frozen pairs and one abstract pair had equal native bridge height.  All
5,265 responses had constant positive sign, and every checked recurrence,
upper-path, global identity, and energy identity passed.  Since the crossing
count was zero throughout, this run did **not** exercise a nonzero localized
flux, neutral-flux, proper-neutral-subflux, or strict energy-drop instance.

Finally, the pseudo-orbit audit read the 37 distinct first-crossing cores from
the completed coprime $u\le10$ certificates.  None had a parent numerator
divisible by $D$.  Consequently there was no genuine decoded-parent context
on which to measure first departure or terminal suffix rejoining; the
pseudo-orbit CSV correctly contains only its header.

This computation therefore gives a strong bounded no-falsifier result for
`GES-C1`, but leaves GES-D1's nonzero crossing-flux structure and GES-D2's
decoded-parent shadowing connector empirically unexercised.

## Entry 3: Computational Classification Corrected

**Status: completed 2026-08-04; Entry 2 remains provenance, but its `GES-R7`
promotion is withdrawn.**

Repository document taxonomy was clarified after Entry 2.  All computational
findings—including exact finite censuses and checker-backed certifications—are
empirical for placement purposes.  They belong in a workspace
`*-emp-results.md` file and the empirical result index only when they are
durable enough to constrain or orient future theoretical work.  Otherwise
they remain supporting evidence in `working_data/` and the active work ledger.
They do not belong in a theoretical results file or the theory result index.

Under that threshold, this probe round is supporting rather than durable.  It
found no crossing or nonzero flux, largely re-expressed the already frozen CTF
ordering certificate in common-clock notation, and had no decoded-parent core
on which to exercise the pseudo-orbit connector.  Its bounded no-falsifier
panel is useful provenance and calibration, but it does not materially
constrain the next theory agent beyond the existing open interfaces.

Accordingly:

1. proposed label `GES-R7` is withdrawn and must not be cited;
2. the computation was removed from the theoretical results file and theory
   result index;
3. no `green-envelope-shadowing-emp-results.md` file or empirical-index entry
   is created; and
4. Entry 2 plus the `working_data/green_envelope_shadowing/ges_dynamic_20260804*`
   artifacts remain the complete supporting record.

## Entry 4: Certificate Threshold Refined

**Status: completed 2026-08-04; supersedes Entry 3's categorical placement
rule without changing this probe round's classification.**

The repository standard now permits an exact computational certificate in a
standard theoretical results file only at an exceptional threshold: it must
either discharge a named necessary finite obligation in an active closure
proof or establish a genuinely novel and major standalone bound or exhaustive
exclusion. Other reviewed computational findings enter `*-emp-results.md` only
when future theory agents are expected to need them as durable structural
constraints. All remaining computation stays in `working_data/` and the work
ledger.

The completed GES dynamic series still falls in the last category. It supplies
useful bounded calibration, but neither discharges a closure-critical proof
obligation nor establishes a landmark bound/exclusion, and its nonzero-flux
and decoded-parent target branches were not exercised. Therefore the withdrawn
`GES-R7` label remains withdrawn, and no empirical result is promoted.

## Entry 5: Carry-Overshoot Residue Corollary Promoted

**Status: completed 2026-08-15; promoted `GES-R6a` from the coprime
fixed-row return audit.**

The cross-workspace proof record is the
[`OAC coprime-boundary audit`](../order-apery-carry/OAC-coprime-boundary-audit.md).
Within the exact `GES-R6` scope,

```math
\rho(M)=Dx^\dagger+4e
```

implies

```math
[3^{-u}\rho(M)]_D
=[4e3^{-u}]_D
=[4e2^{-n}]_D.
```

Because $4\cdot2^{-n}$ is a unit modulo $D$, the defect-to-residue map is a
permutation of $\mathbb Z/D\mathbb Z$. Thus small ordinary size of $e$ alone
does not control the converted least residue. The received temporary lift
notation was deliberately not retained: the direct bracket avoids collision
with AOP's canonical first-hit lift. No new persistent symbol or glossary edit
was required, and no strategy document or computation was changed.
