# FUJI2/12 bounded fixed-expression check for an explicit ZR2 density floor

Preregistered: 2026-10-18, America/Los_Angeles.

Purpose: evaluate one fixed elementary perturbation inequality derived from
the cleaned-bridge argument in FUJI2/12. This is not a Collatz-row, word,
cycle, or modulus search.

## Fixed constants

\[
\alpha=\log_2(3/2),\qquad
\Lambda_*=\frac{1001}{1000},\qquad
\delta_*=\frac9{200},
\]
\[
\lambda
=
\frac{36\log(20/19)}{(\log 2)^2}.
\]

Pin
\[
s=10^{-7},
\qquad
\epsilon=\frac1{16000}.
\]

The conservative physical-corruption bounds in FUJI2/12 are
\[
|B|\le6S_{\rm bad},
\qquad
|B^+|\le8S_{\rm bad}.
\]
Thus the asymptotic discarded-start fraction is bounded by
\[
\theta
=
\frac{(8+6/\epsilon)s}{1+\alpha}.
\]

Use the binary entropy
\[
H_2(\epsilon)
=
-\epsilon\log_2\epsilon
-(1-\epsilon)\log_2(1-\epsilon).
\]

The fixed sufficient upper expression is
\[
R
=
H_2(\epsilon)
+
\frac{(1-\alpha)\log_2(5/4)}{1+\alpha}
+
\frac{\lambda\Lambda_*\delta_*}
{(1+\alpha)(1-\theta)}.
\]

Discriminator:
\[
R<\frac{25}{128}.
\]

If strict, the candidate robustness proof gives an explicit eventual
necessary bad-support density
\[
S_{\rm bad}/u>10^{-7}
\]
for every scoped full-\(D\), \(\delta\le9/200\) target, after the usual
"sufficiently large" threshold. If nonstrict, record failure and do not
search other \(s,\epsilon\) pairs without a new preregistration.

## Command and limits

Use Python standard-library math only, evaluating exactly this one pair.
No grids, optimization, randomness, row generation, package installation,
network access, or parameter adjustment.

Report \(\alpha,\lambda,\theta,H_2(\epsilon),R,25/128-R\).


## Outcome

Executed exactly the one preregistered standard-library expression. No grid,
optimization, row generation, word generation, randomness, or parameter change
was used.

Computed values:
\[
\alpha
=
0.5849625007211562,
\]
\[
\lambda
=
3.843369787386118,
\]
\[
\theta
=
0.006057430378088848,
\]
\[
H_2(1/16000)
=
0.0009630271400244338.
\]

The fixed perturbation upper is
\[
\boxed{
R
=
0.1951580977658677,
}
\]
while
\[
\frac{25}{128}
=
0.1953125.
\]
Therefore
\[
\boxed{
\frac{25}{128}-R
=
0.0001544022341322948
>0.
}
\]

The preregistered discriminator succeeds. The only candidate consequence
licensed by this run is the pinned density statement \(S_{\rm bad}/u>10^{-7}\)
eventually in the theorem's stated scope. The decimal evaluation remains
supporting evidence until independently audited; no larger density or altered
\(\epsilon\) is inferred.
