# BISON10 GCG/R0 — Generic all-row genealogy-to-contiguity transfer

Created: 2026-10-03 (America/Los_Angeles).
Owner: BISON10/10.
Status: **author proof, independent review pending**.
Scope: row-variable positive-(D) legal profiles and a sound phase-separated integer relaxation; no exact product is used.
Target connection: compulsory literal phase incidence / actual connected arcs.
FR01 relationship: the elementary narrow-corridor seam implication is a merged KOALA-K2 / GECKO-S2/S3 / LEMUR-L5 prior. The new delta claimed here is the gcd-free mechanical ceiling, generic row-variable depth/arc tradeoff, and explicit all-seam coverage threshold. No FR fixed-row constants or coverage counts are imported.

## GCG common context

Let
[
n=u+z,qquad 0<z<u,qquad D=2^n-3^u>0,
]
with **no coprimality assumption**.

Root a binary word of length (n), weight (u), at a maximum-walk cut: if
(N(j)) is the number of ones in its first (j) positions, require
[
nN(j)-ujge0qquad(0le jle n).
	ag{GCG.1}
]
Every cyclic word admits such a cut by starting after a minimum of the cumulative walk. The first bit is then one.

Let (j_t) be the physical position of the (t)-th odd bit, indexed
(0le t<u), with (j_0=0), and extend (j_u=n). Put
[
U_t=leftlfloorrac{tz}{u}ightfloor,qquad
m_t=t+U_t=leftlfloorrac{tn}{u}ightfloor,qquad
L_t=m_t-j_t.
	ag{GCG.2}
]
Then GCG.1 gives (L_tge0). If (a_t=U_{t+1}-U_t) and
(g_t=j_{t+1}-j_t-1), then
[
L_{t+1}=L_t+a_t-g_tle L_t+a_t,qquad L_0=L_u=0.
	ag{GCG.3}
]
Hence (L) is a legal bridge even when (gcd(u,z)>1).

Define the mechanical profile (L=0), its numerator
[
ho_0=sum_{t=0}^{u-1}2^{m_t}3^{u-1-t},
qquad
m_{m mech}:=ho_0/D.
	ag{GCG.4}
]

The phase-separated integer relaxation used below has, for each odd phase (t),

- a positive odd source copy (x_t);
- the actual one-step odd successor (y_t=f(x_t)) with the prescribed gap;
- the source (x_t) and shifted predecessor endpoint (y_{t-1}) both licensed as phase-(t) values;
- the zero-specific phase ceiling proved in GCG1 below on **both** copies;
- at one retained incoming depth (1le k<u), AOP-R46.1 shifted representatives
  [
  x_t=c_t+M_k q_t,qquad
  y_{t-1}=c_t+M_k q'_{t-1},qquad
  M_k:=2cdot3^k.
  	ag{GCG.5}
  ]

A genuine positive integer cycle, expressed at its maximum-walk root, maps into this relaxation. The relaxation does **not** impose the seams (y_{t-1}=x_t), successor-multiset closure, exact product, Hall tightness, a child/filter population or least-state rooting.

<a id="gcg1"></a>
## GCG1 — gcd-free mechanical state ceiling

**Claim.** For every positive rational periodic profile represented by a legal (L) as above,
[
0<X_t^{m odd}(L)<2^{L_t+1}m_{m mech}
qquad(0le t<u),
	ag{GCG.6}
]
without assuming (gcd(u,z)=1).

Moreover,
[
m_{m mech}
<
rac{1000}{3},u,n^{13.3}
<
rac{1000}{3},n^{14.3}.
	ag{GCG.7}
]

### Proof

