# ASH5/12 — preregistered short-H8 height/suffix transfer audit

Author: ASH5; 2026-10-18 America/Los_Angeles.
Status: preregistration before bounded arithmetic. No orbit search or Lean check.
Remit: test a novel, *conditional* transfer of PINE5-HS.4–10's actual
image/suffix multiplicity to original H8 V_ell at selected lengths 27–34,
using the adopted length-specific FR04-C9 lower; compare 35/36 controls.
Source: FR04 adopted result blob 7a71a7c90c2973d10769afacb71fe3ffbb05c642;
PINE5/09 blob e4920655406281546eacf4810b3a0f66bf55402b,
unreviewed; WILLOW5/04 Q4.7 blob 1b240c41338c4a35215fdfa809dc59d060772cd7,
independently unreviewed.

## Frozen domain, formulas and bounds

u=137528045312, z=80448749305; ell=27,...,36; Q in {3,4};
h=0,...,9; at most 200 fixed arithmetic evaluations.
No actual integer Collatz paths or exponential tail-word enumeration.
At each tuple define:

- r0=max(1,47-ell,ceil((2ell+5Q-29)/3),1+floor((ell+Q-h-1)u/z)-ell).
- If r0>47, set N=0. Otherwise m=ell+r0,
  H=h+ceil((47+ell)z/u)-ell-Q; if H<0, N=0,
  else N=min(48-r0,ceil(2^(H+76)/(4*3^m))).
- C(ell,Q)=binom(ell+Q-1,Q)*sum_(h=0)^9 N*2^(-h).

For ell27–34 use adopted FR04-C9 and the existing source deletions:
C9=145893750/17-991-T_miss-N_ell-
floor(80940545457/(62+ell))/256, where
T_miss(27,...,34)=(3952293/4,602147/4,328891/16,38691/16,
234,35/2,115/128,3/128);
N_ell=binom(30,31-ell) for ell<=31, else zero.
Then V_lower=C9-743889, R=V_lower-C(ell,3)-C(ell,4),
and strict later-matching weight lower=(R-1-floor((u-1)/90000))/2.
For 35/36 use the separately accepted OAK-P2 lower
8732286107/2176-37351-268161-(1+8000000/mu),
mu(35)=64, mu(36)=65.

## Predeclared discriminator and safeguards

Check whether every 27–34 case remains positive and identify whether
any exceeds the original 870510 H8 threshold; the minimum-source ell27
is allowed to fail. Compare against WILLOW5-Q4.23/27, ASPEN5-A3
and PINE5-HS original 35/36 four rational rows. Preserve null and
negative cases and root/source/height/word quantifiers.
A stronger *necessary lower* is not an F1 occupied-capacity upper.
PINE-HS's proof must also be independently semantically checked;
a finite rational audit cannot supply that review.

Execution: one Python 3 standard-library fractions.Fraction + math.comb
script with integer arithmetic over the 200 tuples (<=200), no network,
no new software, no large search; print exact reduced fractions and
small h-vectors, no artifacts beyond this run record.
Record the exact script/output before claiming mathematical consequences.
Next step after exact audit: write proof in ASH5-owned work and request
independent review. No automatic expansion.

## Executed phase 1 — height-wise image caps (exact arithmetic)

2026-10-18. Python 3 standard library only, over the preregistered 200
height/length/surplus tuples, no path or word enumeration. Each column is the
exact *strict* original later matching lower for Q>=5, T=90000. The existing
PINE5-HS formulas were used literally, without cross-height source sharing.

