# Step 3 Low-Entry Barrier Hypothesis

Date: 2026-06-18

Purpose: isolate the Lemma 2 spike.  Low entry is not automatic for generic
AB-like words, but the cycle-facing supply route now closes asymptotically:
AB minimax plus Lemma M and the Baker denominator-gap bound put a genuine
cycle minimum below any fixed linear cap, and the residue-lift identity turns
that minimum into a low-entry root.  Entry-barrier probes remain useful
diagnostics for generic AB-like words.

## Coordinate

For a rooted parity word $w^{(j)}$, let $R_j$ be the least nonnegative
parity-cylinder residue modulo $2^n$, written in triangular address bits

```math
R_j=\sum_{t=0}^{n-1}\ell_t(j)2^t.
```

Define the minimum positive rooted entry and its top address bit by

```math
R_{\min}(w)=\min_{j:R_j>0}R_j,
\qquad
h_E(w)=\left\lfloor\log_2 R_{\min}(w)\right\rfloor,
\qquad
d_E(w)=n-h_E(w).
```

Then a low-entry root below cap $B$ exists iff

```math
R_{\min}(w)<2^B
\quad\Longleftrightarrow\quad
h_E(w)<B.
```

Equivalently, in the minimizing root, all triangular address bits
$\ell_t$ with $t\ge B$ vanish.

## Falsifiable Hypotheses

**False easy hypothesis.**  AB-like high-floor words automatically have low
entry.  This is false: the AB word itself has high triangular address bits
near the row end.

**Entry-barrier hypothesis.**  There are constants $f,C_{\text{AB}},C_E>0$
such that, for all sufficiently large positive rows,

```math
w\in\mathcal D_{\text{AB}}(f,C_{\text{AB}})
\quad\Longrightarrow\quad
h_E(w)\ge n-C_E.
```

Here

```math
\mathcal D_{\text{AB}}(f,C_{\text{AB}})
=
\{w:m(w)\ge f m_A,\ G_A^-(w)\le C_{\text{AB}}/n\}.
```

This would exclude low entry for every cap $B<n-C_E$, in particular for the
Step 4 regimes with $B$ far below the row length.

**Weaker asymptotic version.**  It would already be useful to prove

```math
h_E(w)\ge n-o(n)
```

uniformly on the centered cell.  This still rules out any low-entry cap
$B\le\alpha n$ for fixed $\alpha<1$ after a finite front.

**Tail-density strengthening.**  A stronger, more structural version is that
the minimizing triangular address has positive high-tail density:

```math
\#\{t\ge B:\ell_t=1\}\ge c(n-B)
```

for $B\le\alpha n$ in the centered cell.  This is not needed to exclude low
entry, but it may be easier to prove by transfer/automaton methods than the
exact last-one bound.

## Probe Read

Existing and fresh certificate probes support the entry-barrier shape.  The
columns below use the minimum positive rooted entry, not a fixed root.

| row | cap | cohort / gate | count | deficit range | high-tail weight |
|---:|---:|---|---:|---:|---:|
| `(89,56)` | `24` | AB | `1` | `5` | `22` |
| `(89,56)` | `24` | H2, floor $\ge0.9$, Green $\le1$ | `15` | `4..11` | q50/top `29/38` |
| `(145,91)` | `20` | AB | `1` | `9` | `44` |
| `(145,91)` | `20` | H2, floor $\ge0.9$, Green $\le1$ | `70` | `5..12` | q50/top `59/73` |
| `(233,147)` | `24` | AB | `1` | `6` | `89` |
| `(233,147)` | `24` | H2, floor $\ge0.9$, Green $\le1$ | `48` | `6..13` | q50/top `99/117` |
| `(317,200)` | `46` | AB | `1` | `9` | `138` |
| `(317,200)` | `46` | H2 sample, floor $\ge0.15$, Green $\le3$ | `200` | `5..16` | q50/top `131/157` |
| `(377,237)` | `24` | AB | `1` | `8` | `165` |
| `(377,237)` | `24` | H2, floor $\ge0.9$, Green $\le1$ | `29` | `6..11` | q50/top `173/189` |

The exact AB root at index zero also has dense high-tail address bits.  Across
the checked positive rows `(34,21)`, `(65,41)`, `(89,56)`, `(145,91)`,
`(233,147)`, `(317,200)`, `(377,237)`, `(466,294)`, the last nonzero address
bit is within `1..5` positions of the row end and the address-bit density is
about `0.42..0.56`.

After adding exact centered-defect fields to
`tools/probe_closure_entry_certificate.py`, a row `(317,200)` sample gives the
same read in the actual Lemma 1 coordinate:

| gate | survivors | deficit range | high-tail weight |
|---:|---:|---:|---:|
| $nG_A^-\le1$ | `1` AB record | `9` | `138` |
| $nG_A^-\le4$ | `1` AB record | `9` | `138` |
| $nG_A^-\le10$ | `4` records | `7..10` | q50/top `129/145` |
| $nG_A^-\le100$ | `54` records | `7..13` | q50/top `132/152` |

