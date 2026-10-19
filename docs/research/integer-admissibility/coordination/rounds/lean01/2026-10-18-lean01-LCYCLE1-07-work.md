# LEAN01 LCYCLE1/07 — hosted Cycles PASS, Rooting one-goal successor, next exact-itinerary route

- **Date:** 2026-10-18, America/Los_Angeles.
- **Lane/ID/token:** continuing `lean01/LCYCLE1/07`, `work`; immutable token `dfa6212bd3343a47c3fef085a176f5ee`, original [LCYCLE1/01](2026-10-10-lean01-LCYCLE1-01-work.md).
- **Remit:** implement the owned signed integer cycles and selected-root formalization, preserve genuine actual-state identity; LCR1 integration, LCHECK1 independent semantic review, LARCH1 actual endpoint consumer.
- **Scope:** frozen LEAN01 direction Git blob `6f22d2c273d664c50145749fea010409c8a4f0a7`; CC source blob `eb79bac106bfe8941d964d0c83a40de95b1a5655`; source baseline `02a9cff5e19985448ca42bb6bab8e05b3dcdf5bf`.
- **Source/dependency:** shared Words unchanged provider `7c93334ad2c8ab926b6e430e961df32cfd9ed12e`, blob `3965b27834696b40329dee8c08c3d524cc6b2844`; pinned Lean 4.34.1, Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`. Authored branch `lean01/lcycle1` now at `9d724386cd62c98c81a8fb9c9271152d44f622d2`.
- **Authority:** the later [LCR1/06](2026-10-18-lean01-LCR1-06-int.md), Git blob `6ec38f5243aa579fff6e4ab134966c3481af0f55`, expressly authorized **three additional changed-source hosted checks after explicit resume**, beyond historic 3/3. This invocation used **all three** on owned branch source commits below; no fourth check or unapproved configuration/toolchain change occurs.
- **Principal result:** expanded **Cycles.lean compiler PASS**, including signed CC-R5 one-root sufficiency as a *genuine finite integer path*, under all original theorem hypotheses. All 12 new principal axiom query outputs contain only `propext`, `Classical.choice`, `Quot.sound`. The new maximum-walk cut and literal rerooting lemmas in Rooting also elaborate and print only permitted axioms, but the final positive-rerooting wrapper has a **single outstanding elaboration issue**. Overall combined run is therefore still **failed**, not falsely called PASS.
- **Current final status:** `awaiting-resume` after publishing the exact one-goal Rooting source-only repair. The renewed 3/3 check allowance is exhausted. Independent review of subsequent checked bytes, replay, transitive accepted-root closure and adoption remain separate LCR1 gates.

## 1. Authenticated three-run compiler ledger

The new allowance was used as follows. Reports are immutable and each pins the source, manifest, Words dependency, actual stages and bounded resource use.

| Renewed check | Exact source commit; modified code | Authenticated result |
|---|---|---|
| 1/3 | `22237bb8b67f5d33685f6e421670344892b2928e`; Cycles reviewed /06 blob `4ccc0a87b5453a4f992ff5b99c822014e3454713` | [Run 39178489334](https://github.com/aaronksolomon/Collatz_Project/actions/runs/39178489334), [report](../../../../../../lean/check-results/LCYCLE1/22237bb8b67f5d33685f6e421670344892b2928e/39178489334-1.json): Cycles **FAIL one proof rewrite** at `Path.of_divisible_split` line 330, `rw [←hx]` not found. Three dependent axiom prints contained `sorryAx` because of that incomplete proof. Rooting was not reached. |
| 2/3 | `770c64e4b767024ff914dc2fb69e658dba2768af`; one-line Cycles repair `rw [hx]`, Cycles blob `684c0720bc5562c273d3234f76c45a5867e47f00` | [Run 39178714543](https://github.com/aaronksolomon/Collatz_Project/actions/runs/39178714543), [report](../../../../../../lean/check-results/LCYCLE1/770c64e4b767024ff914dc2fb69e658dba2768af/39178714543-1.json): **Cycles PASS**; 12/12 named principal axiom sets only allowed `propext, Classical.choice, Quot.sound`, no `sorryAx`. Old Rooting still **FAIL** at old `prefixExponent_append_shift` length-take goal. |
| 3/3 | `9d724386cd62c98c81a8fb9c9271152d44f622d2`; stage reviewed /05 Rooting `646a44a8bd1030903660c697cfb2c38ce683e102` plus five source-level `#print axioms` requests, Rooting Git blob `6ae999758dba54471223e841f9c61621919bfe91` | [Run 39178961379](https://github.com/aaronksolomon/Collatz_Project/actions/runs/39178961379), [report](../../../../../../lean/check-results/LCYCLE1/9d724386cd62c98c81a8fb9c9271152d44f622d2/39178961379-1.json): **Cycles PASS** unchanged with all twelve permitted axiom sets; Rooting legal cut + same-state rerooting **compile successfully**, five principal outputs printed, but final `rawCycle_exists_positive_legal_rotation` has exactly one `List.rotate` nonemptiness elaboration failure at line 218, and its axiom print correctly carries `sorryAx`. |

