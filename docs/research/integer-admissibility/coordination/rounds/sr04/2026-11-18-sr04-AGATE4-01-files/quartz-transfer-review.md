# Independent uptake review: QUARTZ4 sections 6–8

Date: 2026-11-18 (America/Los_Angeles).
Reviewer: `/root/witness_verifier`, noncoauthor of QUARTZ4's arguments.
Reviewed repository object: `2026-11-18-sr04-QUARTZ4-01-work.md`, Git blob
`f7837b5b2ea264c25324bc14ebdbb5a5c4f488f6`, SHA-256
`533ade1000e46018934e40000d3580ab9a10258899fdc008c77d582c3ed651d9`.
The supplied local copy has one additional terminal blank line; removing only
that transport newline reproduces the cited Git blob exactly.
Scope: semantic delta review of sections 6–8, reusing the earlier checked
finite-fiber core. No new search, trajectory computation, external theorem
certification, or external write was performed.

## Disposition

**ACCEPT Q4-C3 and the analytic statements in sections 7–8 within their
declared probability laws and interval scopes.** Normalizations, strict
inequalities, and the Fourier character signs are correct. The new identities
do not supply a mixing bound, prevalence estimate, or additional existence
result. The following scope distinctions should remain explicit in lead uptake.

## 1. Attained interval and strengthened selection bound

For $I_{\rm A}=\{B+1,\ldots,x_{\rm A}\}$, W1 supplies $p>0$.
Its native least-address status and $x_{\rm A}<2^{72}$, together with
$N\le2^{60}$ and $C=\binom{485}{306}>2^{413}$, give
```math
Np\le N\#I_{\rm A}/C<2^{-281}.
```
The retained core inequality $\mathrm{TV}\ge1-Np$ therefore yields the
strict bound $\mathrm{TV}>1-2^{-281}$ as stated. This is the posterior
versus prior law of the complete B1 **record**, under the uniform fixed-weight
word law. It is not an integer-uniform probability law and does not show
instability of every coarse statistic.

The record-selection inequality itself needs no recovery certificate.
The statement that every native source in this particular interval is a
qualifying near-return uses the inherited finite recovery certificate and
the automatic-quality interval. The source explicitly keeps that dependency
separate from W1's direct exact-quality check.

## 2. What a successful coarsening would require

If $\mathcal D_I<\ell$, at least one positive-prior-mass occupied coarse
record must have $0<p_R<2\ell$. Otherwise every record contributes absolute
error at least $\ell$. Uniformity on its $m$ distinct addresses and its
$h\ge1$ hits then gives $m>h/(2\ell)\ge1/(2\ell)$.
For $\ell\le2^{-385}$ this requires more than $2^{384}$ addresses, hence
more than $2^{324}$ fine records of size at most $2^{60}$.

These strict inequalities and the converse non-firing assertion at or below
the stated merge limit are correct. The assertion is an **existential
necessary condition on an occupied bucket**, not a requirement that every
occupied bucket be that large. It is not sufficient for a successful bound.
It counts support, not operations, memory, proof length, or runtime, and
applies only to the specified two-sided common-reference absolute-error
certificate. A one-sided lower bound or signed aggregation is not ruled out.

## 3. Restricted and full populations

For the binary-exponent family, the source correctly pays terminal oddness
with an ordinary grid of size $2^{486}$. Distinct exponent words have distinct
native addresses there. With $F_{12}=\binom{306}{127}\le2^{306}$ and
$0<\#I\le2^{100}$, $F_{12}\ell_{12}\le2^{-80}$.
A hit therefore has $p_{12}/\ell_{12}\ge2^{80}$; no hit has exactly the
baseline absolute discrepancy. In either case even the fully aggregated
two-sided uniform-grid error cannot be smaller than its main term.
This permits hits and does not exclude that grammar. Earlier odd-grid
normalization wording is correctly repaired in section 6.1.

