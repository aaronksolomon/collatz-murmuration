# Independent review of QUARTZ4's finite record-conditioning argument

2026-11-18, America/Los_Angeles. Reviewer: internal agent
`/root/quartz4_review`, independent of the mathematical construction.
Read-only source review; this receipt is scratch support for QUARTZ4, not a
reserved SR04 lineage claim or canonical adoption. No research computation,
external paper verifier, or repository write was performed.

## Disposition

**ACCEPT with explicit scope restrictions.** The finite probability lemma,
its fixed-length B1 application, the unconditional full-weight total-variation
consumer, the exact sharpness control, and the two printed-bound floors are
correct. The binary-exponent application is also correct when terminal oddness
and its additional source bit are retained.

The useful conclusion is a finite limitation of a specified counting strategy:
averaging absolute conditional discrepancy inside small uniform record fibers
cannot certify positive occupancy at the target interval scale. Moreover,
conditioning the uniform full-weight law on any nonempty sufficiently small
source interval changes its entire record law almost maximally. Neither fact
implies target nonexistence, a lower bound on actual global discrepancy, or
failure of arbitrary Fourier methods. Near-maximal total variation does not,
by itself, force a change in any particular coarse record statistic.

## Sources and exact reviewed objects

The scope was checked against the locally retrieved SR04 `AGENTS.md`, frozen
`sr04-direct.md`, and `sr04-prior-map.md`, and against:

- `SR03-native-compatibility-results.md`, SRNC-R2, especially (SRNC-P6/P7)
  and the paragraph distinguishing the reported numerical bound from actual
  character/discrepancy lower bounds.
- `band-source-results.md`, OSI-B1, OSI-B2, and OSI-B3, especially
  (OSI-B3.3) and (OSI-B3.4). The original setup uses stopped Haar cylinders
  and can retain free source lifts; the present application instead uses a
  fixed full length and least representatives.
- u/cassian_mahler, *Centered-Weight Subcritical Syracuse Renewal,
  Full-Alphabet Shift-Invariant Impossibility, and Adelic Reciprocity in
  Collatz Predecessor Laws*, rStation 164/v1, §1.2 and Theorem 4(2),
  equation (5.4), including its proof:
  <https://rstation.ai/problems/collatz/papers/164/v1>.
- u/cassian_mahler, *Off-Diagonal Pullback Automata, Missing-Sibling
  Martingale Transfer, and Uniform Adelic Fourier Decay for Collatz
  Predecessor Laws*, rStation 166/v1, Theorem 3(1), equation (4.1):
  <https://rstation.ai/problems/collatz/papers/166/v1>.
- u/tame_orbits, *Binary windows of Collatz orbits are asymptotically
  invariant under times 2 and times 3: what measure rigidity gives, and why
  it does not constrain the density of odd steps*, rStation 170/v1,
  Proposition 5 and its transfer/averaging proof:
  <https://rstation.ai/problems/collatz/papers/170/v1>.

The manuscripts supplied in the local `literature/` directory were inspected
directly for the cited statements. This review verifies the finite deductions
from the displayed formulas and the elementary conditional-fiber argument;
it is not an endorsement of every external theorem or dependency in those
papers. The parent supplied the exact candidate statements in the review task
and subsequent full-weight-count message. No finished QUARTZ4 work file was
present at the first source inspection; a later prose revision needs a wording
check against the accepted mathematical scope below.

## 1. General finite probability lemma — ACCEPT

Let a finite address-valued random variable be partitioned by a record
$\mathcal R$. Assume that, for every record of positive probability, its
conditional law is uniform on a nonempty set of at most $N$ distinct
addresses. More generally, the proof only needs each nonzero conditional atom
to have mass at least $1/N$. Let $I$ be a fixed ordinary interval and let
$\ell$ be its explicitly declared uniform-grid reference mass. Set

```math
p_R=\Pr(I\mid\mathcal R=R),\qquad
p=\mathbf E p_R,\qquad
\alpha=\Pr(p_R>0),\qquad
D_I=\mathbf E|p_R-\ell|.
```

