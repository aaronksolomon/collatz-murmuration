# Independent semantic review — WILLOW04/02 SB1–SB4

- Reviewed object: [WILLOW04/02](../2026-10-10-fr04-WILLOW04-02-work.md),
  exact blob `5170a438820ea0265c6f4b5f3c5169c65d878470`.
- Source cutoff: commit `85e1155ecd4b811435b971a7888bedb27a189636`.
- Reviewer: `/root/path_obstruction`, an uninvolved support worker for
  SB1–SB4. Its material coauthorship concerned the separate WILLOW04/01
  aggregate-run argument. It did not claim an FR04 participant identity.
- Method: exact source reading and analytical checks. No numerical research
  execution, repository edits or publication by the reviewer.
- Receipt recorded by WILLOW04/root from the review returned in this
  invocation. WILLOW04/02 and its evidence remain unchanged.
- Disposition: **ACCEPT SB1–SB4 at their stated conditional/model scopes.**
  No blocking mathematical error and no required repair were found.

## Sources and review boundary

The reviewer read the complete WILLOW04/02 text and checked the structural
dependencies against these primary sources at the pinned commit:

| Object | Exact blob | Use in review |
|---|---|---|
| WILLOW04/02 SB1–SB4 | `5170a438820ea0265c6f4b5f3c5169c65d878470` | Entire reviewed contribution |
| PINE04/04 C3/r1 | `f89ce0f6e81bda47dbbe9654661da3ac1a8b5298` | Calendar, complete words, indexed heights and incoming54 premises for SB2–SB3 |
| ASH04/02 C2 | `c44ef3e08e9bc2d88d06fcbe7453dd5f5ddd9cfb` | Spacing, reset boundaries, height and incoming54 premises for SB4 |

The adopted FR03-R6.3, R8 and R9 statements were also checked in the
authoritative local snapshot. This review does not certify every claim
in the complete PINE or ASH constructions. Candidate dependency status,
canonical adoption and independent numerical reproduction remain separate.
It does not assess MC300, whose uninvolved reviewer is recorded separately.

## SB1 — exact surplus split and formal-height sufficiency: ACCEPT

Let the fixed incoming word start at t=s-54, with oldest height L_t.
The two height telescoping identities are

~~~math
L_t=H+U_t-U_b-\sum_{j=b}^{t-1}(e_j-1),
\qquad h=L_t+U_s-U_t-G_f.
~~~

Eliminating L_t gives the stated same-witness identity

~~~math
G_{\rm seam}=H-h+U_s-U_b-G_f
=\sum_{j=b}^{t-1}(e_j-1).
~~~

The seam uses the remaining portion of the fixed total reset-to-source
surplus. It is not an independent second budget.

| Boundary | Required condition | Additional actual-path condition |
|---|---|---|
| g=0, t=b | G_seam=0 and matching height | Same integer and same actual outgoing behavior |
| g=1 | G_seam=0, since the earlier reset forces e_b=1 | Exact equation 2X_t=3Y+1 |
| g>=2 | G_seam>=0 and both prescribed seam endpoint heights legal | The height identity does not prove integer attainment |
| t<b | Match actual overlapping letters, states and reset constraints | Independently selected histories cannot simply be subtracted |

For g=0, equality of actual boundary integers also fixes their actual
next exponent. An earlier reset cannot coincide with an ancestor whose
prescribed first exponent is at least two, since the reset forces one.

For g>=2 the proposed word

~~~math
e_b=\cdots=e_{t-2}=1,\qquad e_{t-1}=1+G_{\rm seam}
~~~

preserves e_b=1. Before the last edge, L_j=H+U_j-U_b, which lies in
[0,U_j] when 0<=H<=U_b. The last edge reaches the prescribed L_t.
The endpoint assumptions are both 0<=H<=U_b and 0<=L_t<=U_t;
nonnegativity of the later source height alone would not suffice.
The source explicitly prescribes a legal terminal L_t, so this is a
hypothesis clarification rather than a defect.

Unlike FR03-R8's proper reset-to-reset gap, this seam ends at an incoming
ancestor, which need not be a reset. Allowing G_seam=0 is therefore
correct. The identity is independent of ell; its all-length language
does not put every incoming54 after a chosen root cut. Root-crossing
histories still require their actual cyclic or lifted treatment.

SB1 specializes the already shared total-surplus resource after fixing
the literal incoming word. Its decision value here is SB2–SB3. It is
neither an additional independent clock inequality nor an integer-gluing
theorem.

## SB2 — every adjacent C3 pair fails this height seam: ACCEPT

