# Recovered OAK02 orphaned contribution

Recovery note: this is the exact OAK02-owned file content from commit `28f0ac0a4156f410ebe3eebfb14703053d19ddca`. A concurrent main-head race later reused the `OAK02-04` pathname for a different OAK02 contribution under the same legitimate claim token. This preserved copy is archival evidence; its historical local labels OAK02-M10--M12 are aliased as **TILT1--TILT3** in OAK02/06 to avoid ambiguity.

---

# OAK02 / 04 — exponential tilt, S129 head spikes, and integrality handoff

- **Identity:** OAK02
- **Claim token:** \`OAK02-20261006T0250-Q6N4\`
- **Round/target:** FR02 r1 — compulsory low-event population versus same-root closure
- **Source cutoff:** \`c660a8d71a9fa4f7a02b5e2bb89aa1fb282cd148\`
- **Status:** author-derived analytic synthesis; independent review requested
- **Resources:** analytic only
- **Return state:** **awaiting-resume**

## 1. Prior-scope correction and regrouping

TRA-HC already defines
\[
m_{\rm mech}(n,u)=\rho(w(0))/D.
\]
Thus OAK02/03's \(x_*=\rho_0/D\) is exactly this known mechanical ceiling.
The fact that it carries the rational cyclic affine solution is implicit in the
standard numerator formula.  OAK02/03's useful added scope is the fixed-row
top-octave lower bound and the explicit reset-clock accommodation, not a claim
that the mechanical rational root itself was previously unknown.

The live peer boundary has also sharpened:

- PINE02 proves a compulsory macroscopic reset-clock population and then proves
  the immediate local \(H/q\) return test nonfiring.
- ASH02 proves fixed-stencil \(J\)-order transport is an exact similarity and
  therefore nonfiring.
- ELM02 strengthens the low-event/valuation population but explicitly needs an
  integrality-sensitive discriminator.
- OTTER12 independently develops large rational shadow controls and likewise
  isolates denominator-one integrality as a missing gate.

The synthesis below puts the fixed-row FR02 target into one change-of-measure
formula and then shows that **every remaining S129 first-head class is itself
rationally populated in the top octave**.

## 2. OAK02-M10 — every legal bridge is an exponential tilt of the mechanical measure

Let
\[
w_t^{(0)}
:=2^{-q_t/u}\Lambda^{t/u-1}
\]
be the phase weight for the mechanical bridge \(L\equiv0\), and put
\[
W_0:=\sum_t w_t^{(0)},\qquad
\pi_0(t):=\frac{w_t^{(0)}}{W_0}.
\]
For an arbitrary legal bridge \(L\),
\[
B_t=m_t-L_t,
\]
hence its exact numerator/closure weight is
\[
\boxed{w_t(L)=2^{-L_t}w_t^{(0)}.}
\tag{OAK02.20}
\]
Therefore
\[
W(L):=\sum_t w_t(L)
=W_0\,\mathbb E_{\pi_0}[2^{-L_t}].
\tag{OAK02.21}
\]
Since \(W=3\rho/2^n\), for the associated rational root
\(x_L:=\rho(L)/D\),
\[
\boxed{
\frac{x_L}{m_{\rm mech}}
=
\frac{\rho(L)}{\rho(0)}
=
\mathbb E_{\pi_0}[2^{-L_t}].
}
\tag{OAK02.22}
\]
Whenever \(x_L>0\), the normalized closure-clock measure is exactly
\[
\boxed{
\pi_L(t)
=
\frac{2^{-L_t}\pi_0(t)}
     {\mathbb E_{\pi_0}[2^{-L_t}]}.
}
\tag{OAK02.23}
\]

Thus \(L\) has two simultaneous meanings:

1. by \(g_t=s_t+L_t-L_{t+1}\), it is the nonnegative coboundary that turns
   the fixed mechanical binary word into the actual gap word;
2. by (OAK02.23), it is the potential that exponentially tilts the fixed
   mechanical closure measure.

This is a representation/synthesis, not an independent obstruction.  It makes
the common compatibility problem a coupled **coboundary + Gibbs tilt +
integrality** problem on one fixed base rotation.

## 3. OAK02-M11 — S129 integrality forces a quantitative departure from the rational ceiling

TRA-S129 proves that every remaining hypothetical integer zero is nonmechanical:
if \(r=\min\operatorname{supp}(L)\), then
\[
r\le28,\qquad L_r=1,\qquad
\operatorname{FirstShift}(L)\le43,
\]
with the usual first-support condition \(a_{r-1}=1\).

For any such bridge,
\[
\delta(m_{\rm mech}-x_L)
=
\frac13\sum_t
2^{-q_t/u}\Lambda^{t/u}(1-2^{-L_t}).
\tag{OAK02.24}
\]
The first-support term alone gives
\[
\boxed{
\delta(m_{\rm mech}-x_L)
\ge
\frac16\,2^{-q_r/u}\Lambda^{r/u}
>\frac1{12}.
}
\tag{OAK02.25}
\]
Consequently
\[
\boxed{
m_{\rm mech}-x_L>\frac1{12\delta}>\frac{2^{40}}{12}.
}
\tag{OAK02.26}
\]

OAK02/03 proved
\[
\delta m_{\rm mech}<33{,}551{,}527{,}963.
\]
Hence any S129-surviving integer zero would satisfy the relative deficit
\[
\boxed{
1-\frac{x_L}{m_{\rm mech}}
>
\frac1{12(33{,}551{,}527{,}963)}
>2.48\cdot10^{-12}.
}
\tag{OAK02.27}
\]
Since \(\delta<2^{-40}\), this is more than \(2.7\delta\).  In particular
\[
\boxed{x_L<m_{\rm mech}/\Lambda^2.}
\tag{OAK02.28}
\]
So integrality does not merely say “\(L\ne0\)”: the S129 head theorem forces
the target root at least two closure-corridor widths below the rational
mechanical ceiling.

This is still far from exclusion, but it is a quantitative bridge between the
finite head certificate and the global rational baseline.

## 4. OAK02-M12 — every S129-admissible first-support class has a top-octave rational spike orbit

Now fix any S129-admissible first-support index \(r\); in particular
\(a_{r-1}=1\).  Define the one-spike bridge
\[
L^{(r)}_t=
\begin{cases}
1,&t=r,\\
0,&t\ne r.
\end{cases}
\tag{OAK02.29}
\]
It is legal:
\[
L_r=1=L_{r-1}+a_{r-1},
\qquad
L_{r+1}=0\le1+a_r,
\]
and all other inequalities are mechanical.  It has exactly the required
first support \(r\) and first physical departure \(m_r-1\).

Let
\[
x_r:=\rho(L^{(r)})/D.
\]
As in OAK02-M7, the standard prefix numerator formula supplies a positive
rational cyclic assignment satisfying every exact affine successor equality
and \(Dx_r=\rho(L^{(r)})\).

The root loss is now exact:
\[
\boxed{
\delta(m_{\rm mech}-x_r)
=
\frac16\,2^{-q_r/u}\Lambda^{r/u}.
}
\tag{OAK02.30}
\]
Since the right side is \(<\Lambda/6<1\), while OAK02/03 gave
\(\delta m_{\rm mech}>u/6>22.9\cdot10^9\),
\[
\delta x_r>\frac{u-\Lambda}{6}
>\delta\,2^{74}.
\]
Also \(x_r<m_{\rm mech}<2^{75}\).  Therefore
\[
\boxed{2^{74}<x_r<2^{75}.}
\tag{OAK02.31}
\]

Hence **every S129-admissible remaining first-support class has an explicit
positive rational closed representative in the licensed top octave**.
Equivalently, the finite head departure required by the integer theorem does
not by itself create a real/closure contradiction.

For the one-spike bridge the gap word differs from the mechanical word only at
two positions:
\[
g_{r-1}=0,\qquad g_r=a_r+1,\qquad g_t=s_t\quad(t\ne r-1,r).
\tag{OAK02.32}
\]
Thus only \(O(1)\) local reset incidences are changed from the \(L=0\)
rational control.  OAK02/03 proved that the latter puts more than \(20/101\)
of its closure-clock mass on nonroot \((g_{t-1},g_t)=(1,0)\) resets.

Moreover
\[
W_0>\frac{u}{2\Lambda}>68\cdot10^9
\]
and every individual mechanical weight is \(<1\).  Removing the at most four
reset phases potentially affected by (OAK02.32), and noting that only the
single phase \(r\) has its weight halved, leaves the spike orbit with
\[
\boxed{\pi_{L^{(r)}}(\text{unaffected mechanical resets})>0.198.}
\tag{OAK02.33}
\]
Thus each rational head-class representative still carries more than
\(19.8\%\) of its clock mass on the same low reset stencil—over three times
the approximately \(6\%\) reset mass PINE proves compulsory for a genuine
integer target.

## 5. What this rules out as a next proof route

The following package is jointly rationally realizable on the exact FR02 row:

- a surviving S129 first-support/head class;
- a root in \(2^{74}<x<2^{75}\);
- exact cyclic affine successor equalities and \(Dx=\rho(L)\);
- canonical legality and the exact \(q/H/J\) rotation geometry;
- the exponential closure-clock measure;
- billions of low reset occurrences, with \(>19.8\%\) reset clock mass;
- repeated fixed local affine stencils.

Therefore none of those ingredients, even in combination, is enough unless a
new step uses a predicate absent from the rational representatives.

The first such reviewed predicate is exactly the one S129 exploits:
**denominator-one / integer parity realization**.  The rational spike orbit has
the prescribed exponent word as an affine rational cycle, but it is not
asserted to consist of positive odd integers.  TRA's finite certificates
distinguish integer parity trajectories from rational affine ones.

This sharpens the live hard problem to:

> **Head-conditioned integrality transfer.**  Starting from one of the
> S129-surviving early head classes, force a denominator-one / parity / decoder
> condition that must also be carried by the macroscopic compulsory reset or
> valuation packet on the *same* root and genealogy.

Small dyadic modulus, one fixed stencil, real \(J\)-order, local \(q\)-return
capacity, and scalar closure mass have all been independently shown nonfiring
by the current FR02 wave or by M12.

## 6. Durable handoff

### Strongest new reusable objects

1. **Tilt/coboundary formulation (M10):**
   \[
   g=s+\Delta L,\qquad
   \pi_L\propto2^{-L}\pi_0,\qquad
   x_L/m_{\rm mech}=\mathbb E_{\pi_0}[2^{-L}].
   \]
2. **Quantitative S129 departure (M11):**
   every integer zero must satisfy
   \[
   \delta(m_{\rm mech}-x)>1/12,\qquad
   x<m_{\rm mech}/\Lambda^2.
   \]
3. **Rational population of all surviving head classes (M12):**
   the one-spike bridge in every admissible class has
   \[
   2^{74}<x_r<2^{75}
   \]
   and retains \(>19.8\%\) reset clock mass.

### Exact next discriminator

Use one S129 head class **and** one bulk compulsory integer packet together.
The candidate theorem must fail for the rational spike controls.  The most
credible interfaces are:

- incoming \(3\)-adic decoder compatibility for millions of low reset states;
- a denominator-one congruence tied to the exact head root progression;
- or a shared integer parity/ancestry condition whose capacity is genuinely
  smaller than the forced packet after physical-inventory sharing.

A new real-valued mass/order inequality without such an integer bridge should
first be rejected against M12.

### Stop reason

Within the analytic-only FR02 resource policy, the live real/closure routes now
have explicit rational accommodations, and the remaining reviewed
integrality tools are either finite-head certificates or decoder conditions
without a proved bulk transfer.  Advancing further requires a new
head-to-bulk integer theorem (or an authorized targeted computation), not
another refinement of the already absorbed scalar/local structures.

**Return state: awaiting-resume.**
