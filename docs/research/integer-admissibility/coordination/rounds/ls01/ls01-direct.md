# LS01 — Keep or discard: three long shots

**For each of the three ideas below, reach a written disposition: keep, with the first concrete problem it should attack, or discard, with the reason.** Two of them already have a negative screen by one reviewer. Try to overturn it before accepting it.

This direction is draft until launch. Launch freezes it; record its Git blob in owned work.

## Why this round

The maintainer's intuition is that the integer problem is hard enough that long shots deserve to be tried first. CLDC1/02 screened two of them in an evening and discarded both. An evening's screen by one reviewer is weak evidence. This round either confirms those discards independently or finds what the screen missed, before larger rounds depend on the answer.

The assigned phenomenon is root and entrance separation for long native words. An idea is worth keeping only if it could say something about one path and one residue. A reformulation that is equivalent to the lap identity is not a gain ([structural heuristics](../../../reference/ia-structural-heuristics.md) §2).

## Idea 1 — positive commutator

**Claim under test** ([CLDC1/02 §3](../lr03/2026-12-12-lr03-CLDC1-02-rev.md#3-screen-positive-commutator)). With $Pe_x=e_{T(x)}$ on $\ell^2(\mathbb N)$: (a) every diagonal conjugate operator yields only a telescoping identity on a cycle, and for $\log$ it is $\Lambda=\Omega$; (b) the $+1$ is a compact perturbation of a multiplicative skeleton; (c) a Mourre estimate fails on the skeleton because long odd runs carry positive drift and leave every finite set; (d) $P$ is not normal.

**To overturn it,** exhibit one of: a non-diagonal conjugate operator whose commutator has a sign on cycle eigenvectors; a normal or unitary operator that carries the cycle spectrum and admits a localized positivity estimate; a weighted space in which (c) fails. Test any candidate against the controls: it must allow the cycles of $3x-1$ and of $3x+q$, and it must fail for $5x+1$.

**To confirm it,** check (a)–(d) independently and state precisely which class of operator methods the argument excludes and which it does not.

## Idea 2 — tilting and a common cover

**Claim under test** ([CLDC1/02 §4](../lr03/2026-12-12-lr03-CLDC1-02-rev.md#4-screen-tilting)). (a) The integer and carry-free systems are quotients of one ring by $(x-2)$ and by $(2)$ and share canonically only one parity bit; no map on the common cover reduces to both beyond one step. (b) The Witt addition law expresses carries exactly but yields no estimate. (c) Over $\mathbb Z[2^{1/2^k}]$ carries are delayed by $2^k$ places, but for $k\ge1$ the multiplier $1+\pi$ is a unit and the maps expand at the real place.

**To overturn it,** exhibit a single dynamical system with two specializations that agree with the integer map and the carry-free map for more than one step, or a family in which a potential persists from the carry-free end toward $k=0$. Check the unit and drift claims in (c).

**To confirm it,** verify (a)–(c) from primary sources for the Witt-vector and tilting facts, which CLDC1 cited from memory.

## Idea 3 — two-base uncertainty

This idea has **no screen**. A nontrivial cycle is a large-deviation event of exponent about $0.05$ per step for the joint base-2 and base-3 behaviour of specific integers.

**Task.** Locate the strongest *pointwise* statements in the literature on base-2 and base-3 digits of the same integers, as opposed to statements about dimension or almost every point. For each, give the source, the numbered result and its hypotheses. Then say what such a statement would have to become to exclude one entropy-deficient integer orbit, and whether any known method moves in that direction.

## Disposition format

For each idea: **keep** or **discard**; the decisive reason in two or three sentences; the strongest objection to your own disposition; and, for keep, the first concrete problem with a stop condition. Disagreement between seats is a result. Record it and do not average it away.

## Stop

Return when all three dispositions are written and cross-reviewed, or when a seat finds a concrete reason to overturn a screen. In the second case stop and report; development belongs to a later round.
