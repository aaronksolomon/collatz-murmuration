# Integer Admissibility Directions 15 — Prime-Window Hard Corner

Date: 2026-09-03

Status: frozen 2026-09-04; prime-window hard-corner gate retained but the
broader Direction-14 closure scope restored by Direction 16; `PL-0` and
`PL-1` completed; no full-scale phase opened

Successor:
[IA Direction 16](./ia-directions-16.md)

Frozen predecessor:
[IA Direction 14.6](./ia-directions-14.6.md)

Frozen compute companion:
[IA15-CDIR-15](../compute-directions/IA15-CDIR-15.md)

Strategy reconciliation:
[IA prime-window worst-case reset](../snapshots/ia-prime-window-reset-2026-09-03.md)

Local theory audit:
[Prime divisor-pressure collapse and `PL-1` interface](../IA15-prime-local-audit.md)

Maintained heuristic boundary:
[IA structural principles and heuristics](../ia-structural-heuristics.md)

## 1. Governing Scope

The lead branch is the conditional hard class

```math
\mathscr R_{\mathrm{PW}}
:=
\left\{
(u,z):
\begin{array}{l}
0<z<u,\ \gcd(u,z)=1,\\
D(u,z):=2^{u+z}-3^u\text{ is prime},\\
0<(u+z)-u\log_2 3\le z/2^{71}
\end{array}
\right\}.
\tag{IA-15.1}
```

For a concrete zero query, require the nonempty actual-cycle interval

```math
2^{71}\le x\le
U(u,z):=\left\lfloor m_{\mathrm{mech}}(u,z)\right\rfloor.
\tag{IA-15.2}
```

No infinitude or density of $\mathscr R_{\mathrm{PW}}$ is assumed as a proved
fact. Prime $D$ is prioritized because it deletes every proper-factor proxy,
not because composite rows cease to matter to eventual all-row closure.

## 2. Established Hard-Corner Boundary

On a prime row:

1. proper determinant-factor carries do not exist;
2. the cyclic cofactor coordinate degenerates to the zero/nonzero answer;
3. every homomorphic phase quotient is constant or injective; and
4. full-$D$ zero exclusion must therefore use a target-anchored full-modulus
   consequence or a genuinely nonlinear lossy coordinate.

The scalable `XRS-R41` and `XRS-R42` families lie outside (IA-15.1). They do
not transfer the ambient intractability boundary into the exact cycle-facing
class. Conversely, small-row zero-separation probes lie below the known
survivor-row scale. They are retained as the intended laboratory for the
onset and local form of legal rigidity, but do not by themselves establish
cycle-facing severity.

The central question is now:

```math
\boxed{
\begin{array}{c}
\text{Does prime full-}D\text{ phase remain structurally irreducible}\\
\text{after canonical legality and the exact Archimedean windows meet,}\
\text{or do those same conditions force a target-zero incompatibility?}
\end{array}}
\tag{IA-15.3}
```

## 3. Two-Scale Connector Rule

The program deliberately separates:

1. **local discovery scale**, normally $n\sim10^2$--$10^3$, where exact
   prime-$D$ rows and tractable legal subclasses are used to discover the
   first stable obstruction, counterexample, or reconstruction threshold; and
2. **generic adversarial scale**, where the proposed mechanism must be stated
   on $\mathscr R_{\mathrm{PW}}$ and the actual quotient window.

A local probe need not satisfy (IA-15.1)--(IA-15.2), but it must label those
gates as false and preserve the exact formula intended for transfer. Local
success is supporting evidence only. A generic claim requires a theorem or
full-scale conditional calculation satisfying every gate below.

A proposed connector must be defined on $\mathscr R_{\mathrm{PW}}$ and retain:

- the canonical legal bridge or an explicitly loss-controlled image;
- the fixed zero target and full determinant $D$;
- cyclic/root compatibility;
- the row survivor strip (IA-15.1); and
- the actual quotient interval (IA-15.2).

It must also pass two information tests:

1. a symmetry moving the zero label cannot preserve the complete connector;
2. if the connector determines exact endpoint membership, an independent
   legality or Archimedean theorem must restrict its attainable values.

Prime-local factorization, average occupancy, and a small-row surrogate do not
pass this gate by themselves.

## 4. Outcome Tree

### `PW-0` — Existing-Structure Compatibility Audit

Audit every currently imported scalable severity or method-limit mechanism
against primality, (IA-15.1), and (IA-15.2).

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `PW-0C` | One existing family satisfies all three gates with a nonempty actual query window | Exact family, prime hypothesis, legal carriers, quotient range, retained target coordinate | `PW-1`, full-$D$ fast-fail theorem on that family |
| `PW-0W` | Existing scalable families fail at least one gate | Gate-by-gate failure proofs and the strongest surviving local identities | `PW-2`, construct a prime-window normal form rather than scaling an ambient probe |
| `PW-0N` | The audit is undecidable because the family requires an unproved infinite prime-value assertion | Exact prime-value sequence and all proved row/window conditions | `PW-E`, conditional-existence split; no empirical infinitude claim |

