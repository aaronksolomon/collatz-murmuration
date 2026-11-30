# LR03 — Uniform raw alignment: necessary structure or a scalable counterfamily

**Prove or disprove uniform decline of recoverable raw alignment across the
cycle-relevant native population below.** Start from hypothetical retained
alignment and derive what its actual history must satisfy, or construct a growing
native family that evades the proposed necessity. Every principal result should
identify a universal implication advanced, an exact branch still uncovered, or a
specific implication falsified. This is a discovery objective, not a demand to
finish the conjecture in one round.

This prelaunch revision adopts [PRC1/02 §§2–6](2026-11-30-lr03-PRC1-02-rev.md)
over the original finite-ladder emphasis; [CPR1's receipt](2026-11-30-lr03-CPR1-01-prop.md)
records sources, claim-state checks and review. Preserve VSLC1's four collaborating
seats, native evidence and finite controls. No prior mathematical claim is promoted.

## Population, quantity and quantifiers

Use a complete positive integer shortcut trajectory $x=x_0,\ldots,x_n=y$, all
$n+1$ states above two, with parity word $W$, $u>0$ odd sources and
$\theta=3^u/2^n<1$. Write $g=1-\theta$, $D=2^n-3^u$, affine numerator $\rho$,
rational closing root $\xi=\rho/D$, and root share $R=\xi/x$ (PRC1 calls this $Q$;
the evaluator calls it `root_share`). Record exact error $\delta=|1-R|$ and side.
The organizing population $\mathcal N$ includes **all contracting count rows,
all positive native entrances, both endpoint directions, repeated sources and
the hypothetical exact-closing branch**. All-even words have zero root share and
are a trivial omitted case, not a lost cycle branch.

The least positive address $A_W$ and actual lift $x=A_W+2^nh$ remain separate.
Study the least-address subpopulation explicitly; any reduction from all entrances
needs proof on its stated rows. Never transfer survival or low-state information
from a supplied lift to its least representative without replay. Distinct-source,
near-critical, bounded-complexity, fixed-prime-support and bounded-edit classes
are useful strata, not silent replacements for $\mathcal N$.

For nonclosure define raw alignment and available raw bits by

```math
P_{\rm align}=-\log_2|1-R|,\qquad
P^+_{\rm align}=\max(0,P_{\rm align}).
```

At $R=1$ assign both the value $+\infty$. The target is

```math
\mathcal E(N):=\sup\bigl(\{0\}\cup
 \{P^+_{\rm align}(W,x):(W,x)\in\mathcal N,\ n\ge N\}\bigr)
 \longrightarrow0.
```

Equivalently, for every fixed $p>0$ there is $N_p$ such that every eligible word
of length at least $N_p$ avoids $1-2^{-p}\le R\le1+2^{-p}$.
The tail supremum is nonincreasing by definition; its vanishing is the unproved
substance. Strict monotonicity of each adjacent row optimum is not required.
An unbounded native family retaining a fixed $p>0$ refutes this target; an isolated
finite example refutes only an appropriately quantified intermediate claim.
A family with $R$ large but outside the fixed band is not that counterfamily.

Keep detuning $\Lambda=n\log2-u\log3$ visible. A bound $B(n,u)$, or a theorem in
an explicit detuning regime, is a legitimate step; identify the remaining rows
before claiming uniformity. On descending words $0<R<1$, raw decay is equivalent
to uniform $R\to0$; with both directions it means avoiding every fixed band around
one, not necessarily forcing all shares to zero. On nonclosing words,

```math
P_{\rm end}=-\log_2g+P_{\rm align},\qquad
Q_{\rm end}=P_{\rm end}/\log_2x.
```

Decay of the fraction $P^+_{\rm align}/\log_2x$ is weaker than raw decay. Report
raw alignment, entrance height and row detuning separately; compare exact rational
errors before taking logs. Do not optimize endpoint precision as a substitute.

**Cycle and ambition check.** The main population does not discard closure or
repeated sources. Repeating a hypothetical nontrivial cycle gives arbitrarily
long contracting closing words, so it defeats the stated target regardless of
its least period. A nonclosing/distinct-source result needs a separate periodic
branch or a valid transfer; a cutoff theorem for least periods alone leaves the
smaller periods unpaid. PRC1/02 §2 also gives a conditional padding construction
from a hypothetical nonperiodic divergent orbit, showing why this unrestricted
raw target would imply full convergence. This is a scope calibration, not an
assumed convergence premise. It does not assert the same implication for a
restricted near-critical population or normalized alignment. An informative
partial reduction or disproof of a proposed bridge is valuable at this ambition.

## The coupling to explain

For chronological odd positions $p_0<\cdots<p_{u-1}$, the **same ordered sum**

```math
S(W)=\sum_{j=0}^{u-1}\frac{2^{p_j}}{3^{j+1}},\qquad
A_W\equiv-S(W)\pmod{2^n},\qquad
\xi_W=\frac{\theta}{g}S(W)
```

controls the 2-adic address and real root; the congruence uses odd denominators.
The problem is to constrain the ordinary positive representative jointly with
the real sum. Marginal mixing of words or residues does not control a rare
alignment-conditioned maximum. Carry variables at different cuts must come from
one complete native path, not independently chosen congruence solutions.

On that same path let

```math
\Omega=\sum_{i:W_i=1}\log\left(1+\frac1{3x_i}\right),\qquad
R=\frac{e^\Omega-1}{e^\Lambda-1}.
```

For a fixed raw threshold $p$, put $\kappa=1-2^{-p}$ and
$R_\kappa=\log(1+\kappa(e^\Lambda-1))$. Retention forces
$\Omega\ge R_\kappa$. PRC1/02 §3.2 localizes at least $R_\kappa/2$ of that
correction to actual odd visits $x_i\le H=2u/(3R_\kappa)$.
The threshold is row-dependent and may tend to zero. This need not mean many
visits, repeated contexts or a reusable loop: **one or a few heavy visits with
long irregular arrivals are a central surviving case**. The identity and
localization are starting information, not independent obstruction costs.

Investigate a covering alternative: retained alignment forces a quantitatively
controlled arithmetic return structure around those visits, **or** avoiding that
structure imposes enough ordinary-address or correction loss. Prove or falsify
both the extraction and its consumer. Retain actual connector numerators,
coefficient heights, seam dependence and correction indices. Transient histories
with changing contexts and no reusable return loop need their own coverage;
increasing the rank allowed in a return graph does not automatically include them.

No single powerful theory is prescribed. Return-word/symbolic induction, S-unit
methods, quantitative Subspace results, arithmetic renewal or Fourier methods may
supply a bridge if their hypotheses are forced on the actual aligned object.
A deficient-rank/sufficient-rank alternative is one possibility: prove what
rank deficiency forces, or compare a nonzero determinant's required mixed-prime
divisibility with its fully accounted ordinary height. It still needs extraction
from every relevant word. Bound dimensions, ranks, coefficients and exceptional
sets; a solution-count theorem is not a numerical height bound, and an almost-all
law is not a pointwise separation theorem. Follow primary sources and exact
scope through the [prior map](lr03-prior-map.md); comparison papers are not imports
merely because they are recent or use the right terminology.

## One shared theorem/search loop

1. State a candidate necessary condition from retained alignment with same-path
   variables, quantifiers and the strongest prior. All four researchers engage
   with its arithmetic hypotheses and adverse examples; do not collect words
   first and defer their mathematical relevance to another agent.
2. Build a necessary-condition relaxation only if every target word projects
   into it. Preserve exact counts, selected native carries, correction by actual
   visit and arrival/recovery joins as needed. Identify what it forgets.
3. Search the configurations that most challenge the inequality or escape the
   proposed structural cover; attempt full realization by edits, inverse arrivals
   or trajectory-first constructions. Let coordinated edit count, arithmetic
   factors and return types grow when the hypothesis requires it. Check the
   fixed band around one, not just a large root-share score.
4. Turn a failed realization into an exact necessary implication if possible;
   otherwise retain its precise failed join and sampler limitation. Fully native
   counterexamples prune or repair the proposed bridge. Preserve explanatory
   weak examples and failures even on rows whose cycles are already excluded.
5. Seek a proved recursion, induction or generating rule transferring scale.
   A declining fixed family may explain a branch; it is not all-word coverage.
   If only a narrow class is covered, name its complement and a discriminator
   that tests the missing dependence.

Use one shared family or conditional class at material exchanges while preserving
a structurally different construction. CHERT3 maintains a short collective map
in owned work: implication, prior, evidence, scope, missing branch and disposition.
Roles overlap and can change when another representation explains more. No peer
wait or mandatory successful high-alignment witness precedes useful theory.

## Finite laboratories and calibrated priors

Keep (485,306), (1539,971), (2593,1636) as laboratories; optional later rows must
serve a stated mechanism. The determinant-one ladder adds (1054,665) and has
only $k=0,\ldots,23$ on its contracting side (PRC1/01 §6); it is not an unbounded
family. A held-back family evaluation at 1539 or 2593 can test a prospective
prediction, but three ceilings/records cannot prove the target or ordered optima.

Use SRSM's basin-free 485/1539 cycle certificates and transfer lemmas as controls
for which steps require the cyclic join. The packaged 485 descending two-bit
coverage is locally verified, conditional on SRRA-R4's finite recovery inputs,
and not canonically promoted by this setup. PRC1/01 §2 additionally bounds raw
alignment below 0.23 bits at 1539/971 and 0.44 bits at 2593/1636 **conditional on
its external ordinary-delay input D and repository recovery input R**. These
candidate reviewed deductions remove the proposed later-row two-bit benchmark
under those imports; they are neither attained optima nor a monotone scale law.
A proof using fewer inputs remains meaningful. Do not rerun finite censuses as
intake or use finite coverage as a reason to discard an explanatory example.

## Outcomes and continuation

| Outcome | Preserve | Next mathematical action |
|---|---|---|
| A necessary structural implication survives challenge | Proof, full domain, all exceptions and actual native consumers | Quantify its consequence and cover or falsify the surviving branch. |
| A growing native family retains a fixed raw-bit band | Generator, full replay/join proof, least/lift provenance and unbounded parameter | State exactly which asymptotic claim it refutes and what arithmetic permits retention. |
| A weak or small example breaks a proposed bridge | Minimal native witness and the exact missing hypothesis | Prune the inference; test a repaired dependence without reclassifying the witness as generic attainment. |
| A return/rank method misses transient or few-heavy-visit histories | Explicit lost information or surviving construction | Prove extraction for that branch or charge its actual connectors directly; no free recurrence. |
| A statistic telescopes, reconstructs the word or never fires | Equivalence or non-firing scope, failed joins and sampler coverage | Retain the useful representation; seek the first discarded joint relation or close that method within scope. |
| Only finite bounds or one fixed-family decay result emerge | Their premises, strongest prior and explanatory delta | Identify a precise scale-transfer/exhaustiveness question, not automatic larger enumeration. |

No worker is invoked by this document. Bounded experiments begin only on manual
invocation under the intake's owned run record; no large search or new census,
canonical promotion, external publication or global IA reset is assigned.
