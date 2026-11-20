# J4LIT independent review of JASPER4/02

Reviewer: **J4LIT**, bounded independent helper to JASPER4.
Scope: the wave-2 mathematical assembly through Entry 8, and the separately
preregistered independent fixed check C. No remote writes, additional search,
finite-certificate replay, or inverse-beam replay were performed by this reviewer.

## Disposition and accepted source

**Correctness: ACCEPT under the stated hypotheses and the explicit corrections
in §§4.1 and 8.1. Scientific consequence: ACCEPT as conditional same-path
constraints and scoped countercontrols; RESTRICT against claims of attachment,
a global optimum, or a second independent correction resource.**

This review accepts the substantive body of
[JASPER4/02](../2026-11-19-sr04-JASPER4-02-work.md), from the heading
“Orientation and retained scope” through the end of §8.3, at these pins:

| Item | Accepted identifier |
|---|---|
| Published assembly commit | 95adbf871da59605a5f06d9ba7e6ef56d87a09c0 |
| Published work blob | 14d7815e28f7c061b0632d55e6ad5a6921157806 |
| Full pre-return work SHA256 | 28b095ec0dcfec3286033a303572a7091359a51d543bb477640fb66af409f77c |
| Substantive body SHA256 | 2332a60ad1eb1defcbbc5abb0f12158b97a5f46335b13322d0dc4c5ddefde8a9 |

The full-file and body hashes were independently checked. Subsequent active
header and return-metadata changes are outside this pin; this review does not
assert acceptance of later mathematical additions.

The reviewed population is the full native 485-step, 306-odd population with
integer entrance above two and all 486 states above two. There is no population
quality threshold or height cap. Particular lemmas retain their own explicit
guards. The Phase-A and Phase-B lifetime/peak premises remain dependent on the
published recovery certificate, whose finite census was not repeated here.

## Mathematical acceptance and critical guards

1. **Correction and resets, §§1.1 and 6.1–6.2.** The finite-odd geometric floor,
   first-reset lower bound, and exact successive-reset identity (W2.1–2,
   W2.14) follow from the same chronological affine correction sum. A reset
   contributes only when another observed odd input follows it. Equality
   requires the asserted remaining order to be native at the actual state.
   The second-reset/slack implications (W2.15–19), residue condition, and
   ordinary-height condition are correct. They require the same actual
   incoming correction, or a justified lower bound on it. Substituting an
   upper bound as though exact could falsely exclude a prefix.

2. **Finite future and ordinal floors, Entries 2 and 4.** The deductions
   \(N\le239\), \(R\le151\), the remaining descent clock, and the first155
   Phase-A odd-source floor follow from one completed low future. The
   Phase-B analogue gives the first87 odd-source floor without an entrance
   cap. These source sets are nested. Section 8.1 correctly replaces the
   earlier “disjoint ordinal statements” wording: products use disjoint
   first87/next68/later blocks, each input once. The original76 count and
   its elementary inequality are valid under their guards but are
   superseded for the selected tail by ONYX4's87 count.

3. **Selected actual tail, §§3.1, 4.3 and 7.** The native tail from2237467
   to78457189112 has80 steps and60 odd inputs. Any full attachment needs
   an actual405-step,246-odd prefix. Since this endpoint exceeds \(F_A\),
   all observed states have the Phase-A floor. The exact tail correction
   and ordinal prefix bound give (W2.9–10) with no entrance cap and no
   requirement that the anchor be the first low visit. The strict upper
   entrance inequality uses the positive correction of the odd-containing
   prefix. Neither real interval nor bound proves native occupancy.

4. **Pair uptake, Entry 7.** ACCEPT the disjoint-factor argument in (W2.22).
   There are at least43 disjoint adjacent odd pairs in the405/246 prefix;
   the exact pair factor is \(1+5/(9v)\). With
   \(H_M=P_M/A_M^2\), its monotonicity gives \(H_{M_A}<H_{M_B}<1\).
   Each high/high, crossing, or low/low pair has normalized factor at most
   \(H_{M_B}\) relative to the assigned individual floors. Unpaired factors
   retain those floors. This proves the displayed product without using a
   factor twice. Consequently \(\kappa_{\rm pair}<\kappa_{87}<1/3\), and
   every actual attachment obeys
   \(\delta\ge1-\kappa_{\rm pair}>2/3\).
   The comparison in §7.2 is also correct: the actual80/60 tail has at
   least20 pairs and its odd sources exceed \(M_A\), so its correction is
   strictly below the displayed generic tail allowance. This improves the
   specific applicable generic paired bound; it is not a proof of optimality
   over every possible generic floor/pair allocation.

5. **Native controls, Entries 1 and 5.** The symbolic constructions and
   stated correction formulas are correct. Family5.1 first descends at485;
   its entrance is the least odd source, whereas its endpoint is the
   minimum of all states. Family5.2 first descends at2 and has its actual
   minimum at time4, so its entrance must not be called the minimum.
   Its four-unit gain survives endpoint-parity rounding. The local
   second-reset family is minimum-rooted and supplies two units beyond
   the first-reset-plus-parity relaxation; it still needs an actual475/298
   incoming prefix. The ordinary-rounding and parity limitations of the
   earlier short controls are accurately retained.

6. **Low-state and prefix consumers, §§6.3–6.4.** The full-row entrance
   bound \(x\ge M_B\), hence \(y>\theta M_B>2^{20}\), is valid using the
   same stopping receipt. For \(m\le2047,a=2,b=1\), the deductions
   \(\ell\le11\), \(R\ge14\), and (W2.20) are correct. Any minimum claim
   also needs the observed later odd states to remain at least \(m\).
   The prefix upper bound (W2.21) requires an actual minimum \(m<M_A\)
   and \(p\ge155\). Section 8.1 correctly specifies the integer
   \(H\ge0\) in (W2.19), equivalently the indicated floor logarithm.

