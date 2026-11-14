# T3REV1 — Wave-3 QH bootstrap, minimum and canonical cut review

Reviewer: **T3REV1**, independent nonauthor.
Status: **frozen review of the published Entries 4–6 and the specified
opening/Entry-7 assembly**.
Review method: analytic proof and consequence checking, source inspection,
content comparison and hash verification. No numerical research, formal
run, new construction, repository edit or board edit was performed.

## 1. Exact target, verdict and review boundary

| Item | Exact pin |
|---|---|
| Work | TOPAZ3/03 through Entry 7 |
| Repository path | docs/research/integer-admissibility/coordination/rounds/sr03/2026-11-13-sr03-TOPAZ3-03-work.md |
| SHA-256 | 8995ca47f848859274240cd25767c0a8011d7d9dcf7e97a2d004b0d69fcda176 |
| Git blob | dcf6b7051da0f39835cac7e138e6a2b681a04076 |
| Publication commit supplied by owner | d701b58ec469b11ac891a8d81b811c179ec9c3e0 |

The local SHA-256 and Git blob match the requested target.
I compared the earlier remote blob
d4862fff831479b6be4d00384b9638b3c71910f3 with this actual text:
Entries 1–3 are byte-preserved.

**Proof verdict: ACCEPT the finite inequalities and asymptotic
implications in Entries 4–6.** No failing inequality or missing
arithmetic premise was found.

**Scope verdict: RESTRICT two pieces of wording.**

1. In §5.1, eliminating the minimum returns precisely \(\Gamma\)
   over the displayed continuous relaxation \(J/P\le s\le J\).
   Native positive integers also satisfy \(s=h_m\ge1\). When
   \(J/P<1\), this is not the exact native optimization. The actual
   refinement (M2), its comparison with \(\Gamma\), and (M4) remain valid.
2. In §5.3, if the final observed odd block is truncated and \(t=0\),
   its exit \(p=y\) need not be a forward peak. Formula (M5) remains
   valid for that last observed odd-block exit. Calling \(p\) a peak
   requires that the odd block be complete, in particular when actual
   halvings follow it.

These qualifications concern interpretation, not a failed bound.
The owner acknowledged the first and intends an append-only
clarification. No future clarification or localization/phase candidate
receives a verdict in this receipt.

**Consequence verdict: ACCEPT at the scopes in §6.** The QH bootstrap
removes a supplied-time hypothesis from an accepted consumer. The
minimum-dependent bound retains additional actual-path information.
The canonical cut localizes the product/weighted burden, and under
the specified time comparison it localizes required correction.
None establishes an unrestricted upper complexity law, locates the
minimum under the weaker correction-only threshold, or supplies a
precise-return construction, cycle exclusion or convergence result.

| Claim group | Verdict |
|---|---|
| (Q2)–(Q5), fixed-dictionary no-time bootstrap | ACCEPT; fixed dictionary, actual endpoint guards and inherited QH stopping scope retained |
| (M1)–(M4), actual minimum and positive-part constraint | ACCEPT; continuous-relaxation qualification above |
| (M5) and earlier-global-peak counterexample (M6) | ACCEPT; last-exit/actual-peak terminology qualified above |
| (K1)–(K6), first one-bit-margin cut, all-phase floor and lift index | ACCEPT |
| (K7)–(K8), split-block product, weighted burden and tail correction | ACCEPT |
| (K9) and separate minimum-location threshold | ACCEPT at their distinct stated hypotheses |
| Changed opening and Entry 7 receipt assembly | ACCEPT; earlier proof/status cutoff and new pending candidates are distinguished |

## 2. Dependencies and source verification

The previous proof receipt remains frozen:
```
tmp/topaz-wave3-potential-review.md
SHA-256 2e1b2376610892df2817de1040f9efdf0072ff690ea9905a266d8bbf4d92f05a
```

The current review reuses only its accepted mathematical claims and
the previously inspected intake:

