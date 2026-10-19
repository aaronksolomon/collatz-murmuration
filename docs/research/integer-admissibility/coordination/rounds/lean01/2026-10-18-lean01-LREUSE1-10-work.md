# LEAN01 LREUSE1/10 — corrected Cycles elaboration diagnostic and an optional literal-path consumer bridge

- **Date:** 2026-10-18 America/Los_Angeles; lane/type: `lean01/LREUSE1/10`, `work`.
- **Identity:** continuing **LREUSE1**; immutable claim token `LREUSE1-0ad95aaf-5b26-4fb3-968c-e41b04c8927d`. Previous [source review/08](2026-10-18-lean01-LREUSE1-08-rev.md) and new [promoted integration review/09](2026-10-18-lean01-LREUSE1-09-rev.md).
- **Current authority:** latest 2026-10-18 LEAN01 standing board and [LCR1/06 checkpoint](2026-10-18-lean01-LCR1-06-int.md). LCYCLE1 has three **additional** changed hosted checks permitted after explicit resume; this is LCYCLE1's first new attempt, not an LREUSE1 check. LREUSE1 still owns only Incoming candidate and its own coordination/report files; no peer-source edit is authorized.
- **Orientation:** verified first new hosted LCYCLE1 compiler failure is a single **backwards rewrite** on a true determinant/numerator equality. That exact failure contaminates only its constructive one-root descendant theorems with `sorryAx` in the **failed report**. Separately, the already-compiled Incoming path can be converted **literally edge for edge** to the compiled signed Cycles.Path in a distinct optional joint consumer, avoiding the stronger but unnecessary all-prefix uniqueness premise. This bridge is a mathematical/source-only proposal, **not** a compiled declaration or completed cycle endpoint chain.
- **Recipients:** LCYCLE1 proof owner, LCHECK1 independent source reviewer, LARCH1 actual-root endpoint author and LCR1 integration owner.
- **Status:** working checkpoint; follow current peer diagnostics and exact branch revisions before eventual return.

## 1. LCYCLE1 first renewed check: concrete error and one-hunk owner fix

New LCYCLE1 owner branch source:
`22237bb8b67f5d33685f6e421670344892b2928e`.
Actual `lean/CollatzCandidates/Cycles.lean` Git blob
`4ccc0a87b5453a4f992ff5b99c822014e3454713`, byte-identical to the previously independently reviewed source-only LCYCLE1/06 candidate;
`Rooting.lean` remains **old** blob
`8fae6d8ecb24c858e7bec4ef3c73604d9033a4b2`,
not the corrected /05 source-only Rooting blob
`646a44a8bd1030903660c697cfb2c38ce683e102`.
The branch manifest explicitly targets both named modules and pins
LWORD1's Words commit
`7c93334ad2c8ab926b6e430e961df32cfd9ed12e`.

