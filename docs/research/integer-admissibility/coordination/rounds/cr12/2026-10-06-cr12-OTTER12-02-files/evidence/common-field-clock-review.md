# OTTER12/02 private follow-up — clock interiors and a common-field ancestor-tail bound

Status: analytic source intake plus a same-packet refinement of CF/R0.
No new identity, remote write, research scan, or numerical execution.

## CR0. Pinned intake and disposition

All three requested current sources were read at main
bfcaea2e92d084d30ef2d77bb48b1bb66ce76883:

| Source | Blob | Directly relevant result |
|---|---|---|
| MAPLE02/10 work | 00bb31b924b93cd583c2e61e8b2c594e10b56afb | CI: an actual canonical-clock interior has small discarded weight; bounded-defect endpoint corridors become uniformly compatible on the retained carrier |
| OAK02/18 work | 0f3fff6e17cd6c572dd24f12828e79964eaad742 | M51–M54: a far inversion fixes its whole-segment exponent total, but both renewal congruences still leave an enormous exact parity language; representative location remains unproved |
| ELM02/18 work | 20910703ddb5303ed46d359b9ec7ccd5cf8ca833 | M46–M48: a synchronized first renewal transports order and the lifted relative weight distribution; it does not create an additional order obstruction |

The narrow predecessor ELM02/17 was also read to check the selected
carrier boundary, blob 102ba850adde1cedebef6f2eef4991215bbf5ccd. No
other new peer family was surveyed. MAPLE10's work sections 2 and 8 are
the candidate discussion intended by root.

None of these displayed results bounds CF/R0's endpoint-weighted past
high-height tail. Their scopes differ:

* MAPLE removes actual boundary concentration on a future-renewal carrier;
  it does not transfer the old OAK packet to a native past-forcing weight.
* OAK's far chronological bridge and its fixed total exponent do not select
  CF's first past mismatch or its endpoint-weighted high-gain class. A
  large number of exact cylinders is not a representative-occupancy theorem.
* ELM's common future map preserves an already selected distribution. It
  supplies no bound on a heterogeneous past shared-word gain.

The direct new inference below uses MAPLE's clock identity on the original
CF packet itself. It retains more than 0.999 of that packet's squared
weight on unequal-address pairs while putting every first past forcing
source in a nonseam clock interior. A second elementary lemma bounds the
remaining ancestor tail by the one original row gap budget, with explicit
overlap. That bound is quantitative but not claimed to be strong enough
for a useful capacity contradiction.

## CR1. Original packet and clock conventions

Retain the full fixed-FR domain and original actual packet P from CF/R0,
with its fixed canonical height h, exact following renewal length r,
and original canonical weight W_P. In particular,

~~~math
0\le h\le9,\qquad1\le r\le42,\qquad
W_P>W/16000>375000.
~~~

The original incoming word depth is denoted by L=39 here, to distinguish
it from any harmonic radius in the separate generic work. Its ordered
unequal-address pair set D has weight

~~~math
Q> (1-2^{-12})W_P^2.
\tag{CR1}
~~~

All phases and weights below come from this one cycle. Define the ordinary
canonical representatives 0,...,u-1 by

~~~math
A_t=3^t2^{-B_t},\qquad w_t=\frac1{\Lambda A_t},\qquad
P_t=\sum_{j<t}w_j,\quad T_t=\sum_{j\ge t}w_j,
\quad P_t+T_t=W.
~~~

Every canonical phase weight is less than one, including w_0=1/Lambda.
MAPLE CI gives the exact margins at every nonroot actual phase:

~~~math
3w_t(X_t-A_tx)=P_t,
\qquad 3w_t(\Lambda A_tx-X_t)=T_t.
\tag{CR2}
~~~

On a universal-cover lift A_(u+j)=A_j/Lambda and w_(u+j)=Lambda*w_j.
Those lifted weights must not be called the ordinary canonical weights
after wrapping their phase representatives.

For all ordered endpoint pairs, the initial zero-height anchor uses the
signed unwrapped angular interval q_t-q_s in (-u,u), as clarified in
CF/R0. Taking its positive residue without changing orientation would
alter the height lift. All pair sums here remain ordered.

## CR2. A compulsory nonseam clock interior in the same packet

Define

~~~math
P^\circ=P\cap\{t\ge L+2,\ T_t\ge L+1\}.
\tag{CR3}
~~~

There are L+2 early canonical phases t<L+2, with total weight less
than L+2. The set T_t<L+1 is a terminal chronological suffix, whose
entire weight is less than L+1. Thus

~~~math
b:=W(P\setminus P^\circ)<2L+3=81.
\tag{CR4}
~~~