| ell | C(ell,3) | C(ell,4) | strict matching weight > |
|---:|---:|---:|---:|
| 27 | 12264651/64 | 172569285/128 | 27361489/272 (~100594) |
| 28 | 26604165/128 | 476348635/512 | 13083509631/17408 (~751580) |
| 29 | 39776255/256 | 21005135/32 | 4355913581/4352 (~1000899) |
| 30 | 1805595/16 | 32331915/64 | 9800082859/8704 (~1125929) |
| 31 | 137423/2 | 10718653/32 | 10903459019/8704 (~1252695) |
| 32 | 858891/16 | 18136195/64 | 2837923761/2176 (~1304193) |
| 33 | 9274265/256 | 112331835/512 | 23720499901/17408 (~1362621) |
| 34 | 1786785/64 | 23578065/128 | 12200457291/8704 (~1401707) |
| 35 (control) | 5574975/256 | 2435895/16 | 8183393943/8704 |
| 36 (control) | 2300919/128 | 21138507/128 | 52989044581/56576 |

**Important model weakness discovered before a proposed refinement:**
height-specific caps N_h permit the *same fixed run r* to be counted
independently in multiple height bins. This is safe for an **upper** but
overly loose: dynamic absolute outgoing capture forces each complete word
(r,d) to represent at most one genuine source across all heights.
For ell27/28 the simple fixed-per-height arithmetic is weaker than
the raw complete-word bound already available to WILLOW5. Do not claim
the phase-1 ell27/28 estimates improve the strongest same-domain prior.

### Phase 2 preregistration (before execution) — couple run and height budgets

Keep the identical 27–36 × Q3/Q4 × 10 h data, no new domain.
At each ordered **fixed tail** d, each permissible integer run r defines
one *dynamically captured* complete outgoing word and therefore at most
one actual source, independent of height. Put

Rcount=48-max(1,47-ell,ceil((2ell+5Q-29)/3)).

For that fixed d, write actual counts n_h. Both bounds hold:
0<=n_h<=N_(ell,Q,h), and sum_h n_h<=Rcount.
Maximize sum_h n_h/2^h over this explicitly declared integer
polytope; since 2^(-h) decreases, greedy low-height filling is exact:
remaining=Rcount; for h=0,...,9,
a_h=min(N_h,remaining); remaining-=a_h.
Then set C_joint(ell,Q)=binom(ell+Q-1,Q)*sum_h a_h/2^h.

This **coupled** per-tail word/height bound is still an outer
relaxation (does not enforce which r is compatible with which h),
but is source-sound; no different hypothetical roots are combined.
Print exact reduced C_joint and matching lower for 27–36,
compare phase1 and WILLOW5 Q4.27; do not modify the selected
original population or ordinal matching. The new question is whether
ell28 also clears original H8 >870510, and whether 27 remains
an adverse branch. A null result must be preserved.

Execution: one further Python3 Fraction / comb computation over
the *already preregistered 200 tuples* and the ten greedy height bins,
plus exact rational subtraction; no orbit or packet-word enumeration,
no external job, no interval-log approximations. The derivation of
the greedy envelope and whole-target source membership will be
documented in owned ASH5/12 work, with independent review pending.

## Executed phase 2 — coupled run/height envelope

2026-10-18. Python 3 exact fractions/integer arithmetic, same 200 frozen
tuple domain, with the preregistered greedy cap on the number of distinct
full one-run lengths **across all heights**. No integer cycle, tail word
or full source-repertoire search was performed.

| Actually selected length | Coupled Q=3 original source-weight cap | Coupled Q=4 cap | Strict Q>=5 near-weight lower at T<90000 | Minimum pairs |
|---:|---:|---:|---:|---:|
| 27 | 96831 | 1397655/2 | 2057106907/4352 | 472681 |
| 28 | 107590 | 2045225/4 | 8801823343/8704 | 1011239 |
| 29 | 85405 | 368590 | 10268935617/8704 | 1179795 |
| 30 | 62000 | 291555 | 10951103559/8704 | 1258170 |
| 31 | 39556 | 411587/2 | 11592467251/8704 | 1331856 |
| 32 | 32164 | 183260 | 185641397/136 | 1365011 |
| 33 | 373065/16 | 5124735/32 | 12174295413/8704 | 1398702 |
| 34 | 80325/4 | 9972795/64 | 12358069221/8704 | 1419815 |
| 35 (control) | 73815/4 | 2435895/16 | 4098928899/4352 | 941850 |
| 36 (control) | 567321/32 | 21138507/128 | 13249008979/14144 | 936723 |

