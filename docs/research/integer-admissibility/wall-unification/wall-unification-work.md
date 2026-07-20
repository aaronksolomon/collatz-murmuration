# Integer-Admissibility Wall Unification Work Ledger

Status: active append-only ledger  
Opened: 2026-07-17

## Seed Context

The IA wall packet asks for a scalable obstruction and, in particular, a
coordinate connecting canonical bridge / Green geometry, Knight arithmetic,
and parity-cylinder address / carry structure. The governing exact inputs are
the positive-denominator row

```math
D=2^n-3^u>0,
```

the canonical bridge numerator $F(L)$, the parity-cylinder residues $R_j$, the
rational fixed coordinates $X_j$, and the periodic carry recurrence

```math
g_j=\frac{R_j-X_j}{2^{n-1}},
\qquad
g_{j+1}=\frac{3^{w_j}}2g_j+\kappa_j.
```

This ledger records received theory, verification, exact consequences, and
neutral probe designs. Proved claims will later be distilled into an
`wall-unification-results.md` file and indexed in
[`../../theory-result-index.md`](../../theory-result-index.md). Proposed
program changes remain here until explicitly reviewed and accepted.

## Entry 1: Received Unification Push

**Status: received 2026-07-17; proposed claims under audit.**

The external theory return proposes four main advances.

1. With

   ```math
   y_j=-\frac{g_j}{2}
   =\frac{X_j-R_j}{2^n}
   =\frac{T_{w^{(j)}}(R_j)-R_j}{D},
   ```

   periodic nonintegral lift orbits allegedly satisfy the universal gap

   ```math
   \max_j\operatorname{dist}(y_j,\mathbb Z_{\ge0})\ge\frac15.
   ```

   The proposed proof rounds every $y_j$ to its nearest nonnegative integer,
   uses the carry recurrence to force an exact integer recurrence when all
   errors are below $1/5$, and closes the homogeneous error recurrence around
   the period.

2. With $E_j=DR_j-\rho_j$, $e_j=E_j/2^n$, odd-step position
   $j_t=t+P(t)$, and gap carry digit

   ```math
   C_t=\kappa_{j_t}
   +\sum_{r=1}^{\gamma_t}2^r\kappa_{j_t+r},
   ```

   the return proposes the exact source and bridge-order identities

   ```math
   e_0
   =\sum_{j=0}^{n-1}\kappa_j2^j3^{u-s_{j+1}}
   =\sum_{t=0}^{u-1}C_t\omega_t2^{-L_t}.
   ```

   Canonical-root lift-zero would therefore impose a real weighted balance
   among the signed block digits $C_t$.

3. In a coprime row, for discrepancy path

   ```math
   h_{j+1}=h_j+u-nw_j,
   ```

   the return proposes a carry--Knight summation-by-parts identity and the
   projective signed discrepancy polynomial

   ```math
   \mathcal C_{L,\kappa}(Y)
   =\sum_tC_tY^{-(r_t+uL_t)}.
   ```

   This is intended to encode bridge heights, Knight exponents, and address
   carries in one object.

4. If $d=\gcd(n,u)$ and $x_{\min}$ is the least cycle coordinate, the return
   proposes that

   ```math
   x_{\min}
   >\frac1{3\left(2^{d/[u(u-1)]}-1\right)}
   ```

   forces the minimum-coordinate root to be the canonical maximum-walk root.

The return recommends replacing single-phase high-return quality by the
orbit-wide normalized lift defect and pursuing a carry-contact mass theorem
for the negative block set $\{t:C_t<0\}$. These are recommendations, not yet
accepted program direction.

Initial audit cautions to resolve before promotion:

- the return writes $153n^{14.3}<2^{n/4}$ from $n\ge549$, whereas the
  continuous quarter-cap inequality begins at $n=550$; $n=549$ is valid only
  for the actual cap $\lceil n/4\rceil$;
- the precise root-free scope of $[\mathcal C_{L,\kappa}]$ must distinguish
  arbitrary phase shifts from odd-step / gap-block rerooting;
- all signs in the $g_j$, $y_j$, $E_j$, $e_j$, and $\kappa_j$ chain must be
  checked directly against the canonical definitions;
- the locking conclusion must verify uniqueness or tie handling in the
  definition of the canonical maximum-walk root.

## Entry 2: Repository-Side Audit And First Consequences

**Status: audited 2026-07-17; four exact claim chains survive with the
qualifications below. No canonical direction change has been adopted.**

### 2.1 Integral-lift gap

The received normalized variable is sign-consistent with the repository:

```math
E_j=DR_j-\rho_j,
\qquad
g_j=\frac{E_j}{D2^{n-1}},
\qquad
y_j=-\frac{g_j}{2}
=-\frac{E_j}{D2^n}
=\frac{X_j-R_j}{2^n}.
```

The canonical identity
$T_{w^{(j)}}(R_j)-R_j=-E_j/2^n$ therefore gives

```math
y_j=\frac{T_{w^{(j)}}(R_j)-R_j}{D}.
```

The carry recurrence becomes

```math
2y_{j+1}=3^{w_j}y_j-\kappa_j.
```

The $1/5$ rounding proof is valid. If every $y_j$ is within strictly less than
$1/5$ of a nearest $k_j\in\mathbb Z_{\ge0}$, then

```math
3^{w_j}k_j-\kappa_j-2k_{j+1}
=2\varepsilon_{j+1}-3^{w_j}\varepsilon_j
```

is an integer of absolute value below $1$. It vanishes, and the errors obey
the homogeneous recurrence. Periodicity and $3^u/2^n<1$ force every error to
vanish. Consequently

```math
\boxed{
\text{nonintegral fixed profile}
\Longrightarrow
\max_j\operatorname{dist}(y_j,\mathbb Z_{\ge0})\ge\frac15.
}
```

Equivalently,

```math
\max_j\operatorname{dist}(g_j,2\mathbb Z_{\le0})\ge\frac25,
\qquad
\max_j\mathfrak d_j\ge\frac D5.
```

The induced all-phase return-quality implication is also valid:

```math
\min_jQ_j^{\mathrm{int}}
>
\log_2\frac{5\cdot2^n}{D}
=
\log_2\frac5{1-2^{-\epsilon}}
\Longrightarrow
\text{integral return}.
```

This closes packet Avenue A as a universal **orbit-wide separation theorem**.
It is not itself a cycle exclusion: a hypothetical integer cycle lies on the
zero-defect branch. The constant $1/5$ is certified but not yet proved sharp,
so “uniform lattice gap” is preferable to “spectral gap” at promotion.

### 2.2 Exact block-carry source and canonical balance

With $e_j=E_j/2^n=-Dy_j$, the repository signs give

```math
2e_{j+1}=3^{w_j}e_j+\kappa_jD.
```

One-period iteration verifies the received source identity

```math
e_0
=
\sum_{j=0}^{n-1}\kappa_j2^j3^{u-s_{j+1}}.
```

Grouping an odd step and its following zero gap is exact. The received symbol
$C_t$ collides with the canonical RLL corridor indicator, so any promotion
should instead use the provisional gap-carry digit

```math
\widehat\kappa_t
:=
\kappa_{j_t}
+\sum_{r=1}^{\gamma_t}2^r\kappa_{j_t+r}.
```

Then

```math
e_0
=
\sum_{t=0}^{u-1}\widehat\kappa_t\omega_t2^{-L_t},
\qquad
\frac{e_0}{F(L)}
=
\sum_t\pi_L(t)\widehat\kappa_t,
```

where
$\pi_L(t)=\omega_t2^{-L_t}/F(L)$. Direct iteration across one odd step and
its following zeros also gives the useful local form

