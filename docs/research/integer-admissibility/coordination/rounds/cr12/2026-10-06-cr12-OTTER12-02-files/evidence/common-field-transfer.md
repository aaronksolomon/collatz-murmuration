# OTTER12/02 private receipt — actual first-forcing flow and its weight kernel

Status: analytic partial theorem, independently checked at the core map and
weight-cocycle level. No new identity, remote write, numerical research, or
independent per-pair auxiliary cycle is used.

## CF0. Sources and retained domain

Root supplied repaired main 38ed6542d920da5cf3491934abb97353c07161bc.
At that pin the relevant newer sources personally read for this receipt are:

| Source | Blob | Relevant comparison |
|---|---|---|
| OAK02/13 | 83cb93ebd25f4f474c7aa8a312b99cd1ad58b87e | M35–M36: fixed-surplus legal accommodation and dyadic cylinder-location separation; weighted head/middle/suffix transfer remains open |
| ELM02/14 | 32f10dcd19d3cd452528639f4d9a232a01839969 | M33–M35: at most 1811 future aggregates and a fixed-translation ceiling carrier of mass greater than W/1,065,664,840 |

Neither displayed theorem transfers the weight of pairs of actual packet
endpoints to their first past forcing event. No wholesale audit of their
earlier FIR/CEDAR/FR01 dependencies is asserted here.

The direct retained input is the frozen OTTER12/01 DA receipt,
otter12-difference-support-weighted-address-review.md, especially DA1,
DA8–DA13c. Its MAPLE04 source cutoff is
cf75a86b52cea8251fffe94fd8ce20441a5f2c1f and its OAK07 cutoff is
e54207533a2ac0cf3580a56011ca022bc0b010cc. Those statements preserve the
full fixed-FR corridor premises and the certified low-reset mass premises.
The conclusions below have precisely that conditional domain; they are not
generic CR12 claims.

Fix the one genuine cycle and its original common height field:

~~~math
(n,u,z)=(217976794617,137528045312,80448749305),\qquad
2^{e_t}X_{t+1}=3X_t+1,\qquad
\Lambda=2^n/3^u>1.
~~~
The root x is its actual minimum, x is at least 2^71 and less than 2^75,
and L_t=floor(log_2(X_t/x)) is the original canonical height. All phases
below are in Z/uZ. Canonical weights satisfy

~~~math
\omega_t\le x/X_t\le\Lambda\omega_t,
\qquad \omega_t<2^{-L_t},\qquad
W=\sum_t\omega_t.
~~~
Retain OAK's single actual packet P with fixed h,r,a, where
0<=h<=9 and 1<=r<=42. Every t in P is a reset start with exactly r
forward exponent-one edges, so its incoming exponent is at least two and
e_t=...=e_{t+r-1}=1 while e_{t+r}>=2. The packet has

~~~math
W_P:=\sum_{t\in P}\omega_t>W/16000.
~~~
Its incoming R=39 address atoms, normalized by W_P, each have mass less
than epsilon=2^(-12). Thus the ordered pair set

~~~math
\mathcal D=\{(s,t)\in P^2:I_R(s)\ne I_R(t)\}
~~~
has raw endpoint weight

~~~math
Q:=\sum_{(s,t)\in\mathcal D}\omega_s\omega_t
>(1-\epsilon)W_P^2.
\tag{CF1}
~~~
This is the deterministic quadratic weight of pairs in one existing
packet. It is not another additive closure clock and makes no independence
assumption.

## CF1. An actual common-field first-forcing map

For (s,t) in D let p in {0,...,R-1} be the exact number of matching
backward exponents. Put k=p+1 and define

~~~math
F(s,t)=(s-k,t-k),\qquad F^+(s,t)=(s-p,t-p).
\tag{CF2}
~~~
At F the two outgoing exponents b,c differ. At F+ the next p exponents
match and carry the pair to (s,t). Let E be their common sum; E=0 when
p=0.

The equal-height anchor at (s,t), together with the exact MAPLE height
lift, proves that F is its first backward nonzero forcing in the same
difference system. F+ is the successor of that forcing event. The
following r+1 forcing positions starting at (s,t) are zero, as in DA11.

These maps preserve the ordered pair's temporal lag and hence its angular
offset modulo u. For the initial equal-height anchor on all ordered pairs,
take the signed unwrapped difference d=q_t-q_s in (-u,u). Do not silently
replace a negative d by its positive residue modulo u: adding u changes
the lifted height by minus one and loses that zero-height anchor. One may
instead reverse the orientation of that pair while retaining its original
ordered label and weight; this is not an unordered quotient. Retain the
same lifted angular interval through the whole path. In particular, do not
replace the common lifted height condition by an assertion that both
canonical representatives have equal heights after an angular seam.

