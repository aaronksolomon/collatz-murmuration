# Signed Descent Noncoprime Directions

Date: 2026-08-03

Status: retained sheet source direction; repository-wide priority is now
governed by [Direction 07](../directions/ia-directions-07.md) and the
[`order-apery-carry` direction](../order-apery-carry/directions/order-apery-carry-directions-01.md)

Governing results:
[`signed-descent-noncoprime-results.md`](./signed-descent-noncoprime-results.md)

Governing work ledger:
[`signed-descent-noncoprime-work.md`](./signed-descent-noncoprime-work.md)

## 1. Established Starting Point

For $d=\gcd(u,z)>1$, SDN-R1--SDN-R8 establish:

1. the exact torsion-sheet semimodule and complete sheet-gap poset;
2. descent rank as sheet-semimodule generator number;
3. removable-filter antichains and ordered principal sheet paths;
4. the full-$D$ sheet character, faithful to the cyclic obstruction quotient,
   and its positive lift;
5. the exact $24D$ sheet loss ladder and lower-rung comparability model;
6. unconditional pure-seam exclusion and an exact seam-support rung budget;
7. reduced-ray floor invariance, the no-new-decoding gate, arbitrary-seam
   cleared-loss oscillation, and exact seam prefix carries;
8. exact rung cofactor content, a reduced-row candidate window, all-rung
   first-phase pins, and the ground first-sheet lock;
9. the sheet-zero-atom reformulation, exact comparable-rung carry corridor,
   skip barrier, two-sided carry lock, and logarithmic contact window;
10. the two-bottom cofactor gate and exclusion of every no-wrap rung
    $j\ge2$;
11. the two-sheet three-bottom ground floor and all-sheet localization of
    any remaining two-bottom ground candidate to the last sheet;
12. proper-sheet-period reduction and sorted-layer braid-rank transfer; and
13. the all-row positive descent floor under its stated imports.

The scalar core modulo $D_{\mathrm{red}}$ remains only a necessary shadow.
The full positive sheet character retains the geometric cofactor and must
govern every closure argument.

## 2. Priority 1 — Wrapped Sheet Atoms And Carry Completion

For a candidate quotient $x$, SDN-R7a proves that if
$D_{\mathrm{red}}x$ decodes on the reduced row, then the unique full-row
decoding of $Dx$ is the repeated reduced word. A least-period noncoprime
survivor must therefore satisfy the genuinely new-decoding pattern

```math
\begin{gathered}
D_{\mathrm{red}}x
\text{ does not decode on the reduced row},\\
D_{\mathrm{cof}}D_{\mathrm{red}}x
\text{ decodes on the full row}.
\end{gathered}
```

SDN-R7f makes the remaining higher-rung target exact. Every higher decoded
rung contains a lower rung if and only if every sheet zero atom has
normalized mass below $D$. SDN-R7g closes the entire no-wrap branch at
levels $j\ge2$, so every surviving atom at those levels is forced-wrap.

For an already comparable drop $r=j-i$, SDN-R7f gives

```math
\nu_2(r)=e_p(L)-2,
\qquad
\nu_3(r)\ge u-q-1,
```

and confines $p,q$ to logarithmic windows at the two temporal ends. It also
forces

```math
2^{\nu_2(G_j^{\mathrm{red}})}3^{u-q_j-1}\mid r.
```

If $j$ is smaller than that product, the parent is carry-locked and must be
excluded directly. If it is carry-open, prove an order-preserving
carry-completion theorem that lands a legal upper-filter path on some mass
$rD$. Adjacent descent is especially rigid: the parent's first occupied
phase is $2$ and its last is $u-1$.

SDN-R7d now makes the binary part of this target exact. At seam $s$, a
positive height $h_s$ is precisely a loss of $h_s$ valuation bits from the
formal $s$-fold reduced-prefix target. A zero seam either returns with proper
period or carries beyond the reduced-block boundary. The remaining theorem
must coordinate these prefix carries with one full-$D$ legal filter; a set of
separate dyadic congruences is not enough. The proof must retain the full
sheet character and cofactor coupling; independent congruences modulo
$D_{\mathrm{red}}$ are insufficient.