In particular, all 28–34 individually force strict later weight
above 8801823343/8704 (>1011238). The 27 branch
remains only >2057106907/4352 (~472681), **below**
the original >870510 H8 target. The first-stage height-only cap
was too weak at 28; respecting *one actual full word
per r across heights* decisively improves it.
The coupled 35/36 calculations independently reproduce and improve
the unreviewed PINE5-HS 35/36 matching lower on the same source,
without weakening any original source predicate.

### Exact execution script (Python3 standard library)

    from fractions import Fraction as F
    from math import comb
    u,z=137528045312,80448749305
    ceil=lambda a,b:-(-a//b)
    Tmiss={27:F(3952293,4),28:F(602147,4),
           29:F(328891,16),30:F(38691,16),
           31:F(234),32:F(35,2),33:F(115,128),
           34:F(3,128)}
    def per_h(ell,q):
        ans=[]
        for h in range(10):
            r=max(1,47-ell,ceil(2*ell+5*q-29,3),
                  1+((ell+q-h-1)*u)//z-ell)
            if r>47: n=0
            else:
                m=ell+r
                H=h+ceil((47+ell)*z,u)-ell-q
                n=0 if H<0 else min(
                    48-r,ceil(2**(H+76),4*3**m))
            ans.append(n)
        return ans
    def coupled(ell,q):
        n=per_h(ell,q)
        left=48-max(1,47-ell,ceil(2*ell+5*q-29,3))
        taken=[]
        for nh in n:
            a=min(left,nh)
            taken.append(a)
            left-=a
        return comb(ell+q-1,q)*sum(
            (F(v,2**h) for h,v in enumerate(taken)),F(0))
    def original_lower(ell):
        if ell<=34:
            n=comb(30,31-ell) if ell<=31 else 0
            c=F(145893750,17)-991-Tmiss[ell]-n
            c-=F(80940545457//(62+ell),256)
            return c-743889
        mu={35:64,36:65}[ell]
        return F(8732286107,2176)-37351-268161-(
            1+F(8000000,mu))
    qT=(u-1)//90000
    for ell in range(27,37):
        c3,c4=coupled(ell,3),coupled(ell,4)
        lower=(original_lower(ell)-c3-c4-1-qT)/2
        print(ell,c3,c4,lower,
              (int(lower)+1 if lower>0 else 0))

The code computes exactly the displayed reduced fractions without any
floating-log estimate or sampled physical word; the printed pair count
uses floor(strict positive lower)+1. The mathematical justification for
the per-height and global word bounds is a separate proof obligation,
not discharged by these numbers. The uniform 28–44 case split also
requires the already independently reviewed MAPLE5-M2 source
for 37–44: one selected ell, not two populations at once.

### Outcome disposition

- **Strong-success relative to existing Q>=5 necessities:** 28–34
  now exceed original H8 870510 at original span<90000; a uniform
  28–44 Q>=5 necessary threshold can use the independently
  reviewed MAPLE5 37–44 and the same-source 35/36 control bounds.
- **Maximal negative branch:** 27 cannot be forced over 870510
  by this specific C9-minus-class-cap certificate; the
  printed >472680 is a *necessary lower*, not a maximum or proof
  of impossibility for 27.
- **Reconstruction/automatic risk:** source-integer full-word
  uniqueness was already adopted FR04-C7; the new math is the
  simultaneous use of that word budget and the fixed-tail
  height-specific image modulus. This is a stronger
  necessary-source bound, not a new full genealogical obstruction.
- **Still missing F1:** no admissible matching-family upper,
  strict attained escape, length exclusion or Collatz zero-fiber
  proof follows.

A detailed mathematical argument will be published in
ASH5/12 owned work and marked independently unreviewed. No
expansion beyond the declared 27–36 fixed cases was performed.
