# Signed Descent Polygon Work Ledger 02

Opened: 2026-08-02

Status: active append-only ledger

Predecessor:
[`signed-descent-polygon-work.md`](./signed-descent-polygon-work.md)

## Seed Context

The first ledger established the common signed descent obstruction and then
developed the coprime semimodule/filter model through SDP-R18f. The proved
starting point here is:

1. SDP-R1--SDP-R18f for signed descent, coprime flat cores, gap ideals,
   removable filters, principal-cone paths, and their positive full-$D$
   weight;
2. SDN-R1--SDN-R8 for the torsion-sheet semimodule, full sheet character,
   reduced flat shadow, proper-period reduction, and all-row positive descent
   floor; and
3. the inherited IA, RT, CTF, CRF, cycle-bound, and verified-basin results,
   only under the hypotheses stated in their governing files.

The active question is no longer the construction of another obstruction
coordinate. It is rigidity inside the existing positive full-$D$ character.
This ledger begins with the exact loss ladder that refines SDP-R18f and
separates the positive closure debt into higher-rung comparability,
ground-rung exclusion, and the corresponding sheet no-new-decoding problem.
The accepted strategy is governed by the current
[`signed-descent-polygon-directions.md`](./signed-descent-polygon-directions.md);
theorem status remains governed by the results files and the repository
theory-result index.

## Entry 1: Packet 09 Assessment Audited And Loss Ladder Promoted

**Status: completed 2026-08-02 as SDP-R18g--SDP-R18i and
SDN-R3a--SDN-R3b/SDN-R7a--SDN-R7b; the higher-rung, ground-rung, and general
sheet-rigidity statements remain open.**

### 1.1 Provenance And Architectural Disposition

The received GPT theory return is preserved byte-exactly at
[`snapshots/packet-09-assessment-theory-return-2026-08-02.txt`](./snapshots/packet-09-assessment-theory-return-2026-08-02.txt)
with SHA-256
`fe3f6b9617db35b78fefe094e321e4f5a0c915073fbce080f26ab0838131016d`.
Its claim, dependency, overlap, scope, and symbol dispositions are recorded
in
[`packet-09-assessment-proof-audit-2026-08-02.md`](./packet-09-assessment-proof-audit-2026-08-02.md).

The return remains in the existing SDP/SDN coordinate space. Its central
quantity is SDP-R18f's positive Frobenius mass, resolved into an exact
arithmetic ladder; the sheet clauses evaluate the existing SDN-R3 character
rather than introduce a reduced or independent obstruction. The raw return
is kept in the SDP workspace as one received object, while named sheet
results retain the established SDN namespace.

### 1.2 Coprime Promotions

SDP-R18g proves the exact rooted-loss identity

```math
W_{+}(I(L))
=
6\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u),
```

the phase-zero class $x_0(L)\equiv3\pmod4$, and the full-zero ladder

```math
W_{+}(I(L))
=
W_{\mathrm{ground}}(n,u)
+24D\operatorname{lev}_{4D}(L).
```

Every nonempty neutral filter has mass $24jD$ and normalized root jump
$4j$. Fixed-numerator decoding makes every rung contain at most one rooted
profile, so a proper neutral child is exactly a contained lower decoded
rung.

SDP-R18h sharpens the ideal-wide no-wrap gate to the $24D$ scale. A no-wrap
profile with at least two bottom gaps lies only on rung zero or one; every
higher no-wrap rung has exactly one bottom gap. The Frobenius loss formula
gives the ground necessary condition

```math
\varepsilon_{n,u}>\log_2\!\left(\frac{49}{48}\right),
```

with the stated very-large-period consequence under the imported verified
basin. IA-R7.1 and CC-R11 also give the repaired polynomial candidate bound

```math
\left|\operatorname{Rung}_D(n,u)\right|
<
1+\frac{250}{3}un^{13.3}.
```

### 1.3 Sheet Promotions

SDN-R3a evaluates the two sheet generators under the full character as
$2$ and $3/2$, producing a typed positive weight
$\operatorname{wt}_{+}^{\mathrm{sh}}$ and the exact criterion

```math
\chi_D(\mathcal G_F^{\mathrm{sh}})\equiv0\pmod D
\iff
D\mid W_{+}^{\mathrm{sh}}(F).
```

