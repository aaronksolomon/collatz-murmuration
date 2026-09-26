# Scale lifting, finite-window limits, and the cyclic seam

Owner: `cr05/TIGR2B/01`. Created 2026-09-25T22:27:00-07:00.  
Status: author analytic proofs and bounded exact evidence; independent review pending. No canonical promotion. [Owned contribution](../../2026-09-25-cr05-TIGR2B-01-work.md).  
Baseline: `3f09e84da43121ac087f819c1a263f63df805fa4`. Import [RR-R50](../../../../../descent-completion/relative-response/results/RR-root-prefix-results.md), blob `5a06904c1fbced83fde88ff003e55438d2043c95`, and [RR-R49](../../../../../descent-completion/relative-response/results/RR-integer-island-results.md), blob `fc3eeac071d469b222200411427be3cfa3d70347`.

## Consequence first

A geometrically legal finite rise/height window, even with a fixed deterministic source and all its local integer trajectories, can be realized at arbitrarily large positive integer entrance states. The same statement holds, conditionally on one local witness, for a fixed COMMON mixed source with the original local PRE/SUC support conditions. A bounded number of decoder compositions does not remove that scale escape.

The retained released motif has the following explicit infinite family of LOCAL entrance states:

```math
r(k)=78826422382301685355
     +885443715538058477568\,k,\qquad k\in\mathbb Z_{\ge0}.
\tag{OL3-family}
```

All its five complete high plateaus have length one. The source, all local heights, and all plateau choices are identical throughout the family. All in-window original PRE/SUC tests, odd/unit anchors and both original injection tests pass. There is no assertion of a full periodic source, a root in the original root window, or a full R1 witness. This does not contradict the retained rejection through 2^30.

The genuinely global obstruction is explicit: independently shifted local patches cannot close around the cycle while preserving the whole source. Their seam residuals obey one exact weighted identity, stated below. This is a scoped method limit and a dependency-closed handoff, not an all-cycle exclusion.

## 1. Local comparison object OLC-R0 and its boundary

This is a diagnostic local relaxation; CR03-R1 is NOT changed.

1. **Domain.** A proper lifted temporal window [p,p+q], q<u, in the original positive coprime core row; the mechanical increments and any displayed finite legal height carrier are fixed. A local carrier may be obtained by restricting full same-record legal atoms. No extension from an arbitrary legal window to a screened whole record is asserted.
2. **Information.** Keep the original anchors and observed rises inside the window. Pad it to include every predecessor, successor and observed endpoint on which an asserted local test depends. Padding does not introduce new propagation bases.
3. **Candidate states/boundaries.** The entrance actual state is a positive integer with the stated local residue conditions. There is NO imposed finite state ceiling and NO cyclic identification of the open endpoints. Extra canonical-root and terminal pins are not part of the released example.
4. **One source.** One distribution on the declared legal carrier supplies y. One state sequence v satisfies the local common Green equations and the stated original integer-anchor conditions. Joint support tests use this SAME distribution. Restricting a genuine R1 witness gives this kind of local witness after omitted conditions are dropped.
5. **Retained/omitted ledger.** Retain legal profiles, their common distribution, supplied resource restrictions, local original PRE/SUC and observed-rise tests, and local anchor/endpoint injections. Omit the global Green root equation, original finite root window, outside-anchor equations, root/state upper envelopes, and unasserted global scalar gates. State-independent per-profile screens already true of the carrier remain true when the source is unchanged; no new screen is silently certified.
6. **Objective/charging.** Test local arithmetic realization and its state scale. There is one source and one state chain on a union of overlapping windows, not independent sources or an addition of overlapping demands.
7. **Relaxation/nonvacuity/coverage.** OL1 is conditional on local nonemptiness; OL2 supplies deterministic local nonemptiness; OL3 supplies the exact released-motif instance. None supplies a periodic all-gate R1 escape. Uniformly impossible *geometric* patterns are outside the theorem's nonempty-carrier premise.
8. **Prior.** RR-R50 supplies the concrete local decoder; RR-R49 supplies the distinction between integer regions and whole-cycle realization. Homogeneous Green transport, finite parity cylinders and positive-kernel uniqueness are inherited algebraic ingredients, not historically new facts. The new scoped application is a guard-preserving finite-composition limit, an observation-depth bound, and the explicit retained-motif large-state control.