```math
\boxed{
2^{\gamma_t+1}R_{j_{t+1}}
=3R_{j_t}+1+2^n\widehat\kappa_t.
}
```

The allowed digit range is

```math
-2\le\widehat\kappa_t\le2^{\gamma_t+1}-1.
```

A negative digit is exactly $-2$ or $-1$ and requires every zero-step carry
in that gap to vanish.

The explicit floor estimate has a stronger consequence than the return
noticed. The positive-denominator condition gives
$u<n/\log_2 3$, so the received two-logarithm calculation sharpens to

```math
m_A
<
\frac{e^{13.3\cdot0.46057}}
{3(\log_2 3)^{14.3}}n^{14.3}
<0.211n^{14.3}.
```

This is below $2^n$ for every $n\ge91$, so an integer-cycle candidate is
already lift-zero at the canonical maximum-walk root from that onset. The
quarter-suffix onset is unnecessary for this purpose. Hence every hypothetical nontrivial cycle
in the imported cycle domain must satisfy the real balance

```math
\boxed{
\sum_t\pi_L(t)\widehat\kappa_t=0.
}
```

Writing $N=\{t:\widehat\kappa_t<0\}$ and
$P=\{t:\widehat\kappa_t>0\}$ gives the necessary inequalities

```math
\sum_{t\in P}\widehat\kappa_t\pi_L(t)
=
\sum_{t\in N}|\widehat\kappa_t|\pi_L(t)
\le2\pi_L(N),
\qquad
\pi_L(P)\le2\pi_L(N).
```

This balance is stronger than $D\mid F(L)$ because it uses canonical
lift-zero, but it is an exact re-expression of $E_0=0$, not an independent
second admissibility condition. Its potential value is the sign and contact
geometry exposed by $\widehat\kappa_t$.

The received claim $153n^{14.3}<2^{n/4}$ from $n\ge549$ needs the minor
correction already noted in Entry 1: it holds with $n/4$ from $550$, or with
$\lceil n/4\rceil$ from $549$. More importantly, retaining
$u<n/\log_2 3$ improves the proved quarter-cap onset itself to $n=505$.

### 2.3 Carry--Knight summation by parts

For a coprime row, define

```math
h_0=0,
\qquad
h_{j+1}=h_j+u-nw_j.
```

At the odd-step positions,

```math
h_{j_t}=-(r_t+uL_t).
```

The received telescoping calculation is correct modulo $D$. With
$\gamma^u\equiv2$ and $\gamma^n\equiv3\pmod D$,

```math
2^n\mathcal K_w(\gamma)
\equiv
-\gamma^{-z}\mathcal P_L(\gamma)
\pmod D,
```

and gap grouping at $Y=\gamma$ gives

```math
\boxed{
2^n
\sum_t\widehat\kappa_t\gamma^{-(r_t+uL_t)}
+
\mathcal P_L(\gamma)
\equiv0\pmod D.
}
```

This is a valid change-of-order identity. It does **not** provide an
independent modular obstruction: because $2^n$ is a unit modulo odd $D$, the
signed carry polynomial vanishes at $\gamma$ exactly when the existing R47
Knight polynomial $\mathcal P_L$ vanishes there. Its new value must therefore
come from coefficient sparsity, sign structure, real weighted balance, or a
more efficient endpoint/resultant representation.

The full phase polynomial

```math
\mathcal K_w(Y)=\sum_j\kappa_jY^{h_{j+1}}
```

is projectively root-free under arbitrary cyclic phase shifts. The compressed
gap polynomial

```math
\sum_t\widehat\kappa_tY^{-(r_t+uL_t)}
```

is immediately projective under odd-step / gap-block rerooting; arbitrary
phase rerooting requires either returning to $\mathcal K_w$ or explicitly
tracking a split gap. The received unrestricted root-free wording should be
qualified accordingly.

### 2.4 Minimum-root locking and a stronger threshold

The locking argument is valid for $u\ge2$. At the minimum-coordinate root,
failure of the maximum-walk inequality at $1\le t<u$ gives

```math
j_t\ge\left\lfloor\frac{tn}{u}\right\rfloor+1.
```

The reduced rational grid supplies a gap of at least $d/u$, where
$d=\gcd(n,u)$, while the exact orbit-product upper bound supplies

```math
j_t-t\log_2 3
\le
t\log_2\left(1+\frac1{3x_{\min}}\right).
```

Thus the received sufficient threshold

```math
x_{\min}
>
\frac1{3\left(2^{d/[u(u-1)]}-1\right)}
```

does force the minimum root to be a maximum-walk root. For a least-period
cycle, its globally least numerator then makes it the canonical
minimum-numerator maximum-walk root; no unresolved tie remains.

The return drops a useful positive term. Put
$\epsilon=n-u\log_2 3>0$ and define the exact row threshold exponent

```math
\mu_{n,u}
:=
\min_{1\le t<u}
\frac{\lfloor tn/u\rfloor+1-t\log_2 3}{t}.
```

Then the same proof gives the sharper locking criterion

```math
\boxed{
x_{\min}
>
X_{\mathrm{lock}}^{\mathrm{exact}}(n,u)
:=
\frac1{3(2^{\mu_{n,u}}-1)}
\Longrightarrow
r_{\min}=r_{\mathrm{AB}}.
}
```

Since

```math
\mu_{n,u}
\ge
\frac{\epsilon}{u}
+
\frac{d}{u(u-1)},
```

one also has the simpler strengthened sufficient threshold

```math
X_{\mathrm{lock}}^{+}(n,u)
=
\frac1{
3\left(2^{\epsilon/u+d/[u(u-1)]}-1\right)
}.
```

This retained-$\epsilon$ form is the natural interface to the AB floor scale.
Define the exact row locking ratio

```math
\theta_{\mathrm{lock}}(n,u)
=
\frac{X_{\mathrm{lock}}^{\mathrm{exact}}(n,u)}{m_A(n,u)}.
```

Then the deterministic statement closest to the packet's requested
high-floor inverse theorem is

```math
\frac{x_{\min}}{m_A}>\theta_{\mathrm{lock}}(n,u)
\Longrightarrow
r_{\min}=r_{\mathrm{AB}}.
```

Uniform control of $\theta_{\mathrm{lock}}$ along the relevant determinant or
continued-fraction rays is a new proof debt; the received $O(u^2/d)$ threshold
conceals this closer floor-scale connection.

### 2.5 Evaluation

The push provides two promotable exact theorem families and one useful exact
coordinate bridge:

1. the universal orbit-wide integral-lift gap;
2. the source / gap-carry / canonical weighted-balance identities;
3. the minimum-root locking theorem, preferably in the refined form above;
4. the carry--Knight identity as an equivalent signed representation of R47,
   not as a second congruence.

The most promising unification direction is not the pair proposed verbatim in
the return. The lift gap classifies exact versus nonexact return but does not
constrain a hypothetical cycle inside the exact branch. The live cycle-facing
object is instead the canonical real balance

```math
\sum_t\pi_L(t)\widehat\kappa_t=0
```

together with the signed Knight representation and the refined locking ratio.
The next theorem should test whether Green/contact localization makes the
negative clean-gap mass too small to balance the positive carry mass.

## Entry 3: Natural Follow-Ons And Probe Order

**Status: recommended sequence; theorem targets are open unless explicitly
derived below.**

### 3.1 Immediate exact corollaries

The local gap-carry equation already gives an address threshold not stated in
the return. If $\widehat\kappa_t=-q$ with $q\in\{1,2\}$, then