For the mechanical word, extend (m_{t+u}=m_t+n). Composition of the odd-step recurrence around the period gives
[
X_t^{m odd}(0)
=
rac1Dsum_{r=0}^{u-1}
2^{m_{t+r}-m_t}3^{u-1-r}.
	ag{GCG.8}
]
For every (t,r),
[
m_{t+r}-m_tin
left{
leftlfloorrac{rn}{u}ightfloor,
leftlceilrac{rn}{u}ightceil
ight}.
]
Thus every term in GCG.8 lies between its phase-zero mechanical term and at most twice that term; the (r=0) term is not doubled. Therefore
[
m_{m mech}le X_t^{m odd}(0)<2m_{m mech}.
	ag{GCG.9}
]

For general (L), the odd exponents satisfy
[
e_t(L)=1+g_t(L)=1+a_t+L_t-L_{t+1}.
]
Put (Y_t=2^{-L_t}X_t^{m odd}(L)). Then
[
2^{1+a_t}Y_{t+1}=3Y_t+2^{-L_t}.
	ag{GCG.10}
]
Solving this positive cyclic affine system gives the same positive kernel as GCG.8 but with each forcing term multiplied by (2^{-L_{t+r}}le1). Hence
[
0<Y_tle X_t^{m odd}(0),
]
and GCG.6 follows from GCG.9.

For GCG.7, (D>0) gives (2^{n/u}>3). Since (m_tle tn/u),
[
2^{m_t}3^{u-1-t}<rac{2^n}{3}
]
for every (t), so (ho_0<(u/3)2^n). The gcd-free CC-R11 import gives
[
D>10^{-3}n^{-13.3}2^n.
]
Division proves GCG.7. (square)

**Prior relationship.** GCG.6 is the state-ceiling portion of TRA-S105.1 rederived without the coprime hypothesis. TRA-S105's later distinct-state/factor conclusions still use coprimality and are **not** extended here.

<a id="gcg2"></a>
## GCG2 — phase corridor forces the prescribed seam

From legality,
[
L_tle U_t
qquad(0le tle u),
	ag{GCG.11}
]
by induction from GCG.3 and (U_{t+1}=U_t+a_t).

Fix a phase (t). If
[
3^kge2^{U_t}m_{m mech},
	ag{GCG.12}
]
then every GCG/R0 assignment satisfies
[
oxed{y_{t-1}=x_t.}
	ag{GCG.13}
]

### Proof

GCG.5 makes the difference (y_{t-1}-x_t) a multiple of
(M_k=2cdot3^k). By GCG.6 and GCG.11, both positive integers are strictly below
[
2^{L_t+1}m_{m mech}
le2^{U_t+1}m_{m mech}
le2cdot3^k=M_k.
]
Their absolute difference is therefore strictly smaller than its positive modulus, so it is zero. (square)

This is the generic symbolic version of the merged narrow-corridor seam mechanism. It uses neither exact product nor successor-multiset closure.

<a id="gcg3"></a>
## GCG3 — genealogy surplus converts to a contiguous root arc

For a retained depth (k), define
[
h(k):=
max{hinmathbb Z_{ge0}:2^h m_{m mech}le3^k},
	ag{GCG.14}
]
when this set is nonempty.

Then all phases (t) with (U_tle h(k)) have their prescribed predecessor seams forced. Since
[
U_t=leftlfloorrac{tz}{u}ightfloor,
]
every phase
[
1le tle
r(k):=
minleft{
u-1,;
leftlceilrac{(h(k)+1)u}{z}ightceil-1
ight}
	ag{GCG.15}
]
satisfies GCG.12. Therefore
[
oxed{
x_0longrightarrow x_1longrightarrowcdotslongrightarrow x_{r(k)}
}
	ag{GCG.16}
]
is one actual connected root arc inside the relaxation. The wrap seam
(y_{u-1}=x_0) is also forced whenever (h(k)ge0), because (L_0=U_0=0).

Put
[
k_0:=leftlceillog_3m_{m mech}ightceil.
	ag{GCG.17}
]
At depth (k_0), (h(k_0)ge0). Since (D>0) implies
[
rac zu>log_2 3-1>rac12,
]
one has (1<u/z<2), so GCG.15 gives (r(k_0)ge1). Thus the incoming and outgoing seams adjacent to the canonical root are already forced at the **logarithmic mechanical depth** (k_0).