For the full word population the displayed contrast is valid. In the nominal
length-$2^{100}$ interval, $C\ell>2^{28}$. For the attained interval
$I_* =\{B+1,\ldots,2^{80}-1\}$, the inherited row inequality gives
$X_0>2^{80}$, and $\#I_*>2^{79}$ gives $C\ell>2^7$.
Thus the particular probability-quantum obstruction does not prevent full
aggregation in that actual target subclass. This is compatibility with a
relative-count estimate, not a proof of such an estimate or of uniformity.

## 4. Exact fixed-count Fourier transfer

The affine inverse
```math
r(UV)\equiv3^{-a}(2^kr(V)-\rho(U))\pmod{2^n}
```
is correct, and its reduction modulo $2^k$ already enforces the native
prefix cylinder. Applying the character splits it into the prefix phase
at modulus $2^n$ and the tail character at modulus $2^m$ with argument
$t3^{-a}$. Conditional on prefix weight $a$, the two fixed-weight word
pieces are independent and uniform. Their probabilities are exactly
```math
\binom ka\binom m{u-a}/\binom nu.
```
This proves (Q4.27), including its normalization and allowed weight range.
Across the mixture, the same $a$ changes both the multiplier and the tail
weight. Replacing these weight-dependent tail laws with one independent tail
would require an additional transfer argument. No such argument is supplied
by the identity itself.

The Fourier inversion formula (Q4.28) also has the correct normalization
$2^{-n}$ and opposite signs in the interval transform and address character.
The zero-frequency term is exactly $\#I/2^n$; the remaining signed complex
sum is real in aggregate and equals the occupancy correction.

The exact low-conductor vanishing statement is scoped to
$I=\{0,\ldots,2^h-1\}$: every nontrivial character of conductor at most
$2^h$ sums to zero over this interval, leaving only larger conductors in
its correction term. It is not an exact vanishing assertion for arbitrary
intervals such as $I_{\rm A}$. Nor does it rule out proving a separate
structural transfer from low-conductor information to high-conductor terms.
The source's dependence and no-mixing-estimate qualifications are important.

## 5. Scientific consequence and proposed lead uptake

The strengthened selection bound joins the earlier method limit to an actual
occupied target interval. The aggregation comparison identifies which support
obstruction survives complete averaging in two different native populations.
The Fourier identity retains the correct fixed-count dependence and specifies
the signed quantity still requiring a genuine estimate. These are finite
explanations and scoped method boundaries; no new source count beyond the
already known positivity, density, optimum, or universal rarity is established.

Suggested concise lead wording:

> QUARTZ4's updated sections 6–8, blob
> `f7837b5b2ea264c25324bc14ebdbb5a5c4f488f6`, are independently accepted
> here as finite probability and Fourier statements in their declared laws.
> On the attained interval $(B,x_{\rm A}]$, the uniform fixed-weight word law
> has posterior B1-record total variation greater than $1-2^{-281}$ from its
> prior. Automatic quality for all native hits in that interval retains the
> inherited recovery-certificate dependency; W1 itself was checked directly.
> Near-total record selection therefore coexists with an actual native return.
>
> For the specified absolute-discrepancy architecture, successful coarsening
> would require an occupied bucket with more than $2^{384}$ addresses, merging
> more than $2^{324}$ fine records at the $\ell\le2^{-385}$ scale. This is
> necessary support, not a complexity bound or a sufficient construction.
> Even complete aggregation retains a probability-quantum obstruction for
> the restricted binary-exponent family; the full fixed-count population has
> no such granularity obstruction on the exhibited occupied interval. No
> global relative-count estimate has been proved.
>
> The exact fixed-count transfer keeps hypergeometric weight strata, complex
> prefix phases, and their weight-dependent tail laws. Its Fourier inversion
> is correctly normalized. For an initial interval of length $2^h$, only
> conductors larger than $2^h$ occur in the occupancy correction. This scoped
> identity neither extends that exact vanishing to arbitrary intervals nor
> supplies a bound on the remaining signed terms. Prevalence remains open.