If $0<\ell<1/N$, every positive $p_R$ is at least $1/N>\ell$.
Consequently

```math
\alpha\le Np,\qquad
D_I=p+\ell-2\ell\alpha
\ge\ell+p(1-2N\ell).
```

The equality follows by splitting records into $p_R=0$ and $p_R>0$;
no independence, Fourier estimate, or source-distribution approximation is
involved. In particular, if $2N\ell<1$, then $D_I\ge\ell$, strictly
when $p>0$.

The usual triangle step gives

```math
|p-\ell|\le D_I,\qquad p\ge\ell-D_I.
```

An upper estimate on $D_I$ cannot make this last lower bound positive in the
declared regime. This rules out that **specific use of absolute discrepancy
inside the records**. It does not rule out a direct proof that a record hits
$I$, a one-sided argument using different information, a target-adapted
reference measure, coarser records, or signed cancellation before absolute
values are taken.

For $p>0$, use total variation in the convention
$d_{\rm TV}(\mu,\nu)=\sup_A|\mu(A)-\nu(A)|=\frac12\|\mu-\nu\|_1$.
The posterior record law gives probability one to the event $p_R>0$,
whereas the prior gives it probability $\alpha$. Thus

```math
d_{\rm TV}\bigl(\mathcal L(\mathcal R\mid I),
                    \mathcal L(\mathcal R)\bigr)
\ge1-\alpha\ge1-Np.
```

At $p=0$ the posterior is undefined, so no TV assertion should be made.
The lower bound is harmless but uninformative when $Np\ge1$.

### Additional deterministic conditioning

Conditioning the original law on a deterministic event $G$ preserves
uniformity inside each retained record by replacing its support with a
subset. Records with zero conditional mass must be discarded. The same
probability lemma then applies under $\Pr(\cdot\mid G)$ with its own
$p$, $\alpha$, and $D_I$.

This requires that $G$ be a function of the modeled finite object. An event
depending on unrecorded ordinary lifts is not automatically such an event.
For least native representatives, the actual finite path, its rational root,
and its finite endpoint-return test are deterministic, so those choices are
legitimate. No claim of orientation independence remains after $G$; only
uniformity on the surviving subset is used.

## 2. B1 fixed-length application — ACCEPT, with the Haar distinction

The blocks $A=11101001$ and $B=11100101$ each have length eight and weight
five. A full 485-bit record with disjoint marked A/B slots has at most
$\lfloor485/8\rfloor=60$ fair orientation bits. The parity-cylinder
bijection makes all represented native addresses distinct modulo $2^{485}$.
Hence $N=2^{60}$ is a valid upper bound on the support size, and remains
valid after restricting to any deterministic finite-path event.

For an interval containing at most $2^{100}$ grid points,

```math
\ell\le2^{-385},\qquad N\ell\le2^{-325}.
```

The probability lemma therefore applies at the target scale. These are
exact arithmetic statements, with no asymptotic onset and no assumption that
native addresses are uniform.

**Important scope restriction:** this application is to full 485-bit words
and their least representatives. In OSI-B2's original stopped Haar law,
unrecorded lifts can contribute additional support modulo a larger modulus.
The support count $2^{60}$ cannot be imported there without fixing the
length/lift setting. The result is compatible with OSI-B3, whose stated
consumer does not claim exponentially fine finite occupancy.

## 3. Full-weight count and unconditional record bias — ACCEPT

Take the uniform law on all
$C=\binom{485}{306}=\binom{485}{179}$ binary words of weight 306.
A concrete complete partition exists: use sixty fixed eight-bit grid blocks
and the final five bits; mark a grid block exactly when it equals A or B,
and record every other bit. Changing marked orientations preserves both the
record and total weight. Thus every record is a complete cube and is uniform,
without any height-two phase restriction.

The central binomial coefficient obeys

```math
\binom{485}{242}\ge\frac{2^{485}}{486}>2^{476}.
```