No centered-gate survivor in this sample comes close to low entry at cap
`B=46`.

## Algebraic Attack Routes

1. **One-bit lift recursion.**  Use the parity-cylinder construction directly:
   after the first $t$ address bits have been chosen, exactly one choice of
   $\ell_t$ forces the next parity bit.  Prove that AB-centered lower-envelope
   constraints prevent a terminal zero run $\ell_B=\cdots=\ell_{n-1}=0$ of
   linear length.

2. **Entry-cocycle route.**  Use the closure-gap cocycle from
   `step3-closure-cocycle-proof-sequence.md`.  Low entry puts
   $R_{\min}/2^n$ near zero, while AB-centered stability keeps the cyclic
   coordinate profile in the AB floor/defect cell.  The target is an
   inequality converting this mismatch into either low floor or
   $G_A^-\gg1/n$.

3. **Conditional fallback.**  If the entry barrier fails, a low-entry
   counterexample supplies exactly the zero-address suffix used by Step 4.
   Then the shifted-margin / endpoint-height machinery should force fixed
   centered damage.  This gives a clean dichotomy:

   ```text
   cycle-centered cell
     -> entry barrier excludes low entry,
        or low entry triggers Step 4 centered damage.
   ```

## Fast Falsification Test

Search generated or supplied word cohorts for:

```math
m(w)\ge f m_A,\qquad G_A^-(w)\le C_{\text{AB}}/n,\qquad h_E(w)<B.
```

The current tools can now test this directly or through proxies:

- `tools/probe_closure_entry_certificate.py` for highest address-bit and
  high-tail certificates, including exact `centered_green_defect`,
  `centered_green_scaled_n`, min-entry closure precision, and min-entry
  profile-scale fields;
- `tools/probe_closure_entry_barrier.py` for entry-bit and cap-margin
  summaries.

Post-processing the CSV remains the cleanest way to test multiple candidate
centered gates at once.

## Three-Pressure Probe Read

Review and follow-up probing split the low-entry barrier into three possible
extra inputs.  The split is now useful because each input has a different
failure mode.

1. **Upper profile scale.**  A low entry $R_j<2^B$ only forces a small
   closure gap if $X_j$ is already known to be on the AB scale.  The current
   centered cell is one-sided: $G_A^-$ prevents downward centered damage but
   does not prevent upward spikes.  Therefore this route needs a genuine
   upper-envelope input, a two-sided centered profile bound, or a root-local
   upper lemma at the low-entry minimizer.

2. **Suffix-band upper gate.**  Low entry supplies a zero-address suffix.
   Step 4 can exploit that suffix if an upper gate such as $X_B\in I_s(f,M)$
   is also supplied.  This is not by itself a Step 3 proof; it separates into
   an upper-gate supply lemma and the existing Step 4 exploitation lemma.

3. **Closure precision.**  The closure identity gives an exact rooted
   finite-source sum for $K_j$.  A plausible theorem is not generic continuum
   transversality for all AB-like profiles, but a discrete damage-or-separation
   statement: low entry plus a too-small $K_j$ should force either
   $m(w)<f m_A$ or fixed centered damage.

Fresh CSV outputs:

- `working_data/closure_entry_certificate_row317_B46_C32_three_pressure_seed20260618.csv`
- `working_data/closure_entry_certificate_rows145_377_B24_C24_three_pressure_seed20260618.csv`
- `working_data/closure_entry_certificate_ab_rows_three_pressure_20260618.csv`

For row `(317,200)` with cap `B=46`, defect cap `32`, and the centered gate
`floor_ratio >= 0.15`, the new scale columns give:

| gate | survivors | deficit q50/top | entry scale q50/top | profile max q50/top | suffix min q50/min | $K$ bits q50/top |
|---:|---:|---:|---:|---:|---:|---:|
| $nG_A^-\le10$ | `4` | `9/10` | `2.835/2.936` | `6.438/8.301` | `0.996/0.985` | `15.499/16.522` |
| $nG_A^-\le50$ | `26` | `9/13` | `1.464/8.515` | `8.190/8.555` | `0.953/0.922` | `15.100/19.551` |
| $nG_A^-\le100$ | `54` | `9/13` | `1.464/8.515` | `7.949/22.480` | `0.915/0.843` | `14.760/19.551` |
| $nG_A^-\le300$ | `173` | `8/14` | `1.646/8.515` | `6.919/22.480` | `0.762/0.520` | `14.295/19.942` |

Rows `(145,91)`, `(233,147)`, and `(377,237)` show the same qualitative
pattern on small samples.  Tight centered gates have tame entry/profile scales
and suffix minima close to the AB floor; loose gates admit much larger upward
profile spikes, including random controls with profile maxima far above the AB
scale.  Thus the data supports the shape of an upper-gate or discrete
separation route, but it also supports the reviewers' warning that the
one-sided centered condition alone is not a clean upper-scale theorem.

