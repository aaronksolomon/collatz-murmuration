# T3REV1 — Wave-3 prefix attachment and summary-interface review

Reviewer: **T3REV1**, independent nonauthor.
Status: **frozen actual-text review**.
Scope: new Entries 8–11, the changed opening, §8.4's actual
qualifications, and Entry 12's receipt assembly.
No numerical research, formal run, new native construction, repository
edit or board edit was performed.

## 1. Exact object and verdict

| Item | Pin |
|---|---|
| Work | TOPAZ3/03 through Entry 12 |
| Repository path | docs/research/integer-admissibility/coordination/rounds/sr03/2026-11-13-sr03-TOPAZ3-03-work.md |
| SHA-256 | f4c4f42640307170f61d6cd7baba725705d3222ea79bcf408ff6aa3dc404d753 |
| Git blob | afd7b89f28b4362e6f7f768dd0bfc00f4b9178c0 |
| Publication commit supplied by owner | 89592db38b5b3f2f2acfead326effdbbf1ac7650 |

The local SHA-256 and Git blob were independently verified.
I fetched the preceding blob
dcf6b7051da0f39835cac7e138e6a2b681a04076 and compared its
Entries 1–7 with this target: their bodies are byte-identical.

**Mathematical verdict: ACCEPT.** No failing inequality, false
native construction, circular use of QH, or missing convergence
assumption was found in Entries 8–11.

**Consequence verdict: ACCEPT with the explicit boundaries below.**
The necessary dictionary count and odd depth are localized to the
actual prefix. The phase/ancestor controls remain controlled examples,
and the sensitivity result is a real-envelope limitation, not a
construction of alternative native witnesses or a proof that native
residue obstructions cannot exist.

**Assembly verdict: ACCEPT.** Section 8.4 supplies both requested
qualifications from the second review. The opening and Entry 12
accurately separate the earlier accepted mathematics from these new
claims. No later peer-composition or localization candidate is covered.

Two interpretations should remain explicit in consolidation:

- In Entry 10, \(D\) is the measured global residual held fixed
  during the real-envelope comparison. Formula (F3) uses the
  algebraic consequence of (M2) and the established
  \(\mathcal C_{\rm pre}\ge D\); it does not assume that \(w\)
  is close to \(x\).
- The inverse construction in §9.4 guarantees literal
  least-prefix membership \(u<2^k\). It does not assert the
  quantitative limiting coefficient (A1) for every arbitrary
  choice of ancestor depth. Its entire declared grammar is
  nevertheless excluded from fixed positive normalized
  precision by the stronger uniform controlled-horizon test
  (A8).

These are scope readings of the actual proof, not a discovered
failed bound. The owner has acknowledged the first and intends
to state it explicitly in a later append; that later text has
not been reviewed here.

## 2. Dependencies and inherited licenses

This review reuses the two exact frozen wave-3 proof receipts:

```
tmp/topaz-wave3-potential-review.md
SHA-256 2e1b2376610892df2817de1040f9efdf0072ff690ea9905a266d8bbf4d92f05a

tmp/topaz-wave3-cut-review.md
SHA-256 c41d0d03a21134e314455d7fd84fc811b22c9ab042861f1a9e4ca02004c6abdc
```

The active arithmetic and orbit premises remain:

| Source | Exact use |
|---|---|
| SRRP, blob f36eecf763d32991081097ee330fc9e7aaafc5e5 | R1's correction identity, adopted separation, R2's precision horizon and least-source condition, R4's actual low source, and the proof of R5's fragment bounds |
| AGATE/02, blob 062ff6ed5eb4b3466217e134bdeaa35f4fb4a3cc | Accepted narrow fixed-dictionary integer QH premise, actual low-source/last-odd-source consumer, \(2q-1\) conversion and represented-cycle stopping guard |
| TOPAZ/03 through Entry 7 | Accepted finite potential, actual-minimum refinement, no-time bootstrap, canonical cut and terminal floor, at the previous receipt pins |
| Native affine/cylinder and odd-run identities | Exact identities, with the source, terminal word and endpoint kept distinct |

