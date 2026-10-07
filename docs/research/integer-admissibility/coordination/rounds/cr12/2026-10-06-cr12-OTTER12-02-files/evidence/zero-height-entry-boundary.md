# OTTER12/02 — zero-height selected mass as an exact reset-entry charge

Status: focused analytic boundary refinement, co-developed with root;
the structure_explorer helper independently checked root's entry
amplification and sufficient constant. No remote write, new identity,
scan, or numerical experiment. The prior ORCA audit is unchanged.

This note retains the exact target and selected packet from
`otter12-02-orca-qh-independent-audit.md`, at ORCA18 blob
`ec6d69a731977d63add9363c1404b10370b2080d`. It makes one attempt at that
receipt's OQ9. It does not prove the desired harmonic upper bound.

## ZE1. One common profile, and the correct local pieces

Use the actual quotient profile
~~~math
b_t=(e_t-1)/a=c_t^{(q)}+H_t-H_{t+1}\ge0,\qquad H_t\ge0.
~~~
Retain the same actual integer cycle, the global floor $X_t\ge K$,
$K=2^{71}$, and the zero-height selected packet
~~~math
\mathcal I_0=
\{t:H_t=0,\ d_t^{(3)}=1,\
e_{t-3}=e_{t-2}=e_{t-1}=e_t=1,\
X_t\le L_R\}.
~~~
Write
~~~math
Z_t=X_t+1,\quad J_t=1/Z_t,\quad
J=\sum_tJ_t,\quad
\mathcal H=\sum_t1/X_t,\quad \rho=2/3.
~~~
All indices are cyclic on the one existing witness.

A maximal H=0 plateau is **not** necessarily a one-run. At an internal
edge with both endpoint heights zero, b_t=c_t^{(q)}. A mechanical one
therefore gives a contraction edge $e_t=a+1$ without any positive-height
defect.

Instead partition by actual non-one edges. Define the zero-height reset
entries
~~~math
\mathcal V_0=\{v:H_v=0,\ b_{v-1}>0\}.
~~~
For each v, let B_v be the maximal number of consecutive actual one-edges
starting at v. B_v=0 is allowed, so consecutive non-one edges cause no
exception.

Every t in $\mathcal I_0$ has a unique preceding actual reset entry v.
Backward induction on its incoming one-edges uses
~~~math
b_j=0\Longrightarrow H_{j+1}=H_j+c_j^{(q)}.
~~~
Since H_t=0 and both summands are nonnegative, every predecessor within that
one-run also has height zero, so the entry v belongs to $\mathcal V_0$.

If t=v+j, the incoming-depth requirement gives j>=3 and the outgoing-one
requirement gives j<=B_v-1. Along that prefix,
~~~math
H_{v+j}=\sum_{\ell=0}^{j-1}c_{v+\ell}^{(q)}.
~~~
Thus the exact eligible offset set is
~~~math
\mathcal A_v=
\left\{j:
3\le j\le B_v-1,\
\sum_{\ell=0}^{j-1}c_{v+\ell}^{(q)}=0,\
d_{v+j}^{(3)}=1,\
X_{v+j}\le L_R
\right\}.
\tag{ZE1}
~~~
This is a disjoint cover of the original selected packet.

The sum ends at j-1 deliberately. A source with H=0 and an outgoing
mechanical one may leave H=0 through an actual exponent-one edge; that
source can still be selected. No fourth zero mechanical bit is imposed.

## ZE2. Exact boundary representation and a sufficient charge

The shifted state evolves exactly along every actual one-edge:
~~~math
Z_{v+j}=(3/2)^j Z_v,\qquad J_{v+j}=\rho^jJ_v.
~~~
Hence
~~~math
\boxed{
J(\mathcal I_0)
=\sum_{v\in\mathcal V_0}J_v
  \sum_{j\in\mathcal A_v}\rho^j.
}
\tag{ZE2}
~~~
The physical harmonic mass has the equally exact form
~~~math
\boxed{
\mathcal H(\mathcal I_0)
=\sum_{v\in\mathcal V_0}
 \sum_{j\in\mathcal A_v}
 \frac{\rho^jJ_v}{1-\rho^jJ_v}.
}
\tag{ZE3}
~~~
These are actual endpoint charges on one profile, not independently chosen
replacement one-runs.

