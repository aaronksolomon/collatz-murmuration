# Lemma 5 Two-Contact Phase Program

Date: 2026-06-19

Purpose: cleaned synthesis of an independent review of
`integer-admissibility-proof-outline-v2.md` and `lemma5-crux-ledger.md`.
This note records the most promising route suggested by that review: replace
the local one-cone miss, when possible, by a multi-contact residue
incompatibility.  The pasted source review currently lives at
`gpt55-crux-review.md`; this file is the formatted, proof-facing extraction.

## Read

The L1--L4 reductions appear to have narrowed the integer-cycle problem to a
real compatibility problem, not merely renamed it.  The remaining L5-main debt
is exactly where Collatz-like difficulty should concentrate: an exact dyadic
parity-cylinder phase must avoid a narrow AB/mechanical active window.

The review's main warning is that the current one-cone target may be too
local.  Synthetic data may allow one transported residue to hit one narrow
window.  The more proof-facing route is to use the hard-band geometry to force
two or more active contacts, then eliminate the hidden singleton suffix phase.

## Two-Contact Elimination

Suppose a legal hard-band survivor has two low-credit active contacts $i$ and
$j$.  At each contact the transported suffix form gives

```math
0<\Gamma_i
=
3^{o_i}\rho^A_i
-
D(2^{\ell_i}r_2(s)-c_i)
\le
D3^{o_i}\mathcal B,
```

and

```math
0<\Gamma_j
=
3^{o_j}\rho^A_j
-
D(2^{\ell_j}r_2(s)-c_j)
\le
D3^{o_j}\mathcal B.
```

Here $r_2(s)$ is the exact singleton suffix residue, $\ell_i,\ell_j$ are the
transport lengths from the contact back to the entrance, $o_i,o_j$ are the
corresponding odd counts, $c_i,c_j$ are the affine offsets, and
$\mathcal B=O(m_A/n)$ is the hard-band credit width.

Multiply the $i$ equation by $2^{\ell_j}$ and the $j$ equation by
$2^{\ell_i}$, then subtract.  The unknown singleton phase cancels:

```math
\Xi_{i,j}
:=
2^{\ell_j}3^{o_i}\rho^A_i
-
2^{\ell_i}3^{o_j}\rho^A_j
+
D(2^{\ell_j}c_i-2^{\ell_i}c_j)
=
2^{\ell_j}\Gamma_i-2^{\ell_i}\Gamma_j.
```

If both contacts are hard-band small, then

```math
|\Xi_{i,j}|
\le
D\mathcal B
\left(2^{\ell_j}3^{o_i}+2^{\ell_i}3^{o_j}\right).
```

Thus the single-window problem becomes a determinant-like rigidity problem:
can the same dyadic singleton phase make two AB/mechanical active cells
simultaneously small?

The normalized diagnostic is

```math
\frac{|\Xi_{i,j}|}
{D m_A(2^{\ell_j}3^{o_i}+2^{\ell_i}3^{o_j})}.
```

If this ratio is bounded away from zero on legal and near-legal hard-band
records, L5 should likely be formulated as a two-contact phase-separation
lemma rather than a one-cone lemma.

## Contact Generation

The two-contact route needs a structural bridge from the known global trough
to two usable contacts.

Current local pipeline:

```text
global low-credit trough
-> first mismatch after trough
-> first mismatch is positive child
-> one-cone residue miss
```

The proposed replacement is:

```text
one active contact
-> second active contact or centered damage or scale escape
-> two-contact phase incompatibility
```

A theorem-facing lemma could be:

```text
one low-credit trough + first positive child
=> another low-credit active contact, fixed upper-scale escape,
   or centered AB damage.
```

The one-sided defect $G_A^-$ allows shielding: a positive mismatch can build
credit before a later negative mismatch spends it.  Contact generation should
therefore be proved as a recurrence/return statement, not as a single local
gap statement.

## Carry-Mechanical Coordinate