No adaptive dictionary, rational-denominator theorem, effective
onset for the deterministic lemma, or new external priority is
imported. The previously recorded source-review restrictions
remain in force.

## 3. Entry 8: prefix dictionary complexity

### 3.1 The changed R5 guard is justified by its proof

The prefix endpoint \(w\) may be far from \(x\), so literal
application of R5's displayed near-return hypothesis would
not suffice. The submitted proof correctly identifies its
actual use.

A zero centered dividend with at least one complete native
period traps the deterministic future in that positive
integral template cycle. Every phase is at most the fixed
dictionary ceiling \(B_0\). The canonical terminal floor
gives \(w\to\infty\), and therefore eventually \(w>B_0\).
This rules out the trapping case for every fragment of the
prefix.

The remaining divisibility, zero-repetition, length and
signed-height arguments require no closeness of \(w\) to
\(x\), and their fixed constants are unchanged. The argument
also applies after cutting the parsing at a small actual
minimum, because the later endpoint remains \(w>B_0\).
It assumes neither that all fragment entrances are large
nor that other positive cycles are absent.

The distinction between \(H_{\mathscr D}(v)\) and \(h(v)\)
is preserved. In particular, \(K_0\ge1\) ensures
\(h(w)\le H_{\mathscr D}(w)\).

### 3.2 Expanding dictionaries control the full attaining time

Summing the licensed length and signed-height gates gives
the displayed upper bounds for both \(k\) and
\(H_{\mathscr D}(w)\). Since the actual remaining duration
is \(N=h(w)-G_k\), it is bounded by the latter height.
Thus the prefix count bounds \(k+N=n\), without parsing
the terminal word. This proves (L1).

On the small-count branch
\(q_{\rm pre}\le(\ln\ln x)^2\), (L1) proves
\(n=x^{o(1)}\) before QH is invoked.
R4 supplies an actually visited odd source of size
\(x^{o(1)}\). The canonical terminal floor is
\(x^{1/\lambda-o(1)}\), so that source occurs strictly
before \(k\).

The last odd source \(z\) before \(w\) satisfies
\(w=(3z+1)/2^s\) for an actual \(s\ge1\), regardless of
the cut parity. Hence
\(z\ge(2w-1)/3\ge x^{1/\lambda-o(1)}\).
The low odd source is strictly before \(z\): it cannot be
equal to this large source, and \(z\) is the last odd
source before the cut.

Therefore the whole low-to-large odd segment lies inside
the prefix. Truncating a phase-flexible parsing adds no
fragments. The accepted conversion gives at most
\(2q_{\rm pre}-1\) exponent pieces from a fixed dictionary,
and the growing \(z\) excludes the bounded represented-cycle
stopping set.

The factor \(1/\lambda\) in the lower endpoint logarithm
is absorbed into a fixed constant, proving (L2).
The previously accepted bootstrap then gives (L3).
The large-count and infinite-count branches are automatic.
There is no assumed duration bound hidden in this argument.

For the constant-bit dictionary, the conversion from
prefix fragments to observed prefix odd blocks is valid,
including an odd block split by the cut. Terminal runs
cannot pay this prefix count.

### 3.3 Contracting dictionaries and the stated coefficient

Summed signed transport gives
\[
H_{\mathscr D}(w)
\le H_{\mathscr D}(x)-\chi k+C_1q_{\rm pre}.
\]
Positivity of the shifted height and the relation
\(N\le H_{\mathscr D}(w)\) imply (L4).

If a full-path minimum occurs before \(k\), the parsing
from that occurrence to \(w\) has at most \(q_{\rm pre}\)
fragments. Dropping its negative drift gives the first
case of (L5). If a minimum occurs at or after \(k\), the
terminal floor gives a stronger bound. The shift
\(K_0\ge1\) justifies both comparisons.

For any fixed \(aC_1<1/\lambda\), the hypothetical
subsequence \(q_{\rm pre}\le a\log_2x\) has \(n=O(\ln x)\)
and an actual minimum bounded below by a positive power
of \(x\). Both its total correction and its endpoint
logarithm are negligible relative to the adopted
separation. This is a contradiction.