The clearest working dichotomy is therefore:

```text
low entry in the centered cell
  -> zero-address suffix J
  -> either an upper-gate supply lemma gives min_{j in J} X_j <= M m_A,
     and Step 4 dispatches it,
     or a high-suffix / closure-precision escape must itself force damage.
```

Equivalently, a strong closure version would be:

```math
0<R_j<2^B,\qquad |K_j|\le 2^{B-n+O(1)}
\quad\Longrightarrow\quad
m(w)<f m_A\ \text{or}\ G_A^-(w)\ge c_0.
```

The next blackboard target should be one of these two sharp supply statements,
not the broader claim that all AB-like words have row-terminal minimum
positive entry.

## Blackboard Attempt: Low Entry As Small Closure Gap

Let

```math
M=2^n,\qquad H=2^{n-1},\qquad \lambda=\frac{3^u}{2^n}<1.
```

For a rooted word, write $X_j$ for the real fixed coordinate and $R_j$ for the
least nonnegative parity-cylinder residue.  The closure-cocycle notes define

```math
g_j=\frac{R_j-X_j}{H},
\qquad
K_j=(1-\lambda)g_j.
```

Equivalently, at the base residue,

```math
T_j(R_j)-R_j=-H K_j.
```

Thus if a root has low entry $0<R_j<2^B$ and an independent upper scale
$X_j\le U_B$, then

```math
|g_j|
\le
2^{B-n+1}+\frac{2U_B}{2^n}.
```

In the AB rows checked so far, the AB fixed-coordinate scale is tiny compared
with $2^n$: $\max_j X_A(j)$ is only about `2^8`, `2^7`, `2^14`, `2^15`,
`2^7` in rows `(89,56)`, `(145,91)`, `(233,147)`, `(317,200)`,
`(377,237)`.  Therefore, if an AB-centered survivor also has a theorem-level
upper profile bound $X_j\le U m_A$ or a suffix-band upper gate, low entry with
$B\le\alpha n$ forces $g_j$ and $K_j$ to be exponentially small.

This gives a concrete proof route:

```text
low entry + AB-scale upper bound
  -> exponentially small closure gap g_j
  -> weighted carry-source sum must nearly cancel
  -> prove AB-centered words cannot realize that cancellation.
```

The exact weighted source identity is

```math
g_j
=
\frac{1}{1-\lambda}
\sum_{t=0}^{n-1}
\kappa_{j+t}
\prod_{m=t+1}^{n-1} a_{w_{j+m}},
```

with

```math
a_0=\frac12,\qquad a_1=\frac32,
```

and finite carry alphabet

```math
\kappa_j\in\{0,1\}\quad(w_j=0),
\qquad
\kappa_j\in\{-2,-1,0,1\}\quad(w_j=1).
```

So the missing proof is a transversality / no-cancellation statement for this
weighted finite-source sum under AB-centered geometry.

### What This Attempt Clarifies

The pure entry-barrier hypothesis may be under-hypothesized if Lemma 1 only
contains the lower floor $m(w)\ge f m_A$ and the negative centered defect
$G_A^-\le C_{\text{AB}}/n$.  Those are lower-envelope constraints; they do not
by themselves give an upper bound on $X_j$ at the low-entry root.  A proof of
the entry barrier likely needs one of the following extra inputs:

1. **Upper profile scale.**  Derive $X_j\le U m_A$ or a comparable
   AB-centered upper-envelope bound from the cycle-survivor class.
2. **Suffix-band upper gate.**  Use the existing $I_s(f,M)$ condition; then
   the low-entry tail is exactly the zero-address suffix already handled by
   the shifted-margin / endpoint-height machinery.
3. **Closure precision.**  Replace pure low entry by low entry plus
   near-return.  Then $K_j$ is forced small directly, and the theorem becomes
   a closure-cocycle lower-bound problem.

The cleanest immediate theorem candidate is therefore conditional:

```text
AB-centered cell + low entry + AB-scale upper gate
  -> fixed centered damage,
```

or, contrapositively,

```text
AB-centered survivor + AB-scale upper gate
  -> no low entry below the cap.
```

This is compatible with the current Lemma 5 split: if low entry does occur,
the high suffix is an exact integer itinerary; then either the endpoint is high
and Lemma 1 is contradicted immediately, or the residual low-endpoint no-gap
lemma must do the remaining work.

## Blackboard Round: Sign And Height Split

Date: 2026-06-18

The damage-or-separation target can be sharpened by keeping the endpoint error
integer visible.  Put

```math
\delta=1-\lambda,\qquad
\Delta_j=T_j(R_j)-R_j=-H K_j\in\mathbb Z.
```

Then the fixed coordinate at the low-entry root is exactly

```math
X_j=R_j+\frac{\Delta_j}{\delta}.
```

More generally, if $q_t$ is the ordinary integer orbit started from $R_j$ and