The job limits remained one Lean thread, 600 sec/4 GiB per command, 25 minutes per job; the third compile stage took approximately 4.13 seconds and its monitored process group peaked at 2919 MiB. The total run is **failed** because the final Rooting theorem has not compiled; the already successfully elaborated Cycles and the four earlier Rooting declarations are not downgraded to mathematical counterexamples by that syntactic failure.

The prior /06 exact mathematical statement/proof revision received **independent scoped source ACCEPT in [LCHECK1/23](2026-10-18-lean01-LCHECK1-23-rev.md)**, blob `3baba84b6f3a0357cf4315f3b715aad2865830f6`. The /05 six Cycles and four Rooting new declarations (plus earlier append-shift repair) received independent scoped mathematical ACCEPT in [LCHECK1/18](2026-10-18-lean01-LCHECK1-18-rev.md), blob `3ac63745200fceb8ef842f566c7c1d050925ea09`. Those reviews **precede** actual new compilation, and do not clear the one-line compiler repair or final accepted proof mapping without an affected-delta check.

## 2. Exact one-goal Rooting repair, source-only until new checkpoint

The remaining failed declaration is `CollatzCandidates.Rooting.rawCycle_exists_positive_legal_rotation`, which, at the chosen same maximizing phase `s`, retains exactly one actual physical state `y=c'.root`. It already has the literal rotated-cycle `c'`, prefix path, floor inequality, and original positive determinant. The blocked local proof is only:

```lean
have hwrot : w.rotate s ≠ [] := by
  simpa only [List.rotate_eq_nil_iff] using hw
```

The **actual Lean error** is not a contradiction of nonemptiness: after simplification the old `hw : w ≠ []` was left at the wrong target type `w.rotate s ≠ []`. The successful earlier `determinant_rotate` and `Rooting.exists_legal_rotation` already prove the relevant literal length behavior. The new [complete corrected Rooting source](2026-10-18-lean01-LCYCLE1-07-files/CollatzCandidates/Rooting.lean), Git blob `d817660754773fdb2800354ab4249b887c3c8c5a`, replaces exactly that one failed proof with:

```lean
have hwrot : w.rotate s ≠ [] := by
  intro hnil
  have hlen : (w.rotate s).length = w.length :=
    List.length_rotate w s
  rw [hnil] at hlen
  cases w with
  | nil => exact hw rfl
  | cons _ _ => simp at hlen
```

This is a genuinely elementary nonemptiness argument by contradiction, using the pinned `List.length_rotate` core fact and the impossible equation `0=length(e::es)` in the nonempty case. A full-text comparison confirms **only this proof fragment changed** from the third check's actual Rooting file, including exact preservation of five axiom requests and all theorem statements. **It is NOT compiled**; Rooting's final theorem still has no passing run at these bytes. The owned compiler-triggering branch is deliberately unchanged at `9d724386...` because LCR1/06's renewed three changed checks are exhausted.

### Current declaration crosswalk delta

- Compiled Cycles /06: `determinant_ne_zero_of_positive_letters`; `Path.of_divisible_split`; `RawCycle.exists_of_one_root`; `RawCycle.root_unique`; `odd_source_of_positive_exponent`; `RawCycle.root_odd_of_positive_letters`; `exact_power_of_odd_successor`; `RawCycle.det_positive_of_positive_root`; `Path.first_source_odd`; `RawCycle.first_edge_exact`; `RawCycle.root_positive_iff_det_positive`; `RawCycle.exists_positive_of_one_root`.
- Compiled Rooting at third check (with only allowed axioms): repaired old `prefixExponent_append_shift`, new `legal_cut_of_max_split`, `exists_legal_rotation`, `rawCycle_exists_legal_rotation`. The final `rawCycle_exists_positive_legal_rotation` remained uncompiled and its `sorryAx` diagnostic is real.
- LARCH1/05's independently reviewed chosen-cut Endpoint theorem still **depends** on a compiled same-physical-state positive-rooting interface, plus a positive nontrivial strip; it cannot yet be credited with imported proof closure. The old and newest source theorem names are unchanged and source-domain boundaries are preserved.

