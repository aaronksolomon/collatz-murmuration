# AGATE4 independent review — ONYX4 determinant-one geometry

Date: 2026-11-18, America/Los_Angeles.
Reviewer: `/root/independent_native_route`, internal analytical reviewer
for AGATE4. The reviewer did not coauthor ONYX4 Entry 4.
Status: **ACCEPT G1–G3 with their printed hypotheses and scope.**
This is an independent semantic review and fixed-arithmetic check, not
canonical adoption or a new search.

Object: [ONYX4/01, Entry 4](../2026-11-18-sr04-ONYX4-01-work.md),
Git blob `535b50b1fa12d865b62527fcdaedfce902d372b4`.
The full supplied file was read, including prior comparison and both guard
counterexamples. The blob was also retrieved directly. The local materialized
copy had one extra terminal newline; removing that newline gives the exact
stated Git blob, so no mathematical source discrepancy is present.

## 1. Proof correctness

### G1: accept

Under

```math
p/q<\lambda=\log_2 3<n/u,\qquad qn-pu=1,
\qquad 0<y=T^n(x)<x,
```

set $\eta=q\lambda-p$. The proof correctly obtains
$0<\eta<1/u$.

For a nonempty proper prefix with $a_j$ odd sources and
$\delta_j=qj-pa_j$, the exact exponent relation is

```math
\lambda a_j-j=\frac{\eta a_j-\delta_j}{q}.
```

If $\delta_j\le0$, then $a_j>0$ and this exponent is positive, so affine
positivity yields $x_j>x$.

If $\delta_j\ge1$, then $\eta a_j\le\eta u<1$ makes the prefix contract.
The *actual complementary suffix*, ending at the specified $y$, has
determinant $1-\delta_j\le0$ and positive odd count. Its coefficient expands
strictly. Hence $y>x_j$, giving $x_j<y<x$.

The integer cases $\delta_j\le0$ and $\delta_j\ge1$ exhaust the proper
boundaries, proving both displayed equivalences. The full endpoint has
determinant one and descends by hypothesis, so the first numerical descent
is exactly the first coefficient contraction, including the possibility
that both occur first at $n$.

No hidden minimum-rooted, first-descent-at-$n$, cyclic-closure, convergence,
or integer-specific admission assumption is used. The extension to positive
prescribed affine branch paths with integer counts is correctly scoped.

### G2: accept

The guard $q\le u$ is genuinely used and must remain.

For an expanding proper prefix with $\delta_j=0$, coprimality of $p,q$
gives $(j,a_j)=(kp,kq)$ for $k\ge1$, so its coefficient is at least
$c=3^q/2^p$.

For $\delta_j\le-1$,

```math
\lambda a_j-j\ge1/q\ge1/u>\eta=\log_2 c.
```

Thus every proper state above $x$ lies at least at $cx$.
The full positive affine offset gives $E=x-y<gx$, where
$g=1-3^u/2^n$.
Consequently the printed guard $c-1\ge g$ implies that every proper state
above $x$ has miss strictly greater than $E$. Every proper state below $y$
also has miss strictly greater than $E$.
G1 exhausts the proper states, so the selected endpoint is the unique closest
return through time $n$.

The non-strict hypothesis $c-1\ge g$ correctly yields a strict conclusion
because $E<gx$ is strict. The interval-avoidance statement alone would not
suffice; the source explicitly retains the required extra gap.

### G3: accept

For $(n,u,p,q)=(485,306,84,53)$ the fixed hypotheses reduce to integer
arithmetic:

```math
53\cdot485-84\cdot306=1,\quad
2^{84}<3^{53},\quad 3^{306}<2^{485},\quad53\le306.
```

The additional coefficient-gap condition is exactly

```math
2^{401}3^{53}+3^{306}-2^{486}>0.
```

These comparisons were independently checked with Python integers.
The last positive difference is

```math
106748538078084220200824133475675826556043930684944649825631520618514087713767983280461728414965752017887701770780496325476638622644980178057161.
```

Therefore G3 holds for **every actual descending 485/306 path**.
For $x>2$, the endpoint's quality equals the maximum quality among times
$1,\ldots,485$, with unique minimizing miss at step 485.

## 2. Adverse checks and scope

Both supplied control paths were independently replayed as fixed examples:

| Control | Exact check | Disposition |
|---|---|---|
| $75,113,170,85,128,64$ | Native $(5,3)$ path, determinant one with $(p,q)=(3,2)$; time-three miss $10$, endpoint miss $11$; $c-1=1/8<5/32=g$ | Confirms the quantitative gap cannot simply be omitted from the general claim. |
| $13,20,10,5,8$ | Native $(4,2)$ path, determinant two with $(p,q)=(1,1)$; proper state $10\in(8,13)$ | Confirms interval avoidance cannot simply be extended beyond the unit determinant. |

The fixed check tested no new entrance family and made no exhaustive claim.
The first arithmetic command had a local syntax error before execution;
the corrected command completed the printed comparisons and controls.
No research search or external computation was run.

Necessary scope remains:

- The selected endpoint must descend: $0<y<x$.
- The neighbor bracket and unit determinant are retained for G1.
- Both $q\le u$ and $c-1\ge g$ are retained for the general G2.
- The fixed 485/306 specialization pays those guards by exact powers.
- The result concerns times through 485, not all future times.
- No native existence or ordinary entrance-size distribution follows.
- The larger determinant-two SR row does not inherit this conclusion merely
  from similar count geometry.
- The proof is not an additional integer-specific admission obstruction.

## 3. Dependence and consequence versus AGATE4

The strongest directly inspected priors are
[SRSM-R1](../../../../direct-exclusion/actual-orbit-packing/results/SR01-small-row-results.md#srsm-r1)
and
[SRNP-R1](../../../../direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md#srnp-r1).
They already contain the integer determinant-budget argument and its
minimum-rooted cyclic consequences.
ONYX4 correctly supplies the open descending-path attachment rather than
silently transferring the cyclic minimum hypothesis.
G2 adds the quantitative coefficient gap needed to identify the bounded-window
minimizer.

**Scientific-consequence disposition: retain and use.**
This is a finite open-path corollary/application of the inherited determinant
geometry. The new prediction is the exact avoidance of $[y,x]$, equality of
numerical descent and coefficient crossing, and the common closest-return time
for descending paths with quite different shapes.
Repository inspection supports that scoped consequence; this review does not
establish external novelty.

### Absorption of AGATE4 PL.13

AGATE4's saved W1 check found every proper prefix coefficient expanding and
first coefficient contraction at 485.
Given G1 and W1's independently established first numerical descent at 485,
that fact is now a **direct corollary**.
Retain the 485 exact prefix-power comparisons as redundant fixed-object
validation, not as a separate scientific mechanism or proof debt.

The first-descent lift transfer is likewise covered more generally.
For a fixed descending native word, every positive lift remains descending:
$E_k=E+k(2^n-3^u)>0$.
G1 then makes every lift's first numerical descent equal the same
word-determined first coefficient-crossing time.
For W1 this time is 485; for the ONYX4 word it is 479.

G3 also implies that every one of AGATE4's five descending plateau variants
has its own selected endpoint uniquely closest within its own 485-step window.
It does not make their first descent occur at 485.
The valuation-duration and endpoint-attached suffix-rotation mechanism remains
a distinct contribution; G1–G3 do not determine the maximal same-count plateau
length or pay its $2$-adic and $3$-adic attachment budgets.

## 4. Exact adoption text for the lead consequence map

> **Accept ONYX4/01 Entry 4, G1–G3**, source blob
> `535b50b1fa12d865b62527fcdaedfce902d372b4`, after independent
> noncoauthor semantic review and exact row-power checks. For every actual
> descending 485/306 path, every proper state lies either above the entrance
> or below the selected endpoint; first numerical descent equals first
> coefficient contraction; and the selected endpoint at step 485 is the
> unique closest return among times 1 through 485. This is an open-path
> finite corollary/application of inherited determinant-one geometry, with
> an additional proved coefficient-gap comparison. It supplies neither
> native existence, an entrance-size law, an all-time closest-return claim,
> nor a new integer-specific admission loss. Absorb AGATE4 PL.13 and its
> first-descent lift consequence into this stronger prior; retain their
> saved arithmetic as validation. Keep the endpoint-attached valuation
> plateau law as the separate AGATE4 delta.

No correction to the mathematical statement or proof is required.