```math
3R_{j_t}+1-q2^n
=2^{\gamma_t+1}R_{j_{t+1}}
\ge0,
```

so

```math
\boxed{
\widehat\kappa_t=-q
\Longrightarrow
R_{j_t}\ge\frac{q2^n-1}{3}.
}
```

Thus every negative gap digit starts at a cylinder residue occupying at least
the upper third of the $n$-bit cylinder, and a $-2$ digit starts in the upper
third above approximately $2^{n+1}/3$. This is an exact address-side reading
of the clean negative set $N$.

Canonical weighted balance gives a second elementary dichotomy:

```math
\sum_t\pi_L(t)\widehat\kappa_t=0
\Longrightarrow
\left(
\widehat\kappa_t=0\ \text{for all }t
\right)
\quad\text{or}\quad
N\ne\varnothing\ne P.
```

Therefore any nonzero balanced carry pattern requires at least one high
address record of the displayed kind. Combining this with the packet's
zero-address suffix and exact integer-shadow recurrence is the first concrete
address/contact theorem target.

### 3.2 Theorem priorities

1. **Promote the audited algebra.** Formalize the lift gap, source identity,
   gap-carry recurrence, canonical balance, carry--Knight equivalence, and
   refined locking theorem with canonical symbols. This removes ambiguity
   before experimental work.

2. **Locking-ratio theorem along cycle-facing rows.** Study

   ```math
   \theta_{\mathrm{lock}}(n,u)
   =X_{\mathrm{lock}}^{\mathrm{exact}}(n,u)/m_A(n,u)
   ```

   along the continued-fraction and determinant rays governing the surviving
   denominator strip. A uniform bound below $1$ would turn a declared
   high-floor class directly into canonical minimum-root locking.

3. **Negative-carry address exclusion on the pinned suffix.** Use
   $R_{j_t}\ge(2^n-1)/3$ for $t\in N$ together with low-entry shadow bounds to
   prove that some pinned suffix region contains no negative gap starts.

4. **Carry-contact mass theorem.** Seek a proved upper bound for
   $\pi_L(N)$ and a lower bound for the positive digit mass in the same
   response class. The exact contradiction target is

   ```math
   \sum_{t\in P}\widehat\kappa_t\pi_L(t)>2\pi_L(N).
   ```

   W8--W9 Green localization and R32 weighted support are relevant only after
   an exact theorem connects their low-height mass to the signs of
   $\widehat\kappa_t$.

5. **Signed endpoint compression.** In Knight order, compare the number of
   nonzero $\widehat\kappa_t$ coefficients and their coefficient-change
   endpoints with the existing $2\kappa_{\mathrm K}(L)$ endpoint form of R50.
   The signed polynomial is useful only if this representation is uniformly
   sparser or has a stronger sign/resultant constraint.

6. **Sharp gap constant.** Classify boundary error cycles with
   $\max_j\operatorname{dist}(y_j,\mathbb Z_{\ge0})=1/5$. This can improve the
   robustness theorem but is secondary because it does not constrain the
   exact cycle branch.

### 3.3 Compute probes in recommended order

**Probe 0 — exact identity harness (prerequisite, not a strategy probe).**

Build shared exact helpers and a focused test file that independently checks:

- $g$, $y$, $E$, and $e$ signs at every cyclic root;
- the phase-source and gap-source formulas;
- the local gap-carry residue equation;
- the real weighted identity;
- the carry--Knight congruence in coprime rows;
- rerooting behavior for the full and gap-compressed polynomials.

Reuse `collatz.cycles.rho_vector`, `collatz.ab_green`, and
`tools.profile_parity_cylinders.parity_cylinder_residue`; do not copy their
logic into the tool.

**Probe 1 — row locking-ratio scan (highest value and cheapest).**

For declared continued-fraction / determinant rows, stream

```math
(n,u,d,\epsilon,m_A,\mu_{n,u},X_{\mathrm{lock}}^{\mathrm{exact}},
\theta_{\mathrm{lock}}).
```

The neutral question is whether $\theta_{\mathrm{lock}}$ is bounded away from
$1$, tends to a ray-dependent constant, or approaches/exceeds $1$. The
falsification target for a usable high-floor locking theorem is a sequence of
cycle-facing rows with $\theta_{\mathrm{lock}}\to1$ or larger.

**Probe 2 — gap-carry/contact census.**

On exact finite canonical bridge populations and declared sparse/high-floor
families, record

```math
\#\{\widehat\kappa_t\ne0\},
\quad
\pi_L(N),
\quad
\sum_{P}\widehat\kappa_t\pi_L(t),
\quad
\frac{e_0}{F(L)},
```

together with bridge height, first loss, Green low-contact quality, support
budget, and Knight plateau rank. The principal falsification target is a
family of near-balanced records whose negative mass remains concentrated in
the same low-height/contact region as the positive mass; such witnesses would
defeat a simple height-separation theorem.

**Probe 3 — signed Knight compression census.**

On coprime sparse bridges, compare:

- $u$ terms in $\mathcal P_L$;
- $2\kappa_{\mathrm K}(L)$ terms in the R50 endpoint derivative;
- nonzero gap-carry coefficients after exact collection;
- coefficient-change endpoints of the signed Knight-order profile;
- degrees and heights of any primitive resultant factors.

The falsification target is absence of uniform compression: signed support or
endpoint complexity growing linearly even when bridge/contact rank is fixed.

**Probe 4 — lift-gap sharpness census.**

Exhaust primitive positive-denominator necklaces only over a declared finite
domain and minimize

```math
\Delta_{\mathrm{lift}}
=\max_j\operatorname{dist}(y_j,\mathbb Z_{\ge0})
```

among nonintegral profiles. Record equality and nearest-above witnesses with
their complete carry/error words. This probe tests sharpness and equality
classification, not the already proved $1/5$ lower bound.

Every research probe must stream accepted/worst-so-far rows and counters,
checkpoint enough state to survive interruption, run detached under `screen`,
and write one factual summary under `working_data/wall_unification/`.

## Entry 4: Promotion And Compute Authorization

**Status: verified results promoted; compute round authorized 2026-07-17.**

The audited claims from Entries 2--3 are now distilled into
[`wall-unification-results.md`](./wall-unification-results.md) as WU-R1--WU-R8.
The later repository-consequence audit adds WU-R9.
The theory result index and symbol glossary carry the canonical mappings

```math
\upsilon_j=-\frac{g_j}{2},
\qquad
\widehat\kappa_t
=\kappa_{j_t}+\sum_{r=1}^{\gamma_t}2^r\kappa_{j_t+r}.
```

The hat denotes gap compression of the existing one-step carry/error source;
it is not a separate kind of defect. It also avoids collision with the
canonical RLL corridor indicator $C_t$ used in earlier theory.

The IA wall prompt already contains the complete R47 Laurent polynomial and
congruence as equations (87)--(88), so no duplicate import was added. The
explicit onset refinement was propagated instead: retaining
$u<n/\log_2 3$ gives $m_A<0.211n^{14.3}$, canonical lift-zero from $n=91$,
and the quarter-cap onset $n=505$.

The user authorized proceeding with the recommended compute sequence. The
next entries will record exact commands, detached session names, streaming
outputs, logs, and factual findings.

## Entry 5: Locking-Ratio Catalog Scan

**Status: completed 2026-07-17; factual compute entry.**

The first row-level scan used the existing
`data/convergents_log2_3.csv` catalog through $n\le1{,}000{,}000$. It computed
the rational-grid part of $\mu_{n,u}$ exactly, used the catalog's
high-precision $\epsilon$, and evaluated $m_A$ with the existing
double-precision reciprocal-prefix recurrence.

