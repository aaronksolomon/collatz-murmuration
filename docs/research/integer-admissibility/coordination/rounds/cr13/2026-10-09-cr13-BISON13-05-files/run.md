# BISON13/05 — preregistered global collar / full R4 test

Date: 2026-10-09 America/Los_Angeles. Owner: continuing BISON13
token from /01. Status: **preregistered before execution**.
Follow [BISON13/04 L8–L10](../2026-10-09-cr13-BISON13-04-work.md).
The already-existing \`BISON13/04-files/run.md\` is a separate
concurrent same-ID absorbed-row/entropy prerecord and must not
be modified or replaced.

## Question and predictions

1. Directly falsify the precise L8 and L9 equations on
   exact same-word forward and backward rational shadows,
   at every phase. All inequalities tested with integer
   cross-products (no floating point conclusion).
2. On the **nontrivial absorbed $a=3,R=1,Q=C=7$** rows,
   seek same-word examples with (a) exact primitive gcd-3
   quotient word, canonical legality, (b) **all** numerical
   IAQH-R4 past-factor uniqueness tests for every occupied
   physical height cutoff, not merely the scalar Cq bound;
   (c) one positive odd CRT root in the independent
   $[M/4,M/2]$ interval giving genuine forward and
   backward *local* odd integer histories; (d) full L8
   rational band and $\rho-Dx\ne0$.
   Nonzero defect is not an actual integer cycle.
3. Where $\eta<1/u$, test exact uniform relative
   phase-seam bound <16/u against each forward/backward
   state, without confusing it with absolute integer
   state equality. Report first failed R4 height,
   pair and repeated past factor if any.

## Closed finite domain and limits

Use Python 3 standard library, deterministic RNG seed
131305. Two control rows: $(41,65),(306,485)$.
Absorbed rows selected by a *fixed* rule:
for v=1,...,200 set
$\beta=2(\log_2 3-1)$,
$k=\lfloor v\beta\rfloor+1$,
$u=6v$, $z=3k$, $n=u+z$.
Keep the **first six** with $u\ge24$, $0<z<u$,
$D=2^n-3^u>0$, $7\mid D$, candidate
$0<\eta=n-u\log_2 3<1$ and independently
verified exact $3\rho_{\rm mech}>8uD$.
Floating point is only a filter for row proposals.
All structural predicates and cap/window tests
use exact integers.

Up to 12 deterministic shuffled exact-weight
quotient binary words per absorbed row, canonical
rooted at maximum centered prefix. For each word
check all occupied physical height thresholds
$h\in\{L_t\}$; compute smallest $s_h$ with
$3^{s_h}D\ge2^{h+1}\rho_{\rm mech}$;
if $s_h<u$, test every pair of selected phases
$L_t\le h$ for distinct length-$s_h$ **cyclic
past exponent factors**. Do not infer actual
integer-state injection from passing this
combinatorial necessary condition.

Test 1–3 selected ordinary integer roots in the
licensed interval and a CRT root (short arms
$s=t=1$ or $2$) if one exists. Verify exact
valuation/oddness of both local arms, physical
rational caps, defect and primitivity.
At most 8 rows, 72 absorption word samples,
u<=1200, 3 root shadows per word,
and 2 CRT windows per word. CPU target
under 35 seconds. No arbitrary integer-cycle
search, remote jobs, installations, paid calls
or broader parameter sweeps.

Save exact executable code \`probe_bison13_shadow.py\`
in this folder and append counters, first smallest
survivor or falsifier, source revision and status.
Proof/finite evidence are distinct; no infinite
full-R4 absorption family follows from samples.

## Outcome

Pending before running.