Every endpoint, exponent, height and weight in CF2 belongs to the original
cycle. There is no choice of a new forcing word for each pair.

## CF2. Reset spacing gives an explicit fiber bound

For either F or F+, every image has at most

~~~math
M_R(r):=\left\lceil\frac R{r+1}\right\rceil
\tag{CF3}
~~~
preimages in D. In particular M_39(r)<=20; if r>=38 the map is injective.

Proof: fix a post-event (i,j). A preimage must equal (i+p,j+p), with
p in {0,...,R-1}. Its first endpoint is an exact-r reset start. Two such
reset starts are separated forward by at least r+1 edges: the r exponent-one
edges after the first have no internal reset, and the next possible reset
can only follow its exponent-at-least-two exit. Thus successive eligible
p values differ by at least r+1. An interval of R consecutive integers
contains at most floor((R-1)/(r+1))+1=ceil(R/(r+1)) of them. Here R<u,
so all these short delay representatives are distinct. F and F+ differ
by the fixed one-step shift of their images and have the same fibers.

This bound is on ordered images. Passing to unoriented images without an
explicit weight convention can cost a factor two, including at antipodal
lags; no such quotient is taken here.

The fixed renewal label matters. An arbitrary union of reset packets with
different r does not inherit CF3 with the largest r in that union.

## CF3. The exact canonical weight kernel, including seams

Choose the usual canonical phase representatives 0,...,u-1. The one-edge
law is

~~~math
\omega_{t+1\bmod u}
=\frac{2^{e_t}}3\omega_t\Lambda^{-\chi_t},
\qquad \chi_t=1\ \text{only at the canonical root crossing}.
\tag{CF4}
~~~
This is equivalently the exact no-seam law on the lift
tilde(omega)_(t+u)=Lambda tilde(omega)_t. Canonical weights themselves are
periodic representatives and require the displayed seam correction.

For a preimage of a post-event (i,j), let m_i,m_j in {0,1} count its two
length-p paths' canonical seam crossings. Multiplication of CF4 gives

~~~math
\boxed{
\omega_s\omega_t
=\omega_i\omega_j\,
\frac{4^E}{9^p}\Lambda^{-(m_i+m_j)}.
}
\tag{CF5}
~~~
For the forcing source itself, whose unequal outgoing exponents are b,c,
the corresponding expression is

~~~math
\boxed{
\omega_s\omega_t
=\omega_{i-1}\omega_{j-1}\,
\frac{2^{b+c+2E}}{9^{p+1}}
\Lambda^{-(\widehat m_i+\widehat m_j)}.
}
\tag{CF6}
~~~
The shared-word gain is

~~~math
g=2^E/3^p.
~~~
It is not controlled merely by the number p of shared exponents. In CF6,
DA13a rewrites b+c+2E exactly as

~~~math
2(B_*-v)-|b-c|,
\qquad v=v_2(X_t-X_s),
~~~
where B_*=max(b,c)+E+v is the actual attached forcing exponent. This is
an exact reparametrization of the same kernel, not an extra independent
restriction or charge.

Define the transported endpoint charge of an actual post-event by

~~~math
\nu(i,j)=\sum_{F^+(s,t)=(i,j)}\omega_s\omega_t.
~~~
Then, without any relaxation,

~~~math
Q=\sum_{(i,j)\in F^+(\mathcal D)}\nu(i,j),\qquad
\nu(i,j)=\omega_i\omega_j
\sum_{F^+(s,t)=(i,j)}g(s,t)^2\Lambda^{-m_i-m_j}.
\tag{CF7}
~~~
CF7 is the explicit actual-field pushforward. It preserves all overlap
between different pairs and offsets. It must not be described as proving
Q units of ordinary canonical weight at the forcing sources.

## CF4. A bounded-gain transfer or a compulsory high-gain tail

For any finite real J>=1, retain the same pairs and define

~~~math
\mathcal D_{\le J}=\{(s,t)\in\mathcal D:g(s,t)\le J\},\qquad
Q_{\le J}=\sum_{\mathcal D_{\le J}}\omega_s\omega_t.
~~~
The ordinary canonical product weight of their distinct post-events obeys

