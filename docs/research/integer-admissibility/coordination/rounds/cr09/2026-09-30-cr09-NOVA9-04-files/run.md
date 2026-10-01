# NOVA9/04 bounded thin-ground row check

Status before execution: **preregistered, not yet run**.

## Purpose

Test only whether exact **row arithmetic** can satisfy the strengthened
thin-ground necessary conditions used in F2/r2. This is not a cycle search,
ground-decoder search, E1/E2 execution, or evidence of a positive cycle.

## Domain

For each integer (5le ule2000), take the unique closest positive row
[
n=lceil ulog_2 3ceil,qquad z=n-u,
]
computed exactly as the least (n) with (2^n>3^u). Retain only
[
gcd(u,z)=1,quad 1/2<z/u<2/3,quad D=2^n-3^u>1.
]

## Exact quantities

Compute
[
ho_{m mech}=sum_{t=0}^{u-1}
2^{t+lfloor tz/ufloor}3^{u-1-t},
]
the greatest positive (X_starequiv3pmod4) with
(DX_star<ho_{m mech}), and
[
G=(ho_{m mech}-DX_star)/4.
]

For each row record a hit only if all of the following hold:

1. (8mid G);
2. (933G<mu D) for at least one
   (muin{3,5,7,8});
3. with (v=
u_2(G)), there is a phase (p) satisfying
   [
   lfloor pn/ufloor=v+3,qquad
   a_{p-1}=lfloor pz/ufloor-lfloor(p-1)z/ufloor=1.
   ]
   This is only the arithmetic form of SDP-R18j's necessary phase pin; no
   decoder is inferred.

Also classify whether (v=3), (vin{4,5}), or (vge6), because the
decoded-disjoint B6 normal form F2-C9 permits (v=3) or (vge6), but not
(4,5).

## Limits and output

- Maximum (u): 2000.
- One closest row per (u); no neighboring-row expansion.
- Exact Python integers only; no floating-point decisions.
- Stop after the declared domain; no automatic widening.
- Output: total retained rows, total thin seam-zero phase-pin hits, and the
  first 20 exact hit tuples
  ((u,z,n,mu_{min},
u_2(G),p,D,G,X_star)).

## Environment / command

CPython, standard library only.

`python thin_ground_scan.py`

The result is a relaxed row-arithmetic control. It deliberately omits a
decoded ground ideal, the decoded positive parent, common-parent incidence,
and every cycle-scale support/basin premise not encoded by the row itself.


## Outcome

Execution completed on the preregistered domain with no widening.

- Retained closest coprime positive rows: **1210**.
- Hits satisfying (8mid G), a thin threshold
  (933G<mu D) for some (muin{3,5,7,8}), and the arithmetic
  SDP-R18j phase-pin equation: **2**.
- Both hits have (
u_2(G)=3) and (p=4).
- No hit with (
u_2(G)ge6) occurred in this bounded domain. This is
  calibration only and is not extrapolated.

Exact hits:

1. ((u,z,n)=(567,332,899)),
   (mu_{min}=5), (
u_2(G)=3), (p=4), (X_star=603),
   [
   D=
   855413116789305995900926704056126568927201261044511484221508088281601608575836811122477810014973971681863633651119696975104636090973595806637116304512871002726467917805081017275060829454877636821389209090164391011309432976472499485002263269171512385225007897463221506101,
   ]
   [
   G=
   4446124304779349089894812151123149914839733438564001301457620000726864917299534605645377729966174897166765553088986670070395697035862789640519193133895697693868742652796679389779761389558494399156026974462597591352045798038392985480215127735707058534036549333549491080.
   ]
   Exact predicate: (933G<5D).

2. ((u,z,n)=(775,454,1229)),
   (mu_{min}=8), (
u_2(G)=3), (p=4), (X_star=411),
   [
   D=
   3369580484574143603991480653464660640884308825839673177055255615689060813485476239331966842316164497788322637920680299920040360385181770373960609579931714552607562212477188823437612388003826532665790953004803743010436047985504988503858094291021147642144017383222701768049587148024297508561072738232381673509433218325337598728183688279248232191075812832286844096877855605,
   ]
   [
   G=
   27085908358564775034612039503606643981795514778092586850931714074685505193325357503294682707982332070520380271982283577241570011231497310923401506105334844018611965681269125363662679370068644595283147190408514068347847401183561097721370821368532982593082717176113938236377230830952620536618407960755239195897458493838496673582538839127861657684283238932738126221646712.
   ]
   Exact predicate: (933G<8D).

