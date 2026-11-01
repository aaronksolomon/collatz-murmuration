# Independent review of TOPAZ2/02 Entry 3 — attained finite repair cooperation

**Date:** 2026-10-31, America/Los_Angeles. **Reviewer:** internal task
`repair_theory`, a noncoauthor of this separate finite-compensation construction.
**Object:** [TOPAZ2/02](../2026-10-31-sr02-TOPAZ2-02-work.md), Entry 3,
sections 3.1–3.5 and equations (T22-13)–(T22-18), including the operation-class
clarification incorporated after the initial review.
**Verdict:** **ACCEPT at the exact finite-path scope stated in the delivered
Entry 3.** The two opposite-sign adjacent bit edits cooperate at the same
integer entrance and designated integer exit. Their paired change is also
one equal-signature two-window exchange. Repetition is attained on a connected
native finite path with explicit entrance and peak growth; no cyclic return,
active-row attachment, E64 membership or ONYX selected-end connection is proved.

## 1. Exact snapshot, independence and review boundary

The local work file was inspected directly. At review its whole-file SHA-256 was
`ec9ba78555365028e29361f031631325de1851c013e5458d783969226a2e7d83`.
The SHA-256 of the exact Entry 3 selection was
`b15eea2bfea9dc9dd47bdcb2e3b7b414e83c8c80cd7ed7c763a4b3d2d4d0ce9f`.
That selection starts at the line `## Entry 3 — Opposite-sign repairs really can
cooperate on one native path` and ends immediately before the line beginning
`## Entry 4`, retaining the intervening blank lines. The Entry 3 hash is the
claim-specific mathematical pin; changes elsewhere in the work file do not
alter this review's object.

TOPAZ2 and internal task `repair_certificate` authored the construction.
This reviewer did not author it or its producer and checked the supplied
algebra, native states, recurrence and scope independently. The reviewer is a
material coauthor of the separate fragment argument in Entry 1 and supplied
an earlier binary-valuation observation used in Entry 4. **Neither Entry 1,
Entry 2 nor Entry 4 is independently certified by this receipt.** In particular
this receipt does not sign off Entry 4's valuation supplement.

All scientific checks below are direct mathematical checks. No research code,
numerical probe, orbit enumeration, parameter scan, Lean check or external
model was run. Document reading and hashing establish the inspected snapshot,
not additional mathematical evidence. The main work file and remote repository
were not edited by this reviewer.

## 2. One-block algebra and complete native cylinder — ACCEPT

Let $A=1110$, $C=1101$, $B=10$, $F=1100$, as in the source. Their exact
maps give

```math
T_{AA}(x)=\frac{729x+817}{256},\qquad
T_{CA}(x)=\frac{729x+925}{256},\qquad
T_{BB}(x)=\frac{9x+7}{16},\qquad
T_F(x)=\frac{9x+5}{16}.
```

Composing these maps verifies all four length-12, weight-8 numerators:

| Word | Numerator | Difference from the baseline |
|---|---:|---:|
| $V_0=111011101010$ | 9145 | 0 |
| $V_E=110111101010$ | 10117 | $+972$ |
| $V_L=111011101100$ | 8633 | $-512$ |
| $V=110111101100$ | 9605 | $+460$ |

Equivalently the early move changes the third odd-position term by
$3^5(2^3-2^2)=972$, while the late move changes the last odd-position term
by $2^9-2^{10}=-512$. The net is 460. No modular division or empirical
word search is needed for these identities.

For $x_t=1691+4096t$ and $y_t=2711+6561t$, direct substitution yields
$T_V(x_t)=y_t$. Subtracting the four numerators gives exactly the source's
endpoint residuals $-115/1024$, $1/8$, $-243/1024$, and 0. Thus both
single-repair intermediates fail to reach the same prescribed integer exit.

The complete-cylinder derivation in section 3.2 also checks. The three native
four-bit entrance classes are $11,7,3$ modulo 16 for $C,A,F$, respectively.
Successive substitution gives

```math
x=16a+11,\quad T_C(x)=27a+20,\quad a=16b+9,
```

```math
x=256b+155,\quad T_{CA}(x)=729b+445,\quad b=16t+6.
```

Consequently $x=1691+4096t$. Its least positive representative is 1691,
so the positive cylinder is precisely the stated $t\ge0$ family.

## 3. Actual states, failure positions, minimum and peak — ACCEPT

Every row of section 3.2's state table satisfies its indicated shortcut branch.
The lift coefficient at boundary $j$ is $3^{a_j}2^{12-j}$, agreeing with all
listed coefficients. All source coefficients are even; the displayed constants
therefore fix the same native source bits for every integer $t\ge0$.

The first wrong source bits are indeed 2, 9 and 2 for $V_0,V_E,V_L$.
In the early-failure cases the same even state at boundary 2 is assigned the
odd branch. After the early repair, the native path agrees with $V$ through
boundary 9, where the unrepaired word assigns an even branch to an odd state.
The paired word is native throughout.

All nonempty prefix coefficients of $V$ exceed one, so every proper phase
from a positive entrance exceeds that entrance. The table also proves this
uniformly on the entire native cylinder. The exact peak is at boundary 10,
where the last two even branches leave a value four times the endpoint.
To check that no earlier peak is larger, write
$V=11\,0\,1111\,0\,11\,00$. If the first odd-run peak is $P_1$, the next
two peaks are

```math
P_2=\frac{81P_1+130}{32}>P_1,\qquad
P_3=\frac{9P_2+10}{8}>P_2.
```

