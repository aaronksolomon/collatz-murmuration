# Order-Apéry Carry Directions 03

Date: 2026-08-04; binary-seam reconciliation appended 2026-08-04

Status: active local direction under IA Direction 07; not a proof claim

Governing results:
[`order-apery-carry-results.md`](../order-apery-carry-results.md)

Governing ledger:
[`../order-apery-carry-work.md`](../order-apery-carry-work.md)

## 1. Verified Change

`OAC-R9` closes principal *exact* carries at cycle scale on both gcd branches.
`OAC-R11` extends this to every fixed comparable filter-generator rank: every
cycle-facing exact comparable carry has at least fourteen generators at the
imported floor, and its rank must grow along a hypothetical cycle sequence.
`OAC-R13` now closes the unit-carry endpoint at every rank and without a
comparability hypothesis: on a cycle-facing row every removable filter obeys

```math
8\nmid\bigl(S_+(F)-D\bigr),
```

so an exact carry $S_+(F)=mD$ must have $m\not\equiv1\pmod8$.  Accordingly,
every first-crossing core is necessarily a strict defect $D+e$ with $e>0$;
it is not a near hit to be adjusted down to $D$.

`OAC-R14` adds the four-state seam transition law, forces adjacent decoded
rungs into the incomparable state $3\to0$, and compresses any complete nested
descent to $O((\log n)^2)$ steps. `OAC-R15` gives an exact two-sided cover-star
bracket around the missing lower-rung target, and `OAC-R16` decomposes any
already-existing exact higher carry into principal leaps and nonprincipal
one-level defect transitions.  None of these results proves higher-carry
existence from an arbitrary first defect.

`OAC-R7b` also completes the local second-value description of the
unconstrained bottom strata.  `OAC-R10` pins the odd low-rung target at the
first ambient bottom and makes a simultaneously decoded ground/rung-one pair
disjoint.

The broader received assertion that every fixed-corner exact *exchange* is
impossible is not adopted: an incomparable meet need not decode or have an
integral response.  `OAC-R12` does promote the narrower noncoprime no-wrap
rung-one transverse residue bound, because no-wrap itself makes the transverse
filter proper and supplies the missing strict inequality.

## 2. Active Split

The common proved reduction remains

```math
\text{cycle-facing decoded full-zero ideal}
\Longrightarrow
\begin{cases}
\text{no-wrap atom on rung }0\text{ or }1,\\
\text{exposed parent with an inclusion-minimal first-crossing core.}
\end{cases}
```

The reconciled work order inside Direction 03 is now:

1. **Low-rung decoder rigidity.** Exclude an isolated ground/rung-one decode
   or the seam-inverted adjacent pair forced by `OAC-R14`; use the `OAC-R10`
   parity pin and `OAC-R7`--`OAC-R7b` spectrum as decoder inputs.
2. **Higher-skip promotion or exclusion.** Given a first defect
   $S_+(F_1)=D+e_1$, prove either direct inconsistency of the decoded parent or
   extension to an exact filter $mD$ with $2\le m\le j$ and
   $m\not\equiv1\pmod8$.  A move toward the forbidden unit endpoint is no
   longer a target.
3. **Principal-leap/nonprincipal-transition split.** Classify principal
   multi-level leaps separately from the one-level defect transitions of
   `OAC-R16.3`--`OAC-R16.4`.  Corner rank controls the latter but is not the
   organizing split by itself.
4. **Binary-filtration induction.** Use `OAC-R14` to force any complete
   descent to contain a macroscopic skip and seek stable forbidden skip
   classes on the low-binary regions $\mathcal B_K^{(2)}$.
5. **Noncoprime connector.** Attach the existing sheet-period and transverse
   defect data to each longitudinal defect state.  A return to longitudinal
   residue zero must also satisfy the cofactor/sheet return; mixed
   seam--interior cancellation remains open.

## 3. Active Debts

| ID | Priority | Exact debt | Discharge condition |
|---|---|---|---|
| OAC-03/D1 | P0 | Isolated and seam-inverted low-rung decoder rigidity | Exclude every isolated rung-zero/rung-one target and the forced $h_2=3\to0$ adjacent pair. |
| OAC-03/D2 | P0 | Higher-skip promotion or exclusion | From every decoded first defect, obtain direct decoder contradiction or an exact legal extension of mass $mD$, $2\le m\le j$, $m\not\equiv1\pmod8$. |
| OAC-03/D3 | P0 | Principal leap versus nonprincipal return | Classify principal multi-level leaps and prove return or contradiction for every nonprincipal defect walk. |
| OAC-03/D4 | P1 | Binary-filtration skip rigidity | Turn the $O((\log n)^2)$ compression into a forbidden-skip or macroscopic-skip theorem usable by D2--D3. |
| OAC-03/D5 | P1 | Typed noncoprime defect connector | Coordinate each longitudinal defect state with period, transverse loss, repeated-core residue, and mixed seam--interior data. |

## 4. Computation Gate

No new broad census is authorized.  The next bounded computation should build
defect-transition graphs above the existing $37$ first-crossing cores.  Its
states are nested upper filters $P\supseteq F_1$ with

```math
S_+(P)=qD+e,
\qquad
0\le e<D,
```

and its edges are the inclusion-minimal shifted-threshold moves of OAC-R16.
It should record $q'-q$, $e'$, corner rank, seam-state transition, least exact
return level, and locked states.  This is a falsification panel for D2--D4,
not evidence that a legal endpoint decodes.

A separate small symbolic automaton on $\mathcal B_K^{(2)}$ for $K=6,8$ is
eligible only to identify stable forbidden skip classes and candidate
induction states.  It must not be reported as a finite-row closure theorem.