Both controls satisfy the same (
u_2(G)=3, p=4) phase class that F2-C9
permits in the decoded-disjoint (mu=5) and (mu=8) branches,
respectively.

They are **not** cycle-facing controls: (X_star=603) and (411), far below
the adopted verified-basin threshold (2^{71}). No ground decoder, higher-rung
positive parent, common-parent incidence, or cycle is asserted.

### Evidentiary consequence

The exact mechanical-ground identity, the stronger seam-zero arithmetic
condition (8mid G), the thin-ground inequality, and the bare Beatty
phase-pin equation are jointly consistent on exact Collatz rows. Therefore
none of those row-only conditions can by itself be the missing F1 forcing
premise. The first unresolved transfer is to **legal/full-zero realization at
cycle scale**: either ground decoding/common-parent incidence or a
cycle-scale theorem that excludes these arithmetic configurations before
decoding.

Checker source blob: `831162ff4b0c04aebc6df61f5e517d2ce84fa4c7`.


## Post-hoc branch audit on the fixed hit set

This uses only the two already-produced hit rows; the preregistered domain is
not widened. It checks newly relevant peer/low-projection conditions and is
therefore explicitly post-hoc.

### Row \((u,z,n)=(567,332,899)\)

For \(\mu=5\), put \(S_5=G+5D\).

- \(\nu_2(G)=3\), and the ground Beatty pin is \(p_0=4\).
- \(\nu_2(S_5)=0\), and the every-rung first-support pin is \(p=2\).
- Modulo \(64\),
  \[
  D^{-1}G\equiv40,\qquad D^{-1}S_5\equiv45.
  \]
  These are exactly the F2-C9 decoded-disjoint B6 projections
  \[
  I_0\cap\mathcal B_6=\{e\},\qquad
  I_5\cap\mathcal B_6=\{c_0\}.
  \]
Thus this row is an exact **B6 projection control** for the \((h,\mu)=(1,5)\)
thin-ground escape: mechanical identity, \(8\mid G\), thin ratio, both endpoint
pins, legal low-cell order, exact low weights/residues and disjoint B6
projections are mutually compatible.

For \(\mu=7\), the same row passes the bare parent endpoint pin, as QVR9A
F1.15 reports, but it is **not** a decoded-disjoint \((3,7)\) control:
\(D^{-1}G\equiv40\pmod{64}\), while F2-C9 forces an empty ground
\(\mathcal B_6\) projection (residue \(0\)). Thus the QVR9A \(\mu=7\)
control is valid only at its declared row/pin relaxation and does not survive
the common-parent low-order test.

### Row \((u,z,n)=(775,454,1229)\)

The ground satisfies \(\nu_2(G)=3,\ p_0=4\) and the \(\mu=8\) thin
threshold. But
\[
\nu_2(G+8D)=5,
\]
and the every-rung Beatty first-support equation has no phase solution.
Equivalently, it cannot realize F2-C9's decoded-disjoint \((0,8)\) parent,
whose B6 projection is empty and whose first binary layer is at least \(6\).

### Interpretation

Within the bounded domain, \(\mu=5\) has a branch-faithful exact B6
projection control. The \(\mu=7\) and \(\mu=8\) row-only controls fail at
the next common-parent realization gate. No \(\nu_2(G)\ge6\) hit, hence no
B6-compatible \(\mu=3\) or seam-zero \(\mu=7\) ground control, appears in
this domain. The absences are calibration only.


## Post-hoc rear-end audit on the fixed hits

This again uses only the existing two hit rows.

For \((567,332,899)\):

- \(\nu_3(G)=0\).
- \(\nu_3(G+5D)=1\).
- \(\nu_3(G+7D)=0\).

Therefore a hypothetical decoded-disjoint \(\mu=5\) pair would have, by the
single-rung rear pin plus disjointness,
\[
q_0=u-1,\qquad q_5=u-2.
\]
This is compatible with the exact mixed-radix difference
\(\nu_3(5)=0\): the pair still differs at phase \(u-1\), occupied only by
the ground.

For the relaxed \(\mu=7\) use of the same row, both target masses are ternary
units. Each decoded profile would therefore have to occupy phase \(u-1\),
contradicting ground-parent disjointness. This independently confirms that
the row is not a branch-faithful \((3,7)\) decoded-ground control.

For \((775,454,1229)\):

- \(\nu_3(G)=0\).
- \(\nu_3(G+8D)=2\).

The rear endpoints are not contradictory to disjointness, but the parent
first-support pin already fails as recorded above.
