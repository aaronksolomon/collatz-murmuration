# Sparse Zero-Avoidance Directions 02

Date: 2026-08-09

Status: frozen; superseded by
[`sza-directions-03.md`](./sza-directions-03.md); not a proof claim

Predecessor:
[`sza-directions-01.md`](./sza-directions-01.md)

Governing results:
[`../sparse-zero-avoidance-results.md`](../sparse-zero-avoidance-results.md)

Governing ledger:
[`../sparse-zero-avoidance-work.md`](../sparse-zero-avoidance-work.md)

Verification audit:
[`../sza-post-compute-rank-one-holonomy-proof-audit-2026-08-09.md`](../sza-post-compute-rank-one-holonomy-proof-audit-2026-08-09.md)

## 1. Objective And Current Reduction

Prove exact nonattainment of the closure target in the legal obstruction
language. The direct active route is now

```math
\text{height-minimal terminal tower}
\longrightarrow
\text{canonical top-clipped parent collision state}
\longrightarrow
\begin{cases}
\text{zero component: proper correction or height descent},\\
\text{positive all-window parent: nonzero scalar holonomy},
\end{cases}
```

```math
\text{positive all-window parent}
\xrightarrow{\mathrm{SZA\text{-}R16}}
r\le6
\longrightarrow
\text{bounded-rank exponential-Diophantine exclusion}.
```

The Fourier route remains a secondary global route. `SZA-R14` gives the
correct major-frequency coordinates, but the inverse theorem producing them
from a large target coefficient is open.

## 2. Established Interfaces

1. `SZA-R1`--`SZA-R6`: Fourier energy, exact target coefficient, local cube,
   terminal suffix, and terminal first-return interfaces.
2. `SZA-R7`--`SZA-R9`: canonical legal cubes, bounded dual residuals,
   primal--dual pairing, Wronskian, and seam uncertainty.
3. `SZA-R10`--`SZA-R12`: terminal digits, rooted holonomy, and corrected
   tower--window localization.
4. `SZA-R13`: a vertex belongs to exactly $2^{|\mathcal R(V)|}$ canonical
   cubes, and the complete cover has mean multiplicity
   $2^{0.2512270195\ldots n+o(n)}$ at Collatz density.
5. `SZA-R14`: a bounded-complement dual seam has the exact frequency
   certificate $(H,p,\ell,h_I^\vee)$ and a polynomial certificate count.
6. `SZA-R15`: every proper-window root congruence is a reduction of one
   global class; after all windows, closure is the scalar lift equation
   $h_i^{(0)}+Dk=0$.
7. `SZA-R16`: nonunique localization forces a dominant crossed pair. Under
   an all-root positive penultimate connector and the CTF caps, top rank is at
   most six.
8. `APS-R13` and the APS collision/zero-entry interfaces govern the possible
   zero-component branch. Their exact hypotheses must be retained.

## 3. Adversarial Normal Form

The hardest surviving parent obstruction is now expected to have all of the
following properties:

```math
\begin{gathered}
\text{all proper-window amplitude congruences agree};\\
\mathcal H_i(x_i)=\mathcal M_i h_i^{\mathrm{win}},
\qquad h_i^{\mathrm{win}}\ne0;\\
h_i^{\mathrm{win}}\text{ may have either sign and nontrivial gcd with }D;\\
\mathcal M_i\le Y\Longrightarrow
\text{one adjacent crossed pair dominates};\\
\text{all-root positive capped gluing}\Longrightarrow r\le6.
\end{gathered}
```

Rank three is a separate triangle geometry: its three adjacent crossed pairs
can all overlap. For ranks at least four, at most two roots can fail unique
localization under the strict half-mass threshold.

## 4. Active Debts

