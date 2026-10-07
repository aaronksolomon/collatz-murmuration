# OTTER12/02 independent audit — zero-height selected descendants and entry mass

Disposition: accept the root-authored entry-cover lemma and its constants,
with the exact zero-height branch condition and indexing guards below.
This is an endpoint resource identity on the same actual cycle. No entry
mass cap or integer-cycle exclusion has been proved.

No scans, numerical research, remote edits, or new identity claims were
used. The directly relevant FIFO source was personally read at main
fb2cff1ec6569d6e4ba1f522b4e0596c839efab5:
FALCON12/19 work, blob 9a71137a7682ca53f57b336316d87ed6643c817f,
sections QSA2–QSA3 only. Its broader resonance and stopping claims are
not re-audited here.

## ZE1. Exact cyclic cover

Retain one actual positive integer cycle with state floor X_t>=K>0,
and its quotient representation

~~~math
e_t=1+ab_t,\qquad
b_t=c_t+H_t-H_{t+1}\ge0,
\qquad a\ge1,\quad c_t\in\{0,1\},\quad H_t\ge0.
~~~

The height and symbols are periodic. Write the harmonic weight as
mathcal(H) to distinguish it from the quotient height:

~~~math
J_t=(X_t+1)^{-1},\quad J=\sum_tJ_t,
\quad \mathcal H(A)=\sum_{t\in A}X_t^{-1},
\quad \mathcal H_{\rm orb}=\sum_tX_t^{-1}.
~~~

Let I_3 be OTTER's same actual depth-three, third-shell-selected,
strong-low set, and put

~~~math
I_0=I_3\cap\{t:H_t=0\},\qquad
V=\{v:H_v=0,\ b_{v-1}>0\}.
\tag{ZE1}
~~~

On an exponent-one edge b_j=0, the height law gives
H_(j+1)=H_j+c_j. If a later point on the same one-run has height zero,
nonnegativity therefore forces every earlier height on that run prefix
to be zero and every traversed c_j to be zero.

Trace a member t of I_0 back to the start v of its unique maximal cyclic
one-run. Then v belongs to V. Its offset r from that start satisfies
r>=3, because the three actual incoming exponents of t are one.

For precision, the forced zero mechanical bits are on the edges from v
through t-1. The selected source's own outgoing bit c_t need not be zero:
b_t=H_t=0 allows H_(t+1)=c_t=1.

The set V as defined may contain phases with b_v>0. For those phases
the selected offset set below is empty. For v in V with b_v=0, let B_v
be the length of its maximal one-run, and define exactly

~~~math
A_v=\{r\in\{3,\ldots,B_v-1\}:v+r\pmod u\in I_0\}.
\tag{ZE2}
~~~

All selected phases occur once in this representation. The offsets are
the unique offsets within one maximal run, not arbitrary repeated turns
around the cycle. A positive cycle cannot consist entirely of exponent-one
edges, so the run decomposition is finite. If there are no selected phases
or no outgoing one-edges, the relevant sets are empty and the inequalities
below remain valid.

## ZE2. Shifted reciprocal transport and the exact threshold

On each one-edge, X_(j+1)+1=(3/2)(X_j+1), hence
J_(j+1)=(2/3)J_j. Consequently the exact cover gives

~~~math
\boxed{
J(I_0)=\sum_{v\in V}J_v
\sum_{r\in A_v}(2/3)^r
\le\frac89\sum_{v\in V}J_v.
}
\tag{ZE3}
~~~

The coefficient is the full comparison tail
sum_(r>=3)(2/3)^r=8/9. The actual selected offset sets may be
nonconsecutive; no interval or uniform selector distribution is assumed.

These are physical shifted reciprocals on the periodic actual cycle,
so no canonical-clock Lambda seam factor occurs. The formula is equally
valid for a maximal run crossing the chosen root representative.

Because X_t>=K,

~~~math
\boxed{
\mathcal H(I_0)
\le\frac{K+1}{K}\frac89\sum_{v\in V}J_v.
}
\tag{ZE4}
~~~

Thus the proposed entry cap

~~~math
\boxed{
\sum_{v\in V}J_v
\le\frac{3K}{224(K+1)}\mathcal H_{\rm orb}
}
\tag{ZE5}
~~~

would imply mathcal(H)(I_0)<=mathcal(H)_orb/84, since

~~~math
\frac{K+1}{K}\frac89\frac{3K}{224(K+1)}=\frac1{84}.
~~~

ZE5 therefore excludes the separately asserted branch
mathcal(H)(I_0)>mathcal(H)_orb/84. It is not an unconditional exclusion
of zero-height states, and this audit does not prove ZE5.