## 3. Priority 2 — Interior Ground And No-Wrap Rung One

The arbitrary-seam oscillation debt is now closed at the loss level.
SDN-R7c clears the maximum seam height into a nonnegative integral
cofactor-admissible vector. Unless the word is repeated, it proves

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
>
\frac{55}{96}3^u,
\qquad
(j+1)(2^{\varepsilon_{n,u}}-1)>\frac{55}{384}.
```

For $d=2$, the constants sharpen to $3/4$ and $3/16$. In particular, the
general ground rung requires
$\varepsilon_{n,u}>\log_2(439/384)$, while the two-sheet ground rung requires
$\varepsilon_{n,u}>\log_2(19/16)$.

SDN-R7e sharply localizes the remaining ground atom. Candidate nonemptiness
forces

```math
\frac{z_0}{u_0}
<
\log_2\!\left(\frac{10}{3}\right)-1
<
\frac34.
```

Its first phase is the unique Beatty phase prescribed by the primitive
reduced ground residue. A least-period survivor satisfies

```math
p_0<u_0,
\qquad
\nu_2(G_0^{\mathrm{red}})\le n_0-5,
\qquad
b_{\min}^{\mathrm{sh}}(I_0)\ge2.
```

If the last inequality is equality, SDN-R7g.3a--SDN-R7g.3b reduce the
entire ideal to two disconnected height-one singleton/domino components and
one exact two-token cofactor congruence. Test that sparse boundary before
attempting a general ground decoder.

SDN-R7h closes this sparse ground boundary when $d=2$: every least-period
two-sheet ground survivor has at least three bottom gaps. For arbitrary
$d$, SDN-R7i forces the second component of any two-bottom ground candidate
strictly inside the last sheet. When $d\ge3$, the candidate is endpoint-zero
and nonconstant, hence SDN-R7b forces

```math
\varepsilon_{n,u}>\log_2 3.
```

Thus the first-sheet boundary is closed: the missing ground theorem concerns
only an interior-first new cofactor decoding in the first reduced sheet.
Attack its later valuation sequence or prove the atomic four-unit loss gap;
do not reopen seam contact at or after $u_0$.

The only surviving no-wrap higher branch is rung one. If it has $b$ bottom
gaps, SDN-R7g gives

```math
(b-1)G_0^{\mathrm{red}}<D_{\mathrm{red}},
```

with every bottom weight trapped strictly between the full ground mass and
the exact upper corridor in SDN-R7g.7. A bottom-exposure theorem at this
level would either reveal the ground child or directly contradict no-wrap.

For wrapped profiles, the next seam theorem is not another oscillation
estimate. Along successive legal reductions of maximum seam height, prove
one of:

1. a cumulative removed filter reaches mass $24qD$ and produces a contained
   lower decoded rung;
2. a proper sheet stabilizer appears and SDN-R7 reduces the period; or
3. the forced seam/predecessor loss exceeds the current rung budget before
   the maximum seam height reaches zero.

At maximum seam height zero, apply SDN-R7b on its exact endpoint-zero domain.
At rung zero there is no lower-rung outcome, so the no-skip theorem must
force proper period, loss overflow, or direct decoding contradiction.

SDN-R3b now excludes every nonempty pure-seam neutral subset without a size
hypothesis. Any obstruction to seam-layer descent is therefore genuinely
mixed seam--interior cancellation. SDN-R3c bounds the number and location of
bottom seam cells on each rung.

## 4. Exact Reductions To Apply First

Before introducing a new global estimate:

1. apply SDN-R7 to every proper sheet stabilizer;
2. apply SDN-R7a whenever the reduced target already decodes;
3. apply the SDN-R7c loss/rung floor on every nonrepeated cofactor-admissible
   profile, then use SDN-R7b only after every seam is zero;
4. use SDN-R7d to measure every proposed seam cut by its exact prefix-carry
   valuation;
5. apply the SDN-R7e first-phase pin and candidate window before attempting
   any ground decoder, and discard ground contacts at or beyond $u_0$;
6. apply SDN-R7g immediately to every no-wrap profile: levels at least two
   are closed, while level one has the exact bottom-weight corridor; on a
   two-bottom ground profile, apply SDN-R7h at $d=2$ and SDN-R7i otherwise;
7. on a proposed comparable pair, apply the full SDN-R7f dyadic/ternary
   corridor and two-sided carry lock before attempting filter construction;
8. use the basin-conditional reduced-front propagation only with its exact
   IA-R7.3 hypothesis; and
9. keep the full character when cyclotomic or prime-power components do not
   split integrally.

Sorted layers and the braid defect are supporting structure. Aggregate
reduced-core zero does not imply that an individual sorted layer is zero,
and high layer rank does not by itself lift a neutral filter through the
braid.

## 5. Supporting Interfaces

Useful theorem-facing mechanisms include:

- cyclotomic sheet characters with nonsplit-prime bookkeeping;
- regular sheet polygons at zero resultants;
- resonant-antichain footprint and mixed principal paths;
- top-seam cap paths whose cumulative mass is tracked modulo $24D$;
- braid-liftable neutral filters;
- lower-winding legal cuts that preserve the full obstruction; and
- the proved SDN-R7e--SDN-R7i transport of the coprime ground residue,
  carry corridor, bottom geometry, and no-wrap mass argument.

These mechanisms remain secondary to no-new-level and seam-layer no-skip
rigidity.

## 6. Closed Or Insufficient Routes

- The scalar semigroup $\langle u,z\rangle\subset\mathbb N$ is not the
  noncoprime gap geometry.
- Projection to $\langle u_0,z_0\rangle$ loses sheet phase and the cofactor.
- Aggregate core zero modulo $D_{\mathrm{red}}$ does not imply individual
  block or layer zero.
- Fourier factorization does not create independent integral CRT components.
- High exterior rank alone does not manufacture a neutral sheet filter.
- Pure seam-only cancellation is closed; it cannot serve as the missing
  neutral filter.
- One-bottom full-zero sheet ideals are closed by the cofactor gate.
- Connected two-bottom full-zero sheet ideals are closed; the two-bottom
  boundary consists only of two disconnected singleton/domino components.
- Two-bottom least-period ground profiles at $d=2$ are closed. At $d\ge3$
  their second component is confined strictly inside the last sheet and the
  endpoint-zero separation gate applies.
- No-wrap decoded rungs $j\ge2$ are closed; do not spend a probe or proof
  pass on that branch.
- Applying the endpoint-zero oscillation theorem directly to a nonzero seam
  remains invalid. SDN-R7c is the proved cleared-loss replacement, but its
  loss floor alone does not produce comparability.
- SDP-R18l's numerical support floor $1867$, bottom floor $934$, and
  square-root asymptotic do not transport through aggregate sheet
  obstruction: IA-R8.0c/IA-R3.36 still require a coprime admissible scalar
  boundary.

## 7. Computation And Promotion Boundary

A new probe must test a precise interior-first ground decoder, no-wrap
rung-one bottom corridor, wrapped carry-completion, carry-lock exclusion, or
seam-layer no-skip predicate. Quotient-rung decoding is preferred to
exhaustive profile enumeration, and the closed no-wrap $j\ge2$ branch should
be omitted. Every record should retain the full and reduced targets, rung,
first/last occupied phases, first/last filter contacts, dyadic and ternary
lock orders, seam support and maximum, cleared-loss vector, proper period,
and any contained lower rung. It must state the exact finite domain and full
character used, stream durable artifacts, and preserve failure witnesses.
Frequency data cannot choose between proof routes.

The active repository-wide strategy is Direction 07. This file remains the
sheet-specific source direction beneath the common OAC ER/MCC split. Packet
09 is the pre-ladder state packet; a later task-neutral handoff must import
SDN-R3b--SDN-R3c and SDN-R7c--SDN-R7i explicitly, including the CC-R11 scope
of SDN-R7f.12--SDN-R7f.13.