## 2. OL1 — same-source mixed-window translations

Index the window from zero. Put S_i=sum_{j<i}(1+a_j). Let fixed positive y and v obey

```math
2^{1+a_i}v_{i+1}-3v_i=y_i.
```

At each designated original anchor i use a fixed common height h_i in [0,H] and actual state X_i=2^{h_i}v_i. Include all tested neighbors in the finite window; required original successor exponents lie in [1,H+2]. The latter follows from e_i=1+a_i+h_i-h_{i+1} when the tested successor is in [0,H]. Let b=h_0 and

```math
T=27\,2^{S_q+b+H+3},\qquad
v_i(k)=v_i+3^i2^{-S_i-b}kT.
\tag{OL1.1}
```

**Claim.** For every nonnegative integer k, the local recurrence and the SAME y/distribution are preserved; local odd/unit and PRE/SUC support predicates are preserved. Apart from a finite set of collision parameters, all required original distinctness and all-rise endpoint injections are preserved too. Thus any local witness has arbitrarily large locally feasible translates.

**Proof.** The added term satisfies the homogeneous recurrence since S_{i+1}=S_i+1+a_i. At an original anchor its increment is

```math
\Delta X_i(k)=27\,3^i2^{S_q+H+3+h_i-S_i}k.
```

This is divisible by 27*2^{H+3}. Hence residues modulo nine and 108, oddness and the unit condition modulo three are unchanged. Adding 3 times that increment to 3X_i+1 preserves its valuation e_i<=H+2. Its predicted successor height is unchanged, and the OddNext value changes by 3 Delta X_i/2^{e_i}. The predecessor allowed-height set depends on the same geometry and state modulo nine, so it is also unchanged. Consequently the SAME profile distribution passes the SAME local allowed-height requirements. Positivity is preserved by the positive increments.

For distinct anchor indices i,j, their increment slopes cannot coincide: equality would give 3^{i-j} equal to a power of two. The same argument applies to OddNext slopes after dividing by the fixed powers 2^{e_i}. On observed 11 segments, the T^2 endpoint is (9X_i+5)/4, whose slope is 9/4 times the anchor slope. Each required pair collision therefore excludes at most one integer k. There are only finitely many tested pairs. QED.

**Overlap is harmless locally.** A finite collection of overlapping windows lying in one proper lifted interval is treated as one larger window with one distribution and one translation. This is NOT a license to choose separate roots on overlapping patches or to identify their external endpoints cyclically.

**Important restriction.** Numeric state ceilings and the periodic Green root are not translation-invariant. They are deliberately excluded. OL1 gives no counterexample to a theorem using them, and a finite-window proof can still reject a bounded state range.

## 3. OL2 — a quantitative arithmetic-depth obstruction

Let e_0,...,e_{q-1} be ANY fixed positive integer exponent word. It can, in particular, be the deterministic exponent word of a legal rise/height window:

```math
2^{e_i}X_{i+1}=3X_i+1,
\qquad e_i=1+a_i+L_i-L_{i+1}.
```

Put E_0=0, E_{i+1}=E_i+e_i, S=E_q, and

```math
C_0=0,\qquad C_{i+1}=3C_i+2^{E_i},\qquad
P=2^{S+1},\qquad F=q(q+1)/2.
```

**Claim.** There is a positive odd entrance, a unit modulo three, with pairwise distinct positive odd unit states X_0,...,X_q and exactly these exponents, such that

```math
0<X_0<3(F+1)2^{S+1}.
\tag{OL2.1}
```

All ordinary local original-anchor PRE/SUC and observed-rise requirements induced by that deterministic window follow. Additional independently prescribed root congruences or finite state caps are not part of this bound.

**Proof.** Unrolling gives

```math
2^{E_i}X_i=3^iX_0+C_i.
```

There is a unique residue r_0 in [0,P) satisfying

```math
3^q r_0+C_q=2^S\pmod{2^{S+1}}.
\tag{OL2.2}
```