```math
A_t=\prod_{m=0}^{t-1}a_{w_{j+m}},
```

then

```math
q_t-X_{j+t}=A_t(R_j-X_j)
=-A_t\frac{\Delta_j}{\delta},
```

or equivalently

```math
X_{j+t}=q_t+A_t\frac{\Delta_j}{\delta}.
```

Thus low entry plus small $K_j$ is not a single mechanism.  It splits by the
sign and relative size of $\Delta_j$.

### Branch 1: Downward Return / Direct Cancellation

If $\Delta_j<0$ and $|\Delta_j|/\delta$ is close to $R_j$, then $X_j$ itself
is small:

```math
X_j=R_j-\frac{|\Delta_j|}{\delta}.
```

This explains the old exact low-entry records.  In the existing row `(89,56)`
and `(233,147)` low-entry language CSVs, all records have
$\Delta_j<0$, and the ratio $|\Delta_j|/R_j$ is essentially $\delta$:

| row | records | sign of $\Delta$ | q50 $|\Delta|/R$ | $\delta$ | floor q50/top |
|---:|---:|---:|---:|---:|---:|
| `(89,56)` | `14895` | all negative | `0.15447` | `0.15449` | `0.219/0.563` |
| `(233,147)` | `62` | all negative | `0.007256` | `0.007260` | `0.087/0.186` |

So those records are not mysterious source-sum cancellations.  They are
ordinary downward returns whose affine fixed point is forced toward a low
profile coordinate.  The observed Green/floor damage is exactly what this
formula predicts.

### Branch 2: Supplied Upper Contact

If for some point of the zero-address suffix $J$,

```math
X_{j+t}=q_t+A_t\frac{\Delta_j}{\delta}\le U m_A,
```

then the low-entry problem has supplied the missing upper gate.  The remaining
work is no longer an entry-barrier proof; it is Step 4 exploitation.  In this
branch, the existing shifted-margin / ridge-hit machinery should convert the
upper contact plus AB ridge geometry into fixed centered damage.

The theorem-facing supply statement can be written as:

```math
\min_{t\in J}X_{j+t}\le U m_A
\quad\Longrightarrow\quad
G_A^-(w)\ge c_0
```

with the implication routed through the current Step 4 lemmas.

### Branch 3: High-Root / High-Suffix Escape

The hard branch is the complement:

```math
0<R_j<2^B,\qquad |\Delta_j|\le 2^{B+O(1)},\qquad
\min_{t\in J}X_{j+t}>U m_A.
```

Lift-zero exact-cycle shadows with $\Delta_j=0$ and low entry lie in this
branch whenever their integer orbit stays above the AB scale on the suffix.
Thus this is the part that cannot be dismissed by the downward-return data.

Using the identity above, the high-suffix branch says

```math
q_t+A_t\frac{\Delta_j}{\delta}>U m_A
\qquad(t\in J).
```

For $\Delta_j<0$, this is a no-cancellation condition:

```math
q_t-A_t\frac{|\Delta_j|}{\delta}>U m_A.
```

For $\Delta_j\ge0$, it is automatic unless the integer orbit itself has a low
suffix contact.  Therefore the remaining proof cannot be a generic
small-$K_j$ transversality statement.  It must show that a zero-address
integer suffix with AB-like parity cannot keep every affine contact high
without either:

1. creating a Step 4 upper contact elsewhere;
2. forcing a ridge index where $h_w$ is small and $h_A$ is large; or
3. leaving the AB-centered cell through low floor or fixed Green damage.

This is the current sharp obstruction.  The first nontrivial inequality to
prove is:

```math
\min_{t\in J}
\left(q_t+A_t\frac{\Delta_j}{\delta}\right)
\le U m_A
```

under the surviving low-entry, small-closure, AB-centered hypotheses.  If this
inequality is false, the proof must instead produce a high-suffix escape
contradiction from the integer quotient orbit and AB ridge geometry.

The clean theorem-facing form is therefore not generic $\kappa$-source
transversality.  It is an integer-shadow separation statement.  Under the
negation of separation,

```math
m(w)\ge f m_A,\qquad G_A^-(w)<c_0,
```

low entry plus small closure should force an upper gate:

```math
\min_{t\in J}
\left(q_t+A_t\frac{\Delta_j}{\delta}\right)
\le U m_A.
```

If this holds, Step 4 can run on the supplied gate.  If it fails, the remaining
object is a high-suffix escape: an actual integer shadow stays above the
Step 4 band while the centered word profile avoids every AB ridge.  That is
now the narrowest hard subproblem.

This split also clarifies the role of data: existing forced low-entry records
test Branch 1, while exact cycle exclusion lives in Branch 3.  The evidence
supports the barrier, but the theorem debt is now specifically the high-suffix
escape, not the already-explained downward-return contacts.

## Blackboard Round: Pullback Threshold

Date: 2026-06-18

The high-suffix escape is best stated as a pullback-amplitude obstruction.
Write