- detached session: `wall_lock_ratio_20260717` (completed)
- runner: `working_data/run_wall_locking_ratio_20260717.zsh`
- rows: `working_data/wall_unification/locking_ratio_rows_20260717.csv`
- progress: `working_data/wall_unification/locking_ratio_progress_20260717.json`
- summary: `working_data/wall_unification/locking_ratio_summary_20260717.md`
- logs: `working_data/wall_unification/locking_ratio_20260717.stdout.log` and
  `working_data/wall_unification/locking_ratio_20260717.stderr.log`
- status command: `screen -ls | rg wall_lock_ratio_20260717`

The run completed all `36` eligible positive-denominator rows in about
`0.61` seconds. Exactly `19/36` rows have
$\theta_{\mathrm{lock}}<1$. The observed range is

```math
-6.6209032571\ldots
\le
\log_2\theta_{\mathrm{lock}}
\le
0.2293426778\ldots.
```

The minimum occurs at $(n,u)=(301994,190537)$, where
$\theta_{\mathrm{lock}}=0.0101603699\ldots$. The maximum occurs at
$(13133,8286)$, where $\theta_{\mathrm{lock}}=1.1723007027\ldots$.
Therefore the locking criterion is nonvacuous on some catalog rays and
vacuous on others; no uniform subunit bound is supported by this finite panel.

## Entry 6: Gap-Carry Geometry Census Through $n=18$

**Status: completed 2026-07-17; factual compute entry.**

The second scan reprocessed the existing canonical bridge census through
$n=18$ using the independently tested WU-R3--WU-R4 identities.

- detached session: `wall_gap_carry_n18_20260717` (completed)
- runner: `working_data/run_wall_gap_carry_geometry_n18_20260717.zsh`
- source: `working_data/constrained_rho_families/canonical_floor_loss_records_n18_20260714.csv`
- rows: `working_data/wall_unification/gap_carry_geometry_n18_20260717.csv`
- progress: `working_data/wall_unification/gap_carry_geometry_n18_20260717.json`
- summary: `working_data/wall_unification/gap_carry_geometry_n18_20260717.md`
- logs: `working_data/wall_unification/gap_carry_geometry_n18_20260717.stdout.log`
  and `working_data/wall_unification/gap_carry_geometry_n18_20260717.stderr.log`
- status command: `screen -ls | rg wall_gap_carry_n18_20260717`

All `26,911` records completed in about `2.74` seconds. Every phase-source,
gap-source, and local residue identity matched exactly. There are `9`
lift-zero records: the primitive $(n,u)=(2,1)$ cycle and its repeated
zero-bridge powers through $n=18$. No other lift-zero record occurs.

Among all records, `1,306` have no negative gap digit; `1,297` of these are
non-lift-zero and have positive source. Every one of the `25,605` records with
a negative digit also has a positive digit. The closest nonzero balance has

```math
\frac{|e_0|}{F(L)}
=0.00031304186866940872
```

at ordinal `26022` in row $(18,11)$.

For the `100` closest nonzero balances, the median fraction of negative carry
mass lying at bridge height at most one is `1.0`; the corresponding positive
mass median is `0.8820855874...`. In `25/100` both sign masses lie entirely at
heights zero and one. Thus this panel directly falsifies a naive universal
height-separation heuristic. Any carry-contact theorem needs a finer address,
record, first-loss, or response-class hypothesis.

Fixed small bridge support does not force equally small compressed-carry
support in this panel: bridge supports `1` and `2` already coexist with
compressed-carry support `11`. This motivates the separate signed Knight
endpoint census rather than assuming compression.

## Entry 7: Signed Knight Compression Census Through $n=18$

**Status: completed 2026-07-17; factual compute entry.**

The third scan restricted the same canonical catalog to the `14,206` rows
with $\gcd(n,u)=1$. It collected exact integer Laurent coefficients after
multiplication by $1-Y^{-1}$ for both the unsigned R47 polynomial and its
signed gap-carry analogue.

- detached sessions: `wall_signed_knight_n18_20260717` and the summary-only
  rerun `wall_signed_knight_n18_summary_20260717` (completed)
- runner: `working_data/run_wall_signed_knight_compression_n18_20260717.zsh`
- rows: `working_data/wall_unification/signed_knight_compression_n18_20260717.csv`
- progress: `working_data/wall_unification/signed_knight_compression_n18_20260717.json`
- summary: `working_data/wall_unification/signed_knight_compression_n18_20260717.md`
- logs: `working_data/wall_unification/signed_knight_compression_n18_20260717.stdout.log`
  and `working_data/wall_unification/signed_knight_compression_n18_20260717.stderr.log`
- status command: `screen -ls | rg wall_signed_knight_n18`

Signed derivative support is strictly smaller on `8,413` rows, equal on
`2,331`, and strictly larger on `3,462`. The signed/unsigned support ratio
ranges from `0` at the lift-zero row `(ordinal,n,u)=(1,2,1)` to `6` at
`(26911,18,11)`. Even bridge support one permits signed derivative support
`12` (ordinal `7119`, row $(16,9)$).

Thus there is no uniform signed-support compression on this finite domain,
and fixed low bridge support alone does not control the signed endpoint
count. A viable refinement must use cancellation class, carry-address
geometry, first loss, or another stronger invariant; raw signed support
cannot replace the existing R50 plateau gate by itself.

## Entry 8: Primitive Lift-Gap Sharpness Census Through $n=18$

**Status: completed 2026-07-17; factual compute entry.**

The fourth scan evaluated the exact WU-R1 orbit-wide lift gap on every
primitive nonintegral necklace in the canonical catalog through $n=18$.

- detached sessions: `wall_lift_gap_n18_20260717` and the summary-only rerun
  `wall_lift_gap_n18_summary_20260717` (completed)
- runner: `working_data/run_wall_lift_gap_sharpness_n18_20260717.zsh`
- rows: `working_data/wall_unification/lift_gap_sharpness_n18_20260717.csv`
- progress: `working_data/wall_unification/lift_gap_sharpness_n18_20260717.json`
- summary: `working_data/wall_unification/lift_gap_sharpness_n18_20260717.md`
- logs: `working_data/wall_unification/lift_gap_sharpness_n18_20260717.stdout.log`
  and `working_data/wall_unification/lift_gap_sharpness_n18_20260717.stderr.log`
- status command: `screen -ls | rg wall_lift_gap_n18`

Among `26,787` primitive nonintegral records, none attains the proved
$1/5$ lower bound. In fact none has gap at or below $1/2$. The exact finite
minimum is

```math
\frac{128156}{255583}=0.50142\ldots
```

at ordinal `19023`, row $(n,u)=(18,8)$, with rooted gap word
`[0,1,0,2,0,0,2,5]`. This is finite evidence only. It promotes no stronger
gap theorem, but it changes the natural follow-on question: determine whether
$1/2$ is a universal lower bound and whether it is an unattained infimum, or
produce the first exact counterexample below $1/2$ on a larger declared
domain.

## Entry 9: Repository-Consequence Synthesis After The Compute Round

**Status: audited 2026-07-17; one exact interface promoted, strategy remains
unadopted.**

The carry measure has an exact existing-coordinate interpretation. Since W8
gives $\pi_0(t)=\omega_t/M_{u,z}$ and
$Q_{2,\pi_0}(L)=F(L)/M_{u,z}$,

```math
\pi_L(t)
=
\frac{\pi_0(t)2^{-L_t}}{Q_{2,\pi_0}(L)}.
```