Taking all such fixed \(a\) proves exactly the liminf
coefficient \(1/(\lambda C_1)\) in (L6).
No assertion is made at the borderline itself and no
optimality of that coefficient is established.
This branch uses no QH premise.

## 4. Entry 9: least-prefix and phase gates

### 4.1 The quantitative prefix bound and compatibility identity

The maximum increment \(\lambda\) of \(G\) gives
\[
\lambda k\ge n-h(x)+1.
\]
Combining with R2.3 and \(h(x)/\log_2x\to1\) gives
\[
\liminf k/\log_2x\ge1/(\lambda\beta).
\]
The elementary bound \(\lambda<8/5\) implies
\(\lambda\beta<24/25<1\), so the coefficient is strictly
larger than one. Consequently \(x<2^k\) and, because
\(y/x\to1\), also \(y<2^k\) eventually.

The cylinder composition (A2) is exact. The positive
source below its prefix modulus forces \(r_U=x\) and
\(t=0\), proving (A3). Formula (A4) is the same affine
compatibility expressed through the prefix correction;
its sign and power of two are correct.

A fixed native word and exact endpoint determine at
most one source. The selected cut does not license
independence or free distribution of its lift quotient.
No second correction charge follows from rewriting
this identity.

### 4.2 Even and odd crossing alternatives

For an even crossing, the predecessor is \(2w\).
The two strict/non-strict crossing inequalities force
\(w=2^{N+1}-1\) exactly. This state has \(N+1\) initial
odd steps, so its next \(N\) bits are \(1^N\) and its
selected endpoint is \(2\cdot3^N-1\).
The quotient is one.

If \(N\) is odd, this \(w\) is divisible by three.
A positive shortcut image of an odd integer is
\(2\bmod3\), so every predecessor of \(w\), recursively,
is its even double. Thus the entire pre-cut path consists
of halvings and \(n-\log_2x=O(1)\). This contradicts
R2.3 on a growing precise family. The eventual even-\(N\)
restriction is therefore correct.

For an odd crossing, the actual predecessor
\(v=(2w-1)/3\) is odd and \(w\equiv2\bmod3\).
The displayed integral range for \(w\) is valid; the
index-one boundary cannot be such an odd image.
When \(w\equiv5\bmod9\), \(v\) is divisible by three.
Every earlier step is then a halving, leaving exactly
one pre-cut odd step and again
\(n-\log_2x=O(1)\).
This proves (A6), including the quotient range.

These are necessary phase restrictions. They do not
establish that every retained phase can attach the
original prescribed source.

### 4.3 Short repairs and the weak-return control

All three short-prefix formulas in the table are
positive integer native formulas on their specified
classes. Direct substitution gives the words \(11\),
\(101\), and \(10\) with the asserted parities.
The immediate predecessor of \(w\) has margin below one;
monotonicity of \(G\) places every earlier state below
that threshold. Thus \(w\) remains the first cut.

The new source is below the full-word modulus.
It is a newly chosen source, and its error is not the
error of the supplied source. For a fixed finite set of
prefix words, the affine preimage has
\(\log_2u=N+O(1)\). Arbitrary initial halving pads add
the same amount to time and logarithmic source size.
Hence the entire finite-prefix method has
\(n-\log_2x=O(1)\) and is already controlled by R2.

For (A7), infinitely many odd convergent denominators
are available because consecutive denominators are
coprime. With \(d\) the corresponding numerator minus
\(a\), \(d\ge0\) eventually and
\(d+a-\lambda a\to0\).
The displayed native word and relative-return limit
are therefore valid.

Its first cut is just after its first odd step.
The listed state, quotient two and residue modulo nine
are correct for odd \(a\). Its actual minimum and
single-block correction give equality in (M2).
It remains a weak return with \(n/\log_2x\to1\):
R2 supplies an error lower bound, and relative return
supplies eventual positive quality, so the selected
normalized quality tends to zero. It fails the stronger
least-prefix requirement.

