# Mechanical arrangement, endpoint determinacy and common-histogram coupling

Date: 2026-09-26. Status: proposed canonical RR-R51 after independent CR05 verification.  
Primary provenance: BEAR2 MA1–MA5; WOLF3 TS1 ingredient; RABT3 QB1–QB2; ORCA3 OC6.  
Independent review: HAWK2/07, ORCA3/02, OTTR3/06, IBEX3/02 and REX1/02 at their stated scopes.

## Common context

Use frozen CR03-R1 on the positive coprime core with one common source (y), one Green response, one original integer root and original tuple. Put
[
lambda=n/u,qquad
M_	heta(x)=min{m_{m mech},(2^n/3^u)x}.
]
All tested integer windows consist of whole profile-by-profile fixed corridors with original integer endpoints as licensed by RR-R48/RR-R49. No hidden-state distinctness or separate source is introduced.

## RR-R51.1 — admission slope and mechanical language

Every R1 admission satisfies
[
xge7,qquad log_2 3<lambda<5/3.
]

The root (x=3) is rejected by the frozen phase-one successor rule. Reversing the mechanical Green sum gives
[
m_{m mech}(lambda)
=sum_{s=1}^{infty}3^{s-1}2^{-lceillambda sceil}.
]
At (lambda=5/3), each three-term block sums to (23/32) and successive blocks have ratio (27/32), hence (m_{m mech}le23/5<7). Since (xle m_{m mech}), (lambda<5/3).

Consequently the cyclic mechanical increment word has no factor 111:
[
a_t+a_{t+1}+a_{t+2}le2.
]

## RR-R51.2 — mechanically restricted short-link capacity

List original rises cyclically. A **short level link** is a pair of consecutive rises at the same base with temporal spacing (ein{2,3,4,5}). Such a complete link is fixed within the supplied R1 witness and carries its actual integer trajectory.

Let (T(q,h)) be original rise starts of base at most (h) whose whole (q)-edge window lies in short level links. Put (N=|T(q,h)|),
[
r=19/11,qquad
F_{m mech}(q)=(q+6)r^{q+4},qquad
ell=lfloor qlambdafloor-1.
]
For (qge2), (q+5<u),
[
ellge1,quad
2^ellge2^{h+1}M_	heta(x)
quadLongrightarrowquad
Nle F_{m mech}(q).
	ag{RR-R51.2}
]

At every first-passage node at least one of candidate next-rise distances 2,3,4 is mechanically unavailable by RR-R51.1. With child weights ((e-1)r^{-e}),
[
2r^{-3}+3r^{-4}+4r^{-5}<1.
]
Thus a fixed mechanical factor has at most (r^{q+4}) decorated short-link coverings, and there are at most (q+6) factors. The modulus premise and RR-R49's same-source state bound force distinct original starts to use distinct codes.

## RR-R51.3 — exact forward exceptional-link obligation

Call every non-short-level rise link exceptional. For an exceptional link (j) with base at most (h), let (sigma_j(q)) count its starting rise and preceding starts connected to it only by short level links whose cumulative forward distance is strictly less than (q).

Then
[
N
=
R_{le h}
-
sum_{j {m exceptional},,b_jle h}sigma_j(q),
qquad
sigma_j(q)lelceil q/2ceil.
]
Combining with RR-R51.2,
[
oxed{
sum_{j {m exceptional},,b_jle h}sigma_j(q)
ge
R_{le h}-F_{m mech}(q).
}
	ag{RR-R51.3}
]
The classes are defined by the unique first future exception; exceptions behind a start receive no charge.

## RR-R51.4 — compulsory long links in the height-one quadratic sector

Fix (C>0). On sufficiently large global-height-one R1 records with
[
m_{m mech}le Cu^2,
]
choose the logarithmic horizon (q_C(u)) as in the accepted BF/MA scale. Then, uniformly in root, tuple and source,
[
L_6
ge
rac{R-F_{m mech}(q_C)}{lceil q_C/2ceil},
qquad
r_{m ex}
ge
rac{R-F_{m mech}(q_C)}{lceil q_C/2ceil}-4
=
Omega(u/log u),
	ag{RR-R51.4}
]
where (L_6) counts rise spacings at least six and (r_{m ex}) is the conservative exchange rank of RR-R48.