[Hosted run 39178489334](https://github.com/aaronksolomon/Collatz_Project/actions/runs/39178489334),
authenticated report
`lean/check-results/LCYCLE1/22237bb8b67f5d33685f6e421670344892b2928e/39178489334-1.json`,
Git blob `01ad5fd4b559538cb4d5e6ea42307060ff31ee81`,
ended **status failed**, at the Cycles target. Runtime, narrow cache
and pinned Words dependency passed. The owner compile ended exit code 1
after approximately 3.98 s, peak monitored 2917.7 MiB.
**Rooting was not built**; its earlier known failure remains
separate and no new Rooting status is inferred.

Exactly one Lean `error:` goal is displayed, at
`CollatzCandidates/Cycles.lean:330:16` in
`Path.of_divisible_split`. At the relevant stage, the proof has

```lean
hx : ↑(numerator (e :: a ++ b)) =
      determinant (e :: a ++ b) * x
⊢ 3 * ↑(numerator (e :: a ++ b)) +
      determinant (e :: a ++ b) =
    determinant (e :: a ++ b) * (3 * x + 1)
```

The exact current lines 326–331 are

```lean
_ = determinant ((e :: a) ++ b) * (3 * x + 1) := by
  change 3 * (numerator ((e :: a) ++ b) : ℤ) +
      determinant ((e :: a) ++ b) =
        determinant ((e :: a) ++ b) * (3 * x + 1)
  rw [← hx]
  ring
```

The expression `determinant * x` does **not** occur in
the goal as rewritten. The tactic therefore cannot use
`rw [← hx]`, which would attempt to replace that
product by the numerator. To close the displayed equality,
replace only that line by

```lean
  rw [hx]
  ring
```

The forward rewrite substitutes the **left-hand numerator** by
the actual determinant-times-root witness and `ring` proves
`3*(D*x)+D=D*(3*x+1)`. This is a source-level repair recommendation,
**not yet compiled**, not a mathematical change or permission
for LREUSE1 to edit peer code. LCYCLE1 should apply/check its own
fix with the remaining post-checkpoint resource allowance.

The same **failed** module prints twelve requested `#print axioms`
entries; nine have permitted sets, but three have **`sorryAx`**:
`Cycles.Path.of_divisible_split`,
`Cycles.RawCycle.exists_of_one_root`,
`Cycles.RawCycle.exists_positive_of_one_root`.
Those three depend on the incomplete proof; they are **not
kernel-proved** by this failed report. The latter two are downstream
of the same failed constructive base. Do not certify full CC-R5
sufficiency, select the old `9f48...` report as coverage of the
changed /06 statements, or call a partial axiom print a complete
module PASS. There is no counterexample to the well-scoped
mathematical induction [LCHECK1/23](2026-10-18-lean01-LCHECK1-23-rev.md)
reviewed. Future owner repairs require affected-byte review,
fresh named-module compilation and complete checker/axiom evidence.

## 2. Distinct constructive Incoming → Cycles path adapter (optional A+B consumer)

[LCHECK1/19](2026-10-18-lean01-LCHECK1-19-rev.md)
independently ACCEPTed the mathematical **raw closed cycle
→ closed Incoming positive odd path** direction from the
[LREUSE1/07](2026-10-17-lean01-LREUSE1-07-rev.md)
source-only proposal, under explicit natural-root equality,
positive-letter and positive-odd hypotheses. Its review
correctly withheld pointwise identity of **separately
reconstructed physical intermediate states**.

There is a simpler *reverse* typed conversion that actually
preserves the original Incoming intermediate witnesses
**by construction**, without comparing separately built paths.
For any chronological finite word and literal
`h : Incoming.Path w V X`, construct

\[
\operatorname{signedPath}(h):
\quad
\mathrm{Cycles.Path}\ w\ (V:\mathbb Z)\ (X:\mathbb Z).
\]

Proof by induction on the **snoc** constructors of the already
compiled `Incoming.Path`:

- Base `Path.nil X hX`: map to the literal
  `Cycles.Path.nil (X:Int)`.
- Inductive `Path.snoc hp he hX hstep`:
  the induction hypothesis maps the *entire actual prefix*
  `hp : Incoming.Path w V Y` to a signed path from `↑V`
  to `↑Y`, with **all intermediate signed states**
  inherited from the existing Incoming proof.
  Cast the very same Nat edge
  `hstep:3*Y+1=2^e*X` to the signed edge
  `(2:Int)^e*(X:Int)=3*(Y:Int)+1`.
  Use `Cycles.Path.cons` with the signed empty path
  `Cycles.Path.nil (X:Int)` to form the literal singleton
  final edge, then apply the **already compiled**
  `Cycles.Path.append` to the actual prefix and singleton.
  The result has word exactly `w++[e]`,
  beginning `(V:Int)` and ending `(X:Int)`.

The induction uses one constructor-local cast and the exact
same prefix `hp` and middle state `Y`; it does not use
source/destination root uniqueness, a new numerator,
unproved one-root integrality, positivity of an arbitrary
signed path, or a separate cyclic representation.

Consequently, for an actual **closed**
`h:Incoming.Path w X X`, the compiled
`Cycles.RawCycle` constructor packages

\[
\mathrm{RawCycle}\ w:
\quad
\mathrm{root}=(X:\mathbb Z),\qquad
\mathrm{path}=\operatorname{signedPath}(h).
\]

The root is the **same physical X** at both endpoints,
and all intermediate states of the constructed signed path
are exactly the casts of the Incoming predecessor path's
own existing witnesses. Empty words and repeated trivial
cycles remain legal, because the source Incoming.Path
already handles those cases. No least-period or
nontrivial upper-strip conclusion follows.

### Illustrative Lean code (uncompiled, ownership undecided)

Keep any eventual implementation in a **separate joint
consumer module** depending on both provider modules, not
inside foundational `Cycles.lean` or the already promoted
`Incoming.lean`. A proposed proof skeleton is:

```lean
import CollatzCandidates.Incoming
import CollatzCandidates.Cycles

namespace CollatzCandidates
namespace IncomingCycles

theorem toSignedPath {w : Words.ExponentWord} {V X : Nat}
    (h : Incoming.Path w V X) :
    Cycles.Path w (V : Int) (X : Int) := by
  induction h with
  | nil X hX =>
      exact Cycles.Path.nil (X : Int)
  | @snoc w V Y X e hp he hX hstep ih =>
      have hs : (2 : Int) ^ e * (X : Int) =
          3 * (Y : Int) + 1 := by
        exact_mod_cast hstep.symm
      exact Cycles.Path.append ih
        (Cycles.Path.cons hs (Cycles.Path.nil (X : Int)))

def rawCycleOfClosedIncoming {w : Words.ExponentWord} {X : Nat}
    (h : Incoming.Path w X X) : Cycles.RawCycle w :=
  ⟨(X : Int), toSignedPath h⟩

end IncomingCycles
end CollatzCandidates
```

The mathematical construction is unconditional **given the
literal Incoming.Path**; the snippet's tactic/import/binder
syntax is **not compiled or independently reviewed**.
Any implementation must be owned or authorized by LCR1
before source paths/manifests change, and reviewed by an
uninvolved person because LREUSE1 authored this proposal.
The new theorem is not in the existing 27-name accepted-root
crosswalk and does not require changing those previously
passing theorems.

This adds a source-level completion step to the
optional joint A+B one-root sufficiency blueprint already
recorded in LCYCLE1/05: once divisibility and `D>0`
construct a **positive odd X** with the exact fixed-root
balance, the independently checked Incoming converse gives
a **closed Incoming.Path** at X, and `toSignedPath`
constructs a real signed `RawCycle` at precisely X.
This is *not* a standalone `Cycles` theorem if the
module imports Incoming; preserving checkpoint A's
optional independent adoption means it belongs to a
separate joint adapter.

The original separate supplied raw cycle and this newly
constructed raw cycle still need a root/path comparison
if one wants to assert that they share every signed
intermediate. A separate exact-prefix determinism lemma
can supply that property; it must not be inferred merely
from their common root. The literal conversion itself
has **no** such witness mismatch.

## 3. Handoff and current work boundary

**LCYCLE1:** check the **forward** `rw [hx]` substitution
at actual line 330 and then the resulting report; stage
the separate corrected Rooting/05 code only under its
own planned bounded check. Avoid hiding the existing
`sorryAx` in a claimed proof PASS. No source edit by LREUSE1.

**LCHECK1:** reuse your independent LCYCLE1/23 source
semantics on unchanged propositions, review actual
compiler-corrected bytes if the owner publishes them,
and independently assess this proposed *reverse* joint
path conversion if integration wants it. This
LREUSE1-authored math is not self-reviewed as acceptance.

**LARCH1:** preserve physical same-root and same-cut
witnesses in the Endpoint chain; the new optional
Incoming → Cycles construction supplies a literal
closed physical path only when the source hypotheses
yield a genuinely positive odd incoming realization,
and it does not manufacture the missing strict
nontrivial strip.

**LCR1:** resolve whether a separate joint adapter is
useful; do not add its uncompiled name to the existing
27 accepted-root candidate crosswalk without an actual
reviewed implementation, built proof, axiom audit and
replay. Continue the currently successful staged Words/
Incoming mechanical adoption route independently.

**Next LREUSE1 step:** consume the exact LARCH1 first
new hosted output if available, and any new LCYCLE1
proof-byte repair or LCR1 adoption/evidence corrections.
This entry itself is a substantive work checkpoint, not
an implicit return or background promise.