### 4.4 Arbitrary-depth inverse grammar

For an odd \(3\)-unit, the specified parity of \(e\)
makes \(2^ez-1\) divisible by three.
Two choices differing by two cannot both make it
divisible by nine, since their powers differ by a
factor of four modulo nine. A permitted choice
therefore gives another positive odd \(3\)-unit.
The forward exponent is exactly \(e\), since the
resulting odd endpoint is odd.

Iterating gives the strict bound
\(u<2^Sv/3^a\). Choosing \(3^a>v\) proves literal
least-prefix membership for the prefix of length
\(S+1\). The already fixed final odd step has predecessor
margin below one, so the monotonicity argument preserves
the first cut.

The uniform error estimate is correct:
\(u_j\ge2u_{j-1}\), each removed relative term is at most
\(1/(8\cdot2^{j-1}v)\), and the logarithmic bound sums
to at most \(2/(7v)\).
This proves the logarithmic source formula uniformly
in the ancestor depth.

Since \(S\ge3a\) and \(\log_2v=N+O(1)\), the duration/source
ratio has the stated limsup at most
\(3/(3-\lambda)\). The strict comparison with
\(\lambda/\beta\) is equivalent to \(\lambda^2<3\).
The whole declared grammar therefore lies in a fixed
R2 horizon, even when ancestor depth grows arbitrarily.

The resulting quality statement is an upper limit
at most zero for arbitrary selected endpoints.
Convergence to zero requires an additional actual
relative-return hypothesis. No other inverse grammar
is excluded by this calculation.

The construction's guaranteed least-prefix inequality
must remain distinct from the full asymptotic coefficient
(A1). This distinction does not affect the uniform R2
absorption of the entire grammar.

## 5. Entry 10: sensitivity of the measured real summary

The subpolynomial-time hypothesis is explicit here.
It places the full actual minimum before the cut and
gives \(m=x^{o(1)}\).
Because \(N\ge A_k=J/\lambda-O(1)\) and \(y\sim x\),
\(\ln(m+1)=o(N)\).
Every height in \(I_N\) therefore exceeds \(h_m\)
eventually.

The derivative in (F2) is exact:
\[
B'(h)=(\kappa(h)-\kappa_m)/h.
\]
It lies between \(-\kappa_m/h\) and zero.
Integrating over the bounded-width interval gives the
claimed oscillation, including for the half-open interval.
The actual depth guard remains a separate condition.

The residual \(D\) is held at its measured value in this
comparison. If \(md\to0\), then \(g(h_m)\) dominates \(d\),
whereas \(g(h)=o(d)\) uniformly on \(I_N\). Every
depth-admissible height thus passes the correction
inequality. If \(md\) is bounded below, the oscillation
divided by \(d\) is at most a constant times
\(\ln(m+1)/N\), hence tends to zero.

If another real height fails while the actual height
passes, the actual slack cannot exceed that oscillation.
A fixed positive fractional slack therefore prevents
such rejection in the stated regime. The subsequence
wording correctly handles families for which \(md\)
has no limit.

For (F3), one must use the algebraic consequence of
(M2) together with \(\mathcal C_{\rm pre}\ge D\);
there is no need or license to impose a near-return
condition on the prefix endpoint \(w\).
When \(mD\ge1+\delta\), the resulting lower bound on
the logarithmic depth margin is as displayed.
The inequality \(e^t-1\ge t\) gives the additive
margin, which diverges because
\(h(w)/\ln(m+1)\to\infty\).
It eventually exceeds the interval's bounded width,
so the entire interval passes the depth guard.

These statements compare real envelope values only.
For fixed \(V,N,y\), the affine equation fixes \(w\).
Changing a putative address while keeping that word
and endpoint fixed is invalid. No alternative native
witness, equality saturation, source-preserving phase
change or absence of a residue obstruction follows
from the sensitivity calculation.

The claimed limitation is therefore accepted precisely
as a limitation of this measured summary, at the
\(O(\kappa_m/N)\) slack scale or through a separate
depth failure. It is not an independent fixed-fraction
detuning loss.