This definition-level identity is promoted as WU-R9. It is the precise
interface to W8--W9: their low-height Green localization can be transported
to the carry-balance measure, but only after intersecting with a signed carry
set. Neither W8 nor W9 says which phases lie in $N$ or $P$, and the $n\le18$
gap-carry census shows that height alone cannot supply that missing theorem.

R14--R15 and R32 constrain canonical rooted loss and positive bridge support;
they do not bound signed gap-carry support. The signed Knight census gives
finite counterexamples to treating small bridge support as such a bound.
R16--R17 still provide the promising address interface: they pin the first
positive bridge phase and its cylinder class, while WU-R6 forces every
negative carry start into a high residue address. A useful combined theorem
must show that the R17-pinned suffix or response class cannot contain enough
WU-R6 high-address starts to satisfy the WU-R9 weighted balance.

No canonical IA direction reset follows yet. The surviving focused route is
therefore narrower than the received proposal:

1. seek a first-loss/address theorem linking $N$ to the R16--R17 pinned
   suffix;
2. use WU-R9 to translate that signed-set statement into W8--W9 Green mass;
3. retain R32 as a finite-front bridge-support router, not as a signed-support
   theorem;
4. study a possible universal $1/2$ lift gap separately, because it improves
   robustness but does not by itself exclude an exact cycle.

## Entry 10: Second Theory Return — Terminal Overflow / Prefix Excursions

**Status: audited 2026-07-17; correction accepted, WU-R10--WU-R12 promoted,
arithmetic program retained as proposed.**

The second theory return corrected the interpretation of C7/WU-R7. Let

```math
\mathcal C_{L,\kappa}(Y)
=
\sum_t\widehat\kappa_tY^{-(r_t+uL_t)}.
```

WU-R7 says

```math
2^n\mathcal C_{L,\kappa}(\gamma)
+\mathcal P_L(\gamma)
\equiv0\pmod D.
```

This is a syzygy for the carry record associated with the word. It is not
literally R47 and is not an admissibility condition by itself. Since $2^n$ is
a unit modulo $D$, WU-R7 *combined with R47* transfers R47 admissibility to
$\mathcal C_{L,\kappa}(\gamma)=0$. The correction is adopted in the canonical
results file and theory index. C6 remains the ungrouped phase-carry precursor.

The return also correctly reads the four completed probes as rejecting:

1. minimum-root locking as a universal selector;
2. bridge height/support as a universal control on carry sign;
3. raw signed Knight support as a universal compression;
4. the possible $1/2$ lift gap as a primary exact-cycle obstruction.

The notation $K_j$ used in the received derivation collides with the reserved
repository closure-error symbol. Its quantity is exactly the canonical lift
$\upsilon_j=(X_j-R_j)/2^n$ and is recorded that way.

### Audited proved chain

At the F8-pinned quarter suffix, $\upsilon_{B_{\text{tail}}}=0$ and
$X_{B_{\text{tail}}}<2^{n-B_{\text{tail}}}$. The first later positive lift
must begin with

```math
(w_j,\kappa_j,\upsilon_{j+1})=(1,-2,1),
\qquad
R_j\ge\frac{2^{n+1}-1}{3}.
```

Exact odd-root ratios plus torus closure then force a bridge rise of at least

```math
H_{\text{tail}}
=
\left\lfloor
B_{\text{tail}}-\log_2 3-\epsilon
+\log_2(1-2^{-n-1})
\right\rfloor+1.
```

The mechanical weight floor
$\pi_0(t)>1/(2\Lambda_{n,u}u)$ converts this rise into

```math
\frac{\Delta(L)}{M_{u,z}}
\ge
\frac{H_{\text{tail}}-1+2^{-H_{\text{tail}}}}
{2\Lambda_{n,u}u}.
```

These statements are promoted as WU-R10--WU-R11. Their contrapositive gives
WU-R12: above the complementary return threshold, the entire terminal suffix
is lift-zero and carry-free, and the exact carry-source balance is confined to
the closing prefix.

### Proposed theory-agent program

The return proposes classifying the nonnegative lift-excursion path inside
that prefix and connecting it either to a nonzero resultant or to the existing
R24--R26 mixed-radix cross-determinant obstruction. It specifically recommends
conditioning any next probe on

```math
\upsilon_{B_{\text{tail}}}=0,
\qquad
\kappa_j=0
\quad(B_{\text{tail}}\le j<n),
```

then measuring excursion endpoints, first excursion versus first bridge loss,
the prefix-supported phase-carry polynomial, and mixed-radix factorization.
This arithmetic continuation is **proposed**, not proved or adopted as a
canonical IA direction by this entry. It supersedes Entry 9's Codex-originated
suggestion to push the B10 signed-mass inequality as the immediate primary
route; B10 can at most address an overflow subbranch.

## Entry 11: Third Theory Return — Mechanical Address / Forced Completion

**Status: audited 2026-07-18; WU-R13--WU-R14 promoted; bounded compute pilot
accepted, larger requests triaged.**

The return strengthens WU-R10 with the full threshold quantization of the
integral lift automaton and sharpens WU-R11 first through the exact mechanical
weight floor $\pi_{\min}$. It correctly emphasizes the limitation of WU-R12:
the implication from a high relative floor to a carry-free suffix is exact,
but Barina's verified basin supplies only

```math
\frac{m(w)}{m_A}>\frac{2^{71}}{m_A},
```

whose right side tends to zero as the row envelope grows. No terminal cycle
exclusion follows without another row-uniform floor input.

R17 gives the more scalable new connector. If $p$ is the first positive
bridge index and $e=\lfloor pn/u\rfloor-1$, then an exact candidate agrees
with the mechanical parity cylinder through depth $e$. Combining this with
F8's $x<2^B$, $B=\lceil n/4\rceil$, proves WU-R13:

```math
e\ge B
\Longrightarrow
x=R_{\mathrm{AB}}(e)=R_{\mathrm{AB}}(B),
\qquad
e\le\tau_B(n,u).
```

The phrase “first defect after the cap” is retained only as shorthand for
cylinder depth $e\ge B$; it does not mean the odd-step index $p\ge B$.

WU-R14 then compresses this branch to at most one deterministic word per row.
The first $B$ bits are the mechanical prefix $U_{\mathrm{AB}}$, its cylinder
residue $x_B$ reaches $y_B=H(U_{\mathrm{AB}})$, and—provided
$y_B<2^{n-B}$—the suffix is the unique length-$(n-B)$ itinerary of $y_B$.
Odd-count agreement, canonical maximum-walk rooting, first-defect depth, and
exact return remain independent necessary checks.

### Compute triage

- **A, forced completion:** tractable on bounded rows. Its step count is
  linear, but growing-integer arithmetic makes the received unqualified
  “scales to very large $n$” claim false. The repository catalog reaches
  $n\asymp10^{22}$; those rows are impossible to materialize. The first exact
  pilot is capped at $n\le10^6$.
- **B, address zero runs:** the same caveat applies. The core catalog/cap scan
  is tractable through $n\le10^6$; the requested lower-semiconvergent and
  repeated-gcd panels require separate, explicitly defined row generators.
- **C, constrained rise cost:** a naive rooted DP has a height-by-phase state
  space and is at least quadratic at high rows. The rotation-minimized total
  loss adds global competition. Both are high-cost; the latter is currently
  intractable at catalog scale without a new compression theorem.
- **D, lift-path attrition:** linear per supplied survivor and tractable, but
  the return names no canonical survivor artifact. It should be run only
  after a precise input population is selected.
- **E, early/late census:** tractable only on an already finite necessary-
  candidate set. Exhaustive high-row bridge generation is intractable.