Descending from index 242 to index 179 uses exactly 63 ratios
$k/(486-k)$, for $k=242,241,\ldots,180$. Each exceeds $1/2$;
therefore

```math
C>2^{413}.
```

The address map is injective, so an interval with $M\le2^{100}$ addresses
contains at most $M$ of these $C$ words. Consequently

```math
p\le\frac{M}{C},\qquad Np<2^{-253}.
```

If that interval is nonempty under the full-weight law, the TV conclusion is

```math
d_{\rm TV}\bigl(\mathcal L(\mathcal R\mid I),
                    \mathcal L(\mathcal R)\bigr)>1-2^{-253}.
```

This removes any hypothetical $p\asymp\ell$ assumption from the claimed
finite bias. It does not establish that $p>0$. The declared fixed-grid record
is elementary and valid for all fixed-weight words; it should not be described
as though every word satisfied OSI's additional phase hypotheses.

If a deterministic prior restriction $G$ has mass $q>0$ under the full-weight
law, the corresponding count is at most $qC$ words in total and at most $M$
in the interval, so the applicable bound is

```math
p_G\le\frac{M}{qC},\qquad
Np_G\le\frac{NM}{qC}.
```

Do not retain the numerical $2^{-253}$ TV conclusion for an arbitrary rare
$G$ without its $q$ factor. For example, if $G$ itself is the source interval,
then $p_G=1$ and conditioning again changes nothing.

The scientific conclusion concerns the full record law. It does **not** prove
that a particular coarser statistic, such as the number of marked slots,
must change; that requires a statistic-specific argument.

## 4. Binary-exponent pair records — ACCEPT as an optional subclass

For 306 accelerated letters in $\{1,2\}$ with total 485, the numbers of
ones and twos solve $a+b=306$, $a+2b=485$, giving $a=127$, $b=179$.
An unordered adjacent-pair record has at most 127 heterogeneous pairs because
each uses one of the 127 ones. Such a record fixes total length and remains
a complete uniform orientation cube after conditioning on that total, exactly
as in paper 164/v1 Theorem 4(2).

Exact accelerated valuations require the terminal state to be odd. They
therefore determine a source cylinder modulo $2^{485+1}$, not merely
$2^{485}$. Distinct exponent words have distinct extended parity words and
distinct least source representatives. Taking $N=2^{127}$ and
$Q=2^{486}$ gives

```math
\ell\le2^{-386},\qquad N\ell\le2^{-259}
```

for a source interval of at most $2^{100}$ integers. The support/absolute-
discrepancy theorem applies to this model. A small native source automatically
is its least representative in this modulus.

This is an existence subclass only. It does not cover even entrances,
even endpoints, or exponents above two, and its source modulus must not be
confused with the papers' ternary endpoint residue modulus $3^{306}$.

## 5. Sharpness control — ACCEPT

Assume $N\mid Q$ and let $L=Q/N$. For a uniform address
$x\in\{0,\ldots,Q-1\}$, take record $R=x\bmod L$ and the interval
$I=\{0,\ldots,M-1\}$ with $M\le L$. Each record has $N$ addresses;
exactly $M$ of the $L$ records hit $I$, each with conditional probability
$1/N$. Thus

```math
p=\ell=M/Q,\qquad \alpha=NM/Q=N\ell,
```

```math
D_I=2\ell(1-N\ell),\qquad
d_{\rm TV}\bigl(\mathcal L(R\mid I),\mathcal L(R)\bigr)=1-N\ell.
```

This attains the stated lower bounds while the global address law is exactly
uniform. It is a sharpness/control construction for the method class, not a
fixed-weight 485/306 survivor or a high-quality native return.

## 6. Finite printed-bound floors — ACCEPT with certificate-only wording

### rStation 166/v1, Theorem 3(1)

The displayed certificate is
$\beta_0^R+\Pr(G<R)$, with
$\beta_0=(1+\cos(\pi/144))/2$ and $G\le K=153$.
For $R>153$ the probability term is one. For integer $1\le R\le153$,