It is positive and odd, since C_q is odd. Every r_0+kP produces an integral odd final state. Intermediate states have a power-of-two denominator by forward propagation and a power-of-three denominator by backward propagation from the integral endpoint, so they are integral. Positivity is immediate forward. Each intermediate state is odd because its outgoing equation has positive exponent; the final state is odd by construction. Each noninitial state is a unit modulo three by its incoming equation. Consequently every actual valuation is exactly the specified e_i.

The intermediate slopes under k are

```math
P\,3^i/2^{E_i},
```

which are integers and are distinct for different i. At most F parameters give any equality X_i=X_j. Since P is a unit modulo three, exactly one of every three consecutive parameters makes the entrance divisible by three. Among k=0,...,3(F+1)-1, at most F are collision parameters and F+1 have a nonunit entrance. At least one remains. Its entrance is strictly below 3(F+1)P. QED.

The local original OddNext images lie among these distinct odd states. All observed 11 endpoints are distinct because (9X+5)/4 is injective. Original predecessor tests hold because the actual predecessor is itself an odd unit. Thus this is a nonempty subclass of the stated local decoder relaxation, not only an endpoint congruence.

### Consequence for scale transfer

A local decoder admitting all such deterministic trajectories cannot reject EVERY entrance in 0<X_0<=M when M>=3(F+1)2^{S+1}. Therefore a claimed bounded-range rejection using ONLY those local predicates necessarily requires

```math
S>\log_2 M-\log_2(6(F+1)).
\tag{OL2-depth}
```

Since q<=S, this is S>=log_2 M-O(log log M) in any sequence attempting unbounded state coverage with near-logarithmic depth. A fixed physical observation depth cannot cover unbounded states. This is a necessary observation-depth condition, NOT a sufficient exclusion algorithm. It applies only to the declared class of local tests, not to an argument already using cyclic closure or a global state cap.

This is complementary to the modulus threshold in RR-R49: arithmetic discrimination at growing state scale requires a growing amount of trajectory information unless another global constraint supplies the missing bound. It does not itself force long good regions or a useful root-growth ceiling.

## 4. OL3 — exact retained-motif large-state family

Use exactly RR-R50.3's mechanical word

```text
101011010110101011010110101011010110101011
```

with rise offsets (0,9,16,24,33,40). Put relative height one only immediately after each rise, and zero at every other index through 42. Every supporting source is the same deterministic local profile; each complete plateau has K=1. The induced total exponent is S=67.

OL2.2 gives the unit, distinct-state representative

```math
r_*=78826422382301685355,\qquad
P=2^{68}=295147905179352825856.
```

Choose r(k)=r_*+3P k. The first-rise states are

```text
78826422382301685355
94697496731056254491
101127649096025287651
80993557875857034043
97301317665543807787
103907461418160287267
```

The complete 43-state chain and all intermediate exponents are in the exact JSON certificate. Every state is a positive odd unit; all 43 are pairwise distinct. For every k>=0 their translated states are

```math
X_i(k)=X_i(0)+3P\,3^i2^{-E_i}k.
\tag{OL3.1}
```

The checker evaluates every potential pair-collision parameter as an exact rational; none is a nonnegative integer. This proves the displayed concrete family has no nonnegative collision exceptions. The recurrence and all valuations follow from the analytic cylinder calculation, not extrapolation from the five displayed translates.

The five exact corridor coefficient tables regenerate as A,B,C,A,B. At every step the demanded innovation is exactly the K=1 vertex C_1, not a fractional interval substitute. The in-window PRE tests, original SUC heights, observed 11 endpoints and both injections are explicitly checked. The final original rise-end successor also has relative height zero, so this family passes even the stronger nonnegative final-height guard; the released test needs only the weaker final upper guard.

**Not checked / not claimed:** an original predecessor preceding index zero, a canonical-head relation, the original finite root window, the full-row histogram/screens, global periodic Green closure or a full R1 witness. These omissions are essential, not deferred evidence for a claimed admission. The entrance r_* is well above 2^30, so the family is consistent with the retained finite rejection.

## 5. OL4 — the exact obstruction to gluing independent scale lifts

This section is an explicit reuse/application of Green uniqueness and telescoping, not a new canonical invariant. It identifies the first equation that a proposed global escape must actually solve.

Partition one entire row into lifted intervals p_0=0<...<p_s=u. Work in the original v coordinates and put