~~~math
\boxed{
\sum_{(i,j)\in F^+(\mathcal D_{\le J})}\omega_i\omega_j
\ge\frac{Q_{\le J}}{M_R(r)J^2}.
}
\tag{CF8}
~~~
Proof: Lambda>1 makes each seam factor in CF5 at most one, and there are
at most M_R(r) eligible preimages. Sum the resulting per-image inequality.
Here Q_(<=J) is raw weight. If normalized endpoint probability is used
instead, the right side must additionally contain W_P^2.

In particular, for every J one has the precise dichotomy:

1. Q_(<=J)>=Q/2, and the distinct ordinary post-event weight is at least
   Q/(2 M_R(r) J^2); or
2. more than Q/2 of the same packet's endpoint-pair weight has
   E-p log_2(3)>log_2(J) along its actual common past.

The second alternative is not a new collection of independently chosen
long branches. Its pairs, first forcing events, and high-gain branches
are those of CF2 in the one common field.

There is also a useful literal-height interpretation. Along p matching
edges the real affine law is

~~~math
X_s=g^{-1}X_i+\beta,\qquad
X_t=g^{-1}X_j+\beta,
\qquad
0\le\beta\le(3/2)^p-1.
\tag{CF9}
~~~
The bound follows by induction from each exponent being at least one.
Since p<=38 and x>=2^71, beta<x/2. Therefore if g>J,

~~~math
X_i>\frac J2X_s\ge J2^{h-1}x,
\qquad
X_j>\frac J2X_t\ge J2^{h-1}x.
\tag{CF10}
~~~
For J=2^D, D a nonnegative integer, both actual canonical heights at the
post-event are at least h+D-1 (with the existing nonnegative height
condition still understood). Thus an upper bound on the ordinary
post-event weight can only close CF8 if it is accompanied by control of
this endpoint-weighted, paired high-height tail. The raw high-height
weight is not the endpoint-weighted tail and must not be substituted for it.

No bound on Q_(<=J) is supplied by the kernel alone. In particular,
neither p<=38, the number of forcing-support positions, nor the exact
local B_* attachment implies a useful uniform J at the stated premises.
This last sentence is a limitation of the deduction, not a claimed
counterexample or an assertion of unbounded exponents on the genuine fixed
row. Global row constraints do give finite bounds, and a new theorem may
make them effective on the packet.

## CF5. Scope, prior delta, and exact remaining test

The new gain over DA8–DA13 is an explicit map into the actual first-forcing
events, a reset-spaced multiplicity bound, and its seam-corrected canonical
weight kernel. CF8–CF10 turn the former vague weight-transfer gap into a
specified common-field dichotomy. MAPLE FS's all-offset untyped support
floor remains stronger than any unweighted count advertised here; no such
count is claimed as a new obstruction.

OAK13's legal fixed-surplus family does not give a countermodel for CF7:
it deliberately omits the full original integral cycle and weighted packet.
ELM14's synchronized future carrier is also a different selected family;
its mass cannot be summed with Q or substituted for this packet's events.

The already accepted LR local-germ control remains the strongest local
adversary: it retains scalar closure, the fixed row, an actual finite reset
pair germ and exact atom attachment, but not one original height field for
the whole packet and all offsets. It therefore cannot prove that the
common-field high-gain alternative in CF4 is attainable. This receipt
neither reuses it as such a countermodel nor claims that CF4 excludes it.

The focused remaining question is:

> For the same actual OAK packet and the actual map CF2, can the one common
> height field force a quantitative amount of endpoint-pair weight into
> g<=J for a useful J, or bound the transported high-height tail in CF10
> by an already available single-cycle resource?

A positive answer must retain the same image event and its fiber,
including canonical seams. A negative control must realize the whole
weighted packet in one common field; independently repairing the local
germ of each pair does not answer this question.

## Independent check

The noncoauthor identity_check helper independently accepted CF2's
reset-spacing multiplicity, the negative Lambda seam exponent in CF5,
the raw-weight inequality CF8, and the common-affine high-height
translation CF9–CF10. Its stated guards are retained:
ordered images throughout; the W_P^2 factor if normalized probabilities
are used; no inferred lower bound on Q_(<=J); and no substitution of
native high-height mass for the transported endpoint-weighted tail.
These are independent algebraic checks, not a numerical experiment or a
re-certification of the full imported fixed-row population chain.

Return state: private receipt complete; awaiting root integration and any
narrow requested countercheck. No remote publication has been attempted.
