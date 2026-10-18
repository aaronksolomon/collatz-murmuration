# ASH5/05 — bounded exact-rational audit of OAK5-P3 ten-row table

Author: ASH5; 2026-10-18 America/Los_Angeles.
Purpose: independent numerical verification supporting semantic peer review only, **not** a search for cycles or a new capacity upper. Pre-registered before execution.

## Fixed model and predictions

Read [OAK5/01 P3](../2026-10-18-fr05-OAK5-01-work.md#checkpoint-3--two-sided-absolute-image-sieve-forces-heterogeneous-q4-mass-candidate-oak5-p3) (blob `807201b9609af0713dc58e2288d81e2600367c8f`) and independently reviewed precursor P1/P2 at WILLOW5/02 (blob `adb6ebdb6a7a1794eed73b637845467656bd835d`). The only domain is **ten** selected lengths 35–44 at the exact u=137528045312, z=80448749305 row.

Calculate using Python3 standard-library integers, `math.comb`, and `fractions.Fraction`; no network, no file search, no Lean, no external jobs. For each ell compute
`r=ceil((2ell-14)/3)`, `H=9+ceil((47+ell)z/u)-ell-3`,
`mu=max(ell+r, 1+floor((ell+2)u/z))`,
`K=ceil(((1+2^-40)*2^(H+76))/(4*3^54))`,
`B=comb(ell+2,3)*min(48-r,K)`, and
`f=floor((8732286107/2176-1833603-8000000/mu-B)/2)`.
Check against P3.8's ten predicted tuples and whether every floor is at least 872085. A mismatch fails arithmetic promotion, never justifies altering source hypotheses or expanding domain.

Report exact output and any mismatch; document/arithmetical checks do not themselves validate the analytic source-inclusion theorem.

## Execution and outcome

Executed the preregistered ten-row formula in Python 3 with `Fraction`, `comb` and exact integer floor/ceiling; no network access, searches or formal checks. All ten rows reproduce the published OAK5-P3 table exactly:

| ell | mu | outgoing cap | image-CRT cap | B | floor of matching strict lower |
|---:|---:|---:|---:|---:|---:|
| 35 | 64 | 225330 | 1328670 | 225330 | 914533 |
| 36 | 65 | 236208 | 1442556 | 236208 | 910055 |
| 37 | 67 | 255892 | 1562769 | 255892 | 902050 |
| 38 | 69 | 266760 | 849680 | 266760 | 898347 |
| 39 | 71 | 277160 | 916760 | 277160 | 894780 |
| 40 | 72 | 298480 | 493640 | 298480 | 884902 |
| 41 | 74 | 308525 | 530663 | 308525 | 881381 |
| 42 | 76 | 317856 | 569492 | 317856 | 878138 |
| 43 | 77 | 340560 | 312180 | 312180 | 881660 |
| 44 | 79 | 349140 | 333960 | 333960 | 872085 |

All ten lower floors are above `870510`, and the minimum is `872085` at ell44. The CRT image count is the sharper competing cap only at ell43–44; use both bounds in the same conditional source family. Arithmetic agreement is independent of proof verification. The semantic audit is recorded separately in ASH5's owned review.

## Second preregistration — MAPLE5-M1/M2 exact source-image count

2026-10-18, ASH5, before executing this second bounded check. Independent semantic review of [MAPLE5/01 M1/M2](../2026-10-18-fr05-MAPLE5-01-work.md#M1--actual-reset-image-multiplicity-from-a-longer-common-suffix), pinned blob `59b998397d82702708f9833bade9f9c6d884b9fb`. Fixed scope: selected lengths **37–44**, and tail Q=3 or4 only, no enumeration of reset words, positive trajectories or cycles. Python 3 standard-library exact integer arithmetic only.

For each ell, Q calculate `r0=max(1,47-ell, ceil((2ell+5Q-29)/3))`, `m=ell+r0`, `H=9+ceil((47+ell)z/u)-ell-Q`, `J=ceil(2**(H+76)/(4*3**m))`, `C=min(48-r0,J)*comb(ell+Q-1,Q)`. Verify M1 predictions: at ell37 Q3, J=7; at ell37 Q4, J=1; at ell38–44 Q3/Q4, J=1; the summed C are 155363 at ell37 and at most193545 at ell38–44. Confirm the source-to-matching exact lower `(7795489819/2176-193545-1528090)/2=4049212059/4352`, its floor and the forced short-join floor `930425-699503=230922`.

A mismatch restricts promotion and is reported as such; agreement is only arithmetic support, not proof of the actual root/image/source inclusion. No parameter expansion beyond ell37–44, Q3–4 is licensed by this preregistration.

### Second audit execution/outcome

Executed the preregistered exact integer/fractional calculations. All eight selected lengths agree with MAPLE5-M1/M2's stated bounds; details:

| ell | Q=3: (r0,m,H,J,source cap) | Q=4: (r0,m,H,J,source cap) | Combined source cap |
|---:|---|---|---:|
| 37 | (20,57,19,7,63973) | (22,59,18,1,91390) | 155363 |
| 38 | (21,59,18,1,9880) | (23,61,17,1,101270) | 111150 |
| 39 | (22,61,18,1,10660) | (23,62,17,1,111930) | 122590 |
| 40 | (22,62,17,1,11480) | (24,64,16,1,123410) | 134890 |
| 41 | (23,64,17,1,12341) | (25,66,16,1,135751) | 148092 |
| 42 | (24,66,17,1,13244) | (25,67,16,1,148995) | 162239 |
| 43 | (24,67,16,1,14190) | (26,69,15,1,163185) | 177375 |
| 44 | (25,69,16,1,15180) | (27,71,15,1,178365) | 193545 |

Exact common lower after Q=3/4 deletion and fresh T=90000 matching: `4049212059/4352`, floor `930425`, at least `930426` actual disjoint matched pairs if the analytic hypotheses hold. Short-join lower `930425-699503=230922`, agreeing with MAPLE5-M2.3. No mismatches. These checks are evidence of arithmetic consistency only; independent semantic review of the image injectivity and whole-matching hypotheses is separate.

## Third preregistration — deterministic 328-tail reset-image CRT mini-panel

Author: ASH5, 2026-10-18 (America/Los_Angeles). This fixed probe supports ASH5-M2's **new discriminator**, not a full Q6 census or a numerical-cycle search. Only `ell ∈ {37,44}`, `Q ∈ {5,6}`; four finite parameter cases. Same exact FR04 u and z, and MAPLE5-M1's formula for the longest common reset-image suffix. Python 3 standard library integers only; no network, installation, model calls, Lean, large scan or phase search.

For each (ell,Q), declare exactly these ordered tail patterns of Q surplus across ell positions: (A) all Q at each one of the ell positions, (B) Q−1 at each one of positions 1..ell−1 with the remaining one at position ell, (C) one at each of the first Q positions, (D) one at each of the last Q positions. Remove duplicates if any. Hence exactly `(2ell+1)` or fewer tails per (ell,Q), at most **328** tails total. No random draws, automatic panel enlargement or runtime-dependent stopping.

For each candidate, compute `r0=max(1,47-ell,ceil((2ell+5Q-29)/3))`, `m=ell+r0`, `H=9+ceil((47+ell)*z/u)-ell-Q`, the actual suffix word `f=(1^r0, 2+d1,...,2+dell)`, its exact exponent sum E and numerator C, then the unique CRT image class `Y≡2^(-E)C mod 3^m`, `Y≡3 mod4` modulo `4*3^m`. As `4*3^m>2^(H+76)` for these classes, its least positive Y is the **only candidate image** in the genuine height/root envelope. Record whether `0<Y<2^(H+76)`; for survivors, also test `(2^E Y−C)/3^m` is positive integer and odd. No claim of actual ARR-selection membership or a complete cyclic witness follows, even for a survivor.

Discriminator: if any locally image-admissible tail exists, identify its exact tail positions and the first missing genuine physical/source/phase attachment; if none, classify only this fixed patterned subset as nonfiring, do **not** expand to the full tail repertoire. The hypotheses of the accepted MAPLE-M1 image formula remain necessary, not sufficient. Store counts and example residue values; no global density/randomness claim from this finite panel.

### Third mini-panel outcome — exact arithmetic, no expansion

Ran exactly **328** distinct preregistered ordered tail patterns,
with Python 3 arbitrary-precision integer arithmetic and
the true mod-\(4\cdot3^m\) reset-image CRT constraint.
All computations were on specified local suffix words;
no root, orbit, cycle or large code census was searched.

| Selected ell | Q | r0 | m | H | Tail patterns | Image candidates below \(2^{H+76}\) |
|---:|---:|---:|---:|---:|---:|---:|
| 37 | 5 | 24 | 61 | 17 | 75 | **1** |
| 37 | 6 | 25 | 62 | 16 | 75 | 0 |
| 44 | 5 | 28 | 72 | 14 | 89 | 0 |
| 44 | 6 | 30 | 74 | 13 | 89 | 0 |

The sole permitted-image residue among the sampled templates
has \(\ell=37,Q=5\), template A with **all five**
surplus units at tail position 2.
The unique positive reset-image candidate is

\[
Y=837869714468704822697196175
<2^{93},
\]
and the exact preceding state at the beginning of the
fixed suffix \((1^{24},2+d_1,\ldots,2+d_{37})\) is

\[
Z=\frac{2^{E_f}Y-C_f}{3^{61}}
=66814313152358533563542405119>0,
\quad Z\ {\rm odd},\quad Z\bmod3=1.
\]

**First omitted source attachment tested, as planned.**
If the full initial run is \(r=r_0=24\), this Z would
be the genuine selected source and violates the
adopted source bound \(X_s<2^{85}+2^{45}\)
(its bitlength is 96). If \(r>24\), the full word
would need at least one additional preceding exponent-one
edge, requiring \(Z+1\equiv0\pmod3\);
instead \(Z\bmod3=1\), so that inverse edge does
not exist as an integer. **This sampled tail is
excluded from every genuine original-source run
\(24\le r\le47\).**

For the other **327** sampled templates the unique
CRT image representative is already above the
physical image-height upper, so no extra precursor
check was needed. The null observations concern
only these fixed single-position/two-position/
front-and-back patterns. They **do not exclude
the full Q5/Q6 tail alphabets**, give a source-mass
bound, imply randomness or justify an enlarged
search. The exact ancestor/source-gate argument
for this one positive residue is developed
analytically in ASH5-R3; no new experiment is
preregistered or automatically launched.

### Independent 328-pattern reproduction and correction-free checkpoint

The deterministic Python 3 replay after publication of the outcomes independently reconstructed the exact affine numerator as `C=3*C+2**prefix` at each exponent step, the unique image class `Y mod 4*3**m`, and the exact suffix source `Z=(2**E*Y-C)//3**m`, asserting divisibility before taking the quotient. The four observed tuples were `(ell,Q,r0,m,H,patterns,allowed-images)` = `(37,5,24,61,17,75,1)`, `(37,6,25,62,16,75,0)`, `(44,5,28,72,14,89,0)`, `(44,6,30,74,13,89,0)`. The unique nonempty case exactly reproduced `Y=837869714468704822697196175`, `Z=66814313152358533563542405119`, `Z mod 3=1`, `bitlength(Z)=96`, and suffix exponent sum `E=103`. This is a correctness replay of the **same 328 preselected patterns**, not a new or enlarged computational experiment. The zero-after-source-gate conclusion and its finite scope stand unchanged.
