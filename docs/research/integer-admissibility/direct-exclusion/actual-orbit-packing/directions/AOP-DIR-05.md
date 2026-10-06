# Actual-Orbit Packing Direction 05 — Residue-Gap Boundary

Date: 2026-08-14

Status: frozen 2026-08-16; final local disposition under IA Direction 10
Route C and debt `IA-10/D3`; optimizer-bootstrap program closed

Governing results:
[`../actual-orbit-packing-results.md`](../actual-orbit-packing-results.md)

Governing ledger:
[`../actual-orbit-packing-work.md`](../actual-orbit-packing-work.md)

Latest claim audit:
[`../AOP-D04-viability-audit.md`](../AOP-D04-viability-audit.md)

Predecessor:
[`Direction 04`](./AOP-DIR-04.md), frozen

Parent IA direction:
[`IA Direction 10`](../../directions/ia-directions-10.md)

## 1. Adopted Disposition

The following architecture is closed as a general cycle-exclusion pathway:

```math
\boxed{
\text{raw profile optimization}
+\text{independent matching}
+S_R=o(R)\text{ root windows}
+\text{scalar delay metrics}.}
\tag{AOP-05.1}
```

This is a mechanism-specific stopping decision, not an impossibility theorem
for every actual-orbit or residue argument. Exact optimizer-window exclusions
and all promoted AOP structural theorems remain valid at their stated scopes.

## 2. Proved Boundary

1. $[\mathrm P]$ `AOP-R36`: restoring the independent-matching optimizer does
   not transfer an actual orbit to the optimizer profile, and absolute-gap
   restoration is incompatible with genuinely growing windows.
2. $[\mathrm P]$ `AOP-R41`: on the maximal-run one-even face,
   coefficient ballot already implies root order and the unrestricted
   ballot-cylinder pressure has base $1/2$.
3. $[\mathrm P]$ `AOP-R42`: short ballot prefixes are genuine row-language
   prefixes and can rejoin the mechanical word with $O(R)$ defect under the
   stated room hypothesis.
4. $[\mathrm P]$ `AOP-R43`: pressure-dominant prefixes have
   $S_R\sim R/2$; every fixed- or sublinear-depth hierarchy has relative
   exponential rate at most $2q_\star<1$.
5. $[\mathrm C]$ The exact witness at $(K,N,D_K)=(3,5,5)$ reverses least lift
   against delay magnitude, delay support, and mechanical defect. No scalar
   monotonic continuation is retained.
6. $[\mathrm C]$ Uncompressed $B^{(S)}$ breadth reaches the declared state
   cap at rapidly decreasing radii. No sequential fixed-depth census is
   active.

## 3. Closed Mechanisms

- further improvement of the independent-matching constants $144$, $320$,
  or $1944$ without an actual-profile transfer theorem;
- sequential continuation through $B^{(4)},B^{(5)},\ldots$;
- fixed- or sublinear-depth root-window enumeration as a model of the
  dominant maximal-run language;
- root-minimum replay as an extra prune on the one-even ballot language;
- lift lower bounds monotone in $\max d_j$, $\#\{j:d_j>0\}$, or
  $\Delta_K^{\mathrm{mech}}$; and
- broader uncompressed transition or profile censuses.

## 4. Re-entry Gate A — Profile-Independent Residue Gaps

For the minimal negative-drift alphabet $1\le k_i\le4$, let

```math
\mathscr U_R^{(4)}
:=\bigcup_{\substack{\mathbf k\in\mathcal C_R\\1\le k_i\le4}}
\left(r_{h,\mathbf k}+M_{h,\mathbf k}\mathbb Z\right)
```

and define its maximum Archimedean gap

```math
G_R^{(4)}
:=\sup\left\{b-a:(a,b)\cap\mathscr U_R^{(4)}=\varnothing\right\}.
\tag{AOP-05.2}
```

$[\mathrm O]$ A material re-entry requires a theorem controlling actual
residue phases, for example

```math
\boxed{
G_R^{(4)}
\le C R^A\left(\frac{32}{15}\right)^R.}
\tag{AOP-05.3}
```

Natural density, translation averaging, or cylinder counts alone do not
discharge this gate.

### Optional terminal PoC

$[\mathrm H]$ If explicitly authorized, the shortest fail-first computation
is an exact symbolic trie for $k\le4$, without fixed $S$, on the smallest
return interval. It must track interval intersections, least roots, residue
counts, and maximum gaps and must stop if no automaton compression or gap
recurrence appears before exponential state growth dominates. No such probe
is active.

## 5. Re-entry Gate B — Proper-First-Hit Modular Anti-Concentration

$[\mathrm O]$ A materially different proper-first-hit route must control

```math
3^{-K}\rho(w)\pmod{D_K}
```

over the full coefficient-ballot delay cone by modular anti-concentration,
inverse-additive structure, or a character estimate tied to the exact budget.
Delay amount alone is insufficient. Small bounded-delay shells are not an
asymptotic model and are not active.

The terminal-even equality branch remains open but deprioritized at its
existing extreme scale floor.

## 6. IA Boundary

Direction 05 closes only the developed AOP implementation of IA Route C.
During this epoch, IA Direction 10 Route C and `IA-10/D3` remained open to a
genuinely new actual-orbit or cross-row invariant. The later
[`IA Direction 11`](../../directions/ia-directions-11.md) freezes the broad
route and retains only the fixed-core/fresh-cofactor interface under
`IA-11/D5`. No claim in this file is changed by that disposition.

## 7. Explicit Nonclaims

No statement here proves that:

- no nontrivial positive cycle exists;
- the maximal-run cylinder union meets every relevant return interval;
- the bound in AOP-05.3 holds;
- proper-first-hit modular anti-concentration holds; or
- every future actual-orbit method must factor through AOP.
