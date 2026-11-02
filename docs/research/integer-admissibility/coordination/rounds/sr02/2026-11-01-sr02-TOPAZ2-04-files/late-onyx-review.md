# Independent analytic review of ONYX2/05 Entries1–3

Reviewer: TOPAZ2 root, 2026-11-01; noncoauthor of the reviewed result.
Actual source: [ONYX2/05](../2026-11-01-sr02-ONYX2-05-work.md),
Git blob `bb8ef74c5c009385547d7d93fd7085e656cc3fbf`.
No research execution, parameter grid, native trajectory replay, formal
check or external numerical-license certification was performed.

## Verdict

**ACCEPT O5.1–O5.8 and O5.10–O5.11 at their exact stated scopes.
ACCEPT O5.9 conditional on the explicitly licensed short-horizon
theorem it invokes.** The direct affine proof suffices for Entry1;
this review does not independently certify the external paper's other
theorems or computations. No future numerical grid or all-time trace
not present in this working revision is covered.

The most relevant uptake for TOPAZ2/04 is the all-word full-cylinder
shortage: the same-word native lifts of our rational control are a
special case of this broader prior-derived diagnostic. Their exact
fixed-word shortfall remains informative, but is not an independent
general obstruction.

## 1. Uniform all-word correction normalization

For each odd position `p_t<=n-u+t`, summation gives

```math
rho(W)<=2^{n-u}(3^u-2^u).
```

Dividing by `3^u X`, rather than only by `2^n`, gives exactly
O5.2's product bound. At `X>=2^n`, the additive ratio inside that
logarithm is strictly below `2^(-u)`, so both

```math
S_W(X)<2^{-u},\qquad \exp(S_W(X))<1+2^{-u}
```

follow. The second statement follows from O5.2 itself, not from the
incorrect inference `S<t => exp(S)<1+t`.

With the supplied row inequality `eta>1/1000`,
`E>eta/(1+eta)>1/1001`. Since `2^6597>2000`,

```math
Y/X<(1+1/2000)/(1+1/1000)=2001/2002.
```

Thus O5.4's signed endpoint gap is correct. It concerns this selected
row endpoint and cannot be changed into a bound on the closest point
over other times. Solving the same product inequality for an entrance
cap gives O5.5. Only the least positive cylinder representative below
`2^n` remains potentially able to supply the full demand. Admission of
that representative is not closure.

## 2. Complete native descent–rise–descent parametrization

In O5.6, `q=(t*2^c+1)/3^b` is odd, and
`V+1=2^b q`. For `0<=j<b`,

```math
R_j+1=3^j2^{b-j}q
```

is even, so `R_j` is odd. At j=b its value is `t*2^c`, which is even.
The initial even run has exactly length a because V is odd; the final
even run has exactly length c because t is odd. Every join is therefore
the same numerical state and all branches are native.

Conversely the displayed shape determines that same q and divisibility
condition, so this is the complete declared three-run class. The
source's restriction `V>1` keeps the intended strictly increasing odd
rise and avoids the trivial endpoint. The stated core minimum and peak,
and their extensions using the supplied terminal future, follow from
the three monotone pieces.

The fixed-terminal admissible c statement uses the standard exact order
of 2 modulo `3^b`, namely `2*3^(b-1)`. It gives one residue class for a
three-unit t, but no uniform lower bound on its least positive c like
the old t=1 special case. The source correctly withholds such a bound.

## 3. Five candidates and the entire later future

Under `X>2M`, an incumbent with error at most X/2 always exists. For
a>=1 it is the first halving. For a=0 the odd rise ends above X and
the following dyadic descent reaches `t<X/2`; at the first crossing
of X that descent contains a value in `(X/2,X]`.

All later terminal-future values are at most `M<X/2`, and hence have
strictly larger error than this incumbent. This is the indispensable
all-future guard. A bounded trace not containing the entire supplied
future would not justify it.

Within each monotone piece, the nearest value is one of the two
bracketing values, clipped to the available endpoints. The initial
descent contributes only its first halving. The time-zero value is
excluded when a=0. Duplicates at a join may be removed, and ties are
resolved by the earliest time. These observations prove the stated
at-most-five-candidate rule. A guarded exact return is impossible
because its continued orbit would put X in the supplied terminal
future, contradicting `M<X/2`.

## 4. Closest-time bound and the conditional precision consequence

The winning value satisfies `Y_*>=X/2`. If it is on the rise, then
`R_j+1>X/2` gives

```math
a<(log_2 3-1)j+1+log_2(1+1/V)
 <(log_2 3-1)j+2.
```

If it is on the final descent, `P/Y_*` gives the same upper bound
after adding the elapsed rising and descent times. Along with a
first-halving winner, every case gives

```math
k_*<(log_2 3)b+2
 <=(log_2 3)log_2(X+1)+2.
```

Because `log_2 3<2`, this is below `floor(2 log_2 X)` eventually.
Only AFTER locating the all-time minimizer in that horizon may the
short-horizon lower error bound be applied. The source makes that
quantifier order correctly and does not reverse `E_L>=E_*`.

The resulting uniform precision limit and rate inherit the precise
logarithmic-form license of the chosen short-horizon theorem. This
review accepts the implication, not a fresh certification of an
unevaluated external constant or a finite-row numerical onset.

## 5. Correction and fixed-row transfer

Only the odd rise contributes positive correction. Its exact product
is `log(1+(1-(2/3)^b)/V)<1/V`. Initial and terminal halvings add none.
With the SR02 counts in this same core, `b=6597` and
`V>=2^b-1`, so the correction is far below the fixed demand. The
source correctly refuses to borrow correction from a later terminal
tail while keeping the core's original word, counts and endpoint.

This result does not prohibit many-rise recoveries, native cycles,
or all starts with arbitrary futures. The new constructive assembly
is the complete arbitrary-terminal class and exact minimizer/time
rule. The affine maximum, odd-run correction, finite-dictionary
comparison and short-horizon implication remain inherited at their
respective scopes.

**Disposition:** scoped analytic acceptance offered; no numerical
grid, new high-precision family, unrestricted all-time bound, or
full-row exclusion is certified here.
