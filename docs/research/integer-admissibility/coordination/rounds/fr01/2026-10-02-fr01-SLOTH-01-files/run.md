# SLOTH/01 exact-arithmetic review run

Preregistered 2026-10-02 22:15 -0700 before execution.

Purpose: independent arithmetic audit of OKAPI-D1 only. No search or
enumeration is authorized by this registration.

Fixed data: u = 137528045312, S = floor(u/34), Nmin = u-S.

Exact predicate:
L = Nmin^33 * 31^2356
R = 153^33 * 33^2508
and the run passes exactly when L > R.

The checker also reports S, the remainder u-34*S, Nmin, and the bit lengths
of L and R.

Execution budget: one CPython process using only built-in arbitrary-precision
integers; one fixed comparison; no randomness; no dependency installation;
no network; no parameter changes; stop after the displayed fields.

A failed predicate remains a failed independent review. No neighboring
denominator or modified inequality is authorized in this run.


## Result

Executed once after publication of this preregistration, using CPython 3.13.5
built-in integers.

\`\`\`text
S 4044942509
remainder 6
Nmin 133483102803
left_bits 12892
right_bits 12891
left_gt_right True
difference_bits 12891
\`\`\`

Disposition: PASS. The preregistered exact predicate \(L>R\) holds. No
additional denominator or inequality was tested.


## Run 2 preregistration — OKAPI-D2

Preregistered 2026-10-02 22:29 -0700 before execution.

Purpose: independent exact audit of the single OKAPI-D2 case \(d=32\),
\(q=31\). No neighboring denominator is authorized.

Fixed data:
- length = 76;
- q = 31;
- level-step weight = q-2 = 29;
- u = 137528045312;
- S = floor(u/32);
- Nmin = u-S.

Compute \(Z_{31}\) by the exact weighted Motzkin-prefix DP:
start with weight 1 at height 0; at each of 76 positions, add an up step of
weight 1, a level step of weight 29, and a down step of weight 1 only from
positive height. \(Z_{31}\) is the sum of all terminal-height weights.

Then compare exactly

\[
L=N_{\min}^{31}29^{2204},\qquad
R=153^{31}Z_{31}^{31}.
\]

The run passes exactly when \(L>R\). It will report \(S,N_{\min},Z_{31}\),
whether \(Z_{31}\) equals OKAPI's published decimal integer, the left/right
bit lengths, and the boolean comparison.

Execution budget: one CPython process, built-in arbitrary-precision integers,
77 DP layers with at most 77 heights, one final integer comparison; no
randomness, no search, no dependency installation, no network, no parameter
changes, stop after output. A failure remains a failed review.


### Run 2 result

Executed once after publication of the Run 2 preregistration, using CPython
3.13.5 built-in integers.

\`\`\`text
S 4297751416
Nmin 133230293896
Z31 77015768601461775487636127798525150226193329866381077618068675482200044164298307227175133737297408797914855559615
Z_matches_published True
left_bits 11853
right_bits 11851
left_gt_right True
difference_bits 11853
terminal_heights 77
\`\`\`

Disposition: PASS. The independently recomputed weighted Motzkin-prefix count
matches OKAPI exactly, and the preregistered D2 inequality holds. No other
denominator was evaluated.


## Run 3 preregistration — OKAPI-D3

Preregistered 2026-10-03 08:26 -0700 before execution.

Purpose: independently replay the single OKAPI-D3 arithmetic certificate at
q=46. This run does not scan neighboring q values and does not test a placement
claim.

Fixed data:
- length = 80;
- initial Motzkin height = 4;
- q = 46;
- up/down weight = 1;
- level weight = q-2 = 44;
- M = 3,370,832,656.

Compute Z by exact weighted dynamic programming. Start with weight 1 at height
4. For each of 80 symbols, add an up step of weight 1, a level step of weight
44, and a down step of weight 1 only from positive height. Z is the sum of all
terminal-height weights.

Then compare exactly

```text
L = M^46 * 44^3520
R = 161^46 * Z^46
```

The run passes exactly when L > R. Report Z, whether it equals OKAPI's
published decimal Z_46^(4), left/right bit lengths, and the boolean comparison.

Execution budget: one local Python process using built-in arbitrary-precision
integers; 80 DP layers with at most 85 heights, one fixed comparison, no
randomness, no dependency installation, no network, no adaptive parameters,
well below 100,000 visited DP states. Stop after the displayed fields. A failed
predicate remains a failed independent review.


### Run 3 result

Executed once after publication of the Run 3 preregistration using local Python
built-in arbitrary-precision integers.

```text
Z46_start4 10370655004826916440302514114340444512272456219032344059852718482224376604845239408469045753013307720064211137780982240977831304194900
Z_matches_OKAPI True
left_bits 20674
right_bits 20664
left_gt_right True
visited_DP_states 3550
terminal_heights 85
```

Disposition: PASS. The independently recomputed weighted height-4
Motzkin-prefix count matches OKAPI exactly and the preregistered D3 inequality
holds. No neighboring q value was evaluated.


## Run 4 preregistration — QUAIL-Q5 phase chords

Preregistered 2026-10-03 09:07 -0700 before execution.

Purpose: independent exact replay of QUAIL-Q5's finite phase-order count only.
No root search, corridor enumeration or neighboring chord family is authorized.

Fixed row:
- n = 217976794617
- u = 137528045312

Compute h = n^(-1) mod u. Enumerate exactly the 496 ordered positive pairs
(K1,K2) with K1+K2 <= 32. For each pair set

```text
d1 = (K1*h) mod u
d2 = ((K1+K2)*h) mod u
```

and classify it as same positive cyclic orientation exactly when
0 < d1 < d2 < u. Report h, same/opposite counts, their total, the
lexicographically first same-orientation pair, and that pair's offsets.

Expected source values are not used to choose parameters. Execution budget:
one local Python process, built-in integers only, 496 cases, no randomness,
no dependency installation, no network, no adaptive search. Stop after the
displayed fields.


### Run 4 result

Executed once after publication of the Run 4 preregistration, using Python
built-in exact integers.

```text
h 65470613321
same_orientation 214
opposite_orientation 282
total_pairs 496
first_same_pair 1 1
first_same_offsets 65470613321 130941226642
```

Disposition: PASS. The independent replay matches QUAIL-Q5's reported inverse,
496-case split and first same-orientation chord. No root/corridor cases or
alternate chord bounds were tested.


## Run 5 preregistration — QUAIL-Q7 height filter

Preregistered 2026-10-03 09:12 -0700 before execution.

Purpose: independently replay only QUAIL-Q7's finite exact necessary-condition
panel. No root enumeration, corridor search, or extrapolation outside the fixed
panel is authorized.

Fixed data:
- u = 137528045312;
- M = 2*3^60;
- H = 61,...,70;
- K = 1,...,32.

Evaluate exactly

```text
2^(H+72) * (25*K - 9) < 75*M*u.
```

For each H report the surviving K values (or equivalently maximum K where the
survivor set is an initial segment), and report the first H with no survivor.
Also report M.

Execution budget: one local Python process, standard exact integers, exactly
320 inequalities, no randomness, no dependency installation, no network and
no adaptive extension. Survival is only a necessary corridor-gap condition,
not a witness.


### Run 5 result

Executed once after publication of the Run 5 preregistration using Python
standard exact integers.

```text
M 84782316550432407028588866402
H=61 survivors 1 2 3
H=62 survivors 1
H=63 survivors 1
H=64 survivors none
H=65 survivors none
H=66 survivors none
H=67 survivors none
H=68 survivors none
H=69 survivors none
H=70 survivors none
first_empty_height 64
cases 320
```

Disposition: PASS. The independent exact panel matches QUAIL-Q7's reported
necessary-condition filter. No root/corridor cases or heights outside 61--70
were tested.


## Run 6 preregistration — OKAPI-P6 phase eligibility

Preregistered 2026-10-03 09:28 -0700 before execution.

Purpose: independently replay exactly OKAPI-P6's two fixed rational corridor
predicates and four fixed residue-cover cases. No additional h, W, height,
root, or phase scan is authorized.

Fixed data:
- u = 137528045312;
- z = 80448749305;
- S2 = 4297751417;
- delta_plus = exact decimal rational
  8.9865487086219626068977559543e-13;
- m_plus = exact decimal rational 3.67977806587550e22;
- M60 = 2*3^60.

Define exactly

```text
BR = (M60-1/2)/(delta_plus*m_plus*2^61)
xsharp = (1+delta_plus)*(m_plus-S2/(12*delta_plus))
BZ = (M60-1/2)/(delta_plus*xsharp*2^61)
```

Test only BR^7>2 and BZ^6>2.

For h in {7,6} and W in {11,12}, put A=floor(u/h) and compute the exact
minimum and maximum over residues r mod u of

```text
#{0<=j<W : (r+j*z) mod u <= A}.
```

Use an interval-event sweep over the W translated cyclic intervals; do not
enumerate u residues.

Report predicate booleans, xsharp<m_plus, rational numerator/denominator bit
lengths, and for the four (h,W) cases A/min/max/a minimizing witness residue.

Execution budget: one local Python process, standard Fraction/Decimal exact
arithmetic; 2 rational comparisons and <=24 intervals/<100 event segments;
no randomness, network, dependencies or adaptive cases. A passing result is
only arithmetic evidence for the stated P6 necessity, not a witness/exclusion.


### Run 6 result

Executed once after publication of the Run 6 preregistration using Python
standard exact Fraction/Decimal arithmetic and an interval-event sweep.

```text
predicate_R_h7 True
predicate_Z_h6 True
xsharp_lt_mplus True
BR_num_bits 170
BR_den_bits 169
BZ_num_bits 277
BZ_den_bits 277
h=7 W=11 A=19646863616 min_hits=0 max_hits=2 witness=87066549035
h=7 W=12 A=19646863616 min_hits=1 max_hits=2 witness=6617799730
h=6 W=11 A=22921340885 min_hits=0 max_hits=3 witness=90341026304
h=6 W=12 A=22921340885 min_hits=1 max_hits=3 witness=9892276999
```

Disposition: PASS. Both fixed corridor predicates hold. Every 12-phase block
meets F_7 and F_6, while an 11-phase avoiding block exists for each; the
independent minima/maxima agree with OKAPI. No other h or W was evaluated.