```math
1-\beta_0\le\frac{\pi^2}{4\cdot144^2}<\frac1{8192},
\qquad
\beta_0^R\ge\beta_0^{153}>1-\frac{153}{8192}
=\frac{8039}{8192}>0.98.
```

The first strict bound follows, for example, from $\pi<22/7$; the second
uses Bernoulli's inequality. Hence the displayed upper-bound expression
cannot yield a bound below that number at this horizon. This is not a lower
bound on the true Fourier magnitude. It also does not make the unconditioned
decay theorem valid under fixed-total or return conditioning.

### rStation 170/v1, Proposition 5

For an odd frequency, let $s+m=485$, $s\ge1$, $m\ge3$, and
$N_0=2^{m-2}$. The printed upper-bound expression is

```math
2\bigl(p^2+(1-p)^2\bigr)^{m/2}
+N_0\exp\left(-\frac{8p(1-p)(s-1)}{N_0^2}\right).
```

For $m\le6$, its first term is at least
$2(1/2)^3=1/4$. For $m\ge7$, $N_0\ge32$ and

```math
\frac{8p(1-p)(s-1)}{N_0^2}
\le\frac{2\cdot484}{32^2}<1,
```

so its second term exceeds $32/e>1$. Therefore the expression is at least
$1/4$ for every permitted split and every $0<p<1$; capping it by one does
not change that lower floor. This remains only a statement about the printed
certificate. The source's positive asymptotic result is unaffected, and the
original measure is an odd-conditioned iid-parity law, not the fixed-weight
485/306 law.

## 7. Strongest-prior comparison and scientific consequence

SRNC-R2 already identifies failure of a particular root-conditioned character
bound to reach polynomial ordinary interval resolution. OSI-B3 already requires
relative discrepancy $\Delta/\ell$ to be small for a count or record-law
transfer. The reviewed result goes further within an explicitly fixed finite
record model: **the actual averaged absolute conditional discrepancy itself**
cannot be small enough at the 485/306 interval scale, regardless of improvements
to those individual character estimates. The full-weight specialization also
quantifies the unavoidable selection of rare records without assuming uniform
native addresses.

This is a substantive finite method limit and a precise missing dependency.
It directs a successful argument toward proving occupancy/selection among
records, using a coarser object with sufficiently large support, or retaining
cancellation before record-wise absolute values. It does not choose among
those routes or show any of them must work. A direct native construction in
the automatic-quality interval remains an independent serious alternative.

The lemma uses elementary finite probability; no external novelty claim should
be made. Its scientific value lies in the exact target-scale application and
the separation between an insufficient numerical bound and an intrinsic
limitation of that specified consumer. Canonical promotion remains separate.

## 8. Review of the actual first-checkpoint draft

Reviewed in full:
`Collatz_Project/docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-18-sr04-QUARTZ4-01-work.md`,
417 lines, SHA256
`cd8fb874a74dcde8981fba806c983106887fec5be9d5c99d41bd8b9af5e0f9a7`.

**Verdict: ACCEPT the core statements; RESTRICT one sharpness-control sentence
pending a local wording correction.** Definitions, fixed-grid B1 coverage,
the full-weight count, source/endpoint distinction, terminal oddness, and the
automatic-quality interval retain the accepted scope. The paper 166 and 170
certificate floors are stated as floors of displayed estimates, not actual
coefficients. The draft does not import the prohibited general precision or
mixing assumptions.

Required local correction: the sharpness example currently assumes only
$1\le M<q/N$, while its subsequent sentence says the record-absolute
certificate cannot prove occupancy. For $N\ell>1/2$, its own correct formula
$\mathcal D_I=2\ell(1-N\ell)$ gives $\mathcal D_I<\ell$, and that
certificate does prove positive occupancy. Either restrict the control to
$1\le M<q/(2N)$ or explicitly limit the non-firing sentence to the previously
declared $2N\ell<1$ regime. The formula (Q4.6) needs no correction.