| Source | Pin and exact use |
|---|---|
| SRRP | f36eecf763d32991081097ee330fc9e7aaafc5e5; common precision context, logarithmic separation, R1–R4, R5 endpoint guards, R6.1 time envelope, R7 contracting-dictionary floor |
| AGATE/02 | 062ff6ed5eb4b3466217e134bdeaa35f4fb4a3cc; Entries 13–14, especially (A3.W2.37) and the accepted narrow fixed-dictionary integer QH premise |
| ONYX/02 | 549638de0a944569da725c28a5a7045908b5e40a; accepted finite gate, already accounted for in the previous receipt |
| TOPAZ/03 Entries 2–3 | d4862fff831479b6be4d00384b9638b3c71910f3, accepted at the exact previous receipt cutoff |
| TOPAZ/02 collapsed control | Reused exact native control, not a new construction |

I re-read the actual SRRP fragment/time guards and AGATE
(A3.W2.35)–(A3.W2.37), including the last-odd-source endpoint,
\(2q-1\) parsing and represented-cycle stopping guard.
AGATE Entry 13's historical HOLD is superseded by Entry 14;
no adaptive or rational-denominator extension is imported.

I also checked the cited
[paper 15, version 2](https://rstation.ai/problems/collatz/papers/15).
Its “Statement and conventions” uses stopped positive integer
prefixes, phase-flexible exponent pieces and free one-gaps.
Corollary 4 states a cyclic cost floor of order
\(\ln t\,\ln\ln t\) in the odd period \(t\), outside the fixed
represented-cycle set. This supports the submitted decision not
to promote the weaker cycle projection as a new cycle record.
This is statement/scope verification, not a new certification of
the paper's broad adaptive or rational proofs.

## 3. Entry 4: no-time QH bootstrap

### 3.1 Endpoint and dictionary guards are paid

For a fixed finite dictionary, all constants in SRRP-R5/R6.1 are
fixed. The supplied precision predicate implies \(y/x\to1\).
Thus the original-source guard \(x>2B_0\) and near-endpoint guard
\(E_n<x/2\) hold eventually. They do not require every fragment
entrance or the actual path minimum to be large.

The native fragment argument excludes a vanishing affine
dividend through its actual trapping consequence: a represented
cycle would keep the later endpoint in a fixed bounded set.
It does not assume that all nontrivial cycles are absent.

For positive maximal drift, taking logarithms of SRRP-R6.1
gives (Q2), with a fixed additive constant. The minimum fragment
count is a legitimate choice because an admissible decomposition
of that finite count exists. Infinite count is treated separately.

The accepted AGATE consumer (Q3) uses the actual R4 low odd
source, then the actual last odd source before the selected
endpoint. The latter is at least \((2y-1)/3\), hence grows with
\(x\). Replacing it by the odd part of \(y\) would not justify
this step; the submitted proof correctly does not do that.
The fixed induced exponent dictionary, \(k\le2q-1\) conversion,
and bounded represented-cycle stopping set are preserved.

### 3.2 The bootstrap is not circular

Let \(H=\ln x\), \(L=\ln H\).
On the only nontrivial count branch, \(q\le L^2\), the elementary
time envelope proves
\[
\ln(n+2)=O_{\mathscr D}(L^2)=o(H).
\]
Therefore the supplied-time hypothesis of (Q3) has already
been established before that inequality is used.

Taking the logarithm of (Q3) leaves
\[
L\le C_1q/\ln(q+2)+O_{\mathscr D}(\ln L).
\]
The error is \(o(L)\), so inversion gives both forms of (Q4).
On the other branch, \(q>L^2\), both lower bounds are automatic.
The function \(t/\ln(t+2)\) is increasing for \(t\ge0\), as used
in the text.

No family-dependent dictionary, uniform-in-dimension Evertse
claim or unproved time hypothesis enters the argument.
The precision exponent and adopted separation data remain fixed.

Every nonempty binary period has nonzero drift. Hence the
remaining dictionary case is the all-contracting branch,
where the already adopted \(\Omega(\ln x)\) floor is stronger.
For \(\{0,1\}\), at most \(2r+1\) constant-bit fragments cover
a word with \(r\) observed odd blocks, including arbitrary
initial and final even strings. This proves (Q5).

## 4. Entry 5: the minimum-dependent correction bound

### 4.1 Monotone potential and exact minimum cut

The logarithm bases in (M1) are consistent:
\[
\kappa(h_m)=\frac{h_m\ln2}{2^{h_m}-1}
=\frac{\ln(m+1)}m.
\]
The function \(\kappa\) is decreasing and positive.
Consequently
\(F(h)=g(h)+\kappa_m\ln h\) is nondecreasing for
\(h\ge h_m\).

For each actual odd step the correction identity (M3) is exact.
Before an occurrence of the minimum, the odd \(F\)-increments
are nonnegative, so their correction is at most
\(\kappa_m\ln P_{\rm pre}\).
On the minimum-to-end tail, every even \(F\)-increment is
nonpositive. The sum of odd increments is therefore at least
\(F(J)-F(h_m)\).

Adding these statements and using exact cut factorization
proves (M2). Any occurrence of the global minimum may be used.
Initial halvings, final halvings, truncated odd blocks and
multiple occurrences of the minimum cause no exception.

The minimum-to-end product is at most \(P\), so
\(J\le Ph_m\) and \(V\ge0\).
Also \(m\le y\), hence \(h_m\le J\).
The all-even case gives \(h_m=J\), \(P=1\) and equality zero.

### 4.2 Comparison with Gamma and the native-range qualification

For the submitted one-variable expression
\[
B(s)=g(s)-g(J)+\kappa(s)\ln(Ps/J),
\]
the cancellation of \(g'(s)\) with the derivative of \(\ln s\)
leaves exactly
\[
B'(s)=\kappa'(s)\ln(Ps/J).
\]
It is nonpositive on \(J/P\le s\le J\). Thus the actual
minimum-dependent bound is at most \(B(J/P)=\Gamma(P,y)\).

This proves the claimed refinement. The precise interpretation
of the optimization sentence is the continuous relaxation:
if \(J/P<1\), the maximizing relaxed value lies below every
positive integer state's shifted height. No exact native
attainment or native optimization should be inferred from
that sentence. This qualification does not weaken (M2).

### 4.3 Positive parts and cycle statements

The defect identity and \(\eta\le1/2\) give
\(\mathcal C\ge D=d-2\eta\), possibly with \(D\le0\).
Combining this with (M2) and the separate fact \(V\ge0\)
gives the first positive-part bound in (M4).
Using \(g(h_m)\le1/m\) and \(g(J)\ge0\) gives the second.

Thus the positive-part notation is essential: the statement
does not require \(D>0\), but a positive lower constraint
needs the numerator of the relevant positive part to be
positive. No obstruction is obtained from a negative budget.

For a full cycle rooted at its actual minimum,
\(J=h_m\) and \(\mathcal C=\mathcal L>0\), so the displayed
cycle inequality follows directly from (M2).
Both the odd-step product and the correction are invariant
under rotation of the full cycle, including a rotation
through the interior of an odd block. This is a conditional
shape constraint, not a cycle exclusion or a new separation
estimate.

### 4.4 Last exit and the earlier-global-peak counterexample

The final \(t\) halvings preserve \(P\) and \(\mathcal C\).
Applying (P7)/(P8) to the prefix ending at their actual
entrance gives (M5), including the factor \(2^{-t}\).
The finite defect gate still refers to the original return
and its defect; it is not silently replaced by a different
prefix defect.

If \(t=0\) and the final observed odd block is truncated,
the entrance of this empty halving suffix is simply \(p=y\);
it need not be a peak. The formula remains valid, while
“actual last peak” requires the completeness qualification
in §1.

The submitted control (M6) is exact.
For \(c=6j+3\), \(q=(2^c+1)/9\) is a positive odd integer.
The start \(4q-1\) has exactly two odd steps to \(2^c\),
then exactly \(c\) halvings to 1, followed by \(1\to2\).
Its last peak is 2, while its earlier global peak is \(2^c\).
The initial two-step product tends to one, and the final
\(1\to2\) product is \(\lambda\); the correction has the
fixed positive contribution \(\ln(4/3)\).
The proposed substitution of the earlier global peak into
\(\Gamma\) would therefore tend to zero and fail.

This is a compact falsification of that substitution,
not a precise-return family or a hard cycle adversary.

## 5. Entry 6: the canonical terminal cut

### 5.1 Existence, crossing and arbitrary phases

The increments (K2) follow exactly from the shortcut map.
They are positive and bounded above by \(\lambda\).
Since \(G_0<1\), \(G_n=J>1+\lambda\), the first crossing
exists strictly inside the path and satisfies
\[
0<k<n,\qquad 1\le G_k<1+\lambda.
\]
This is the first crossing of the specified one-bit margin,
not the first time the actual source is a positive cylinder
lift.

For every later time, \(G_t\ge1\), so the remaining duration
is at most its entrance height. Leading even steps can be
removed in the product-bound proof because they increase
the remaining-height surplus. Removing trailing even steps
only shortens the duration and leaves the product unchanged.
The remaining observed odd blocks satisfy the same
backward induction as (S2), including a truncated last block.
If none remain, the product is one.

Thus (K3) is valid at every terminal cut, with arbitrary
initial and final phases. Actual terminal steps are retained
in the definitions of \(G,k,w,N,y\); they are removed only
inside this auxiliary proof.

### 5.2 Floor on all terminal states and remaining odd count

Summing (K2) gives
\[
J-G_t=\lambda A_t+\Delta_t,\qquad \Delta_t\ge0.
\]
The net height increase is at most \(\beta A_t\).
Together these give (K4), with the correct direction of
both inequalities. It bounds every actual terminal state,
not only the selected odd entrances.

For an even block from \(2^cz\) to \(z\), the total even
increment in \(G\) is
\[
\log_2\frac{z+1}{z+2^{-c}}
\le\log_2(1+1/z).
\]
There are at most \(A_k+1=O(J)\) such blocks, and every exit
has the floor from (K4). This proves
\(\Delta_k=O(J2^{-J/\lambda})\).
The bounded range of \(G_k\) then gives (K5).

This controls the number of terminal odd steps up to a
bounded error. It does not separately claim that the
entire terminal duration is \(O(J)\); many halvings may
still occur.

### 5.3 Actual native lift index

Since \(h(w)=N+G_k\), exponentiation gives
\[
2\le(w+1)/2^N<6.
\]
As \(N\ge1\) and \(w\) is an integer, the floor quotient
in (K6) is in \(\{1,2,3,4,5\}\).
Moreover \(w\ge2^{N+1}-1>2^N\), so the actual entrance is
indeed a nonleast positive representative of its native
length-\(N\) parity cylinder.

For a supplied power-precise family, the already adopted
SRRP-R2.3 source/time condition supplies \(G_0<1\) eventually,
and \(y\sim x\) supplies \(J>1+\lambda\).
The least full-word source and bounded positive terminal
lift are therefore on one actual trajectory.
No replacement source, odd-only inversion convention or
free choice of lift is used.

The finite quotient menu does not make the residue,
word length, native cylinder or prehistory a finite set.
No such stronger conclusion is accepted.

### 5.4 Weighted burden and correction are different localizations

Exact cut factorization gives \(P\le\lambda P_{\rm pre}\).
Thus the accepted whole-path product floor already holds
on the prefix, up to a fixed multiplicative factor.

For the terminal observed blocks, concavity gives
\[
\ln(1+\beta\alpha)\ge\alpha\ln\lambda
\quad(0\le\alpha\le1).
\]
Together with (K3), this proves
\(\sum_{\rm tail}\alpha_i\le1\).
On the prefix,
\(\sum_{\rm pre}\alpha_i\ge\ln P_{\rm pre}/\beta\),
so the weighted lower scale localizes there as stated.

If the cut splits a block, these are the fractions of
the two observed pieces with their own entrance heights.
The original unsplit fractions are not additive across
the cut. The submitted convention is necessary and correct.

Monotonicity of \(\Gamma\) in \(P\) and (K3) imply (K8).
For \(n\le x^\theta\) and
\(\nu\theta<\min(\varepsilon,1/\lambda)\), both the terminal
correction and the endpoint logarithm are \(o(d)\).
The exact identity, nonnegative correction and
\(|\mathcal L|\ge d\) then force \(\mathcal L>0\), and give
all three statements of (K9). The comparison is automatic
when \(n=x^{o(1)}\).

Locating the minimum requires an additional comparison:
the R1/R4 low-source bound is of size \(O(n^{\nu+1})\),
whereas the entire terminal suffix has the polynomial
floor from (K4). Hence the polynomial-time condition is
\((\nu+1)\theta<1/\lambda\), together with
\(\nu\theta<\varepsilon\).
The weaker condition sufficient for (K9) is not enough.

| Consequence | Sufficient hypotheses retained in this packet |
|---|---|
| Canonical cut, bounded tail product and bounded tail weighted sum | Supplied power precision; no attaining-time premise |
| Required correction lies before the cut | \(n\le x^\theta\), \(\nu\theta<\min(\varepsilon,1/\lambda)\) |
| Actual global minimum lies before the cut | \(n\le x^\theta\), \((\nu+1)\theta<1/\lambda\), \(\nu\theta<\varepsilon\) |
| Both latter conclusions | Automatically for \(n=x^{o(1)}\) under fixed positive precision |

## 6. Scientific consequence and assembly verdict

Entry 4 is a valid scope extension of the already accepted
QH consumer. It improves the unconditional expanding-dictionary
floor by the stated iterated-logarithm factor without adding
a time premise. Its arithmetic input remains inherited;
the result neither constructs nor excludes all supplied
precise returns. The all-contracting prior and the stronger
source cycle comparison are preserved.

Entry 5 adds the actual minimum to the finite correction
relation and yields a depth/variation alternative on one
path. It does not give an independent upper bound on that
variation, a sublinear occupancy theorem, or a contradiction
for arbitrary cycles. The continuous-relaxation and last-exit
qualifications above must accompany consolidation.

Entry 6 selects an actual terminal cut and places it in the
exact bounded-product regime. This is a chronological
restriction with the original source and endpoint retained.
The product and weighted burden are already paid before
that cut; correction is paid there under the separate
quantitative comparison. This is stronger information than
freely selecting a new lifted recovery.

It does not yet localize the fixed-dictionary count floor.
A bounded sum of fractions is not by itself a bound on the
number of tiny fractions. Nor does a five-value lift quotient
supply an upper description bound or a finite native phase
classification. Those proposed next candidates are outside
this review.

The changed opening accurately distinguishes the accepted
Entries 2–3 from pending Entries 4–6 and presents the next
discriminator as future work. Entry 7 accurately records the
previous verdict and its consequence restrictions. I checked
the published artifact copies:

```
2026-11-13-sr03-TOPAZ3-03-files/potential-review.md
SHA-256 2e1b2376610892df2817de1040f9efdf0072ff690ea9905a266d8bbf4d92f05a

2026-11-13-sr03-TOPAZ3-03-files/prior-audit.md
SHA-256 7f3808ea17044c0d775b1d4978ea7d1ce671101127bc7913d963d3fb085adcad
```

Both match the frozen originals. Entry 5 supplies the earlier
nonblocking positive-suffix-entrance clarification without
rewriting the accepted proof body. No verdict is silently
inherited by later mathematics, and no canonical-adoption
status is claimed.

**Final disposition:** ACCEPT the reviewed mathematics and
assembly at the exact target pin, with the two wording
restrictions and the consequence boundaries above.
Future appended qualifications or theorem candidates
require their own actual-text receipt.