The same $24D$ mass spacing and rung model therefore hold on every positive
gcd branch without reducing modulo $D_{\mathrm{red}}$. SDN-R3b proves that
a full-$D$ neutral subset of the pure seam antichain must have cardinality
divisible by $D_{\mathrm{red}}$, excluding nonempty seam-only cancellation
when $D_{\mathrm{red}}>d-1$.

SDN-R7a proves mechanical-floor invariance along a fixed reduced ray and the
exact no-new-decoding gate: when a reduced target decodes, its cofactor lift
can only decode to the repeated reduced word. Its reduced-front exclusion
retains the IA-R7.3 and verified-basin hypotheses. SDN-R7b promotes the
low-rung oscillation inequality only on the endpoint-zero concatenated-block
domain required by IA-R3.21; arbitrary torsion-sheet profiles with nonzero
internal seam heights remain outside that theorem.

### 1.4 Exact Low-Area Certificate And Resultant Gate

The deterministic exact-integer probe
[`probe_sdp_low_area_full_d.py`](../../../../tools/probe_sdp_low_area_full_d.py)
completed in detached session `sdp-low-area-full-d-20260802`. Its durable
record is
[`low_area_full_d_u488_family494_20260802_summary.md`](../../../../working_data/signed_descent_polygon/low_area_full_d_u488_family494_20260802_summary.md).
The completed certificate covers:

- $30{,}112$ coprime positive rows through $u=488$ and $7{,}741{,}675$
  legal singleton profiles, with zero full-$D$ hits; and
- the $487$ SDP-R18f.19 three-cell profiles for $8\le u\le494$, again with
  zero full-$D$ hits.

The exact analytic cutoffs $u=489$ for nonterminal singletons, $u=189$ for
the terminal singleton branch, and $u=495$ for the three-cell family all
pass their base, predecessor, and monotone-tail checks. The singleton panel
upgrades the existing CRF-R44--CRF-R45 conclusions to an unconditional
direct proof while retaining their former basin-based arguments as
alternative provenance; no duplicate SDP singleton result was created.

SDP-R18i promotes the algebraic nonterminal consecutive-core resultant gate
for $m\ge1$ and $m+\ell\le u-1$, together with the certified full-$D$
exclusion of the SDP-R18f.19 specialization. It does not promote the
received broader assertion that every fixed interval length has a completed
finite front.

### 1.5 Repairs, Overlap, And Surviving Boundary

The audit repaired the received candidate-count endpoint by retaining the
additive $1$, restricted the noncoprime oscillation argument to its proved
block domain, and canonicalized the loss, rung, bottom-gap, reduced-power,
target-numerator, and sheet-weight symbols. The one-cell claim overlaps the
existing CRF singleton family and is recorded there rather than under a
duplicate label. The general consecutive-interval statement is retained
only in SDP-R18i's proved nonterminal orientation; terminal intervals beyond
the singleton edge remain untreated.

The proved ladder does not establish that a decoded higher rung contains a
lower one or that the ground rung is empty. The next exact interfaces are:

1. higher-rung ideal comparability;
2. ground-rung exclusion;
3. no-new-decoding or an equivalent sheet-rigidity theorem beyond the
   concatenated-block domain; and
4. a separate all-rank negative atomic classification, since the positive
   ladder does not create a negative monotone cone.

Packet 09 remains the pre-ladder handoff. A later task-neutral state packet
must import these results and scopes rather than retroactively changing
Packet 09.

## Entry 2: Coprime Direction 06 Strong Round And Exact Residue

**Status: completed 2026-08-02 as SDP-R18j--SDP-R18l. The
cycle-facing no-wrap branch is closed for every rung $j\ge2$; the complete
coprime case is not closed.**

### 2.1 Round Disposition

This round attacked the two coprime Direction 06 debts directly: decoded
higher-rung descent and ground-rung exclusion. Independent derivations were
reconciled against SDP-R18f--SDP-R18i, IA-R2.28, IA-R8.0c, IA-R9.0, the
legal-ideal predecessor rules, and the exact numerator decoder. The promoted
claims were then adversarially checked for unit assumptions, off-by-one
constants, least-period scope, and circular use of the hypothetical-cycle
premise.

The main strategic change is precise. Arithmetic rung order is not an
ideal-order monotonicity theorem, so adjacent-rung monotonicity is no longer
used as the intended interface. The exact target is instead the mass of an
inclusion-minimal full-zero ideal. This keeps the work inside the existing
SDP positive-character coordinate while separating carry-locked candidates
from candidates on which descent could actually act.

### 2.2 Promoted Theorems