| ID | Priority | Exact debt | Discharge condition |
|---|---|---|---|
| SZA-D8 | P0 | Penultimate all-window connector | For a height-minimal terminal tower and its canonical top-clipped parent, prove either a zero collision component yielding a proper correction/lower-height legal object, or a positive collision state that supplies at every root a common proper-window amplitude satisfying the two caps and nonzero `SZA-R15` holonomy. |
| SZA-D9 | P0 | Zero-component descent branch | Type every possible zero entry/exit using the applicable APS result and prove that it forces a proper closed correction or strict height descent without leaving the legal domain. |
| SZA-D10 | P0 | Bounded-rank parent exclusion | Under the positive branch of D8 and `SZA-R16`, exclude ranks $r=3,4,5,6$ using the exact sources, crossed weights, nested top masks, tower suffix class, and scalar lift equations. |
| SZA-D11 | P1 | Rank-six height/alternation closure | Combine `SZA-R16.11` and `SZA-R16.13` with coarea and legal top-mask constraints to eliminate or reduce the high-height rank-six branch. |
| SZA-D2 | P1 | Dual major-arc inverse theorem | Prove that a large height-stratified target contribution yields a dual-zero corridor with bounded complement and seam, so `SZA-R14` applies. |
| SZA-D3 | P2 | Primal--dual wall transversality | Use `SZA-R9` only after D2 emits a typed seam family. |
| SZA-D6 | P1 | Exact target assembly | Assemble the surviving direct or Fourier exclusions in the exact `SZA-R2` target coefficient. |

`SZA-D1` is closed in its full-family bounded-overlap form by `SZA-R13`.
A sparse selected cube family or signed resolution is not excluded, but is no
longer a P0 route. `SZA-D5` is replaced by D8--D10: incompatible root
amplitude classes are impossible by `SZA-R15`, while nonzero scalar holonomy
and reconstructed-chart compatibility remain live.

## 5. Immediate Theory Order

1. Write the canonical top-clipped parent and collision state entirely in
   the `SZA-R10`--`SZA-R12` entrance coordinates.
2. Prove the D8 dichotomy, checking positivity and all-root window membership
   separately; do not infer either from a single minimum entrance.
3. Route every zero component through the exact APS zero-entry/zero-exit
   classification and test whether the output is a legal strict descent.
4. On the positive branch, instantiate `SZA-R15.8`--`R15.10` at every root
   and apply the hypotheses of `SZA-R16.10` explicitly.
5. Split the remaining direct problem into rank-three triangles and ranks
   four through six. Treat rank six first through its height floor and
   alternating crossed-weight identity; then reduce ranks five, four, and
   three by exact source and suffix constraints.
6. Return to the Fourier inverse theorem only if the connector fails or the
   bounded-rank systems retain an unbounded legal family.

## 6. Computation Gate

The active compute program has three ordered spikes. Each tests a typed
analytic interface and reuses existing exact legal-language data before any
new enumeration.

### 6.1 Spike J — Full Fourier Inverse Envelope

**Status: completed finite probe outcome.** No threshold in
$\{1,2,3,4\}\times\{1,2,4,8,16,32\}$ qualified on either calibration row.
At $(S,K)=(4,32)$, the row envelope remained $1$ on all four rows and the
held-out surviving $L^1$ mass was $0.9961625$ and $0.9993657$. The simple
fixed bounded-seam inverse mechanism tested here is stopped. Any renewed D2
route must add a genuinely different hypothesis, such as a typed coherent
frequency family or a scale-dependent certificate, and must be separately
preregistered.

For every row and occupied height, compute the complete height-stratified
spectrum

```math
Z_H(k)
:=
\sum_{\substack{L\in\mathcal L_{u,z}\\\operatorname{ht}(L)=H}}
e^{2\pi i k(\chi(L)-r_*)/D},
\qquad k\in\mathbb Z/D\mathbb Z.
```

For each nonzero $(k,H)$, enumerate every maximal zero corridor of the
height-normalized dual word $\mathbf d^{(k2^{-H})}$ and retain its certificate

```math
(s_I,|h_I^\vee|),
\qquad
s_I:=u-|I|.
```

For preregistered thresholds $(S,K)$, report the exact surviving envelope and
mass

```math
E_H(S,K)
:=
\max_{\substack{k\ne0:\\
\nexists I,\ s_I\le S,\ |h_I^\vee|\le K}}
|Z_H(k)|,
```

```math
\mathfrak M_H(S,K)
:=
\frac{
\sum_{k\ne0}|Z_H(k)|
\mathbf1_{\nexists I:\ s_I\le S,\ |h_I^\vee|\le K}
}{
\sum_{k\ne0}|Z_H(k)|
}.
```