## 6. Entry 11: deterministic correction average and odd depth

### 6.1 Initial depth bound

Multiplication of actual prefix step ratios gives
the first inequality in (O1).
The canonical bound \(w>2^N\) makes its duration
inequality strict. Since
\(3+1/m_{\rm pre}\le4\), the final bound follows.

R2.3 consequently forces
\(\liminf p/\log_2x\ge1/(2\beta)\), and in particular
\(p\to\infty\). This is obtained before the average
correction lemma is used, so there is no circularity.

### 6.2 The deterministic lemma needs no convergence premise

Fix \(B\). Only finitely many positive cycles can meet
\(\{1,\ldots,B\}\), because each such state belongs to
at most one cycle. Their union is finite and has some
finite maximum \(M_B\).

If a path repeats a state at most \(B\), determinism
traps its remaining future in one of those cycles.
Thus, for endpoints \(w>M_B\), each low state appears
at most once. Its total odd-source correction is
at most the finite constant \(K_B\).
Every other odd input contributes at most
\(\ln(1+1/(3B))\).

Dividing the displayed estimate by \(p\), taking the
family limit for fixed \(B\), and then sending \(B\)
to infinity proves (O2).
No positive-cycle finiteness theorem, convergence
claim, growing-minimum premise, or nonrepetition
hypothesis is used. The finite \(M_B\) is not given
an effective value or onset.

### 6.3 Improved coefficient

The exact compatibility identity gives
\[
n-\log_2x
=\lambda p+\mathcal C_{\rm pre}/\ln2
-\log_2(w/2^N).
\]
The last term is uniformly bounded by the canonical
quotient range. With (O2), this is (O3).

For each fixed \(\delta>0\), its upper estimate and
R2.3 imply the lower ratio with coefficient
\(1/((\lambda+\delta)\beta)\); letting
\(\delta\downarrow0\) proves (O4).
No upper bound on \(n/\log_2x\) is needed.

The consequence is a necessary prefix odd-depth
condition. It does not turn odd depth into maximal
odd-run count, bound a dictionary cost above, or
settle source/endpoint compatibility once these
necessary counts are large enough.

## 7. Scientific consequence and assembly disposition

Entry 8 genuinely localizes the already licensed
complexity floor: the terminal word is unrestricted,
while its actual duration relation lets prefix count
control the full time. The arithmetic input remains
QH/R1, and the result does not rule out a sufficiently
complicated prefix.

Entry 9 preserves the distinction between a necessary
native address condition and a freely selected new
source. Its finite and arbitrary-depth controls are
absorbed by the older R2 horizon, not promoted as new
precise adversaries. Literal least-prefix existence
does not solve prescribed-source attachment.

Entry 10 identifies a precise limitation of the real
summary while leaving the smaller slack scale and
native residue relation open. It does not manufacture
independent witnesses or an additional correction charge.

Entry 11 is valid deterministic occupation bookkeeping
combined with the adopted precision horizon. It removes
an unnecessary growing-minimum condition from the
coefficient, without introducing another separation
resource.

Section 8.4 correctly supplies both earlier scope
qualifications: continuous relaxed optimization and
last observed odd-block exit versus complete peak.
The changed opening reports the accepted/pending
boundary accurately.

The published second receipt was checked directly:

```
2026-11-13-sr03-TOPAZ3-03-files/cut-review.md
SHA-256 c41d0d03a21134e314455d7fd84fc811b22c9ab042861f1a9e4ca02004c6abdc
```

It matches the frozen original. Entry 12 faithfully
records its actual pin, mathematical acceptance,
scope restrictions and lack of a prospective verdict.
It correctly treats Entry 8 as a separate proof,
rather than inferring dictionary count from a bounded
sum of fractions.

**Final disposition:** ACCEPT Entries 8–11 and the
reviewed assembly at the exact target pin, with the
measured-summary, native-address, selected-quality,
prior-absorption and no-prospective-verdict boundaries
preserved above.