- **F, conditioned signed Knight:** support, span, and sign changes are
  tractable on bounded conditioned outputs. High-degree cyclotomic
  factorization and complementary resultants are intractable on the large
  catalog rows.

The accepted A/B pilot is implemented by
`tools/probe_wall_forced_address.py`. It streams forced and address rows,
flushes after each catalog row, checkpoints counters and arguments, and stores
bounded exact checksums instead of attempting enormous decimal expansions of
return defects. This entry records the theory return and compute decision; its
finite outputs will be summarized separately after the detached run.

## Entry 12: Forced-Completion / Address Pilot Through $n\le10^6$

**Status: completed 2026-07-18; exact finite WU-E3 promoted.**

The detached deterministic scan covered all `26` positive-$D$ rows in the
canonical continued-fraction/semiconvergent catalog with
$505\le n\le1{,}000{,}000$. The largest eligible row is
$(301994,190537)$. For every row, the WU-R14 forced completion has too few
one-bits: deficits range from `-141` to `-29483`. Hence every tested
depth-$e\ge B$ branch dies by row-weight mismatch. All prefix endpoints pass
the suffix-range check, all return defects are negative and nonzero, and only
`3/26` selected roots are maximum-walk roots.

At the five caps $\alpha=0.10,0.15,0.20,0.25,0.30$, the largest observed
mechanical address continuation lengths are `4, 4, 7, 2, 5`. The overall
maximum $\tau_B-B=7$ occurs at $(75235,47468)$ for $\alpha=0.20$. This is
finite evidence for short continuation, not an asymptotic theorem.

- session: `wall_forced_address_1e6_20260718` (completed)
- runner: `working_data/run_wall_forced_address_1e6_20260718.zsh`
- forced rows:
  `working_data/wall_unification/forced_completion_1e6_20260718.csv`
- address rows:
  `working_data/wall_unification/address_zero_runs_1e6_20260718.csv`
- summary:
  `working_data/wall_unification/forced_address_1e6_20260718.md`
- progress:
  `working_data/wall_unification/forced_address_1e6_20260718.json`
- logs:
  `working_data/wall_unification/forced_address_1e6_20260718.stdout.log` and
  `working_data/wall_unification/forced_address_1e6_20260718.stderr.log`
- status command: `screen -ls | rg wall_forced_address_1e6_20260718`

No extension beyond $n\le10^6$ is inferred. The catalog's next scales rapidly
become computationally expensive, and its terminal rows near $10^{22}$ cannot
be materialized. Separate lower-semiconvergent and repeated-gcd panels remain
unrun because the received request did not define their generators.

## Entry 13: Canonical-Root Correction And Exact Rerun

**Status: corrected 2026-07-18; Entry 12's numerical details are superseded
by this entry and WU-E3.**

Post-run verification found that `uniform_ab_parity_vector` produces the
correct AB necklace but at a rotated root whose bridge can have height `-1`.
WU-R13--WU-R14 require the displayed lower-mechanical zero-bridge root. The
probe now constructs it directly from

```math
a_t
=
\left\lfloor\frac{(t+1)(n-u)}u\right\rfloor
-
\left\lfloor\frac{t(n-u)}u\right\rfloor,
```

and a focused test checks the resulting zero-gap word. The complete panel was
rerun detached as `wall_forced_address_1e6_rerun_20260718`.

The qualitative conclusion is unchanged: all `26/26` forced words fail by
odd-count deficit. The corrected range is `-146` through `-29399`; all return
defects are negative and nonzero; every suffix-range check passes; and only
`1/26` selected roots passes the maximum-walk test. Corrected address maxima
for $\alpha=0.10,0.15,0.20,0.25,0.30$ are `8, 4, 5, 3, 4`, with the overall
maximum `8` at $(11025,6956)$ and $\alpha=0.10$.

The canonical CSVs, progress file, logs, and summary listed in Entry 12 were
replaced by the rerun outputs. WU-E3 and the state template record only these
corrected values.

## Entry 14: Cross-Program Integer-Supply Attrition Synthesis

**Status: completed 2026-07-18; historical v4 evidence promoted as IA-ER2 /
ER12, no theorem or direction reset.**

The repeated empirical phenomenon is broader than empty filters. The useful
object is an attrition profile: a declared starting population, survivors
after each nested restriction, cumulative and conditional rates where
meaningful, and a nearest-miss margin when a stage is empty or sparse.

The frozen selector-phase v4 evidence was previously distributed across the
proof outline, lemma ledgers, and `working_data/` summaries. The recovered core
funnel is:

```math
22{,}020{,}093\text{ exact cap starts}
\to15{,}148\text{ low-entry records}
\to12{,}966\text{ floor passes}
\to0\text{ centered-gate passes}
```

on rows $(89,56),(145,91),(233,147)$. Reversing the search direction yields
`730` formal-hard H2 records but zero singleton low-prefix hits. The two active
fronts contain `4,900` nonempty intervals and zero legal progression hits.
Nearest misses shrink from `66.794`--`208.92` bits at the singleton window to
`16.560` bits at the row-89 active interval, so emptiness and robustness are
not the same statistic.

The synthesis also preserves the necessary caveats: long-suffix low-window
hits have tiny null expectation; all `3,362` first-downcrossing control
intervals lie outside theorem scale; adversarial rows 1024 and 4096 do reach
formal-hard records; and selected integer cylinders can be strongly enriched.
Thus the finite record supports a severe wall after intersecting structural
and exact arithmetic gates, not universal emptiness of integer supply.

The canonical broad promotion is IA-ER2 in
`integer-admissibility-emp-results.md`; ER12 indexes it; and
`integer-supply-attrition-survey.md` gives the cross-program comparison and a
minimum reporting schema for future probes. The direction-neutral state
packet imports the compact empirical picture.

## Entry 15: Fourth Theory Return — Transverse Three-Channel Funnel

**Status: audited 2026-07-18; WU-R15--WU-R16 promoted; two focused compute
panels implemented and authorized by the user's request.**

The return argues against extending the existing broad censuses. It separates
the remaining wall problem into three channels:

1. terminal overflow, where ascent phases carry more mechanical weight than
   arbitrary phases;
2. late first loss without overflow, where the mechanical address continuation
   is an exact Hensel valuation and WU-R14 leaves one forced word per row;
3. early first loss, where the historical low-entry, hard-band,
   interval/progression, and bounded HSE-certificate gates should be studied at
   their intersections rather than replaced by one global rarity parameter.

Two exact theorem chains survive repository-side checking. First, if
$d=\gcd(n,u)$, an ascent phase has $0\le r_t\le z-d$. Summing the exact
mechanical residue distribution gives

```math
\pi_0(t)
>
c_{\mathrm{asc}}(n,u)
=
\frac{2^{1-(z-d)/u}(1-2^{-d/u})}{\Lambda_{n,u}d}.
```

The first arrivals across a rise of $H$ therefore lose more than
$c_{\mathrm{asc}}(H-1+2^{-H})$. Applied to WU-R11, this tends to
$\ln3/3$ on near-critical coprime rows and is promoted as WU-R15. This is a
stronger overflow inverse theorem, not a new row-uniform lower bound on a
hypothetical cycle floor.

Second, with $M=M_{u,z}$ and $R_B=R_{\mathrm{AB}}(B)$,

```math
\chi_B=\frac{M-DR_B}{2^B}
```

is integral and

```math
C_B=\tau_B-B=\min\{n-B,v_2(\chi_B)\}.
```