Calibrate thresholds only on $(12,7)$ and $(13,8)$; hold out $(18,11)$ and
$(21,13)$. A held-out-stable sharp collapse supplies a quantitative candidate
for D2. A surviving near-maximal envelope or substantial mass for every
bounded threshold falsifies the simple bounded-seam inverse mechanism.

### 6.2 Spike K — Connector-Defect Transport

**Status: coordinate typing requested before computation.** The received
connector does not uniquely specify the parent circuit, root partition,
collision-to-amplitude map, or cap height. The exact theory task is
[`sza-penultimate-connector-typing-2026-08-09.md`](../prompts/sza-penultimate-connector-typing-2026-08-09.md).
Do not launch a connector census until that task returns an executable defect
identity or corrected finite specification.

After typing the APS collision state in the `SZA-R10`--`SZA-R12` entrance
coordinates, compute for arbitrary positive-height legal bridges

```math
E_{i,a,b}(L)
:=
[Dx_i^{\mathrm{col}}-Q_i]_{M_i(a,b)}.
```

Search for and then verify exactly an identity

```math
E_{i,a,b}(L)
\equiv
\Phi_{i,a,b}(\mathbf q^{[H]})
\pmod{M_i(a,b)}
```

with explicit integral $\Phi_{i,a,b}$. A homogeneous identity would prove
the congruence portion of D8 under $\mathbf q^{[H]}=0$. Any offset, missing
state coordinate, or exact counterexample repairs the connector before it is
used. Because the calculation tests an identity, nonterminal bridges may be
used without treating them as terminal evidence.

### 6.3 Spike L — All-Root Scalar-Lift And Chart Atlas

On the existing rank-$3$--$7$ CRT survivors, compute at every root

```math
(\mathcal M_i,r_i,h_i^{(0)}),
\qquad
\mathcal H_i(r_i+k\mathcal M_i)
=\mathcal M_i(h_i^{(0)}+Dk),
```

together with cap membership, positivity, reconstructed charts, overlap
discrepancies, and crossed-pair slack. Report the first failed D8 hypothesis
for every circuit and preserve the most adversarial rank-$3$--$6$ cases for
D10. This atlas may falsify naive connector or chart-gluing extensions; it
cannot support the terminal connector without the exact terminal hypothesis.

### 6.4 Execution Order And General Gate

Spike J is complete. Run Spike K next because it attacks the P0 connector
algebraically despite the absence of terminal hits. Run Spike L only after K
fixes the collision-to-entrance coordinate map.

Outside these spikes, computation is authorized only when it tests one of the
following typed interfaces:

- exact symbolic checking of the D8 connector identities on any genuine
  terminal-compatible examples or exact formal fixtures;
- exhaustive rank-$3$--$6$ template checks after the allowed exponent/source
  domain is proved finite;
- falsification of a proposed rank-six alternation or height inequality on
  legal first-return circuits satisfying its full hypotheses; or
- held-out testing of a preregistered large-contribution-to-bounded-seam
  inverse statistic for D2.

Every probe must retain the repository streaming, detached-session,
checkpoint, and factual-report rules. Nonterminal circuits must not be given
terminal suffix constraints.

## 7. Retired Or Deprioritized Mechanisms

- bounded or mildly growing overlap for the complete canonical-cube family;
- incompatible proper-window amplitude residue classes at one root;
- universal sign, unit magnitude, or primitive order of normalized holonomy;
- additional magnitude-only Fourier budgets;
- further unstructured radius scaling or isolated-window nonemptiness tests;
- treating the ordinal $19{,}468$ residue as exceptional rather than the
  simplest observed scalar-holonomy normal form.

## 8. Scope Firewall

`SZA-R16.10` is conditional and does not apply to the exact terminal circuit,
whose holonomy is zero. It applies to the nonintegral penultimate parent only
after D8 supplies positive capped common-window amplitudes and capped rational
closed amplitudes at every root. The completed G--I computations are finite
supporting evidence, not cycle exclusion. No statement here proves the
penultimate connector, bounded-rank exclusion, target cancellation, or
positive-cycle exclusion.

## 9. Governance

This file is the only active numbered SZA direction epoch. Direction 01 is
frozen as its predecessor. A later material strategy change creates
`sza-directions-03.md`; it does not rewrite this epoch. Broader IA strategy,
state packets, debts, and TODOs remain unchanged until an explicit IA
reconciliation.