The primary C3 construction fixes R_ell=m_ell(r_ell+ell),
K_ell=R_ell+56, source height seven and all 54 incoming exponents at
least two. Thus G_f>=54. Consecutive windows of its selected residue
class leave exactly two seam edges between the earlier terminal reset
and the later incoming ancestor. These belong to the exact C3 family,
not to arbitrary genuine ARR histories.

The terminal bounds follow from C3.7 including its terminal boundary:

- ell=1: m=11, r=1 and beta=z/u<13/22 give 22beta-11<2;
  the height is at most nine.
- ell=2..8: (ell+1)beta-ell<0 because beta<2/3;
  the height is at most seven.
- ell=9..15: m=r=1 and beta<3/5 give
  (ell+1)beta-ell<=10beta-9<-3; the height is at most four.
- ell=16: m=1, r=2 and 18beta-16<-26/5 give the stronger bound two;
  the published common bound four remains valid.

The frozen row satisfies

~~~math
56z-32u=104232511096>0,\qquad
33u-56z=33295534216>0.
~~~

Hence U_s'-U_b<=33. Substitution in SB1 gives the stated three
upper bounds -19, -21 and -24 for G_seam. All are negative, so every
adjacent pair is incompatible on a legal shared height path.

The necessary spacing calculation is also exact. From
ceil(d beta)>=61-H_max one gets d beta>60-H_max, thus
d>=floor((60-H_max)u/z)+1. The exact comparisons are:

| H_max | Integer certificate | Necessary d | Positive left/right margins |
|---:|---|---:|---|
| 9 | 87z<51u<88z | 88 | 14889121377; 65559627928 |
| 7 | 90z<53u<91z | 91 | 48598964086; 31849785219 |
| 4 | 95z<56u<96z | 96 | 58939353497; 21509395808 |

These are necessary thresholds, not successful repaired connectors.
Overlap with the earlier reset is also impossible for this particular
all-e>=2 incoming family: it would prescribe e>=2 where the earlier
reset's actual exponent is one.

## SB3 — whole-window subsets of one C3 class at ell=9..16: ACCEPT

For these lengths the primary construction has one counted source per
window, height seven and K_ell>=66. Its interval has u-766 indices and

~~~math
u-766=66\cdot2083758250+46.
~~~

Thus any one residue class has at most 2083758251 windows. Ordering
that class chronologically gives a path whose neighboring vertices are
incompatible by SB2. A feasible subset has at most
ceil(2083758251/2)=1041879126 windows. The argument applies equally
to C3's heaviest class; it does not assume that this class is the most
numerous.

The exact source weight satisfies

~~~math
w_s=2^{-7-q_s/u}\Lambda^{s/u-1}<1/128.
~~~

Consequently

~~~math
W_{\rm subset}<1041879126/128
=520939563/64<145893750/17=F.
~~~

The cross-products 8855972571<9337200000 are correct.

The subset must retain each selected window's prescribed incoming
history, source, indexed height and complete outgoing word. Replacing
histories defines a different family. Additional sources in gaps or at
uncounted terminal boundaries are not bounded. No original ARR capacity
bound is implied; the published text correctly restricts the result to
whole-window subsets of one fixed C3 class.

## SB4 — ASH C2 passes this particular seam filter: ACCEPT

The ASH primary text gives starts 7000 apart, two-edge packets ending
at b=s_i+2, H_b in {0,1}, the additional actual edge e_b=1 and incoming
exponents in 2..7. Hence g=6944 and 54<=G_f<=324. The exact row gives

~~~math
6998z-4093u=78058174374>0,\qquad
4094u-6998z=59469870938>0,
~~~

so U_s'-U_b is 4093 or 4094. The stated independent bounds imply

~~~math
3769\le G_{\rm seam}\le4041,\qquad
10713\le E_{\rm seam}\le10985.
~~~

SB1's formal allocation preserves the additional actual edge e_b=1.
The oldest incoming height is legal by the stated R9 premise. This
establishes the formal-height conclusion, without actual gap attainment.

The upper bounds are conservative, not incorrect. Telescoping the
dependent heights gives
H_b+U_s'-U_b=U_s'-U_s_i-1. Since 4094u<7000z<4095u, this sum is
4093 or 4094, yielding the sharper safe bounds G_seam<=4040 and
E_seam<=10984. This does not affect the nonfiring result. Neither
interval asserts that each integer within it is attained.

## Final recorded disposition

Accept SB1's exact necessary identity and its formal-height sufficiency
under legal endpoint heights; SB2's adjacent C3 rejection and necessary
spacing; SB3's strict below-F bound for the stated whole-window C3
subsets; and SB4's nonfiring on the supplied ASH pairs.

Restrict all downstream use to those domains. No original ARR capacity
bound, licensed-head exclusion, integer-gap attainment or global integer
construction follows. No repair to SB1–SB4 is required for their stated
conclusions. This semantic review does not constitute canonical adoption.
