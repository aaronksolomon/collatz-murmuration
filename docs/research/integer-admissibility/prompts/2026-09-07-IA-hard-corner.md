# Follow-on: Small Theorems At The Hard Corner

Continue your relative-response return in this thread. The original IA
context remains as supplied; below is only the corrected integration and
subsequent theory/compute delta. Please pursue a small, proved advance in
one coherent hard direction. Prefer a new structural implication over another
reformulation, easier numerical bound, or broad route survey.

**Numerical bounding work is prohibited unless the bound can clearly lead
to a generic row-exclusion mechanism.** Before invoking this exception,
state the row family, exact exclusion implication, and why the proposed
bound would discharge a substantive hypothesis of that mechanism. Improving
a finite threshold, constant, or easy-row estimate alone does not qualify.

## 1. Corrections To Your Return

Retain $n=u+z$, $0<z<u$, $\gcd(u,z)=1$, $D=2^n-3^u>1$.
Use canonical $j_t(L)=t+\lfloor tz/u\rfloor-L_t$ for one positions and
$\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}$ for your $\mathsf B_L$.
Write $\mathbf k=L-K$ for your relative $d$; reserve $d$ for the row gcd.

- `OAC-R21` refutes **ambient legal exposure-only** bottom descent. Its
  parent is neither zero nor cycle-facing; zero-cycle `BMC`/`MCC` remain open.
- $\mathbf k\mapsto L-\mathbf k$ is **order reversing**. Its domain is
  a finite bounded integer difference-constraint set, not a scaling cone.
  Strict response positivity requires $\mathbf k\ne0$.
- Canonical means **maximum-walk root**, not automatically minimum state.
  Minimum-root locking is proved under the additional condition

  ```math
  x_{\min}>[3(2^{\mu_{n,u}}-1)]^{-1},\qquad
  \mu_{n,u}=\min_{1\le t<u}
  \frac{\lfloor tn/u\rfloor+1-t\log_2 3}{t}.
  ```

  Containment as nonnegative cumulative valuation difference survives
  without locking; the minimum-state interpretation is conditional.
- Your stochastic recurrence/product already occur in `GES-R2`. Explicit
  positive weights, relative denominator, composition, hysteresis and
  laminar block identities were verified. None forces an integral response
  or localizes full-$D$ cancellation to an individual block.
- Universal positivity/averaging alone cannot distinguish neutrality.
  This is not impossibility of all Archimedean arguments. Prime denominator
  dichotomy is not impossibility of nonlinear, legality-sensitive decision.

## 2. Subsequent Response Theory — Proved

For a fixed legal parent, abbreviate

```math
\begin{aligned}
\operatorname{Desc}(L)&=\{\mathbf k\in\mathbb Z^{u+1}:k_0=k_u=0,
\ 0\le k_t\le L_t,\ k_{t+1}-k_t\ge-g_t(L)\},\\
\mathbf f(\mathbf k)&=\operatorname{Resp}_L(\mathbf k),\qquad
\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}\mathbf f=2^{\mathbf k}-\mathbf1.
\end{aligned}
```

`RR-R9`: for every $m\ge1$,

```math
\exists\mathbf y\in\mathbb Z^u:\mathsf A\mathbf y\equiv2^{\mathbf k}-\mathbf1\pmod m
\iff\gcd(D,m)\mid\rho(K)-\rho(L).
```

Thus moduli coprime to $D$ impose no solvability condition. Nonetheless,
response precision retains **exactly** truncated relative height:

```math
[\mathbf f(\mathbf k)]_{2^b}=[\mathbf f(\mathbf k')]_{2^b}
\iff\min(\mathbf k,b)=\min(\mathbf k',b),\qquad
\text{injective on all }\operatorname{Desc}(L)\iff b\ge\operatorname{ht}(L).
```

Rational residues use odd denominators. Even without integrality,
$\nu_2(X_t^{\mathrm{odd}}(L)+f_t)=k_t$ and
$f_t\equiv\mathbf1_{\{k_t>0\}}\pmod2$. Each attained precision class
is a legal child interval $[K^-,K^+]$.

`RR-R10`–`R11`: its attained response extrema are
$\mathbf f^-=\mathbf f(L-K^+)$ and $\mathbf f^+=\mathbf f(L-K^-)$.
For the common residue $\mathbf f^{[b]}$, define