No packet-dependent distribution assumption is used. The loss is paid
once from the original canonical packet, not once per pair or address.

Discarding all ordered pairs with at least one removed endpoint costs at
most 2bW_P-b^2<2bW_P. Therefore the retained unequal-address pair weight
obeys

~~~math
\begin{aligned}
Q^\circ
&>\left(1-2^{-12}-\frac{162}{W_P}\right)W_P^2\\
&>\left(1-2^{-12}-\frac{162}{375000}\right)W_P^2\\
&>\frac{999}{1000}W_P^2.
\end{aligned}
\tag{CR5}
~~~

The denominator remains the original W_P^2. For the last comparison,
2^-12<1/4000 and 162/375000<1/2000 suffice. All original packet labels
and all incoming addresses of the retained phases remain unchanged.

For a retained pair, its first past forcing source occurs k=p+1<=L
edges before each endpoint. Thus both source indices are at least two.
Their tail clocks are at least the endpoints' tail clocks, hence at
least L+1=40. There is no canonical wrap on either path.

Moreover T_t>=L+1 and every canonical weight being less than one imply
u-t>=L+2. Any candidate segment of at most L edges from either retained
past source, or its immediate successor, is therefore also wholly within
the same canonical chronological period.

The original CF multiplicity bound remains

~~~math
M_L(r)=\left\lceil\frac{L}{r+1}\right\rceil\le20.
~~~

Its post-event weight kernel now has no seam correction on this retained
family:

~~~math
w_sw_t=w_iw_j\left(\frac{2^E}{3^p}\right)^2.
\tag{CR6}
~~~

This simplifies the actual kernel; it does not bound its gain.

## CR3. Uniform finite-segment corridor absorption

This is a local comparison theorem at the actual sources selected above.
It is not a claim that every comparison word is realized by the original
cycle, or that separately chosen comparison words fit one global field.

Fix an actual source i with T_i>=L+1. Take any positive-exponent
comparison word of length ell<=L, starting at the actual X_i. Let its
homogeneous scales be

~~~math
\widehat A_{i+j}
=A_i\,3^j2^{-E_j},\qquad
\widehat w_{i+j}=\frac1{\Lambda\widehat A_{i+j}},
~~~

and let Y_0=X_i,

~~~math
2^{\widehat e_j}Y_{j+1}=3Y_j+1.
~~~

Assume the comparison weights at the visited nonroot phases are all
less than one. In particular the original actual segment has this
property. A replacement word that is consistent with the same mechanical
phases and nonnegative canonical heights has it as well: locally
B_t=t+floor(tz/u)-L_t, so

~~~math
\log_2w_t=-L_t-q_t/u-(1-t/u)\log_2\Lambda<0.
~~~

That observation is only a sufficient condition for the weight cap; it
does not assert integral realization or full closure of a replacement.

For each prefix j<=ell, put

~~~math
S_j=\sum_{v=0}^{j-1}\widehat w_{i+v}.
~~~

The affine recurrence and CR2 give exactly

~~~math
\boxed{
3\widehat w_{i+j}(Y_j-\widehat A_{i+j}x)=P_i+S_j,
}
~~~

~~~math
\boxed{
3\widehat w_{i+j}(\Lambda\widehat A_{i+j}x-Y_j)=T_i-S_j.
}
\tag{CR7}
~~~

Since 0<=S_j<j<=L for j>0, T_i>=L+1, and P_i>0, all these
prefix endpoints lie strictly inside their corresponding root corridors.
No additional total-exponent bound is needed beyond the stated
comparison-weight cap. That cap itself implies
2^E_ell<3^ell*Lambda*A_i at the final endpoint and therefore supplies
a finite bound for each fixed actual source.

Consequently, on the compulsory same-packet family CR5, these same
endpoint corridors add no further rejection among the comparison words
that satisfy the stated weight cap. No existence of large-gain
comparison words is inferred.
The arithmetic location of integer representatives, the common field,
and overlapping branches remain substantive. This is an absorption
boundary, not a high-gain accommodation or a cycle construction.

MAPLE's more specialized defect interval [1/2,2) need not contain the
defect of an arbitrary shared past word. CR7 does not import that reset
bound: it uses the exact finite-prefix clock instead.

## CR4. A genuine common-field bound for the transported ancestor tail

There is an elementary quantitative bound that uses one original row
resource rather than independent per-pair paths. It is coarse, and its
possible usefulness must be assessed at its actual constants.

For an integer D>1, let A_D be those t in P^circ having some ancestor
t-j, with 1<=j<=L-1=38, at canonical height at least h+D-1. Because
g_v=e_v-1>=0 and