The current audit realizes `PW-0W`: `XRS-R41` and `XRS-R42` fail the row
window, while the determinant-carry lane fails the prime-factor gate.

### `PW-1` — Conditional Full-$D$ Fast Fail

Open only if `PW-0C` supplies an exact family. Test the strongest declared
target-anchored lossy state first.

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `PW-1S` | The state forces a full-$D$ miss throughout the actual window | Uniform inequality or finite certificate plus its exact lifting theorem | Prime-window exclusion theorem |
| `PW-1X` | A scalable common state has zero/nonzero full-$D$ aliases | Paired legal family, same public state, endpoint residues, window witnesses | Method-limit theorem for the declared state; `PW-3` stronger-state audit |
| `PW-1R` | Successful decisions require exact endpoint phase or word reconstruction | Earliest reconstruction theorem and decoder | Terminal noncompression statement for the declared class; `PW-3` only with a strictly different primitive observation |
| `PW-1N` | The sound lossy state is non-firing on a prime-window survivor | Worst survivor family and exact unused information | `PW-3`, add only the named missing target correlation |

### `PW-2` — Local Discovery And Prime-Window Normal Form

First use manageable exact prime-$D$ rows to locate a stable target-anchored
legal mechanism and its strongest adversarial failure. Then use
continued-fraction/semiconvergent row structure and canonical bridge
coordinates to seek a parametric representation on
$\mathscr R_{\mathrm{PW}}$. The required output is one of:

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `PW-2L` | A stable local prime-$D$ separator or failure type appears | Minimal onset row, exact state, controls, counterexamples, proposed scale law | Prove the exact-window transfer, then `PW-1` |
| `PW-2S` | A lossy target-anchored normal form has a uniform forbidden region containing zero | Normal form, realization theorem, forbidden inequality | `PW-1` on the induced finite/compressed state |
| `PW-2X` | Any normal form preserving zero also preserves an unbounded legal free mode | Exact free mode and two target-distinct realizations in the window | Conditional method boundary; `PW-3` correlation audit |
| `PW-2R` | The normal form is equivalent to exact endpoint or bridge decoding | Reconstruction equivalence | Record the tautological boundary; route to `PW-3` with the exact missing inequality named |
| `PW-2N` | Local behavior is unstable or current imports do not transport it to a hypothetical cycle witness | Minimal instability witness or missing interface and first failed map | Change the declared local state or return to cycle-witness transport; do not extrapolate |

### `PW-3` — Severity/Complexity Meeting Point

Join exactly one severe cycle-facing inequality to exactly one full-$D$
target correlation. Success is a strict zero exclusion; failure must preserve
either a target-moving alias, a surviving free mode, or an exact
reconstruction equivalence. Untyped feature accumulation is not a successor.

### `PW-E` — Prime-Row Existence Split

For a conditional exclusion theorem, quantify over every member of
$\mathscr R_{\mathrm{PW}}$; infinitude is unnecessary. For an asymptotic
complexity theorem or counterfamily, state infinite prime-row supply as a
separate hypothesis unless it is proved. Bounded primality searches may
produce examples or compositeness certificates but cannot discharge this
branch.

## 5. Active Debts

| ID | Debt | Exact discharge |
|---|---|---|
| IA-15/C0 | Prime-window connector | A target-anchored, full-$D$, loss-controlled state valid under (IA-15.1)--(IA-15.2) |
| IA-15/C1 | Cycle-witness transport | Proof that the connector is a necessary image of the original hypothetical cycle, not only an ambient legal carrier |
| IA-15/Z0 | Zero severity | A strict forbidden-value, descent, or incompatibility theorem at the fixed zero target |
| IA-15/M0 | Prime full-phase complexity | A scoped alias/noncompression theorem inside the exact window, or its falsification by a lossy separator |
| IA-15/E0 | Infinite prime supply | Needed only for an unconditional asymptotic prime-row family, not for rowwise conditional exclusion |
| IA-15/X0 | Composite return | Resume the frozen carry lane after the prime-window branch yields a theorem or a precise method boundary |

## 6. Work Order And Stops

1. Treat `PW-0W` as completed by the reconciliation audit.
2. `PL-0` has selected 48 conditional prime rows at the local discovery
   scale. The prime-local audit selects the absolute-phase legal neighborhood
   of the existing $(116,73,43)$ CBR-E2 hard survivor as the candidate `PL-1`
   state; run it only with matched controls and a reconstruction audit.
3. Treat every small-row outcome as mechanism discovery; do not cite it as
   evidence for (IA-15.3) until the exact transfer gate is discharged.
4. At survivor-row scale, open compute only when a theorem-defined compressed
   state can be evaluated without enumerating the full legal language.
5. Preserve primality as a conditional hard assumption; do not substitute
   probable-prime frequency for a proof.
6. Keep the composite carry program frozen and recoverable.

Direction 15 claims no prime-value infinitude, positive-cycle exclusion,
prime-window noncompression theorem, or intrinsic proof-complexity lower
bound.