```math
\operatorname{BoxInt}_t=[f_t^-,f_t^+]\cap(f_t^{[b]}+2^b\mathbb Z).
\qquad
\exists t:\operatorname{BoxInt}_t=\varnothing
\Longrightarrow\text{no relative-neutral child in the class}.
```

If all boxes are singleton, test their vector $\mathbf f^*$ by
$\mathbf1+\mathsf A\mathbf f^*=2^{\mathbf k^*}$ and legal class membership.
Uniqueness of a **possible integral response** need not identify the hidden
child. Every coordinate is a positive cell-mass test: for removed filter
$F=I(L)\setminus I(K)$,

```math
D f_t=\operatorname{Mass}_{L,t}^{\mathrm{resp}}(F),\qquad
D f_0=4S_+(F),\qquad
D\mid\operatorname{Mass}_{L,t}^{\mathrm{resp}}(F)\iff D\mid S_+(F).
```

Different real envelopes, one modular obstruction. `RR-R12` disproves
coarse root-box dominance on a two-child precision-one class at $(13,8,5)$:

```math
\operatorname{BoxInt}_0=[2432/1631,3456/1631]\cap2\mathbb Z=\{2\},
\quad
\operatorname{BoxInt}_1=[3648/1631,5184/1631]\cap2\mathbb Z=\varnothing.
```

But the stronger scalar root-mass lattice already rejects it:
$[2432,3456]\cap(2432+1024\mathbb Z)\cap1631\mathbb Z=\varnothing$.
No advantage over all licensed scalar tests has been proved. These are
relative-fiber tests; absolute-zero descent additionally requires a zero parent.

## 3. Absolute-State Carriers And Composable Certificates — Proved

A carrier is **proper** when it contains at least two necklaces and two
canonical endpoint phases. Physical ambiguity and hypothetical zero-state
uniqueness are different notions.

`TRA-S1`–`S6`: write $w=ps$ at its first prefix satisfying
$|p|+|p|_1\ge n+u-\log_2D$. Put $|p|=k$, $|p|_1=A$,
$N=n-k$, $U=u-A$. A single-root observation is

```math
(k,A,r_2,r_3),\qquad
r_2=[-3^{-A}\rho(p)]_{2^k},\quad r_3=[2^{-N}\rho(s)]_{3^U}.
```

It decodes $p$ exactly, leaving the carrier
$\mathcal C=\{ps:|s|=N,|s|_1=U,\rho(s)\equiv2^Nr_3\pmod{3^U}\}$.
Let $R$ be the CRT representative of $(r_2,r_3)$ and

```math
V=\left\lfloor\frac{2^z(3^u-2^u)}D\right\rfloor,\qquad
Y_j(x)=\frac{3^{|p_{[0,j)}|_1}x+\rho(p_{[0,j)})}{2^j},\qquad
\widehat T=(R+2^k3^U\mathbb Z)\cap
\bigcap_{j=0}^{k}\{x:1\le Y_j(x)\le V\}.
```

Then $\widehat T=\varnothing$ excludes every zero word in $\mathcal C$,
using only the observed prefix, including its exit. Nonempty $\widehat T$
does not impose the hidden suffix/closure equation.

For three common-type critical roots with two exact observed connecting
arcs, the observation decodes one prefix $Q$, leaving a single hidden
interval $H$ constrained modulo $3^U$. Properness requires omitted arc
length $\ell_3>k+U\ge u$; hence the observed two arcs total less than $z$.
Observed-arc state equations reduce to one CRT progression and pulled-back
windows. There is also an exponentially large proper-carrier family on
$(n,u,z)=(6a+1,3a+2,3a-1)$, but for $a\ge4$ these rows are already
root-excluded: observation capacity only, not hard-window survival.

`TRA-S7`–`S8`: in the declared singleton-candidate regime, join root
observations on **one accumulated physical carrier**. Pinned prefix states
must agree at overlaps and cannot repeat at distinct positions on a primitive
cycle. Proper-policy feasibility has the exact $\exists$-query/$\forall$-answer
recursion. Constant-answer cores can obstruct every such policy. From the
full rooted prior, every first atomic critical-root query has a singleton
answer, witnessed by a rotation of $0^z1^u$; this is overdisclosure of that
query model, not intrinsic hardness of the cycle regime.