Since every offset is at least three,
~~~math
\sum_{j\in\mathcal A_v}\rho^j
\le\sum_{j=3}^{\infty}\rho^j
=\frac89.
~~~
Also $1/X_t\le((K+1)/K)J_t$. Therefore
~~~math
\boxed{
\mathcal H(\mathcal I_0)
\le\frac{K+1}{K}\frac89
      \sum_{v\in\mathcal V_0}J_v.
}
\tag{ZE4}
~~~
Entries with an empty $\mathcal A_v$ may be omitted from this upper bound
if that stronger selected-entry restriction is retained explicitly.

A sufficient condition for the OQ9 target is precisely
~~~math
\boxed{
\sum_{v\in\mathcal V_0}J_v
\le\frac{3K}{224(K+1)}\,\mathcal H
\quad\Longrightarrow\quad
\mathcal H(\mathcal I_0)\le\mathcal H/84.
}
\tag{ZE5}
~~~
The constant checks because $(8/9)(3/224)=1/84$.
This condition is sufficient, not necessary. ZE2 retains the sharper local
offset mask if a future theorem can use it.

No independent obstruction follows merely from rewriting the selected mass
as this boundary charge.

## ZE3. Baseline and positive-height-drop entries are distinct resources

Split $\mathcal V_0$ into the disjoint classes
~~~math
\mathcal V_{\rm base}
=\{v:H_{v-1}=H_v=0,\ c_{v-1}^{(q)}=1\},
~~~
~~~math
\mathcal V_{\rm drop}
=\{v:H_{v-1}>0,\ H_v=0\}.
~~~
Legality gives
~~~math
b_{v-1}=1\quad(v\in\mathcal V_{\rm base}),
~~~
and
~~~math
b_{v-1}=H_{v-1}+c_{v-1}^{(q)}
\quad(v\in\mathcal V_{\rm drop}).
~~~
These classes exhaust $\mathcal V_0$.

At any incoming edge, put e=e_(v-1), Z=Z_(v-1). Then
~~~math
Z_v=\frac{3Z+2^e-2}{2^e},
\qquad
\boxed{
\frac{J_v}{J_{v-1}}
=\frac{2^eZ}{3Z+2^e-2}.
}
\tag{ZE6}
~~~
Thus the exact zero-height entry charge equals
~~~math
\sum_{v\in\mathcal V_{\rm base}}
\frac{2^{a+1}Z_{v-1}}
     {3Z_{v-1}+2^{a+1}-2}J_{v-1}
+
\sum_{v\in\mathcal V_{\rm drop}}
\frac{2^{1+a(H_{v-1}+c_{v-1}^{(q)})}Z_{v-1}}
     {3Z_{v-1}+2^{1+a(H_{v-1}+c_{v-1}^{(q)})}-2}J_{v-1}.
\tag{ZE7}
~~~

The first class has no positive-H cell at either incident phase. A
defect-only local charge would omit it entirely. The second class genuinely
marks a positive-height boundary, but its entry weight is amplified by ZE6;
it cannot be replaced by the unamplified harmonic mass at positive H.
For large Z the factor approaches $2^e/3$, so no small uniform
amplification bound follows from this geometry.

This is the exact missing split: a closing entry estimate must control both
baseline zero-height resets and positive-height drops on this same profile.

## ZE4. The one global reset balance is much too coarse

Let $\mathcal N=\{t:b_t>0\}$, let $J_N=\sum_{\mathcal N}J_t$,
and let $\mathcal V_{\rm all}=\{t+1:t\in\mathcal N\}$.
Stationarity of the total shifted mass and the exact one-edge law give
~~~math
0=-\frac13(J-J_N)
  +\sum_{t\in\mathcal N}(J_{t+1}-J_t).
~~~
Therefore
~~~math
\boxed{
\sum_{v\in\mathcal V_{\rm all}}J_v
=\frac13J+\frac23J_N.
}
\tag{ZE8}
~~~
This identity handles consecutive non-one edges as written.

