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