The review suggested a more global coordinate pairing the AB mechanical phase
with the dyadic carry phase.  For a suffix beginning at $b$, let

```math
\Phi_k=nS_k-uk
```

measure rotation discrepancy, where $S_k$ is the odd count in the first $k$
suffix steps.  For the suffix residue dynamics, write

```math
q_{b+k}
=
\frac{3^{S_k}r_2(s)+c_k}{2^k}.
```

Define the carry-centered error

```math
K_k
:=
3^{S_k}r_2(s)+c_k
-
2^k A_{b+k}.
```

Then

```math
\frac{K_k}{2^k}
=
q_{b+k}-A_{b+k}.
```

Hard-band contact means $K_k/2^k$ sits in a thin negative corridor.  A useful
target is a carry-energy or forbidden-region statement:

```text
K_k cannot remain in a thin negative corridor
while the mechanical discrepancy Phi_k is balanced
and the dyadic address has a long zero tail.
```

This coordinate is a candidate unification of the AB/mechanical frame and the
classical $2$-adic parity-cylinder frame.

## Singleton Cap Consistency

The current L3 singleton condition uses the crude growth bound
$q_B<2^{2B}$, so $L>2B$ suffices.  If $B$ is linear and
$L\approx n-B-C$, this effectively asks for $B<n/3$ up to margins.

The proof should explicitly check compatibility with L2B:

```math
\log_2 m_A < B < n/3.
```

If this margin is tight, improve the growth bound.  A row-aware estimate should
have the shape

```math
q_B
\lesssim
2^B\max_{0\le k\le B}\frac{3^{S_k}}{2^k}
+
O(2^B),
```

giving a possible singleton condition closer to

```math
L>B+O(\max(\text{prefix log multiplier}))
```

instead of $L>2B$.

## Deprioritized Routes

- **Raw parity/Sturmian agreement.**  Existing checks already show that raw
  word agreement is not the right derived itinerary.
- **Single nearest odd-point arguments.**  Parity-only nearest points can be
  far closer to the AB coordinate than the actual transported singleton
  residue.
- **Pure entropy nonconcentration.**  A theorem of the form
  $\min\{R(w): |w|=n,\ |w|_1=u\}\ge2^{cn}$ from row count alone likely asks
  for a deterministic finite-time stopping-density theorem.  Keep it as a
  diagnostic, not the main proof route.

The AB-conditioned low-address theorem remains viable because it uses the
mechanical phase and hard-band constraints:

```text
low triangular address
+ near-critical row
+ AB-centered hard band
=> centered damage or scale escape.
```

## Probe Queue

1. **Synthetic one-cone feasibility.**  Generate formal $(t,v,s)$ candidates
   satisfying small $\Gamma_t$ without full legality.  If many exist, the
   standalone one-cone theorem is probably too strong.
2. **Two-contact elimination test.**  For real and synthetic near-hard records,
   compute $\Xi_{i,j}$ over pairs of active contacts and track the normalized
   ratio above.
3. **Contact recurrence test.**  Starting from a global low-credit trough,
   check whether the first positive child forces a second low-credit contact,
   fixed upper-scale excursion, or centered damage.
4. **Carry-coordinate plots.**  Plot $K_k$ against $\Phi_k$ for legal and
   near-legal records.  Look for forbidden regions or consistent phase drift.
5. **Improved singleton bound.**  Replace $q_B<2^{2B}$ with a row-aware
   multiplier bound and measure how much cap room is gained.

## Integration Points

- `lemma5-crux-ledger.md`: record the two-contact route as the main alternative
  to a local one-cone proof.
- `lemma5-global-pullback-positivity.md`: treat the entrance-pullback bad cell
  as the one-contact projection and add two-contact elimination as the next
  sharpened object.
- `integer-admissibility-proof-outline-v2.md`: update L5-main debts from
  "prove one-cone separation" to "prove one-cone separation or replace it with
  multi-contact phase incompatibility."
- `priorities.md`: rank two-contact phase separation and contact generation
  ahead of pure low-address starvation.