More generally, at depth (k=k_0+s),
[
h(k)geleftlfloor slog_2 3ightfloor,
	ag{GCG.18}
]
so GCG.15 gives an explicit connected-arc growth law. Each surplus ternary generation beyond (k_0) forces a row-dependent positive number of additional prescribed seams.

By GCG.7,
[
k_0=O(log n)
	ag{GCG.19}
]
uniformly over all positive rows. For example
[
k_0le
leftlceil
log_3!left(rac{1000}{3}n^{14.3}ight)
ightceil.
	ag{GCG.20}
]

<a id="gcg4"></a>
## GCG4 — explicit all-seam subperiod threshold

Define
[
k_{m all}
:=
leftlceil
log_3!left(2^{z-1}m_{m mech}ight)
ightceil.
	ag{GCG.21}
]
If (k_{m all}<u), then all (u) prescribed seams are forced:
[
oxed{y_{t-1}=x_tquad	ext{for every }tmod u.}
	ag{GCG.22}
]
Hence the phase-separated one-step relaxation collapses to one actual cyclic itinerary, without using exact product.

Indeed (L_tle U_tle z-1) for (t<u), and
[
2cdot3^{k_{m all}}ge2^z m_{m mech}
]
dominates every GCG.6 phase ceiling.

The depth is genuinely subperiod asymptotically:
[
rac{k_{m all}}u
le
rac zulog_3 2+O!left(rac{log n}{u}ight)
<
log_3 2+o(1).
	ag{GCG.23}
]

### Explicit uniform onset (uge256)

GCG.7, (zle u-1) and (n<2u) give
[
2^{z-1}m_{m mech}
<
2^{u-2}rac{1000}{3}(2u)^{15}.
	ag{GCG.24}
]
At (u=256), the desired
[
3^{u-1}>
2^{u-2}rac{1000}{3}(2u)^{15}
]
is equivalent after multiplication by (3) to
[
3^{256}>1000cdot2^{389}.
]
But (3^{12}>2^{19}) gives
[
3^{256}>3^{252}>2^{399}>
1000cdot2^{389},
]
since (1000<2^{10}).

For
[
R(u)=
rac{3^{u-1}}
{2^{u-2}(2u)^{15}},
]
[
rac{R(u+1)}{R(u)}
=
rac32left(rac{u}{u+1}ight)^{15}>1
qquad(uge256).
]
One elementary verification is
[
left(1+rac1uight)^{15}
le
sum_{j=0}^{15}left(rac{15}{u}ight)^j
<
rac1{1-15/256}
=
rac{256}{241}
<
rac32.
]
Thus
[
oxed{uge256Longrightarrow k_{m all}le u-1.}
	ag{GCG.25}
]

No coprimality is used in GCG1–GCG4.

## Generic target interpretation

GCG/R0 is a **compulsory interaction theorem for a declared relaxation**, not a positive-cycle exclusion by itself.

- **G0 object:** one maximum-walk legal parent/scaffold, one source and shifted predecessor endpoint per phase, exact one-step maps, phase ceilings, and incoming residues at one common depth. The target is the genuine positive cycle; exact product is not a premise.
- **G1 realization:** a genuine cycle supplies the legal profile, phase states, ceilings and AOP-R46 factor incidence. GCG2 forces the omitted seams once the depth/corridor inequality fires.
- **G2 witness:** all data use the same row, parent, phase labels and mechanical denominator. No marginal witnesses are spliced.
- **G3 reuse:** no additive cost is charged. Congruence plus a common phase corridor is one uniqueness argument.
- **G4 scale:** GCG3 gives a row-variable depth-to-connected-arc law; GCG4 gives full phase gluing by (k/u<log_3 2+o(1)), explicitly for (uge256).
- **G5 adversary:** below the relevant corridor threshold, NI-style nonincidence and open transport remain possible in weaker models. NI controls do not satisfy the required phase ceilings/genealogy simultaneously and therefore do not refute GCG.