Thus $P_3=4T_V(x)$ is the maximum for positive inputs. In particular the
minimum and peak in the native family are $x_t$ and $4y_t$.

Since $x_t\equiv t+2\pmod3$, the entrance is a three-unit exactly for
$t\not\equiv1\pmod3$. The first odd branch leaves a three-unit, and every
later native branch preserves three-unit status. This verifies the source's
whole-path condition and its two explicitly displayed examples.

## 4. Repetition and its two numerical resources — ACCEPT

The reduced conjugacy follows from
$6561-4096=85\cdot29$ and $9605=85\cdot113$:

```math
29T_V(x)+113=\frac{6561}{4096}(29x+113).
```

Because $4096\equiv6561\equiv7\pmod{29}$ and $113\not\equiv0\pmod{29}$,
there is exactly one $s_r\in\{1,\ldots,28\}$ satisfying the displayed
congruence. The formulas for $x_r,y_r$ and every block endpoint $x_{r,j}$
are therefore integral and positive. Iterating the conjugacy proves
$T_{V^r}(x_r)=y_r$.

The integer-endpoint principle then forces the complete prescribed word
$V^r$ to be native. Also $0<x_r<4096^r$, and its inverse endpoint
congruence is unique modulo $4096^r$ because $6561^r$ is odd. This verifies
the complete positive lift cylinder (T22-16), not merely existence of the
displayed representatives. At $r=1$, $s_1=12$, recovering 1691 and 2711.

Every block entrance lies in the already checked one-block cylinder. The
same two local repairs therefore cooperate at each actual block entrance;
the proof does not combine unrelated endpoints. The repeated numerator
correction in (T22-17) follows from the exact concatenation formula for
equal-length, equal-weight blocks. Its contextual multipliers are positive
and shared by the $+972$ and $-512$ local changes.

For every positive input,

```math
T_V(x)-x=\frac{85(29x+113)}{4096}>0.
```

Successive block endpoints therefore increase. The prefix and peak checks
above prove that the minimum of the entire finite path is $x_{r,t}$ and
its maximum is $4y_{r,t}$. Taking $s_r\ge1$ proves both bounds in
(T22-18). The source correctly distinguishes the minimum/entrance resource
from the peak resource. They are consequences of one exact recurrence,
not two independent charges to be added.

The three-unit test for the least representative is also correct:
$x_r\equiv2(s_r+1)\pmod3$, so it fails precisely when $s_r\equiv2\pmod3$.
The lift coefficient $4096^r$ is 1 modulo 3; excluding one class of $t$
therefore makes the entire native path three-free for every $r$.

## 5. Operation-class correction and finite-path restriction — ACCEPT as incorporated

The first review identified a necessary distinction, now explicit in sections
3.1 and 3.3. Each individual operation swaps adjacent bits of unequal one-bit
weights, so it is not individually a T3 equal-signature-window exchange.
Jointly the two operations are exactly one exchange of $10$ at $[2,4)$
with $01$ at $[9,11)$; those two windows have equal length and weight.
Thus one copy uses two local adjacent bit swaps, also describable as one
equal-signature two-window exchange. Repetition uses the stated $2r$ local
swaps or $r$ such window exchanges. The source makes no unsupported
minimality claim for either operation count.

The result consequently refutes a universal assertion that opposite-sign
local repairs cannot cooperate to attain an integer connection. It does not
provide a counterexample to T3: this short connection from 1691 to 2711
does not have the specified long ONYX middle or its selected integer ends.
It also does not refute A4, Entries 1–2, or a theorem requiring active-row
counts and exact cyclic return.

In particular the path counts are $(12r,8r)$, every copy is expanding,
and $y_{r,t}>x_{r,t}$. The recurrence is along finite paths, not around a
cycle. The entrance is the minimum of this finite path; no identification
with a hypothetical surrounding cycle's global minimum is automatic.
An additional connected repayment segment would be required at the same
integer states. No such segment, full-row attachment or E64 membership is
asserted or supplied.

## 6. Strongest-prior comparison — correct distinction

The cited [OTTER17/01 section 8](../../cr17/2026-10-23-cr17-OTTER17-01-work.md#8-a1-r1--attained-integer-shadowing-when-the-original-cap-is-omitted)
was read directly at Git blob `23284045320313e952d7d736428ebd5eed491888`.
Its A1 already constructs arbitrarily many actual integer repetitions of
$11010$, with an exact least-positive entrance formula, exponential entrance
growth, and a nonclosing endpoint. Its missing cap and cyclic endpoint
equality are expressly retained. The binary-cylinder and repeated-word
conjugacy mechanisms are therefore prior; a general integer-shadowing theorem
or a generic exponential height cost is not a new contribution here.

Entry 3's distinct payload is its explicit pair of opposite-sign local edits:
both single-edit intermediates fail native admission at the same entrance,
while their combination reaches the same fixed integer exit on one complete
native path, and that local cooperation recurs with compatible integer states.
The source preserves this distinction and does not claim external novelty.

## 7. Final disposition

**ACCEPT Entry 3 at the pinned selection.** The operation-class correction is
present, the two numerical resources remain distinct, and the repeated-family
scope is finite and noncyclic. No mathematical correction to the inspected
Entry 3 remains required. The adverse conclusion is local cooperation with
explicit resource growth, not an attained escape from the reviewed long-middle
or full-cycle theorems.

This is independent semantic review, not canonical promotion or numerical
reproduction. A material mathematical change to the pinned Entry 3 needs a
delta review. The review makes no independent claim about Entry 4.