```math
E=\frac{\Delta_j}{\delta},
\qquad
Y_t(E)=q_t+A_tE=X_{j+t}.
```

If $m(w)\ge f m_A$ and $G_A^-(w)\le\varepsilon$, then every coordinate must
satisfy the necessary lower barrier

```math
Y_t(E)
\ge
f m_A+h_A(j+t)-\varepsilon m_A.
```

Equivalently,

```math
E\ge
\Theta_{\text{all}}(f,\varepsilon)
:=
\max_{0\le t<n}
\frac{
  (f+h_A(j+t)/m_A-\varepsilon)m_A-q_t
}{A_t}.
```

Therefore the clean contradiction form is:

```math
E<\Theta_{\text{all}}(f,\varepsilon)
\quad\Longrightarrow\quad
m(w)<f m_A\ \text{or}\ G_A^-(w)>\varepsilon.
```

The suffix upper-gate branch is the same pullback inequality restricted to
$J$ and with the extra upper-contact level $U$:

```math
\Theta_J(U,f,\varepsilon)
:=
\max_{t\in J}
\frac{
  m_A\max\{U,\ f+h_A(j+t)/m_A-\varepsilon\}-q_t
}{A_t}.
```

If

```math
E\ge\Theta_J(U,f,\varepsilon),
```

then the suffix can stay both high and compatible with the one-sided centered
lower barrier.  That does not prove safety.  It only means any centered
violation must move outside the suffix, so the relevant obstruction becomes

```math
E<\Theta_{\text{all}}(f,\varepsilon)
\quad\text{while}\quad
E\ge\Theta_J(U,f,\varepsilon).
```

This is exactly what the fresh probe sees in the row `(89,56)` high-suffix
records.

### Probe: High-Suffix Escape

New tool:

- `tools/probe_high_suffix_escape.py`

Run:

```bash
uv run python tools/probe_high_suffix_escape.py \
  --low-entry-csv working_data/low_entry_language_row89_56_B22_records.csv \
  --low-entry-csv working_data/low_entry_language_row233_147_B24_records.csv \
  --deficit-cap 24 \
  --analysis-upper-gate 1 \
  --floor-gate 0.15 \
  --centered-scaled-gate 10 \
  --record-csv working_data/high_suffix_escape_low_entry_rows89_233_C24_20260618.csv
```

The probe verifies the exact shadow identity and records suffix/global
pullback slack.  With $U=1$, $f=0.15$, and
$\varepsilon=10/n$, the summary is:

| filter | count | suffix slack q50/top | global slack q50/top | global slack max |
|---|---:|---:|---:|---:|
| all exact low-entry records | `14957` | `-6.261/8.530` | `-14.473/-0.278` | `-0.278` |
| suffix min $X>m_A$ | `2208` | `0.252/8.530` | `-6.607/-0.553` | `-0.553` |
| suffix min $X>m_A`, suffix slack $\ge0$ | `1774` | `0.363/8.530` | `-6.734/-0.553` | `-0.553` |
| suffix min $X>m_A`, floor $\ge0.15`, suffix slack $\ge0$ | `1169` | `0.297/6.210` | `-6.136/-0.553` | `-0.553` |

Interpretation: lower-row high-suffix candidates can pass the suffix pullback
threshold, but they still fail the global pullback threshold by a fixed margin.
The damage witness moves outside the zero-address suffix.  Row `(233,147)` is
already harsher: the exact low-entry records do not even pass the suffix
threshold at $U=1`.

This gives the next precise theorem target:

```math
\Theta_{\text{all}}(f,\varepsilon)>\Phi
```

where $\Phi$ is the strongest available upper bound for $E$ in the cycle or
near-cycle branch.  For lift-zero exact cycles, $\Phi=0$.  Thus a clean
lift-zero exact-cycle version would be:

```math
\Theta_{\text{all}}(f,C/n)>0
```

for every low-entry high-suffix candidate in the asymptotic regime.  The
suffix-only version is insufficient; the proof must use the whole rooted
shadow against the whole AB ridge profile.

## Spike Round: Residue Lift And Low-Entry Supply

Date: 2026-06-18

Reviewer feedback exposed a useful correction.  The least-residue shadow and
an actual integer cycle lift must be kept separate.  Let

```math
D=2^n-3^u,\qquad
\delta=\frac{D}{2^n},
\qquad
\Delta_j=T_j(R_j)-R_j.
```

Then E5 gives

```math
X_j=R_j+\frac{\Delta_j}{\delta}
=
R_j+\frac{2^n\Delta_j}{D}.
```

If the fixed coordinate is an actual integer cycle value in the rooted parity
cylinder, then it has the residue-lift form

```math
X_j=R_j+2^n k_j,\qquad k_j\in\mathbb Z_{\ge0},
```

and therefore

```math
\Delta_j=Dk_j,
\qquad
E=\frac{\Delta_j}{\delta}=2^n k_j.
```