~~~math
L_{t-j}-h
=\sum_{v=t-j}^{t-1}g_v-\sum_{v=t-j}^{t-1}a_v,
\qquad a_v\in\{0,1\},
~~~

every such endpoint satisfies

~~~math
\sum_{v=t-(L-1)}^{t-1}g_v\ge D-1.
\tag{CR8}
~~~

Fix a phase v. Its gap can occur in the displayed incoming windows only
for reset endpoints t lying among v+1,...,v+L-1. Exact-r reset spacing
therefore bounds this multiplicity by

~~~math
M_{L-1}(r)=\left\lceil\frac{L-1}{r+1}\right\rceil.
~~~

Summing CR8 over A_D and then enlarging to all original packet windows
uses the single row sum sum(g_v)=z exactly once per bounded incidence:

~~~math
|A_D|(D-1)\le M_{L-1}(r)z.
~~~

Every endpoint has w_t<2^-h, so

~~~math
\boxed{
W(A_D)\le
\frac{2^{-h}M_{L-1}(r)z}{D-1}.
}
\tag{CR9}
~~~

This is a bound on weight at the original low endpoints, tagged by their
actual past high ancestors. It is not a bound on native ancestor weight.

CF9–CF10 prove that any pair with shared-word gain g>2^D has both
post-event ancestors at height at least h+D-1. The case p=0 cannot have
such gain. Thus the retained high-gain pair set is a subset of A_D x A_D,
and its endpoint weight satisfies

~~~math
\boxed{
Q^\circ_{>2^D}
\le\left[
\frac{2^{-h}M_{L-1}(r)z}{D-1}
\right]^2.
}
\tag{CR10}
~~~

The product on the right is just the exact product-weight sum over the
larger deterministic set A_D x A_D. No statistical independence or
realization of arbitrary pairs is assumed.

Combining the same-packet tail estimate, CR5 and CF's multiplicity gives,
whenever the numerator is positive,

~~~math
\boxed{
\sum_{F^+(\mathcal D^\circ_{\le2^D})}w_iw_j
>
\frac{
(999/1000)W_P^2-
[2^{-h}M_{L-1}(r)z/(D-1)]^2
}{M_L(r)4^D}.
}
\tag{CR11}
~~~

The sum is over distinct ordered post-events. This is a finite,
explicit ordinary-weight transfer on the original common field. Its
4^D cost is material. The proof does not claim a useful small D or a
contradiction; it exposes exactly the strength that an improved
endpoint-weighted gap budget would need.

## CR5. Narrow peer audit and the next discriminator

OAK18's exact segment total E=ceil(nT/u) follows from equal endpoint
heights and the reversed q order. Its stars-and-bars inventory counts
positive exponent words before full height-genealogy restrictions. Its
two-renewal lift selects one class modulo 2^(E+r+2) for each word.
These statements are consistent with their displayed scope, but they
neither locate low representatives nor identify CF's weighted pairs.
There is no justified product of that cylinder count with CR5.

ELM18's common next-reset translation and increasing ceiling map preserve
the selected order graph. For weights, its exact fixed factor is naturally
a universal-cover statement. If a selected endpoint crosses the canonical
root, the ordinary representative version is

~~~math
w_{\nu(t)}=c^{-1}\Lambda^{-m_t}w_t,
~~~

where m_t is the crossing count. Relative ordinary canonical weights are
preserved exactly when that count is common, in particular on a nonseam
carrier. This receipt does not promote an unqualified mixed-seam weight
identity. CR2 has explicitly removed that boundary for the CF family's
at-most-39-edge past transport, without asserting the same for a longer
future renewal block.

The next focused positive discriminator is now an improvement of CR9
on the same actual packet: control its endpoint-weighted incoming gap
budget, or its simultaneous large-ancestor incidence, substantially more
sharply than the total row budget z and uniform overlap. A theorem with
that improvement feeds directly into CR10–CR11. Within CR3's stated
comparison-weight cap, the same root corridors add no further rejection;
ELM18's synchronized future renewal similarity likewise supplies no
bound for this heterogeneous past-tail statistic.

This is a genuine partial transfer and a clarified boundary. It retains
the small-G and determinant-absorption hard cases and does not assert
an integer cycle exclusion.

The noncoauthor structure_explorer helper independently accepted
CR1–CR11 at the retained fixed-FR and packet premises. Its separate
receipt is otter12-02-common-field-clock-independent-audit.md. The audit
checks the inclusive tail clock, original W_P^2 denominator, 38/39
indexing, nonseam paths, conditional corridor algebra, endpoint-tagged
gap budget and ordered-pair transfer. The requested CR3 scope repairs
are incorporated above.

Return state: private follow-up complete and independently checked;
awaiting root integration. No remote publication has been attempted.