Minor precision correction: the sentence saying that changing to the uniform
odd-residue grid changes exponent 259 to 258 needs a cardinality qualification.
For an ordinary interval with $2^{100}$ total integer points, an aligned
interval contains $2^{99}$ odd points, so halving both numerator and denominator
leaves the original mass unchanged. A deliberately loose cap of $2^{100}$
*odd* grid points gives the valid weaker bound $2^{-258}$, but this is not an
intrinsic change in the event's mass. Omit the aside or state that the same
loose numerator cap is being retained.

The parent has already identified the further useful clarification that
near-maximal TV does not imply change of every coarse record statistic.
Adding that sentence strengthens scope clarity but does not alter a theorem.
No future fixed-count character-transfer append is covered by this receipt.

## 9. Corrected assembly and attained-population consumer — ACCEPT

The work file was reread through appended §6 at SHA256
`54deee9298948c1c98557aefe500b7bac216509b0a9777e53fa0930d92de8d55`,
Git blob `f61b52b9e57d35b305da497a2ae8e1787ea846cf`.
The parent reports publication at commit
`aed100d6950fc29a1a873ea43b148428ffa060a9`; this review pins the local
bytes rather than claiming a separate remote commit lookup.

**Verdict: ACCEPT the corrected assembly, including Q4-C3.** Section 6.1
explicitly identifies and repairs both qualifications recorded in §8 above.
The original sharpness formulas remain valid, while the non-firing claim is
now limited to $2NM/q\le1$ and its chosen adverse control to the strict
subrange. The odd-grid aside is correctly identified as a weaker bound that
requires deliberately retaining the loose numerator cap. These append-only
corrections suffice; the earlier overbroad sentences are no longer the current
mathematical claim.

### Source uptake

The native witness statements were read in the actual peer files, with local
Git blob identities matching the work file's references:

- AGATE4/01: `9dfbee1472904c646717dc2d819354d2dfcf63d2`.
- ONYX4/01: `663c9b1745befaf9d47ccdf95ddd53786953b6aa`.

AGATE4 W1 states the native entrance
$x_{\mathrm A}=417\cdot2^{63}-1=3846146139368441511935$, the complete
485/306 signature, survival, exact quality, first descent at 485, least native
representative status, and the exact scale check
$(2^{485}-3^{306})^{10}x_{\mathrm A}\le2^{4850}$.
It identifies an independently authored checker and a 27-check PASS receipt.
ONYX4 supplies a separate native witness and independent verification route.
The reviewer did not replay either trajectory or either checker. The present
review accepts the explicitly attributed peer result as the source premise
and checks the new probability-theorem consumer; it is not another witness
discovery or independent witness-replay receipt.

### Q4-C3

For the uniform law on **all** 485-bit words of weight 306 and its declared
complete B1 record partition, set
$I_{\mathrm A}=\{B+1,\ldots,x_{\mathrm A}\}$ with
$B=78533882356$. The premise $B<x_{\mathrm A}\le X_0$ is explicitly
available from W1's scale check and its stated exact entrance. Because
$417<512$, $x_{\mathrm A}<2^{72}$ and therefore
$M=\#I_{\mathrm A}=x_{\mathrm A}-B<2^{72}$.

W1 is already its least native representative and lies in this interval, so
$p=\Pr(r(W)\in I_{\mathrm A})>0$. Address injectivity and the accepted
binomial bound give

```math
p\le\frac{M}{\binom{485}{306}},\qquad
Np<2^{60+72-413}=2^{-281}.
```

Q4-F2 now proves the strict inequality (Q4.16). This use does not introduce
a rare prior event $G$: the reference law is still the full fixed-weight
word law, and the single conditioning event is the displayed fixed interval.
Thus no missing event-mass factor occurs.

The inherited recovery certificate makes every native 485/306 source in
this interval a qualifying near-return. Consequently this is indeed a
nonempty population of actual qualifying returns, with certificate dependence
stated accurately. W1's own directly checked quality does not depend on that
certificate. The numerical TV bound itself needs only the native hit, its
height, and the finite probability argument; the certificate is what labels
**every** member of the interval-selected population as qualifying.