SDP-R18j proves that the normalized ground mass

```math
G_0(n,u):=\frac{W_{\mathrm{ground}}(n,u)}{24}
```

is a strict primitive residue:

```math
1\le G_0(n,u)\le D-1,
\qquad
\gcd(G_0(n,u),D)=1.
```

Every decoded rung has mass $G_0+jD$. If the ground rung decodes, its first
positive phase is uniquely pinned by

```math
\left\lfloor\frac{p_0n}{u}\right\rfloor
=
\nu_2(G_0)+3.
```

The theorem also gives the exact atomic reformulation:

```math
\begin{aligned}
&\text{every higher decoded rung contains a lower decoded rung}
\\
&\qquad\Longleftrightarrow
\text{every inclusion-minimal full-zero ideal }A\text{ has }S_{+}(A)<D.
\end{aligned}
```

A decoded ground ideal is necessarily such an atom, so this reformulation
does not hide the separate ground-exclusion debt.

SDP-R18k proves the exact contact corridor for comparable rungs $i<j$.
Writing $d=j-i$ and $p,q$ for the first and last differing temporal phases,

```math
\nu_2(d)=p+U_p-L_{j,p}-2,
\qquad
\nu_3(d)\ge u-q-1.
```

Thus odd skips start at phase $2$, skips prime to $3$ reach phase $u-1$,
and every skip prime to $6$ joins both seams. The first-contact mass gives

```math
\operatorname{odd}(d)(\Lambda_{n,u}-1)
\ge
3^{-\nu_2(d)-3},
```

so adjacent comparability requires
$\Lambda_{n,u}-1\ge1/27$. The polynomial rung window collapses every
possible comparable filter to logarithmic front and terminal seam windows.
The parent's first dyadic order also supplies an exact carry-lock: if

```math
j<2^{\nu_2(S_{+}(I_j))},
```

then no lower decoded ideal can be contained in $I_j$ and the rung must be
excluded directly.

SDP-R18l combines the elementary bounds
$M\le\sigma$ and $K\le2\sigma+1$ with IA-R8.0c and IA-R9.0. The numerical
endpoint is exact:

```math
\boxed{\sigma(L)\ge1867}
```

for every cycle-facing coprime bridge. The contradiction at
$u=137{,}500{,}000{,}000$ has a margin greater than $12{,}000$ in natural-log
units and is increasing thereafter, including after the Gouillon maximum
switches from its constant to its logarithmic branch.

At the ground rung this gives

```math
\Lambda_{n,u}>\frac{1915}{48},
\qquad
\Lambda_{n,u}-1=\Omega(\sqrt u)
```

along any hypothetical ground-rung sequence, together with the exact
verified-basin period inequality recorded in SDP-R18l.5.

Finally, the bottom-cell predecessor formula and the absence of consecutive
zeros in the positive mechanical increment word prove

```math
b_{\min}(I)\ge\left\lceil\frac{\sigma(L)}2\right\rceil,
\qquad
b_{\min}(I)=1
\Longrightarrow
L=e_p\ \text{or}\ L=e_p+e_{p+1}.
```

Every cycle-facing ideal therefore has at least $934$ bottom gaps. The
one-bottom supports have size at most two and contradict the cycle support
floor; SDP-R18h had already forced every no-wrap rung $j\ge2$ into that
case. Hence all cycle-facing no-wrap rungs at those levels are now excluded.

### 2.3 Neutral-Skip Replay

The theorem-facing replay tool
[`analyze_sdp_neutral_skip.py`](../../../../tools/analyze_sdp_neutral_skip.py)
was run detached in session `sdp-neutral-skip-20260802` against the frozen
full-$D$ comparable-interval catalog
`working_data/cap_tower_first_return/ctf_full_neutral_filter_atoms_v2_20260801_records.csv`,
pinned at SHA-256
`7dd993291cb411eb514287e4ddafb869e53f3207b1e668b87cc737bd1cfc80c5`.
The complete report is
[`neutral_skip_replay_20260802_summary.md`](../../../../working_data/signed_descent_polygon/neutral_skip_replay_20260802_summary.md).

All $1{,}301$ intervals independently reconstruct their child and parent
losses and pass every exact carry and skip check; there are zero failure
witnesses. In particular:

- $e_p=2+\nu_2(d)$ holds for all $1{,}301$ intervals;
- the front bound is saturated in all $1{,}301$, and the terminal bound in
  $1{,}150$;
