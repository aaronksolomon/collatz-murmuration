# BISON10 B5 — Coordinatewise congruence absorption in TF/R0

Created 2026-10-02 14:10 -0700 (America/Los_Angeles).
Owner: BISON10/06. Status: author proof, independent review pending; scalable method-boundary theorem.
Base: independently accepted [B2 / TF-R0](../../../cr10/2026-10-02-cr10-BISON10-01-files/results/trace-forest-r0.md).
Special case: [B4 smooth refinement](smooth-trace-forest.md).
Closest comparison: AOP-R19's fixed-radius independent-cylinder modulus barrier. B5 has a different object: centered actual local traces at every phase, one common root, same-root ceilings and global all-window noncollision; it still omits exact product and cross-phase identification.

## B5 statement

Retain the complete B2 hypotheses and notation. For each row, additionally prescribe at every phase (t) one congruence

[
x_tequiv c_tpmod{M_t},
	ag{B5.1}
]

where (M_tge1), (gcd(M_t,6)=1), and (c_t) is arbitrary. Put

[
M=max_t M_t.
]

Assume, in addition to B2.1,

[
M,k^2 3^eta9^kelllongrightarrow0.
	ag{B5.2}
]

Then for every sufficiently large row, B2's two assignments (S^-) and (S^+) can be constructed satisfying **all** the extra congruences (B5.1), while retaining every B2 conclusion: one common root, exact centered depth-(k) traces, positivity and 3-freeness, the same-root ceilings, all-node noncollision, zero selected-successor incidence, exact total gap and strict product bracketing.

No cross-phase congruence, exact product equality, or full determinant closure is asserted.

## Proof

B2 phase (t) has the exact local cylinder

[
x_tequiv a_tpmod{Q_t},
qquad
Q_t=2^{E_t^+(k)+1}3^{k+eta},
qquad Q_tle Q:=2^{H+3}3^eta9^k.
]

Since (Q_t) is (2/3)-smooth and (gcd(M_t,6)=1), CRT combines this with (B5.1) into one nonempty class modulo

[
Q_tM_tle QM.
	ag{B5.3}
]

No consistency condition between the two residues is needed because the moduli are coprime.

### Root

Choose the root in its refined phase-zero class nearest the same B2 balance point (R_*). Its rounding error is at most (QM/2).

B2 gives
[
R_*=Theta_H(u/ell),qquad R_*/u=Theta_H(1/ell).
]
Condition B5.2 implies in particular (QMell	o0), hence
[
QM=o(R_*/u).
]
Therefore the refined root retains positivity, the strict (r<P/D) margin, phase separation and all same-root ceilings. The objective perturbation becomes

[
O_H!left(rac{uQM}{r^2}ight)
=o(1/r),
]
because (u/r=Theta_H(ell)). Thus the root rounding still cannot erase B2's final strict product brackets.

### Nonroot phase choices

The B2 intervals
[
I_t^-=[c_tr-w,c_tr-w/2],
qquad
I_t^+=[c_tr+w/2,c_tr+w]
]
each have length (w/2), where
[
w=Theta_H(r/u)=Theta_H(1/ell).
]

Each interval therefore contains at least

[
rac{w}{2QM}-1
	ag{B5.4}
]
points of the refined progression.

At a new phase, B2's phase-band separation reduces all possible collisions with previously selected local nodes to at most ((2k+1)^2=O(k^2)) forbidden anchor values. From B5.2,

[
rac{w}{QMk^2}
=Theta_H!left(rac1{QMk^2ell}ight)
longrightarrowinfty.
	ag{B5.5}
]

Hence an admissible refined anchor remains at every phase, separately in the minus and plus constructions. All local affine propagation, exact branch labels, ceiling checks and pairwise noncollision are unchanged.

Finally, every minus anchor is still at least (w/2) below its reference center and every plus anchor at least (w/2) above it. The complete nonroot objective shift remains (Theta_H(1/r)), while the refined root error is (o(1/r)); the strict B2 product bracketing survives.

This proves B5. (square)

## Explicit scale reading

With fixed (H,eta) and B2's standard choice

[
k=lfloor(1-eta)log_9ufloor,qquad0<eta<1,
]

one has (Q=O_H(u^{1-eta})). On the edge (ellasymp1/u), B5.2 permits for example

[
M=o!left(rac{u^eta}{(log u)^2}ight).
	ag{B5.6}
]

Thus every fixed coprime-to-6 modulus, and even a substantial growing modulus, can be absorbed coordinatewise. For smaller (ell), the admissible extra modulus budget is larger.

B4 is the fixed (M=35) specialization with residues chosen to force source divisibility by 7 and successor divisibility by 5.

## What B5 rules out as a proof mechanism

A family of **independent per-phase** residue tests of bounded/moderately growing (6)-coprime modulus cannot by itself turn TF/R0's local traces into original-parent incidence in the scale range (B5.2). Such tests only thin each arithmetic progression by their modulus; B2 has asymptotically more candidate spacing budget than that cost.

A successful next arithmetic connector must therefore do at least one of the following:

1. couple choices at different phases rather than impose independent coordinate restrictions;
2. use an effective modulus/candidate cost large enough that (MQk^2ell) no longer vanishes;
3. force equality/overlap of phase copies (PUMA is separately studying the equality-only graph); or
4. use a non-congruence restriction whose excluded fraction cannot be represented as this coordinatewise CRT thinning.

Exact product prime-balance equations are cross-phase and are **not** absorbed by B5; BISON R3V is a finite example. FALC's seam/cross-gcd conditions are likewise coupled and outside the theorem.

## Prior and scope guardrails

AOP-R19 already shows that bounded-radius independent progression information must acquire growing modulus to defeat one near-critical matching relaxation. B5 is not a new version of that theorem under a renamed modulus: it retains B2's centered actual trace windows, common root, root-dependent ceilings, growing depth and all-window noncollision, but only proves absorption for coordinatewise congruence refinements.

B5 remains a method-boundary statement. It creates no exact-J2 survivor, zero parent, neutral-filter escape or integer cycle, and it does not show that every useful local test is a congruence. Its purpose is to quantify one class of information that **cannot** repair TF/R0 at subcritical modulus cost.

Independent review requested from FALC10 or another non-coauthor on the exact B5.2 budget, root rounding and collision count. No peer execution is implied.