Equivalently, whenever the established depth-three strong-low theorem
gives mathcal(H)(I_3)>mathcal(H)_orb/42, as on its stated a>=14,
K>=257 and licensed-slope branch, ZE5 would force

~~~math
\mathcal H(I_3\cap\{H_t>0\})>\mathcal H_{\rm orb}/84.
\tag{ZE6}
~~~

This is a same-packet entry-mass versus positive-height alternative.

## ZE3. Global stationarity does not supply the required entry cap

Put

~~~math
J_N=\sum_{b_t>0}J_t,\qquad
V_{\rm all}=\{v:b_{v-1}>0\}.
~~~

The successor images of the one and non-one sources partition the whole
cycle. Therefore

~~~math
\boxed{
\sum_{v\in V_{\rm all}}J_v
=J-\frac23(J-J_N)
=\frac J3+\frac23J_N.
}
\tag{ZE7}
~~~

Since V is only a subset of V_all, this supplies the weaker estimate

~~~math
\mathcal H(I_0)
\le\frac{K+1}{K}
\left(\frac{8J}{27}+\frac{16J_N}{27}\right).
\tag{ZE8}
~~~

Even when J_N is small and K large, its leading scale is about
8*mathcal(H)_orb/27, far above mathcal(H)_orb/84. The exact global
identity therefore does not furnish ZE5. A selected zero-height entry
bound is still required.

## ZE4. Baseline and defect-drop entries are different resources

At an entry v in V,

~~~math
b_{v-1}=c_{v-1}+H_{v-1}.
\tag{ZE9}
~~~

There are two disjoint cases:

* Baseline entry: H_(v-1)=H_v=0. Then b_(v-1)>0 forces
  c_(v-1)=b_(v-1)=1. This is not a quotient-height change edge and
  does not itself contain an occupied positive-height defect cell.
* Defect-drop entry: H_(v-1)=h>0, H_v=0, and b_(v-1)=c_(v-1)+h.
  This empties the positive quotient backlog. It does not imply b>=2:
  h=1,c=0 gives b=1.

FALCON19's FIFO definitions are
s_t=floor(tk/u), B_t=s_t-H_t, arrivals p_j, and service times q_j.
They give

~~~math
S(H)=\sum_j2^{aj}\bigl(F(p_j)-F(q_j)\bigr),
\qquad F(t)=2^t3^{u-t}.
\tag{ZE10}
~~~

At a baseline entry across edge v-1, exactly one new unit arrives and
is served immediately, so p_j=q_j=v and its primitive delay cost is zero.
For the cyclic root v=0, the FIFO convention uses boundary time u:
the precise equality is p_j=q_j=u, not zero. Physical entry weight is
still the positive J_0.

At a defect-drop entry, all h old backlog units are served at that
boundary; their arrival times are earlier. If c_(v-1)=1, the additional
new arrival is again served immediately and has zero delay cost. This
matches the exact quotient recurrence and the FIFO source; it does not
by itself compare primitive delay mass to physical entry weight.

Indeed let Y=X_v and e=e_(v-1)=1+a*b_(v-1). The physical entry ratio is

~~~math
\boxed{
\frac{J_v}{J_{v-1}}
=\frac{2^eY+2}{3(Y+1)}.
}
\tag{ZE11}
~~~

For Y>=K and e>=2 this gives

~~~math
\frac{2^eK+2}{3(K+1)}
\le\frac{J_v}{J_{v-1}}<\frac{2^e}{3}.
\tag{ZE12}
~~~

The amplification carries the full exponential factor
2^(1+a(c_(v-1)+H_(v-1))). Even a baseline b=1 entry has an
a-dependent amplification. The local relation and state floor therefore
do not justify an a-uniform constant charging entry J to predecessor J.
This observation asserts no existence of cycles realizing arbitrary
large parameters.

Likewise, the FIFO identity does not automatically bound defect-entry
J by S(H). Baseline entries have positive physical weight and zero
individual delay cost, while defect entries require a proved conversion
between two different weight systems. No such conversion has been
provided by the identities audited here.

## ZE5. Verdict and stopping boundary

The exact cover, cyclic interpretation, 8/9 constant, floor conversion,
3K/[224(K+1)] threshold, global stationarity and FIFO split are accepted
with the guards above. They identify an actual same-packet endpoint
resource, not a separately chosen defect population.

The missing input is an upper bound for the selected zero-height entry
mass in ZE5, handling both baseline and defect-drop entries. The global
reset identity and the primitive FIFO mass identity do not supply that
bound. Therefore this is a useful resource reduction and a precise
method boundary, not a completed zero-height or integer-cycle exclusion.

Return state: independent audit complete; awaiting root's durable handoff.