Separate `TRA-R1`–`R5` results show that complete wrapped-cut classes are
attained-phase singletons and maximal linear missing runs; all declared
interval-rejection games transfer within a class. Hall deficits and signed
interval-incidence certificates force singleton terminals. They constrain
certificate representation, not target occupancy or every analytic method.

## 4. Latest Exact Compute — Finite Supporting Evidence Only

The static atlas exhausted 31 positive coprime rows with $5\le n\le28$:
$4{,}646{,}114$ legal ideals. Zero was root-excluded on 22 rows, a residual
hole on nine; every residual-zero complete-cut class had nonzero aliases.
On $(13,8,5)$, 407 missing phases admit proper rejecting interval partitions
but no proper cell-query tree. A shared certificate can still exclude zero;
uniqueness among holes is not required.

The latest full carrier audits concern the two prime-$D$ rows below.
All counts are exhaustive in the stated observation models.

| Quantity | $(n,u,z)=(21,13,8)$ | $(22,13,9)$ |
|---|---:|---:|
| Necklaces | 9,690 | 22,610 |
| Proper three-root carriers, all potentially proper spacings | 1,580 | 9,877 |
| Such carriers surviving necessary state/prefix windows | 0 | 0 |
| Necklaces covered by those proper rejections | 2,223 | 10,229 |
| Proper single-root carriers | 48,732 | 115,865 |
| Single-root carriers surviving prefix windows | 17 | 6 |
| Necklaces covered by some proper single-root rejection | 9,690 | 22,610 |
| Surviving initial carriers admitting a proper pinned-prefix policy | 1 | 1 |

Every necklace has an eligible common-type triple; proper triple coverage
is still incomplete. Single-root projection yields a **complete finite
existential certificate cover**, not a uniform or transcript-measurable root
selector. Of 23 proper single-root survivors, all pin exactly one necessary
integer; two admit a proper policy after one further query, 21 admit none
under these rules (19 constant cores, two one-split core certificates).

Enlarging the primitive to free candidate evolution changes the boundary:
20/23 fail the universal state window before a full lap. The remaining
three require all 21 generated parity bits under the declared checks:
$674$ has the wrong odd count; $337,506$ have 13 odd steps and stay inside
$[1,807]$, but

```math
T^{21}(337)=263\ne337,\qquad T^{21}(506)=395\ne506,
\quad T(x)=\begin{cases}x/2&x\text{ even},\\ \frac{3x+1}{2}&x\text{ odd}.\end{cases}
```

This generates a hypothetical trajectory from its pinned state. Physical
carrier ambiguity remains, but full-itinerary reconstruction is a stronger
primitive than the proper-query game. No lower bound for other analytic
tests follows from these full-lap cases. No uniform row/cycle conclusion
is inferred from any finite count above.

## 5. Working Heuristic And Requested Theory

**Near-worst-case structural resistance — heuristic, not theorem:** expect
real, hypothesis-sensitive local constraints plus surviving exceptions that
block immediate uniform exclusion **and** easy universal no-go claims.
Seek the smallest nonredundant gain against the strongest licensed baseline,
then characterize its hardest exceptions. Local constraint, unavoidable
coverage, and implementation by a permitted policy are distinct. Preserve
one compatible transcript when composing tests. “Near” predicts no scale
law, randomness, or universal reconstruction requirement; worst cases remain
proof obligations.

Please work at the surviving intersection of full-$D$ arithmetic, legal
genealogy, retained physical ambiguity, and necessary absolute-state
constraints. The relative-response/laminar framework remains available;
the new carrier work shows why neither automatic reconstruction nor automatic
closure is an adequate answer. Choose the strongest coherent continuation
you can justify; do not try to advance every interface at once.

We prefer one modest new lemma with a complete proof and a precise next
obligation over enlarged finite searches, a new
invariant that merely renames the endpoint, or another list of possible
routes. A useful negative step must identify its exact method class and
preserve a counterfamily/free mode that supports the next question. A useful
positive step must state the additional coupling or coverage it actually
forces. Neither need solve the whole problem.

Do theory only. The numerical-bounding prohibition above applies throughout;
the existing finite windows are supplied as context, not as an invitation
to sharpen them. Distinguish proved, conditional, and open claims; state any
new hypothesis beside its use. If a stronger conjecture fails, retain the
smallest valid structural advance and its hardest surviving branch. Avoid
both easy-case closure and easy-case impossibility arguments that leave the
hard domain untouched.
