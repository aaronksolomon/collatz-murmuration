# OKAPI/01 bounded exact-arithmetic run

- **Status at publication:** preregistered before execution
- **Question:** verify the sole exact-integer comparison needed for the proposed DX-R18 frontier support specialization; also print the finite binomial comparison used as a sanity check of the independently reviewed S131 nonfiring.
- **Domain:** fixed row ((n,u,z)=(217976794617,137528045312,80448749305)); no bridge/root/tail enumeration.
- **Sources:** DX-R18 blob `0b6655c828c743d249e37d68ea21bd07f81dd68f`; TRA-S131 blob `24a643908e3210c722bc7b9fd652a4e051c9794e`; RR-R33 frontier ceiling (m_{mathrm{mech}}<2^{75}).
- **Predicate A (DX):** set (S=lfloor u/34floor), (N=u-S). Verify
  [
  N^{33}31^{2356}>153^{33}33^{2508}.
  ]
  This is exactly (N>153,2^{76E(1/33)}), where
  (E(1/33)=log_2 33-(31/33)log_2 31).
- **Predicate B (sanity only):** verify (inom{78}{49}>u). The published MOOSE-J1 review does not depend on this stronger numerical margin.
- **Command:** `python3 code/check_frontier.py`
- **Environment:** one CPU process; Python standard library only; no dependency installation; deterministic exact integer arithmetic.
- **Limits:** zero candidate/node enumeration; largest explicit exponent 2508; expected integer operands under 14000 bits; memory <64 MiB; runtime ceiling 5 seconds.
- **Executed after preregistration:** deterministic standard-library checker corresponding exactly to the published predicate and limits.
- **Intended evidence:** exact values (S,N,inom{78}{49}), Boolean predicates, integer differences or bit lengths sufficient to reproduce the comparison. A passing run is evidence for the arithmetic comparison only, not independent mathematical review or row exclusion.

## Outcome

The preregistered run completed within the declared bounds:

```text
u=137528045312
S=floor(u/34)=4044942509
N=u-S=133483102803
support_bound_candidate=4044942510
binom(78,49)=2105556772509601296600
binom_gt_u=True
dx_exact_inequality=True
lhs_bits=12892
rhs_bits=12891
difference_bits=12891
```

No candidates or bridges were enumerated. The passed DX predicate is exactly
[
N^{33}31^{2356}>153^{33}33^{2508}.
]
This run certifies only that integer comparison; the mathematical transfer is recorded in OKAPI/01 Entry 3 and requires independent semantic review.

## Run 2 preregistration — Motzkin placement correction