- $1{,}281$ reach $q=u-1$;
- all $532$ intervals with $\gcd(d,6)=1$ have $p=2$ and $q=u-1$;
- no adjacent $d=1$ or principal-filter interval occurs; and
- the minimum odd-part and scaled skip slacks are respectively
  $4{,}546{,}124$ and $556{,}331{,}112$.

The annotated record has SHA-256
`bec46bfd7236780ca73610cd44bfc657624e5f27639ef2cd948ca79df7148e67`.
This replay validates and measures the proved identities on the exact finite
catalog; its endpoints are neutral comparable bridge pairs, not asserted
full-zero profiles, and it makes no claim beyond those $1{,}301$ records.

### 2.4 Exact Remaining Coprime Boundary

One strong round does not close the coprime case. It leaves three sharply
typed objects:

1. **Ground atom.** A survivor is the unique row-pinned primitive residue,
   has no neutral filter, occupies at least $1867$ temporal phases on the
   cycle-facing branch, and must satisfy the stronger separation and
   asymptotic complexity bounds of SDP-R18l. The exact missing theorem is the
   four-unit loss gap

   ```math
   L\ne0,\quad D\mid\rho(L),\quad L\text{ cycle-facing and legal}
   \Longrightarrow
   S_{+}(I(L))\ge D.
   ```

   Equivalently, put $N_0=DX_\star$, then recursively set

   ```math
   e_t=\nu_2(N_t),
   \qquad
   N_{t+1}=N_t-2^{e_t}3^{u-1-t}.
   ```

   Ground exclusion says this unique row decoder never terminates at
   $N_u=0$ with strictly increasing exponents and a nonzero legal bridge.
   SDP-R18j pins its first defect but no current theorem controls the later
   valuations uniformly. The support lower bound and cycle-product upper
   bound remain compatible at sufficiently large $u$.
2. **No-wrap rung-one atom.** The only higher no-wrap residue has
   $j=1$, at least $934$ bottom gaps, and

   ```math
   \left(b_{\min}(I)-1\right)G_0<D,
   \qquad
   \frac{G_0}{D}<\frac1{933},
   \qquad
   G_0<\kappa_{+}(m)<D
   \quad(m\in\operatorname{Min}_{\Gamma}(I)).
   ```

   It is already atomic under the no-wrap inequality and therefore also
   requires direct full-zero exclusion. Along any sequence of such cycles,
   IA-R3.36 further gives $G_0/D=O(u^{-1/2})$. The least-residue pin becomes
   tautological once $G_0<\kappa_{+}(m)<D$ is known, so the exact missing
   interface is a bottom-exposure theorem such as

   ```math
   \min_{m\in\operatorname{Min}_{\Gamma}(I)}\kappa_{+}(m)\le G_0.
   ```

   That inequality would immediately contradict no-wrap; equality would
   expose the ground child of normalized filter mass $D$.
3. **Exposed skip-multiple atom.** Here proper-filter mass reaches at least
   $D$, but every legal upper-filter path can still skip each multiple
   $dD$. Carry-locked cases require direct arithmetic exclusion; carry-open
   cases require an order-preserving carry-completion theorem spanning the
   front-to-terminal corridor of SDP-R18k. The weakest exact statement is

   ```math
   S_{+}(I)
   -\min_{m\in\operatorname{Min}_{\Gamma}(I)}\kappa_{+}(m)
   \ge D
   \Longrightarrow
   \exists\,F\subsetneq I,\ \exists\,1\le d\le j:
   S_{+}(F)=dD,
   ```

   under the full cycle-facing and row-specific ground-residue hypotheses.
   Those hypotheses are essential: on $(n,u,z)=(8,5,3)$, $D=13$, the full
   gap ideal has normalized weights $9,8,6,4$ and total $27=1+2D$, while its
   proper upper-filter masses are $4,10,12,18,19$. It is exposed and skips
   both target multiples, but its remainder $1$ is not the row ground
   residue $G_0=5$, so it is not full zero. This exact countermodel rules out
   any proof from generic weight ordering and exposure alone.

The weakest common higher-rung theorem is the atomic mass bound
$S_{+}(A)<D$. Rank, polynomial candidate count, and numeric weight order do
not supply it. The polynomial row window establishes decidability and
constriction, but its $n^{13.3}$ scale is not a practical enumeration method
at enormous rows. The next proof round should therefore target the ground
row pin and the atomic full-zero equation, not a larger undirected profile
census.