The zero-height entries form only a subset of these reset successors.
Using ZE8 in place of a selected zero-height entry bound gives
~~~math
\mathcal H(\mathcal I_0)
\le\frac{K+1}{K}\frac8{27}(J+2J_N).
\tag{ZE9}
~~~
SCL7 supplies
~~~math
J_N\le
\frac{K+1}{K(2^{a+1}-2)}J.
~~~
Even after this small non-one-source correction, the resulting coarse
ceiling has leading coefficient $8/27$, far above $1/84$.
This does not show that the actual packet attains that ceiling; it shows
that the derived balance does not prove the desired upper bound.

In particular, the small shifted mass at non-one **sources** does not imply
small shifted mass at their reset **successors**. ZE8 quantifies exactly why
the incoming amplification cannot be discarded.

## ZE5. Focused disposition

The geometric zero-height attempt yields a rigorous representation and a
specific boundary resource, but not the OQ9 harmonic bound.

A successful continuation would need, on the same actual primitive target,
either the sufficient selected-entry estimate ZE5 or a sharper bound on
the masked entry charge ZE2. Such a theorem must retain the baseline class
$\mathcal V_{\rm base}$, or prove a target-specific reason why its selected
mass is small. Aggregate defect counts, positive-height source mass, and the
unselected reset balance do not supply that allocation.

No local construction here is promoted to a global legal replacement
profile or integer cycle. No minimum-root equality is used. The selected
third-shell bit, depth-three past, physical low window and quotient profile
remain attached to the original phases throughout.

This is the stopping boundary for the focused OQ9 attempt: the missing
quantity is now the explicitly amplified zero-height reset-entry mass,
not an unspecified plateau count.

## ZE6. Strongest-prior interface: FIFO delay cost and the existing rung bound

The directly relevant changed-source interface was read at main
`70732e33ae8a70a43c3a702f6637b40473e1f4b6`:

- FALCON12/19, blob `9a71137a7682ca53f57b336316d87ed6643c817f`,
  QSA2--QSA3's FIFO coordinates and arrival/service mass identity;
- KITE12/24, blob `73b1871cde7c38b1dfbc3ad0d503aca10437c017`,
  HSO35's two-branch primitive-rung synthesis.

Only the interface needed here is used; this is not a certification of all
claims in either file.

FALCON already represents quotient height by ordered unit arrivals p_j and
service times q_j>=p_j:
~~~math
H_t=\#\{j:p_j\le t<q_j\},
~~~
and writes the primitive mass as
~~~math
S(H)=\sum_j2^{aj}\bigl(F(p_j)-F(q_j)\bigr),
\qquad F(t)=2^t3^{u-t}.
~~~
At an entry in $\mathcal V_{\rm base}$, the prior backlog is zero and the
one newly arriving unit is served immediately:
~~~math
p_j=q_j=v.
~~~
Its primitive delay contribution is exactly zero. At a root entry v=0,
use its canonical terminal lift v=u for this FIFO statement.

At an entry in $\mathcal V_{\rm drop}$, the service batch clears a
nonzero backlog. Its previously waiting units have p_j<v=q_j and carry
positive primitive delay cost. If a new unit also arrives at v, that
additional unit can have zero delay. Thus the baseline/drop distinction in
ZE7 has an exact existing FIFO meaning.

This identifies the missing allocation more sharply; it is not a new
independent primitive-mass budget. Immediate service can create a physical
zero-height reset weight even though its own primitive delay cost vanishes.

KITE HSO35 already obtains a primitive-rung lower bound whichever QH branch
wins: direct first-layer mass on the positive branch, or physical
factor-injection/change-count pressure on the zero branch. Its bound may
remain weak and does not locate positive quotient height on the selected
packet.

Accordingly, the intended gain of ZE5 is the stronger **weighted placement
selector**, not a claim that the QH split currently blocks every possible
rung deduction. If ZE5 were proved by a target-specific restriction, it
would force positive height on the physical selected packet. The present
entry representation does not prove that restriction and does not replace
the already available KITE rung synthesis.