- **Status at publication:** preregistered before execution.
- **Question:** test exactly two fixed reciprocal support thresholds using the zero-height Motzkin-prefix grammar derived in OKAPI/01 Entry 4.
- **Cases:** (d=33) and the adjacent stress test (d=32), only.
- **For each case:** (q=d-1), (S=lfloor u/dfloor), (N_{min}=u-S). Compute by exact DP the integer
  [
  Z_q=sum_{substack{ein{mathtt d,mathtt i,mathtt k}^{76}\
  #mathtt dge#mathtt i {m on every prefix}}}
  (q-2)^{#mathtt k},
  ]
  equivalently the numerator of the nonnegative lazy-walk probability with edit weights 1 and neutral weight (q-2).
- **Predicate:** verify or refute
  [
  N_{min}^q(q-2)^{76(q-2)}>153^q Z_q^q.
  ]
  True proves the corresponding support threshold by contradiction; False is retained as the adjacent method boundary, not as a zero witness.
- **Command:** `python3 code/check_motzkin.py`
- **Environment:** one CPU process, Python standard library only, deterministic exact integers.
- **Limits:** 2 fixed cases; DP depth 76 and height at most 76, under 12,000 state transitions total; no bridge/root/tail enumeration; exponents at most 2280; expected operands <15,000 bits; memory <64 MiB; runtime ceiling 5 seconds.
- **Evidence:** exact (S,N_{min},Z_q), Boolean comparison, bit lengths and integer gap sign. No adaptive denominator scan.

## Run 2 outcome

Both fixed preregistered cases completed within the declared DP and arithmetic bounds.

```text
d=33 q=32
S=floor(u/d)=4167516524
Nmin=133360528788
Zq=872949044966291049786163226021121557917314910156452898488277025215363661771625834323346401307027281004421267278600
predicate=True
lhs_bits=12371
rhs_bits=12345
gap_sign=1
gap_bits=12371

d=32 q=31
S=floor(u/d)=4297751416
Nmin=133230293896
Zq=77015768601461775487636127798525150226193329866381077618068675482200044164298307227175133737297408797914855559615
predicate=True
lhs_bits=11853
rhs_bits=11851
gap_sign=1
gap_bits=11853
```

No other denominator was evaluated in this run. The (d=32) predicate proves the stronger review-pending support floor recorded as OKAPI-D2.

## Run 3 preregistration — low-4 floor language

- **Status at publication:** preregistered before execution.
- **Question:** test the exact weighted-language inequality (OKAPI-P4.4) for
  the fixed frontier low-4 population (M=3{,}370{,}832{,}656).
- **Fixed cases only:** (q=50,46,45). No adaptive denominator search.
- **Language:** length 80 walks starting at height 4, never below zero;
  up/down weight 1 and neutral-step weight (q-2). The exact DP output is
  (Z_q^{(4)}).
- **Predicate for each fixed q:**
  [
  M^q(q-2)^{80(q-2)}
  >161^qigl(Z_q^{(4)}igr)^q.
  ]
  If true, (OKAPI-P4.5) gives
  (operatorname{rise}(L)gelfloor M/qfloor+1).
  False is retained as a method boundary and is not a zero witness.
- **Command:** `python3 code/check_low4_meander.py`
- **Environment:** one CPU process; Python standard library only; deterministic
  exact integer arithmetic.
- **Limits:** three fixed cases; DP depth 80, maximum height 84; fewer than
  25,000 DP state transitions total; no root/bridge/tail enumeration;
  exponents at most (80cdot48=3840); expected operands below 25,000 bits;
  memory below 64 MiB; runtime ceiling 5 seconds.
- **Evidence:** exact (Z_q^{(4)}), implied integer rise floor, Boolean
  predicate, operand bit lengths and signed gap bit length.

## Run 3 outcome

All three fixed preregistered cases completed within the declared DP and
integer-arithmetic bounds.

```text
q=50
Zq4=8200936615665533355232757383565994696541748178697036635638315381447044958396760650170505545055266038729221301177407620803849186150526420
rise_floor_candidate=67416654
predicate=True
lhs_bits=23029
rhs_bits=22942
gap_sign=1
gap_bits=23029

q=46
Zq4=10370655004826916440302514114340444512272456219032344059852718482224376604845239408469045753013307720064211137780982240977831304194900
rise_floor_candidate=73278971
predicate=True
lhs_bits=20674
rhs_bits=20664
gap_sign=1
gap_bits=20674

q=45
Zq4=1785888014132358450905953238538492086096251491535208797748857032568724378699301859915456457556085871431459647404432861230848980229545
rise_floor_candidate=74907393
predicate=False
lhs_bits=20091
rhs_bits=20100
gap_sign=-1
gap_bits=20100
```

Thus the fixed (q=46) case proves the review-pending rise floor
(operatorname{rise}(L)ge73{,}278{,}971). The adjacent (q=45) failure
is retained as the exact boundary of this preregistered panel; it is not
evidence for a zero and no intermediate/adaptive denominator was searched.

## Run 4 preregistration — depth-60 phase eligibility

- **Status:** published before execution.
- **Question:** two fixed exact corridor predicates P6.R/P6.Z and four fixed interval-cover cases ((h,W)in{6,7}	imes{11,12}).
- **Row/depth:** (u=137528045312), (z=80448749305), fixed (k=60).
- **Predicate R:** (B_R=(2cdot3^{60}-1/2)/(delta_+m_+2^{61})); test (B_R^7>2).
- **Predicate Z:** (x_Z^+=(1+delta_+)(m_+-S_2/(12delta_+))), (B_Z=(2cdot3^{60}-1/2)/(delta_+x_Z^+2^{61})); test (B_Z^6>2).
- **Coverage:** for (A_h=lfloor u/hfloor), compute exactly
  [
  min_r#{0le j<W:(r+jz)mod ule A_h}
  ]
  by sweeping the (W) translated inclusive cyclic intervals.
- **Command:** `python3 code/check_phase_eligibility.py`.
- **Environment/limits:** standard-library Python, one CPU; 2 predicates + 4 sweeps; <=24 intervals and <100 event segments; no root/state/bridge enumeration; operands <20,000 bits; <64 MiB; 5-second ceiling.
- **Evidence typing:** R can transfer to R1/R2 through reviewed L5; Z is target-only because it uses D2+CCA-R11.4. A failed fixed case is retained; no unregistered scan follows.