Combining this identity with WU-R13 gives $e-B\le C_B$ and at most
$\lceil u(C_B+1)/n\rceil$ first-loss indices. The terminal cap, omitted from
the return's shorthand $C_B=v_2(\chi_B)$, is explicit in promoted WU-R16.
The observed maximum $C_B=8$ among only `130` prior records is correctly
treated as compatible with the generic $2$-adic null rather than evidence for
a universal constant.

The accepted immediate computation is deliberately narrower than the full
request list. `tools/probe_wall_hensel_quotients.py` measures exact $C_B$ tail
counts, record growth, row arithmetic, and odd Hensel residues on declared
dense, logarithmic, and catalog panels. The existing forced-completion tool now
also records required and realized suffix density plus the first
maximum-walk violation relative to the quarter cut. Both tools stream durable
rows and progress metadata.

Margin decomposition is next once the exact historical input populations and
progression conventions are bound to one tool. HSE template extraction is
also retained as a high-value follow-on, but the existing length-$90$ CSV
stores only one chosen partition per record; a valid set-cover calculation
must first emit the full candidate-template incidence relation. No canonical
IA directions file is changed by this entry. The user should review the
three-channel funnel after the focused panels return.

## Entry 16: Hensel-Tail And Forced-Localization Compute Round

**Status: completed 2026-07-18; factual compute entry; WU-E3 extended and
WU-E4 promoted.**

The exact Hensel panel contains `9,548` records: `4,748` generic
maximal-positive-$D$ rows plus all `26` eligible catalog rows, each at caps
$\alpha=0.10$ and $0.25$. The generic population is dense through $n=5000$
and logarithmically sampled through $n=10^6$. No valuation is terminally
censored. The tail counts are

| $c$ | $C_B\ge c$ | observed rate | $2^{-c}$ |
|---:|---:|---:|---:|
| 1 | 4,682 | 0.49036447 | 0.5 |
| 2 | 2,315 | 0.24245915 | 0.25 |
| 4 | 585 | 0.061269376 | 0.0625 |
| 6 | 142 | 0.014872225 | 0.015625 |
| 8 | 46 | 0.0048177629 | 0.00390625 |
| 10 | 10 | 0.0010473398 | 0.0009765625 |
| 12 | 1 | 0.00010473398 | 0.00024414062 |

The maximum is $C_B=12$ at $(4533,2860)$ with the quarter cap, compared with
$\log_2(9548)=13.22\ldots$. The generic capwise maxima are `11/12`; the
catalog maxima are `8/3`. This exact finite record closely follows the generic
nonzero $2$-adic tail and contains no linear-scale continuation. It proves no
$O(\log n)$ or constant bound.

The forced-localization rerun covers the same `26` catalog rows as WU-E3. All
still fail weight, all final return defects remain negative, and only `1/26`
roots is maximum-walk. Forced-suffix odd densities range from
`0.486600161769` to `0.511316872428`; required density deficits range from
`0.119341563786` to `0.144297654354`. For the `25` maximum-walk failures, the
first violation is `0.601040n` to `0.749923n` after the quarter cut. Thus the
panel does not expose a bounded join-local failure; its dominant weight
mismatch tracks the generic one-half parity benchmark.

Artifacts and detached reproduction are recorded in:

- `working_data/wall_unification/hensel_quotients_dense5000_log1e6_20260718.md`;
- `working_data/wall_unification/forced_localization_1e6_20260718.md`.

The completed round raises the relative value of the early-branch
intersection work. Capacity/phase margin decomposition and full HSE
template-incidence extraction remain the next neutral computations. Directly
extending the forced-word weight panel is lower value unless a deterministic
drift interface is first proposed.

## Entry 17: Fifth Theory Return — Corrected First-Loss Transport Scope

**Status: audited 2026-07-18; Codex's prefix-weight objection retracted;
WU-R17 promoted; selector identification remains open.**

The return correctly identifies a missing R17 hypothesis in the prior audit.
For an arbitrary phase, a length-$e_p$ mechanical prefix need not have $p$
one-bits. But a legal first positive bridge phase satisfies
$a_{p-1}=1$. With mechanical odd positions

```math
\nu_t
=
t+\left\lfloor\frac{tz}{u}\right\rfloor
=
\left\lfloor\frac{tn}{u}\right\rfloor,
```

this gives $\nu_p-\nu_{p-1}=2$. Since $e_p=\nu_p-1$, the prefix through
physical position $e_p-1$ contains exactly $\nu_0,\ldots,\nu_{p-1}$ and hence
exactly $p$ one-bits. The earlier row-$(19,12)$, phase-$3$ counterexample has
$a_2=0$ and is outside the legal first-loss hypotheses.

Combining this prefix-weight fact with R17 and F8 gives an explicit finite
parameterization

```math
x=R(U_{\mathrm{loss}})+2^{e_{\mathrm{loss}}}s
```

and exact transport

```math
T_{U_{\mathrm{loss}}}(x)
=
H(U_{\mathrm{loss}})+3^{p_{\mathrm{loss}}}s.
```

A fixed continuation $V$ selects $s=s_V+2^{|V|}t$ and yields endpoint step
$3^{p_{\mathrm{loss}}+|V|_1}$. This chain is promoted as WU-R17.

The return also correctly reverses the population-inclusion requirement. If
$\mathcal E$ is the exact connector-valid population and $\mathcal H$ the
historical tested population, reuse of a zero-hit result requires

```math
\mathcal E\subseteq\mathcal H,
```

or a direct map from every exact candidate to a tested interval. The reverse
inclusion is insufficient.

No selector theorem is promoted. Identification with SP-R13 still requires
the same entrance coordinate, cyclic segment and orientation, odd-count
equality, base-residue agreement, finite-range agreement, and transport of
the same harmful target interval. The capacity/phase hierarchy and HSE
cautions from the previous audit survive unchanged.

## Entry 18: Accepted Resonant-Extension Reframe And WU Handoff

**Status: accepted program synthesis on 2026-07-18; no theorem-status change.**

The user accepted the cross-program assessment that WU-R1--WU-R17 are best
organized as structural and arithmetic realizations of one cyclic integral
extension, while the proposed resonant inverse theorems remain under audit.
Wall unification therefore becomes the proved localization/carry source stack
inside the canonical IA directions rather than a separate candidate program
awaiting review.

The accepted immediate use of this workspace is:

1. construct the six-part WU-R17/SP-R13 commuting diagram;
2. combine WU-R17's finite $s$-range with the partial-closure lower corridor;
3. derive a Christoffel recurrence for $\chi_B$ before extending Hensel-tail
   computation;
4. retain WU-R15 overflow as a conditional branch theorem until a uniform
   high-relative-floor premise is proved;
5. do not pursue forced-suffix density or raw signed-support compression
   without a new deterministic interface.

The accepted decision and evidence boundary are preserved in
[`../resonant-extension/snapshots/ia-resonant-extension-program-reset-2026-07-18.md`](../resonant-extension/snapshots/ia-resonant-extension-program-reset-2026-07-18.md).

## Entry 19: Empirical-Result Workspace Naming Correction

The empirical-result audit moved the selector-phase evidence formerly labeled
IA-ER1--IA-ER2 into its matching workspace. Current documents cite
SP-ER1--SP-ER2 in
`../selector-phase/selector-phase-emp-results.md`. Earlier entries retain the
former labels and path as historical provenance.

## Entry 20: Exact Closure-Budget Reduction And Durable Rerun

**Status: WU-R18 proved; WU-E3 finite scope extended on 2026-07-18.**

The follow-up theory pass corrected the proposed partial closure test to an
exact sign identity.  For a length-$B$ mechanical prefix $U$ with weight $k$
and cylinder pair $(R,H)$,