So exactness does not by itself imply $E=0$.  It implies $E=0$ only after a
lift-zero conclusion $k_j=0$.

### Revised Cycle-Facing Target

The cleanest low-entry supply lemma is now an upper-scale statement.  In its
general form:

```math
\text{actual cycle survivor},\qquad
0<m(w)\le U m_A<2^B
\quad\Longrightarrow\quad
\exists j:\ R_j=X_j=m(w)<2^B.
```

Indeed, choose a minimum coordinate root.  Since $X_j$ is an integer in its
parity cylinder, $X_j=R_j+2^n k_j$.  If $X_j<2^B\le2^n$, then $k_j=0$ and
$R_j=X_j<2^B$.  Conversely, if no root has $R_j<2^B$, then every cycle
coordinate is at least $2^B$, contradicting $m(w)\le U m_A<2^B$.

Thus the cycle-facing debt is not primarily to prove that generic AB-centered
words have low entry.  In the AB minimax strip, the blackboard round below
specializes this with $U=1$ from AB minimax, leaving the cap inequality
$m_A<2^B$ and large-row import as the live checks.

The older entry-barrier hypothesis remains useful as a conditional fallback
and as evidence about generic AB-like words:

```math
w\in\mathcal D_{\text{AB}}(f,C_{\text{AB}})
\quad\Longrightarrow\quad
h_E(w)\ge n-O(1)
```

but this is stronger than random-residue behavior and is not yet the most
direct cycle theorem.

### Fresh Probe Round

Certificate probes were rerun with the current centered coordinates.

```bash
uv run python tools/probe_closure_entry_certificate.py \
  --row 317,200 \
  --cap-bits 46 \
  --deficit-cap 32 \
  --max-h2 4 \
  --swap-depth 4 \
  --samples-per-depth 120 \
  --random-samples 240 \
  --floor-min 0.15 \
  --green-max 100 \
  --seed 20260618 \
  --progress-every 250 \
  --record-csv working_data/closure_entry_certificate_row317_B46_C32_low_entry_spike_20260618.csv
```

Post-processing by centered defect, not by raw Green bit loss, gives:

| row/cohort | centered gate | survivors | deficit q50/top | high-tail q50/top | profile max q50/top | suffix min min/q50 |
|---|---:|---:|---:|---:|---:|---:|
| `(317,200)` generated | $nG_A^-\le10$ | `1` | `9/9` | `138/138` | `2.990/2.990` | `1.000/1.000` |
| `(317,200)` generated | $nG_A^-\le100$ | `1` | `9/9` | `138/138` | `2.990/2.990` | `1.000/1.000` |
| `(317,200)` generated | $nG_A^-\le300$ | `23` | `9/15` | `133/148` | `14.914/122.251` | `0.521/0.607` |

The multi-row check:

```bash
uv run python tools/probe_closure_entry_certificate.py \
  --row 145,91 \
  --row 233,147 \
  --row 377,237 \
  --cap-bits 24 \
  --deficit-cap 24 \
  --max-h2 4 \
  --swap-depth 4 \
  --samples-per-depth 80 \
  --random-samples 120 \
  --floor-min 0.15 \
  --green-max 100 \
  --seed 20260618 \
  --progress-every 250 \
  --record-csv working_data/closure_entry_certificate_rows145_233_377_B24_C24_low_entry_spike_20260618.csv
```

has the same read.  Tight centered gates retain row-terminal triangular
address obstruction; loose gates admit large upward profile spikes and are not
the theorem-facing cell.

Exact low-entry language records were rescored with the global pullback probe:

```bash
uv run python tools/probe_high_suffix_escape.py \
  --low-entry-csv working_data/low_entry_language_row89_56_B22_records.csv \
  --low-entry-csv working_data/low_entry_language_row145_91_B20_seed2026061612_records.csv \
  --low-entry-csv working_data/low_entry_language_row233_147_B24_records.csv \
  --deficit-cap 24 \
  --analysis-upper-gate 1 \
  --floor-gate 0.15 \
  --centered-scaled-gate 10 \
  --record-csv working_data/high_suffix_escape_low_entry_rows89_145_233_C24_low_entry_spike_20260618.csv
```

For all three rows, no high-suffix record survives
$\operatorname{floor}\ge0.15$ and $nG_A^-\le10$.  Even the best high-suffix
records have large centered damage:

| row | best $nG_A^-$ among $X_{\min,J}>m_A$ | global slack max |
|---:|---:|---:|
| `(89,56)` | `97.816` | `-0.2783` |
| `(145,91)` | `206.455` | `-0.9285` |
| `(233,147)` | no $X_{\min,J}>m_A$ records | `-2.3590` |

This supports the fallback branch: if low entry is supplied, current evidence
still says the word is far outside the centered cell.

A high-row sampled low-entry survey was also run:

```bash
uv run python tools/probe_high_row_low_entry_survey.py \
  --length 377 \
  --cap-bits 24 \
  --samples 2000 \
  --min-return-bits 8 \
  --top-rows 12 \
  --keep-top 80 \
  --seed 20260618 \
  --progress-every 500 \
  --output-prefix working_data/high_row_low_entry_survey_len377_B24_low_entry_spike_20260618
```

It found no sampled low-entry near-return records at the `Q>=8` threshold.
The top sampled return qualities remained negative.  This is only broad
orientation, but it supports the view that low entry plus cycle-quality return
is much narrower than low entry alone.

### Current Spike Conclusion

The best Lemma 2B formulation is now:

```text
actual cycle survivor + AB minimax upper scale + m_A < 2^B
  -> lift-zero minimum root
  -> low-entry zero-address suffix.
```

Then either:

```text
low-entry branch
  -> global pullback / Step 4 centered damage,
```

or:

```text
no low-entry branch
  -> m(w)\ge2^B
  -> contradiction to m(w)\le m_A<2^B.
```

At this point the apparent debt is the two-sided AB-scale import for actual
cycle survivors.  The blackboard round below narrows this further: the upper
side should come from AB minimax, leaving the cap-scale inequality and
large-row import to check.  The next probe/certificate direction is not more
broad sampling; it is to extend the compressed triangular low-entry /
return-state machinery with conservative AB-floor and centered-defect bounds,
so the observed low-entry damage can become certificate-shaped.

## Blackboard Round: AB Minimax Supplies The Upper Scale

Date: 2026-06-18

The first implication in the chain should be pushed.  It is sharper than it
looked in the previous formulation because the required upper scale is already
close to the AB minimax theorem.

For rows in the AB minimax strip, the theorem in
`ab-minimax/ab-minimax-proof.md` says

```math
m(w)=\min_j X_j(w)\le m_A
```

for every parity word in the same row.  Therefore a genuine integer cycle
has, at a minimum root $j_*$,

```math
0<X_{j_*}=m(w)\le m_A.
```

If the cap is chosen so that

```math
m_A<2^B\le2^n,
```

then the residue-lift identity

```math
X_{j_*}=R_{j_*}+2^n k_{j_*}
```

forces $k_{j_*}=0$ and hence

```math
R_{j_*}=X_{j_*}<2^B.
```

Thus the whole low-entry supply chain becomes:

```text
actual integer cycle in an AB minimax row
  -> m(w) <= m_A                         (AB minimax)
  -> m(w) < 2^B                          (AB scale below cap)
  -> k_{j_*}=0 at a minimum root          (residue lift)
  -> R_{j_*}=X_{j_*}<2^B                 (low entry)
  -> zero high triangular address tail   (E1/E2).
```

Equivalently, the no-low-entry branch gives

```math
R_j\ge2^B\quad\text{for every root }j
\quad\Longrightarrow\quad
X_j\ge2^B\quad\text{for every cycle coordinate }j,
```

contradicting $m(w)\le m_A<2^B$.

### Why The Cap Inequality Should Be Asymptotic

The remaining scale check is $m_A<2^B$.  In the $A/B$ row with

```math
a=2v-u,\qquad b=u-v,\qquad \lambda=\frac{3^u}{2^n}<1,
```

the AB minimax proof gives the trough-boundary formula

```math
\zeta_0
=
\frac{2/3}{1-\lambda}
\left[
1+\sum_{\ell=1}^{b-1}
\left(\frac98\right)^\ell
\left(\frac34\right)^{\lceil \ell a/b\rceil}
\right].
```

Since

```math
t:=\frac98\left(\frac34\right)^{a/b}
\quad\text{satisfies}\quad
t^b=\lambda,
```

the ceiling only decreases terms and therefore

```math
\sum_{\ell=0}^{b-1}
\left(\frac98\right)^\ell
\left(\frac34\right)^{\lceil \ell a/b\rceil}
\le
\sum_{\ell=0}^{b-1}t^\ell
=
\frac{1-\lambda}{1-t}.
```

Thus, up to the harmless shift between $\zeta$ and $x$,

```math
m_A\lesssim \frac{1}{1-t}
\le
\frac{b}{1-\lambda}.
```

So the AB floor is at most row-size times the inverse denominator gap.  Any
standard subexponential lower bound for $1-\lambda$ is enough to make
$m_A<2^{\alpha n}$ for every fixed $\alpha>0$ after a finite front.  This is
exactly the large-row cap regime needed for low-entry supply.

The first scale sanity check is strongly favorable:

| row | cap $B$ | $\log_2 m_A$ | $B-\log_2 m_A$ |
|---:|---:|---:|---:|
| `(89,56)` | `22` | `6.332` | `15.668` |
| `(145,91)` | `20` | `5.362` | `14.638` |
| `(233,147)` | `24` | `12.247` | `11.753` |
| `(317,200)` | `46` | `13.178` | `32.822` |
| `(377,237)` | `24` | `5.915` | `18.085` |
| `(466,294)` | `46` | `12.247` | `33.753` |