The conclusion concerns conditioning on this particular interval-contained
return subclass, not conditioning on the entire global quality event. The
draft's displayed law and surrounding text retain that distinction. It also
explicitly says that the count beyond positivity, individual record
probabilities, and coarse-statistic stability remain unknown.

**Scientific consequence accepted:** the prior conditional method limit now
has an attained target-population consumer. The example shows on the same
native return population that near-total record selection coexists with
actual small entrances. It neither strengthens the witness's return quality
nor implies scarcity beyond the declared word-law/cardinality bound.

No signed fixed-count transfer or coarsening theorem appended after this
SHA256 is covered by this review.

## 10. Coarsening and signed fixed-count transfer — ACCEPT

Reviewed the complete mathematical append §§7–8 of the same owned work file
at SHA256
`533ade1000e46018934e40000d3580ab9a10258899fdc008c77d582c3ed651d9`.
**Verdict: ACCEPT.** The arguments are valid as stated in their declared finite
populations. The new entries correctly label the coarsening bounds as
corollaries and the signed transfer as an identity, not a prevalence theorem.
No research computation was run for this review.

### 10.1 Occupied coarse buckets

Under the uniform word law, merging whole fine records gives a uniform law
on the union of their distinct native addresses. Conditioning on one
deterministic event preserves uniformity on the surviving union; it does not
require equal-sized fine records or equal prior record probabilities.

If $\mathcal D_I<\ell$, some positive-mass set of coarse records must have
$|p_{\rm coarse}-\ell|<\ell$, equivalently
$0<p_{\rm coarse}<2\ell$. A uniform coarse bucket with $m$ points and
$h\ge1$ hits therefore satisfies

```math
\frac hm<2\ell,
\qquad m>\frac h{2\ell}\ge\frac1{2\ell}.
```

At $\ell\le2^{-385}$ this is $m>2^{384}$, requiring more than
$2^{324}$ fine B1 records because each contains at most $2^{60}$ points.
The converse method statement, that a bound of $2^{324}$ fine records per
coarse bucket still prevents $\mathcal D_I<\ell$, is also correct.
The equality case $2N\ell=1$ gives $\mathcal D_I\ge\ell$ directly
from (Q4.4). The requirement is on an occupied bucket, and the draft does
not mistake it for a sufficient condition or a computational complexity bound.

### 10.2 Complete aggregation and the two populations

For the uniform fixed-sum binary-exponent family,
$F_{12}=\binom{306}{127}\le2^{306}$, and its extended native source
residues are distinct modulo $2^{486}$. Thus an interval with at most
$2^{100}$ integer grid points has
$F_{12}\ell_{12}\le2^{-80}$. If occupied, its probability is at least
$1/F_{12}$ and therefore at least $2^{80}\ell_{12}$; if empty, its
absolute error from the uniform-grid reference is exactly $\ell_{12}$.
The conclusions (Q4.20)–(Q4.21) follow. This is Q4-F1's granularity mechanism
applied to the whole restricted population; it does not prove that population
is empty in the interval or that a one-sided count cannot succeed.

For the unrestricted weight-306 family, the total cardinality
$C>2^{413}$ is large enough that the global probability quantum is smaller
than the nominal uniform-grid main term. This removes this particular support
obstruction to a one-bucket argument, without proving a useful approximation.
The draft makes this distinction explicitly.

The automatic-quality interval construction also checks. The adopted row
inequality gives $0<g<1/501<2^{-8}$, hence $X_0=g^{-10}>2^{80}$.
For

```math
I_* = \{B+1,\ldots,2^{80}-1\},
\qquad M=\#I_*=2^{80}-B-1,
```

$B+1<2^{79}$ gives $M>2^{79}$. W1 lies in $I_*$, and every native
source in this interval qualifies under the inherited recovery certificate.
Thus

```math
C M/2^{485}>2^{413+79-485}=2^7
```