7. **No-gain comparisons, §§6.5–6.6.** ACCEPT both comparisons as stated
   substitutions. Dropping future even terms from the shifted potential
   gives no stronger bound than the same remaining-odd geometric floor.
   For the automatic cap \(X=F/\theta\), one has
   \(K/X=(3^R m/2^N)/F<y/F\le1\), using \(R\ge1\) and actual
   \(C_V>1\); thus the displayed lower bound
   \(\max(1,K/X)\) is exactly1. This does not prove that1 is the best
   lower bound obtainable from every affine, integer, congruence, or
   independently supplied prefix restriction. The “only automatic”
   wording in §6.4 is accepted as the fallback used in this argument,
   not such a universal optimality assertion.

The withdrawn orientation ordering in §4.1 and the explicit inverse-padding
condition \(\sum e_i\le405\) resolve the earlier presentation issues.
No unresolved algebraic defect blocks the conclusions within these scopes.

## Separate independent fixed validation

Preregistration C was published at commit
2d6f2571b57af22d10641ada0effe6924483e602 in [run.md](run.md).
I wrote [independent_fixed_checks.py](independent_fixed_checks.py) from the
mathematical definitions, without reading or importing either producer
implementation. I statically reviewed it and invoked it **once** under the
declared stdlib,20-second,2000-transition,1-MiB limits.

**PASS: 88 exact checks;1070 native transitions;5 native cases;6 JSONL
records;zero failures.** The cases were the80/60 tail, the least-CRT member
of each full-row family, the two prescribed local second-reset cases
\(t=0,2\), and the named exact rational/integer comparisons. This is not
a numerical verification of every member of an infinite family; those
claims have the separate symbolic review above.

The run preserved complete generating parameters, words, and all486 states
for both full-row controls. It verified the first-descent/minimum distinctions
and the named constants, including
\[
\kappa_{76}\approx0.302070413287018904260892733079,\qquad
\kappa_{87}\approx0.284890740599191971316608890547.
\]
Decisions use the retained exact fractions, not these descriptive decimals.
The pair improvement is analytical; no additional \(\kappa_{\rm pair}\)
run or threshold search was performed. Retained outputs total273176 bytes.

| Artifact | SHA256 |
|---|---|
| [Independent checker](independent_fixed_checks.py) | c4bb569e00fa4d81b434a65bf3c93cc8bf07815a1bebde4d317adf80e3c470e6 |
| [Case evidence](independent-fixed.jsonl) | 6ffd31b2aca587f0427dfe8e88bedf179f2ea23003ca7e48307a1857f52e6c2b |
| [Summary](independent-fixed-summary.json) | b6a093b58d4d4e8ee32a77c7ccb62df94f0c456ad5803a1c5335fd5a589eafd4 |
| [Console receipt](independent-fixed-console.log) | fb532512c4b687df5a2d7db93ce5b2e60ae5fb5a4e97f8483de1394c7e0acf7b |

These hashes were rechecked while preparing this review; the checker and
evidence were not rewritten or rerun. Section8.2 accurately reports this
independent domain. Producer-only counts and peer witness replays are not
part of this independent88-check claim.

## Scientific consequence and strongest-prior disposition

The retained gain is a constraint on the **same attainable prefix and
recovery**, not a new correction budget. REC1/SRRP's exact actual-state
correction accounting remains the parent mechanism. The survival/count
facts remain corollaries of the same finite receipts. ONYX4's first87
ordinal theorem supersedes the76-count consumer here; AGATE4/02 A2.7
supplies the forced pair budget. Entry7 correctly combines those inputs
with the exact selected tail rather than crediting them as new standalone
JASPER4 theorems.

The pair algebra and count implication were independently checked.
The AGATE uptake is attributed to the supplied §7 source pin
4b8dc8cbde88db18fd2b70b9abf5fbe763eef995; this review does not claim
a fresh inspection of that exact remote blob. The ONYX first87 argument
was independently checked at the inspected §3.3 checkpoint. The later
ONYX and QUARTZ return descriptions in §8.3 remain attributed peer status
reports, not witness replays or new independent validations by J4LIT.

The full-row CRT lifts retain the inherited fixed-word/residue-family law
and do not exhibit strong root alignment. The local second-reset control
is, as disclosed, a specialization of the earlier J4.31 family. Its useful
role is to falsify completeness of the weaker first-reset-plus-endpoint-parity
relaxation. No external novelty or unverified literature theorem is imported.

For the specified peak tail, the accepted consequence is
\(\delta\ge1-\kappa_{\rm pair}>1-\kappa_{87}>2/3\), conditional on an
actual attachment. This excludes substantial alignment within that family.
It neither establishes such an attachment nor restricts every route to the
same endpoint or every small-source target.

The completed inverse beam is **not an exclusion certificate**. Its reported
empty retained beam at depth215 leaves21031 discarded admissible states and
exponents above8 unsearched. Its zero floor/interval rejections do not make
the real relaxation an integer feasibility theorem. I did not replay that
beam or verify its implementation, and none of the accepted analytic bounds
depends on its negative result.

The full-population attainable optimum and the required incoming native
prefix remain unresolved. A supplied interval, suffix maximum, or automatic
envelope cap does not independently pay that obligation. The reviewed
continuation preserves this missing implication without asserting a general
impossibility of congruence or Diophantine methods.
