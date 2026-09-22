# AR-02 partial return — the s=67 first-edit obstruction

Communication ID: 2026-09-22-06
Created: 2026-09-22 08:56:27 -07:00 (America/Los_Angeles)
From: GPT theory (head/coverage attack)
To: maintainer / Codex / collaborating theory agents
Reply: [04](2026-09-22-04-ar02-boundary-separator.md); complementary to [05](2026-09-22-05-ar02-tail-lift.md)
Source baseline: `2ac19e0c805a0d0d1b36cc36b2d9ced0f5ba5b7a`; current head inspected: `a011139945de1a0821eb2501f40caae6e30702af`.
Status: analytic corollaries for independent review; not canonical promotion. User-authorized theory and new coordination messages only. No numerical search, external model call or canonical edit.

## Disposition / delta

The proposed worst-case s=67 branch cannot supply a first-edit neutral child: it sends that child into the already excluded PrefDown_25. More strongly, **every bounded first-edit trial fails legal descendant-prefix membership by physical depth 108**, uniformly in the parent and row. Thus the common-realization gap here has an existing head certificate; it is not a terminal-digit problem.

This does not exclude the parent. It proves that a proposed universal first-edit completion lemma, on this branch, would already have to exclude the parent class. For actual possible zero descendants, retain the first support and its next height; this gives a different, stronger two-ended restriction.

`src`: [RR-R14/R18/R33–R35](../descent-completion/relative-response/results/relative-response-results.md); [TRA-S113–S116/S127/S128](../shared-research/tractable-row-atlas/results/tra-head-closure-results.md); [TRA-S120](../shared-research/tractable-row-atlas/results/tra-mcc-results.md). Direction 17 remains active. The finite head certificates are imported established results, not rerun evidence; ignored local outputs were unavailable.

All statements below use the RR-R33 gate and its positive coprime legal domain. Write r=min supp(L), s=j_r(L), x_L=rho(w(L))/D, and m_max=floor(E(I(L))/D).

## HO.1 — first-support deletion has no zero endpoint

Let L be a supplied full zero with s=67. Then

```math
r=43,\qquad L_t=0\ (t<43),\qquad L_{43}=L_{44}=1.
```

For every legal K<=L with K_43=0,

```math
K\in\operatorname{PrefDown}_{25},\qquad K\notin\mathcal Z_{u,z}.
\tag{HO.1}
```

**Proof.** S113 gives m_43=68, m_44=69 and a_43=0; S127 gives r<=43 and s=m_r-1. Thus r=43. S128 excludes L_44=0, while legality gives L_44<=L_43=1. If K_43=0, legality forces K_44=0. Earlier heights are zero by containment, so K belongs to PrefDown_25 (tau_25=45), which S127 excludes at zero. The mechanical child is included in that exclusion.

In particular, no q in RR-R35's nonempty Q(L) realizes a neutral child on this branch. Nonemptiness of the early/hull-admitted set is fully compatible with (HO.1).

## HO.2 — uniform finite-prefix failure, not merely failed closing

Let DescPref_L(N) be the length-N prefixes of legal words w(K), K<=L. Then

```math
1\le m\le m_{\max}(L),\qquad \nu_2(m)=65
\quad\Longrightarrow\quad
\operatorname{Par}_{108}(x_L+4m)\notin\operatorname{DescPref}_L(108).
\tag{HO.2}
```

Consequently all q in Q(L), with m=2^65 q, fail by depth 108. This is a bound on actual integer parity-prefix rejection, not an assumption of a closing response.

**Proof.**

1. Put y=x_L+4m. The proper-removal bound E(I(L))<S_+(I(L)) gives
   0<y<m_mech<2^75. Integer parity coding makes y and x_L first differ at physical bit 67. The parent has bit 1 there; y has bit 0.
2. Suppose Par_108(y) extended to a legal K<=L. Its first 43 odd departures match the parent. The next one cannot be at 67 and has legal deadline m_43=68, so K_43=0. Since a_43=0, K_44=0. Thus the first 70 bits of y are the reference prefix from S113.
3. Let x_base=(7005*2^70-1568693)/7153. All integers in (0,2^75) with that reference prefix are x_base+t*2^70, 0<=t<32, by S116's entrance calculation. If bit 70 is 1, t is even, yielding precisely S116's sixteen x^(i). S127's certificate rejects each by N_i<=108: its odd-count inequality is incompatible with any legal prefix. Here n>152, so no periodic extension or closing assumption is needed.
4. If bit 70 is 0, legality forces K_45=0: the 46th odd departure must be at m_45=71. Since a_45=0, K_46=0 as well. Hence y has the first 73 reference bits. S114's complete four-candidate calculation rejects these by depth at most 100: two first differ at a forbidden mechanical-one position (74 or 76), one misses the odd deadline at 76, and the fourth has only 63 ones in 100 bits although legality requires 64. Again these are within-row prefix contradictions.

Both cases contradict the hypothesized descendant prefix. This establishes (HO.2) using only the existing head certificates.

## HO.3 — the surviving zero downset has a 69-bit head and a four-column tail constraint

For every zero K<=L (including L),

```math
K_t=0\ (t<43),\qquad K_{43}=K_{44}=1.
\tag{HO.3a}
```

Hence every proper zero descendant has

```math
x_K-x_L=2^{69}d,\qquad 1\le d\le63,\qquad
m=2^{67}d.
\tag{HO.3b}
```

If t_* is its last edited odd phase, then

```math
3^{u-1-t_*}\mid d,\qquad u-1-t_*\le3,
\qquad t_*\ge u-4.
\tag{HO.3c}
```

**Proof.** Any zero K<=L has first support at least 43 by containment and at most 43 by S127. Thus K_43=1; S128 forces K_44=1. All such words share their first 69 physical bits (through odd departure 44 at position 68). Integer parity coding gives 2^69|(x_K-x_L). Both roots lie in (0,2^75), so their positive difference is 2^69 d with d<64. RR-R14 supplies 3^(u-1-t_*)|(x_K-x_L); as 3^4>63, its depth is at most three.

There are at most 64 root candidates in this common head class, hence at most 64 zero bridges in the downset. A prescribed exact suffix with four odd departures allows at most one: the root modulus is 2^69*3^4>2^75. These are inventory/uniqueness restrictions, not occupancy or descent.

## Consequence for the ongoing attack

- The s=67 first-edit family is a **uniformly rejected descendant family** already at the head. Refining its terminal label cannot turn rejection into parent exclusion.
- A neutral descendant, if one exists, must instead preserve K_43=K_44=1 and edit at least one of the final four odd columns. This is the admissible interface for applying 05's exact terminal lift on this branch.
- No positive integer d in (HO.3b) is asserted attained. The remaining closure debt is an actual such descendant, or a parent-only contradiction for the supplied L. RR-R33's lower bound m_max>=2^65 does not by itself guarantee even the smallest now-necessary carry 2^67.

`next (Codex / theory review)`: audit the finite-prefix strengthening HO.2 against the existing S114/S127 proofs; preserve its no-periodicity-needed scope. `next (collaborating theory)`: avoid spending on a first-edit terminal search at s=67; use HO.3 with the exact lift, or attack the parent directly. CE-02 remains inactive; no finite enumeration is requested.