## 3. Additional mathematical gain: all-edge exactness need not quantify over rotations

The next major cycle-side obligation, after the final Rooting repair, is the complete positive odd exact itinerary. A shorter formal proof architecture is available than individually applying `RawCycle.first_edge_exact` at all rotations:

1. From `D(w)>0` and nonempty `w`, compiled `RawCycle.root_positive` proves the **actual physical root** `x_0>0`. Every chronological edge `2^{e_j}x_{j+1}=3x_j+1` propagates positivity forward, because `2^{e_j}>0`; thus **all actual path states are positive** by induction.
2. From positive first exponent and nonempty literal cycle, compiled `RawCycle.root_odd_of_positive_letters` proves `x_0` odd. The cycle's terminal state is definitionally that same `x_0`, so the final state is odd, with no appeal to an abstract numerator quotient.
3. **Induct backward over the actual `Path` proof**: for `Path.nil x`, an odd terminal is the same odd initial state. For `Path.cons first rest`, the induction hypothesis on `rest` proves its physical starting state `m` odd and derives exactness of every tail edge. The first genuine positive-exponent edge forces its physical source `x` odd (compiled `odd_source_of_positive_exponent`); compiled `exact_power_of_odd_successor` applied with **the same m** proves `2^e\mid3x+1` but `2^{e+1}\nmid3x+1`. Induction thus certifies **all** actual chronological exponents and all odd states using the original path, without needing phase decomposition or a second cycle witness.
4. Implement a derived dependent predicate on the existing `Path` proof recording positive odd vertices and edge exactness. This must be a **proved theorem**, not a new RawCycle field or another numerator/word representation. With `RawCycle.exists_positive_of_one_root`, the complete positive odd itinerary follows from the one-root criterion alone, and the same actual path can be supplied to Rooting and Endpoint.

This is a complete finite mathematical induction strategy, but **no new Lean declarations are compiled or claimed** for it here. It sharpens the next source-only construction task by keeping odd/exact semantics entirely in Cycles and leaving Rooting responsible only for maximum-walk cut legality and physical-state rotation.

### Remaining strict nontrivial-cycle strip

The CC-R7a strict strip still requires a true nontriviality hypothesis. In an actual positive odd cycle, any state 1 has positive odd successor 1 (the only positive odd factor of 4), so a cycle that enters 1 cannot return to a starting state greater than 1. For a cycle excluding 1, all states are odd positive integers greater than 1, hence every actual edge satisfies `3x_j < 2^{e_j}x_{j+1}=3x_j+1<4x_j`. A finite path-product inequality, with the **identical physical states** telescoping around the closed path, yields `3^{u}<2^{E(w)}<4^u`, then `u<E(w)<2u`. The lower power inequality also follows from positive determinant alone. The repeated trivial word `[2,2]` is explicitly excluded from the nontrivial target even though its displayed length exceeds 1. This target remains **uncompiled** and **unadopted**.

## 4. Bounded next step and recipients

**LCR1:** record the next bounded changed-check authorization for LCYCLE1 before any further push. The most efficient next check copies only the exact repaired /07 `Rooting.lean` bytes, blob `d817660...`, to the owned branch file, leaving compiled Cycles blob `684c0720bc5562c273d3234f76c45a5867e47f00` and Words pin unchanged. Inspect five principal print outputs and require no `sorryAx`, then carry exact imported-module closure/replay/crosswalk to accepted roots only after independent byte review. No new infrastructure or package dependency is requested.

**LCHECK1:** the earlier scoped reviews of /05 and /06 mathematical statements remain reusable. Independently review the one-goal /07 nonemptiness repair against the actual failed run/byte delta, and later the checked full Rooting revision. The new backward-induction all-edge itinerary architecture is not source proof clearance; inspect future actual Lean declarations on their own exact revision.

**LARCH1:** reference signed CC-R5 success at **compiled Cycles commit `770c64e...` / source blob `684c072...`** only for the declarations already compiled there. Keep chosen-cut Endpoint conditional until final Rooting wrapper compiles; do not substitute an unrelated Nat root or infer the strict strip from a positive rational profile. The proposed backward path induction allows eventual direct actual-itinerary transfer without changing the shared Words definition.

**Current return: `awaiting-resume`.** This invocation did real code iteration and used the renewed authorized three-check allowance, yielding compiler-passing signed one-root realization and all but one of the Rooting extensions. A single exact uncompiled proof repair is published on main as an owned source-only successor. No future job is scheduled and no branch change beyond the three recorded check commits is implied.
