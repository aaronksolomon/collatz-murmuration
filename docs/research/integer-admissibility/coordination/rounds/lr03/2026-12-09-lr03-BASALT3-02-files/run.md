# BASALT3/02 one-cut preregistration

2026-12-09, America/Los_Angeles. Current assignment [CPR1/07](../2026-12-09-lr03-CPR1-07-int.md) permits one still-eligible original-miss-25 forward cut, then the joint comparison or its precise failure.

## Selection before execution

Test whether an original high-phase rounded entrance can pass the finite prior forward gates to one actual odd cut. Scalar indices are the odd integers k=1021,...,8191, increasing. They are new after the three reported /01 controls. Let m=2^k-1, j=ceil(k log2(3/2)), and choose the original odd a in its mod24 class with a=1 mod3, 3^j a=3 mod8, 1≤a−3^k/2^j≤25. Keep only the exact high-phase inequality 2^(8(j+k)−7)≥3^(8k) and 3^(j+1)a=121 mod128. Let x=2^j a−1, y=3^k−1, z=3^j a−1, f=(3z+2)/4. Follow 16 actual shortcut steps from f, then at most 32 free halvings to the next odd cut. Stop the selection at the first candidate for which all observed states before the cut exceed m, and its exact spent product P times 1+1/t at that odd cut fits the conservative original remaining allowance
(1+1/m+2.66/z)/(C_F C_t),
where C_F=(1+1/x)(1−1/[3(z+1)]) and C_t=(1+1/m)/(1+1/y). At our high phase, z/m^(1+lambda*)>1.4, so this lower allowance is valid for every coefficient c in [1.9,2]. No inverse branch is reserved. Every intervening finite forward forecast is then also below this lower budget. The all-odd infinite forecast is only a necessary-condition screen.

Record the one cut's k,j,a,x,y,z,f,t, complete observed short trace, elapsed and remaining count formulas, exact products, residue moduli 7 and 455, and selection/failed-screen counts. Each candidate has at most 48 observed physical steps. At most 3586 scalar indices, 20 seconds CPU, 192 KiB output. Python 3.12, standard library. Stop after first eligible cut or exhaustion. A null result returns the missing forward record without selecting a new range. This is a fixed bounded selector for one record, with strong phase and prefix selection bias, and supplies no census or frequency claim. No complete parent witness is asserted.

Command from this artifact directory is `python3 select_cut.py > cut.json`, with a fresh output path. Script and result are owned evidence. No canonical evaluator change. A future replay of a completed full word must use the existing LR02 evaluator. The new calculation stops before the missing middle.

## Intended comparison

The row family is defined exactly by n=ceil(alpha u) and y/(x(3^u/2^n))=1+1/m+c m^(-1-lambda*) for c in [1.9,2], u sufficiently large for the recorded finite cut and first-hit suffix inventory. The pair (D,Q) and remainder cap use each such row's own exact multiplier. Forward t is a single known integer. The comparison must cover every native first-hit continuation to m at that same (D,Q) within its allowance. The 881→661→31 control must pass. Moduli 7 and455 are fixed before this comparison and must keep common exponents. Height tests retain the actual cap and prescribed endpoint. Published controls are reused at source; no rerun is required for intake.

## Execution receipt

The preregistered selector stopped at k=2843, j=1664 after 912 scalar indices. Of these, 115 passed the high-phase screen and 17 passed the residue/native-prefix screen; 16 then failed the final allowance. No observed-survival failure occurred. The selected word from f is 011111111110110100, ending at an odd t after 18 physical steps and 13 odd steps. The exact trace, products and residues appear in cut.json (69,505 bytes). The successful execution used approximately 0.095 CPU seconds.

The first execution selected the same record but hit Python's decimal-integer serialization limit. The sole execution repair was sys.set_int_max_str_digits(0); the identical domain, selection order, bounds and stopping rule were rerun. No second range or alternate miss was searched. Independent review subsequently replayed this one selected record exactly, including x to f and the terminal run m to y.

The row rule is made concrete in ../2026-12-09-lr03-BASALT3-02-work.md §2: the least u at least 10000 in the stated coefficient interval, with n=ceil(alpha u). Its digits remain unevaluated. All reported inequalities are uniform over that interval and retain each row's own remaining clock. The comparison is analytic; no complete long suffix is enumerated and no full-word native witness is claimed.

## Selected-record comparison check

After selecting k=2843, the comparison evaluates only this saved record. Exact fractions will bracket t times the remaining-cap excess, using numerator coefficients 133/50, 1387/500 and 3001/1000 over z. The middle coefficient is permitted only if the same record passes the exact stronger phase check 2^(16(j+k)-15)>=3^(16k), together with (3/2)^(15/16)>73/50. This tests whether the actual valuation J=v2(t+1) passes SPINEL3/02 equation (7), without advancing the trajectory or selecting another row or entrance. The upper coefficient follows from the analytic bound z/m^(1+lambda)<3001/2000 at k>=20. The singleton odd-height deduction uses that upper bound and Q>=5479. This is one deterministic audit of the saved record, at most 20 CPU seconds and 8 KiB output; no suffix enumeration. Command: python3 verify_cut.py cut.json. Exact rational decimal brackets are rounded outward with denominator 10^12.

## Decisive peer comparison and certificate check

SPINEL3/02 §§6–7, read at blob 39529f90b11f1fada96ac603e3e98704ba6d8774, supplies a stronger same-cut condition: t=13 mod16 forces the next physical letters100, with two compulsory halvings. The exact all-remaining-odds lower bound is t(C−1)>=3−4(2/3)^Q. Compare it with the existing uniform upper bound at Q>=5479; checking Q=10 suffices because the lower bound increases with Q. This uses the one saved t and its forced residue, not a new selection or a row census. The current verifier and its output remain preserved as the weaker passing check.

A separate verify_rejection.py reads the same cut.json, checks t mod16 and v2(3t+1), recomputes the exact upper-cap fraction, checks the Q=10 rational inequality and the original 881→661 control with one intervening halving, and emits a compact certificate. Domain: one saved cut and the mandatory exact positive control. Limit: 20 CPU seconds, 8 KiB output. Command: python3 verify_rejection.py cut.json. No missing suffix is enumerated or advanced; the universal correction inequality covers every continuation.

## Comparison outcome

Both exact comparison verifiers exited successfully. The preserved verify_cut output used 0.015383 CPU seconds and 1151 bytes; the rejection output used 0.004449 CPU seconds and 960 bytes. The one-halving forecast passed after the stronger phase estimate. The two compulsory halvings certified by t=13 mod16 then excluded every continuation with Q>=10 under the same upper allowance; all selected rows have Q>=5479. The positive control retained its actual valuation and passed with equality. The coupled singleton and rejection proof is BASALT3/02 §§4–6, following SPINEL3/02 §§6–7.

Artifacts: select_cut.py and cut.json preserve the selection; verify_cut.py and verification.json preserve the weaker tests; verify_rejection.py and rejection-verification.json preserve the decisive certificate. The transcript's decimal bounds are exact rational brackets. No full parent word or large inverse enumeration was produced. CPR1/07's one-comparison stop condition is met.