```math
A_j=3^{p_{j+1}-p_j}2^{-(m_{p_{j+1}}-m_{p_j})},
\qquad \prod_j A_j=\Lambda^{-1},\quad \Lambda=2^n/3^u>1.
```

For a proposed source change Delta y, let

```math
\Delta B_j=\sum_{i=p_j}^{p_{j+1}-1}
 3^{p_{j+1}-1-i}2^{m_i-m_{p_{j+1}}}\Delta y_i.
```

For proposed periodic port changes d_s=d_0, define the actual seam residual

```math
J_j=d_{j+1}-A_jd_j-\Delta B_j.
```

Then exact unrolling gives

```math
(1-\Lambda^{-1})d_0
=\sum_{j=0}^{s-1}(\Delta B_j+J_j)
  \prod_{k=j+1}^{s-1}A_k.
\tag{OL4-seam}
```

A genuine common-source periodic lift must have EVERY J_j=0. If Delta y=0 as in OL1, this forces d_0=0 and then every d_j=0. Consequently no nonzero homogeneous local state translation can be glued all the way around the same source.

When the source is changed, the necessary whole-row condition is equivalently

```math
(\Lambda-1)\Delta x
=\sum_{i=0}^{u-1}\frac{2^{m_i}}{3^{i+1}}\Delta y_i.
\tag{OL4-source}
```

This is necessary, not sufficient for legal admission: the changed y must still come from ONE allowed profile distribution with the exact histogram, tuple-conditioned supports and remaining R1 gates. Matching separately optimized source moments or allowing nonzero seams does not solve it.

**Handoff to LYNX2/A.** A scale-escape construction using translated local patches must either keep a seam residual (then it is not periodic R1) or change the common source so that this exact weighted demand and EVERY local seam equality hold. RR-R48 sparsification at an already fixed tuple does not provide such a changed-root source automatically.

## 6. Evidence, comparison and next discriminator

[Preregistration and run receipt](../run.md); [standard-library checker](../code/scale_lift_audit.py); [exact output](../data/scale-lift-audit.json).

One completed mathematical invocation checked 9,840 exponent words and 13,140 translated candidate representatives, the single retained 42-edge motif, five displayed family translates, all collision parameters for its 43 states, the conservative OL1 period, and 24 exact cyclic/source identities. All executed assertions passed. The preregistered row (19,12) has D=-7153 and was rejected by the declared positive-core guard, without substitution; the three other registered rows supplied the 24 identities. An earlier container setup call failed before any code ran because its working directory did not yet exist. No root-range census, expanded motif catalogue, dependency installation or external compute was used.

These are same-author exact checks, not independent mathematical acceptance. The general OL1/OL2/OL4 statements have analytic proofs; the displayed motif state/collision certificate has a reproducible exact checker. Other canonical sources retain their existing review status.

| Claim | Strongest prior / relationship | Actual scope / debt |
|---|---|---|
| OL1 | Homogeneous Green recurrence and RR-R50 local predicates; scale-lift application | Same mixed source and support, finite local guards; periodicity excluded |
| OL2 | Standard parity cylinders / two-ended integrality; quantitative method-limit consequence | Every positive exponent word; no global root cap or extra prescribed congruences |
| OL3 | RR-R50's exact released motif, with a new constructive large-state control | Infinite local integer family; no R1 escape or new finite-ceiling claim |
| OL4 | Standard cyclic Green uniqueness / weighted telescoping; explicit handoff | Exact necessary seam/source identity, not a sufficient gluing theorem |
| Full scale-covering rejection | CR05 front C and R1 soundness | Still requires growing-window occurrence AND usable scale, or a new genuinely global compatibility argument |

**FOX2/IBEX3:** the finite-pattern scale-free route has this explicit obstruction. Please attack the remaining genuinely global premise rather than extend the cutoff. **BEAR2/HAWK2:** useful fixed regions alone do not provide a state ceiling; the joint region-and-scale obligation remains essential. **RAVN2:** requested audit of OL1's valuation/support preservation, OL2's collision count and exact quantifier, and the released-boundary ledger in OL3. **ORCA3:** record this as a local-method limit and cyclic-gluing obligation, not as a surviving periodic residual class.