```math
\mathscr E(U;R)-\varepsilon
=
\log_2\frac{3^{u-k}H}{2^{n-B}R}.
```

Thus the sign is certified by one integer comparison.  The mechanical
one-position formula also gives

```math
\mathscr E(U;R)
<
\frac{k2^{\varepsilon}}{3R\ln2},
```

so the received scalar exhaustion inequality requires
$R<k2^{\varepsilon}/(3\varepsilon\ln2)$.  The derivation was audited and
promoted as WU-R18.

The repository-native probe `tools/probe_wall_closure_budget.py` reran the
exact comparison on the WU-E3 panel: all `26` positive-$D$ catalog rows at
five caps, or `130` records.  Every record has
$3^{u-k}H<2^{n-B}R$.  The quarter-cap
$\log_2(\mathscr E/\varepsilon)$ diagnostic ranges from
`-368.3690692817003` to `-75461.48588940738`, and the same run reproduces the
forced-completion deficits `-146` through `-29399`.

Artifacts are:

- `working_data/wall_unification/closure_budget_1e6_20260718.csv`;
- `working_data/wall_unification/closure_budget_1e6_20260718.json`;
- `working_data/wall_unification/closure_budget_1e6_20260718.md`;
- `working_data/wall_unification/closure_budget_1e6_20260718.stdout.log` and
  `.stderr.log`;
- `working_data/run_wall_closure_budget_20260718.zsh`.

The scalar late-prefix exhaustion route is closed in its proposed form.
Partial closure remains available as a coupled coordinate in the early
WU-R17 meeting problem; no deterministic forced-suffix discrepancy theorem
follows from WU-R18 or the finite panel.

## Entry 21: WU-R18 Sharp Bound And Suffix Interface

**Status: theory follow-up audited on 2026-07-18; WU-R18 strengthened without
changing WU-E3's finite scope.**

The completed master-module audit sharpened the theoretical part of WU-R18.
For the lower-mechanical prefix, put $\delta=\varepsilon/u$.  Its exact
geometric numerator estimate is

```math
\frac{\rho(U)}{3^k}
\le
\frac{2^{k\delta}-1}{3(2^\delta-1)}.
```

Therefore scalar exhaustion requires

```math
R
\le
\frac{2^{k\delta}-1}
{3(2^\delta-1)(2^\varepsilon-1)},
```

which sharpens the earlier coarse threshold.

More importantly, if a suffix $V$ of length $N=n-B$ and weight $v=u-k$
returns $H$ to $R$, then

```math
2^NR-3^vH=\rho(V),
\qquad
\mathscr E(U;R)+\mathscr E(V;H)=\varepsilon.
```

Thus a positive valid suffix forces
$\mathscr E(U;R)<\varepsilon$ tautologically.  This does not turn partial
closure into a universal exclusion; it identifies the correct surviving
interface.  The cross-determinant must be the numerator of the same legal
suffix that also meets the itinerary, return, canonical-root, first-loss,
address, and carry requirements.  Current directions replace the former
“partial-closure lower corridor” wording by this exact suffix-numerator
membership problem.

## Entry 22: Occam Audit — Global Carry-Free And Reciprocal Contact

**Status: theory return audited 2026-07-18; WU-R19--WU-R20 promoted; proposed
first-defect dichotomy adopted as direction, not theorem.**

The theory return identified a short global orbit bound that had not been
extracted from F8. At the canonical root, F8 gives the positive integer
$x<2^B$ for $B=\lceil n/4\rceil$. Since

```math
T_b(q)+1\le\frac32(q+1)
```

for both branches and $2^B<(4/3)^n$, every cyclic phase is below $2^n$.
Thus every phase equals its least full-cylinder residue and

```math
\upsilon_j=\kappa_j=0
```

pointwise. This is promoted as WU-R19. It demotes positive-lift excursion and
signed-carry cancellation on the final positive-cycle branch, without forcing
the canonical bridge $L$ to vanish.

The proposed reciprocal formulation also survives, and needs only F8:
splitting the canonical word at $B$ gives

```math
\mathcal C(U)=(x,y),
\qquad
\mathcal C(V)=(y,x).
```

F8 supplies both $x=R(U)$ and the singleton suffix entrance $y=R(V)$; exact
return supplies the reverse endpoint. This is promoted as WU-R20.

The accepted research consequence is to seek a first-bridge-defect contact
dichotomy. A short repayment should produce a bounded Knight or mixed-radix
circuit; a long or diffuse repayment should force excessive positive Green
cost. This is an open program statement, not a result. WU-R14 remains the
late deterministic branch, while WU-R17--WU-R18 are the early finite-contact
interface. The PLC-E1 one-resultant finding supplies the highest-traction
current arithmetic model for the short branch.

The received synthesis and audited status split are preserved in
[`../snapshots/ia-occam-contact-reframe-2026-07-18.md`](../snapshots/ia-occam-contact-reframe-2026-07-18.md).

## Entry 23: Low-Complexity Path Supersedes The Dichotomy Priority

**Status: strategy correction accepted 2026-07-18; WU-R19--WU-R20 unchanged.**

The user superseded Entry 22's first-defect repayment dichotomy as the
governing proof architecture after a stronger interpretation of PLC-E1. The
current target is now the simpler composition

```math
\text{general legal bridge}
\Longrightarrow
\text{low-complexity cap or local circuit}
\Longrightarrow
\text{one-resultant exclusion}.
```

WU-R19's global carry-free theorem and WU-R20's reciprocal cylinder contact
remain proved and useful. First-defect, Green, Christoffel, and cylinder tools
are now evaluated primarily as possible ways to prove the first arrow. The
short-versus-long repayment statement remains a candidate reduction lemma,
not the accepted top-level pathway.

The current snapshot is
[`../snapshots/ia-low-complexity-one-resultant-reframe-2026-07-18.md`](../snapshots/ia-low-complexity-one-resultant-reframe-2026-07-18.md).

## Entry 24: Normalized-Error Symbol Audit

**Status: notation correction recorded 2026-07-19; theorem content
unchanged.**

The earlier wall-unification notation

```math
e_j=E_j/2^n
```

collided directly with the established integer-supply entry exponent
$e_j=\log_2R_j$.  The canonical live notation for the normalized integral
closure error is now

```math
\mathfrak e_j:=E_j/2^n.
```

Accordingly WU-R3 reads

```math
2\mathfrak e_{j+1}
=3^{w_j}\mathfrak e_j+\kappa_jD,
\qquad
\mathfrak e_0
=\sum_j\kappa_j2^j3^{u-s_{j+1}}
=\sum_t\widehat\kappa_t\omega_t2^{-L_t}.
```

WU-R19 gives $g_j=\mathfrak e_j=0$ on its phasewise carry-free branch.  The
results file, theory result index, symbol glossary, and WU TODO use the new
symbol.  Earlier entries in this append-only ledger and frozen snapshots
retain $e_j$ as a historical alias for $\mathfrak e_j$.

## Entry 25: Rounding-Error Symbol Audit

**Status: notation correction recorded 2026-07-19; WU-R1 theorem content
unchanged.**

WU-R1 formerly wrote the local nearest-integer decomposition as
$\upsilon_j=k_j+\varepsilon_j$. That subscripted symbol shared its base with
the total row excess $\varepsilon=n-u\log_2 3$ used throughout the same live
result file. The canonical live proof now writes

```math
\upsilon_j=k_j+\xi_j,
\qquad
2\xi_{j+1}=3^{w_j}\xi_j.
```

The contradiction after one period is identical. Earlier entries and frozen
snapshots retain $\varepsilon_j$ as the historical local alias.