For top feasible rows and the toy linear cap $B=\max(24,\lfloor n/10\rfloor)$,
the same check gives gaps `17.668, 18.638, 11.753, 17.822, 31.085, 33.753,
54.403, 67.829, 90.453, 150.467` at
`n=89,145,233,317,377,466,610,754,987,1597`.

### Revised Read

The first chain is now the preferred one:

```text
AB minimax upper scale + denominator-gap scale
  -> lift-zero low-entry root
  -> E1/E2 zero-address suffix
  -> global pullback / Step 4 damage.
```

The entry-barrier probes are still useful, but mainly as diagnostics and as a
fallback for generic AB-like words.  For actual cycles, the clean route is to
import AB minimax plus the cap-scale inequality, not to prove that all
AB-centered words have low entry.

Next tests suggested by this blackboard round:

1. tabulate $\log_2 m_A$ versus candidate caps $B$ across the row sequence used
   in the proof outline;
2. identify the exact denominator-gap lemma already available in the
   cycle-length-bound notes, or state the needed imported linear-forms bound;
3. update Lemma 2B so "upper-scale lift-zero" cites AB minimax directly.

## Formalization: Asymptotic Low-Entry Supply

Date: 2026-06-18

The blackboard chain closes as an asymptotic lemma once the existing
cycle-bound inputs are imported.

**Theorem.**  Fix any $\alpha>0$ and any cap function $B(n)$ with
$\alpha n\le B(n)\le n$ for all sufficiently large $n$.  Then there is
$n_0(\alpha)$ such that every positive integer cycle candidate of length
$n\ge n_0(\alpha)$ has a rooted parity-cylinder residue satisfying

```math
0<R_j<2^{B(n)}.
```

Consequently, the rooted triangular address has a zero tail

```math
\ell_t(j)=0\qquad(B(n)\le t<n),
```

and E1/E2 supply the ordinary integer-itinerary suffix.

**Proof.**  Let $w$ be a positive integer cycle candidate of length $n$ with
$u$ odd steps, and write

```math
m(w)=\min_jX_j(w).
```

Let

```math
u(n)=\left\lfloor\frac{n}{\log_2 3}\right\rfloor.
```

Since the cycle has positive denominator, $u\le u(n)$.  Lemma M from
`cycle-bounds/cycle-length-bound-proof.md` gives

```math
M(n,u)\le M(n,u(n)).
```

The AB minimax theorem gives $m(w)\le M(n,u)$, hence

```math
m(w)\le M(n,u(n)).
```

For $n\ge4$, the top row lies in the AB minimax strip, and the direct AB
envelope in `cycle-bounds/cycle-length-bound-proof.md` gives

```math
M(n,u(n))
\le
\frac{1}{3(2^{\varepsilon_n}-1)},
\qquad
\varepsilon_n=\frac{n}{u(n)}-\log_2 3>0.
```

Equivalently, putting

```math
\eta_n=n\log 2-u(n)\log 3=u(n)\varepsilon_n\log 2,
```

the denominator gap is

```math
1-\frac{3^{u(n)}}{2^n}=1-e^{-\eta_n}.
```

The Baker lower bound recorded in `cycle-bounds/cycles.md` gives constants
$c_1,C_1>0$ such that

```math
1-\frac{3^{u(n)}}{2^n}\ge C_1 n^{-c_1}.
```

For $0<\eta_n\le1$, $1-e^{-\eta_n}\le\eta_n$; for $\eta_n>1$, the lower bound
on $\varepsilon_n$ is even easier.  Thus, after adjusting constants,

```math
\varepsilon_n\ge C_2 n^{-(c_1+1)}.
```

Since $2^x-1\ge x\log2$ for $x\ge0$,

```math
M(n,u(n))
\le
C_3 n^{c_1+1}.
```

This is polynomial in $n$.  Since $B(n)\ge\alpha n$, for all sufficiently large
$n$,

```math
M(n,u(n))<2^{B(n)}.
```

Therefore $m(w)<2^{B(n)}$.  Choose a minimum root $j_*$.  The coordinate
$X_{j_*}=m(w)$ is a positive integer in its parity cylinder, so by the
residue-lift identity,

```math
X_{j_*}=R_{j_*}+2^n k_{j_*},
\qquad
k_{j_*}\in\mathbb Z_{\ge0},
\qquad
0\le R_{j_*}<2^n.
```

Because $X_{j_*}<2^{B(n)}\le2^n$ for large $n$, we must have
$k_{j_*}=0$.  Hence

```math
R_{j_*}=X_{j_*}<2^{B(n)}.
```

The coordinate is positive, so $R_{j_*}>0$.  E1 and E2 then give the claimed
zero-address suffix. $\square$

**Status.**  Lemma 2B is now closed asymptotically for every fixed linear cap,
assuming the already-local AB minimax theorem, Lemma M, and the standard Baker
denominator-gap input cited in the cycle-bound notes.  The remaining finite
front is explicit in principle but not needed for the large-row theorem.