With the separately retained Hercher–Bařina lower-period/basin import, any hypothetical nontrivial positive cycle has (u) far above 256, so the explicit onset is not the cycle-facing bottleneck. The substantive next debt is **use**, not availability: convert the forced root arc / glued seams into a parent contradiction or a non-overcounted demand that excludes a still-live generic branch.

## Prior comparison

1. **FR01 / KOALA / GECKO / LEMUR:** same-residue narrow-corridor seam forcing is prior. GCG does not claim that elementary mechanism as new. FR01's depth-24/25/60 constants, low-height population counts and fixed-row period-floor ratios are not imported.
2. **F14/F15:** F14 decodes a supplied literal occupancy using primitive order; F15 gets multiset incidence from an exceptionally short common additive interval plus exact product. GCG instead forces the literal phase seam directly from incoming genealogy plus the zero-specific mechanical phase ceiling, with no product equation.
3. **AOP-R46:** provides the shifted residue infrastructure but does not infer source/successor equality at the generic phase ceilings.
4. **TRA-S105 / DX-R18.7:** supply the coprime ceiling and polynomial scale used as priors. GCG1 isolates and rederives the ceiling portion without coprimality; it does not extend S105's coprime distinct-state/factor conclusions.
5. **NI controls:** now independently reviewed at their finite weaker scopes. They demonstrate why product/local maps alone do not give GCG's conclusion; their first omitted premise is precisely the common phase-window/genealogy package used here.

## Review request and next discriminator

A non-coauthor should check:

- the gcd-free maximum-walk/legal representation and GCG1 state ceiling;
- sound import of AOP-R46.1 shifted representatives without seam closure;
- GCG15's exact root-arc endpoint count;
- the explicit (uge256) onset; and
- the distinction between the prior seam principle and the new generic coverage/scale claim.

**Next discriminator:** determine whether GCG3's compulsory root-connected arc can activate an already proved actual-arc demand (RBN-R14/OE or a same-parent filter relation) on a still-live generic branch **without merely restating that a genuine cycle has connected edges**. If every such use is prior-equivalent or requires an unsupplied child/filter population, record that absorption as the method boundary rather than enlarging genealogy depth.


## Late wave4 overlap correction

After GCG/R0 was published, the live board exposed
[FALC10/13 F17–F21](../../2026-10-03-cr10-FALC10-13-work.md).
This changes the novelty boundary and is adopted here.

- F17 independently gives the generic seam-defect lattice
  (y_{t-1}-x_tin2cdot3^kmathbb Z) plus arbitrary licensed-corridor
  forcing, with no coprimality.
- F19/F20 give root-free and uniform sublinear-height firing criteria in the
  canonical **coprime** same-root corridor model.
- F21 uses the zero-specific TRA-S105 mechanical corridor and J3/F14 to show
  that only the third-largest open corridor need fit the genealogy modulus;
  its published scale statement is coprime and sufficiently large.

Accordingly GCG does **not** retain a novelty claim for generic corridor
quantization, root-free coprime low-height forcing, or the statement that
sublinear-height phases can be glued at subperiod depth.

The surviving GCG candidate delta is narrower:

1. the direct derivation of the zero-specific mechanical state corridor
   (X_t<2^{L_t+1}m_{m mech}) without coprimality;
2. its use on both phase copies in a sound target-containing relaxation; and
3. the resulting **noncoprime all-height/full-seam coverage** statement,
   including the explicit (uge256) sufficient onset.

FALC's F21 is stronger on a J3 coprime completion carrier because it tolerates
two extreme corridors; GCG is broader in row gcd and weaker in retained global
closure information. Neither should be charged as an independent second
corridor resource.

GPD/R0 uses only item 1 (the gcd-free state window) plus the already prior
RWZ-R2/R3 pattern mechanism, so this correction does not invalidate GPD.