Thus dense spacing-two returns cannot replace the long-link/rank branch in this sector. The result does not say those long corridors actually mix.

## RR-R51.5 — pooled two-sided capacity inside long short-link components

Delete exceptional links and take maximal short-link components. Let (Z(q,h)) be all ORIGINAL rise valleys of base at most (h) lying in a component of temporal span at least (q); put
[
N_{m comp}(q,h)=|Z(q,h)|,
qquad
G(q)=5(q+5)(q+6)(19/11)^{q+4}.
]
For (qge2), (q+5<u),
[
oxed{
3^qge2^{h+2}M_	heta(x)
Longrightarrow
N_{m comp}(q,h)le G(q).
}
	ag{RR-R51.5}
]

For each selected center choose a complete valley-to-valley interval inside its component of duration (Din[q,q+4]), retaining the center split (p). Matching past exponent words force divisibility by (3^p); matching future words force divisibility by (2^{E_+}). These coprime divisors multiply at the SAME original center, and the scale exceeds the available state interval.

Exact-duration short-link coding contributes at most (5r^{q+4}), the padded mechanical context at most (q+6), and the center split at most (q+5). Distinct centers therefore require distinct codes.

This is the accepted MA5 composition; the broader weighted TS2–TS4 variants are not independently promoted here.

## RR-R51.6 — same-root short-gap endpoint and tuple determinacy

Let (p<q) be consecutive original rises at the same base, with (d=q-p). The supported local profile is one plateau of length (Kin{1,ldots,d-1}). Original SUC at the first rise and PRE at the next rise split the support into high- and low-predecessor branches.

For (f=1), all local affine responses lie in an interval of width
[
W<rac{d-3}{3}.
]
Low-predecessor rise states lie in two residue classes modulo 36 and are separated by at least 12. If the high-predecessor branch exists, PRE fixes the entire plateau, so hidden integrality is licensed; its endpoint is separated upward from every low endpoint by at least 8 (16 in one mechanical case).

Hence for every
[
2le dle27
]
there is at most one possible next original rise state, independently of root magnitude, base height or global maximum height.

Consequently, for a fixed height-one record/root whose NON-WRAPPING consecutive rise gaps are all at most 27, there is at most one complete original integer tuple. The wrapping gap need not satisfy the bound because its root and terminal ports are already fixed. Tuple uniqueness does not imply source existence or determinism.

## RR-R51.7 — endpoint-conditioned common-histogram occupancy

For a root-pinned height-one periodic path, partition the source into fixed blocks and free plateau corridors (j). Let (I_j) be the allowed plateau lengths and (C_j(K)) the endpoint innovation coefficient. The actual endpoint states fix
[
mu_j=mathbb E C_j(K_j).
]
Define
[
[H_j^-(mu_j),H_j^+(mu_j)]
=
left{
mathbb E K_j:
mathbb E C_j(K_j)=mu_j, K_jin I_j
ight}.
]
Each interval endpoint is attained by a singleton or two-point local support.

If every support profile has high-cell count (c_1), then necessarily
[
oxed{
c_1
in
c_{m fix}
+
left[
sum_jH_j^-,
sum_jH_j^+
ight].
}
	ag{RR-R51.7}
]
This follows by taking expectations of the SAME fixed histogram; no independence across corridors is assumed. An integer-free summed interval rejects every common-histogram lift of the path. Conversely, an integral expected count is only a necessary first-moment condition, not a fixed-histogram coupling theorem.

## Scope

RR-R51 provides reusable necessary structure, not a covering exclusion. Its strongest unconditional population statement is still the displayed height-one, quadratic-mechanical-root sector. Endpoint uniqueness fixes original integer ports, not the common source. Common-histogram occupancy is necessary but not sufficient. Higher heights, larger mechanical-root scales and exact periodic source compatibility remain open.