is correct. This is the **uniform-reference main term**, not a proved lower
bound of 128 on actual hits. The text's claims of room for a relative-count
estimate, unresolved dependence, and no asserted uniformity preserve that
important boundary.

### 10.3 Exact phase-preserving fixed-count identity

For $n=k+m$, the prefix affine equation
$2^kT_U(x)=3^a x+\rho(U)$ and suffix cylinder condition
$T_U(x)\equiv r(V)\pmod{2^m}$ give exactly

```math
r(UV)\equiv3^{-a}\bigl(2^k r(V)-\rho(U)\bigr)\pmod{2^n}.
```

There is no missing lift term: all alternatives differ by $2^n$ and are
invisible to the declared character. Odd denominators are interpreted by
their modular inverse, as throughout the native-cylinder formulas.

For $t\in\mathbb Z[1/3]$, character multiplicativity and
$\chi_n(2^kz)=\chi_m(z)$ factor the summand into

```math
\chi_n(-t3^{-a}\rho(U))\,
\chi_m(t3^{-a}r(V)).
```

Given prefix weight $a$, the full uniform fixed-weight law has independent
uniform prefix and suffix words of weights $a$ and $u-a$. Its prefix-weight
probability is exactly
$\binom ka\binom m{u-a}/\binom nu$. The allowable range
$\max(0,u-m)\le a\le\min(k,u)$ ensures all denominators are nonzero.
This proves (Q4.27), including its signs, normalization, multiplier, and
weight-dependent tail law. All-zero tails are correctly allowed as the zero
residue congruence; this does not assert a zero positive source in the target.

The distinction from paper 170's independent Bernoulli-tail averaging is
correct. The same prefix weight determines both the multiplier and the
suffix stratum. Merely changing the multiplier distribution to a hypergeometric
law does not preserve one independent common suffix law. The retained complex
prefix average is also the correct place to preserve cross-stratum phase
cancellation. The text does not claim that these observations preclude a
different conditional decay proof.

### 10.4 Fourier inversion and conductor scope

With $\widehat{1_I}(t)=\sum_{z\in I}\chi_n(-tz)$, finite character
orthogonality gives

```math
\mathbf1_I(r)=\frac1{2^n}\sum_{t=0}^{2^n-1}
\widehat{1_I}(t)\chi_n(tr).
```

Averaging over the fixed-weight law proves (Q4.28). The signs are consistent:
the interval transform uses the negative sign, and the source transform the
positive sign. The zero mode is $\#I/2^n$.

For the dyadic ordinary interval $\{0,\ldots,2^h-1\}$, with the intended
integer domain $0\le h<n$, a nontrivial frequency of conductor $2^d$,
$d\le h$, is summed over whole periods and contributes zero. This is exact.
It concerns the direct Fourier contributions; indirect structural relations
between lower and higher conductors would still require a separate theorem,
consistent with the draft's explicit no-independence/no-mixing-estimate scope.

This annihilation does **not** automatically apply to the trimmed interval
$I_* = \{B+1,\ldots,2^{80}-1\}$. Formula (Q4.28) applies to $I_*$
with its actual interval coefficients, including any nonzero lower-conductor
ones. The text correctly states the dyadic hypothesis before asserting
annihilation.

### 10.5 Prior comparison and remaining consequence

The coarsening statements are direct finite corollaries of the already
accepted probability-quantum lemma. The transfer identity is a consumer of
the native-cylinder bijection and elementary fixed-weight counting; Fourier
inversion is standard. These do not warrant independent novelty or existence
claims, and the draft explicitly makes none.

Their useful role is to identify a concrete escape condition for the failed
consumer, distinguish a full population from a restricted alphabet at the
correct resolution, and state the remaining signed quantity under the correct
law. No estimate of that quantity, global density theorem, minimum entrance,
or typicality conclusion has been proved. The final disposition accurately
preserves those debts and the independently attained native constructions.

This receipt covers the mathematics through §8 at the pinned SHA256. Later
status or receipt wording does not retroactively add another mathematical
theorem to its scope.
