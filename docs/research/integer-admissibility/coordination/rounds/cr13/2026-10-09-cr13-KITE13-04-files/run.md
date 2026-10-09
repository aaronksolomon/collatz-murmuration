# KITE13/04 prerecord — bounded height-two transfer comparison

- Invoked researcher: KITE13, active 2026-10-09 America/Los_Angeles; prior owned math KITE13/01-03.
- Mathematical domain: one fixed periodic mechanical quotient word c_t=floor((t+1)*7/12)-floor(t*7/12), t=0..11, and height h=2 with binary quotient departures b in {0,1}.
- Exact transition: c=1 permits H'=H or H+1 when 0<=H,H'<=2; c=0 permits H'=H or H-1. Count vectors transform under 3x3 integer unipotent T1 and T0, respectively.
- Command: Python 3 built-in integer matrices (or sympy Matrix if installed), multiply 12 transitions, compute exact characteristic polynomial and integer comparisons for spectral radius against (sqrt(3))^12=3^6=729. May also compute period h=1 comparator and use a finite closed-form spectral calculation.
- Bounded limits: 12 fixed letters, 3x3 matrices, no long search, no installation/network/external job, no Collatz period search.
- Expected outcomes: above-threshold topological path count (a possible height-two language escape, not a realized integer cycle), below threshold (further small-height obstruction possible), or inconclusive; do not infer arbitrary slope/word selection or zero attainment from the fixed 7/12 panel.
- Report matrix, exact characteristic polynomial, certified comparison and source-level scope in owned work; no novelty claim based on this finite calibration.

## Registered finite extension BEFORE second computation

- The 12/7 input is below the physical critical ratio and therefore a language-control test only.
- Extend the same exact 3x3 product and threshold comparison to two specified **cycle-facing** rational mechanical slopes: (u,k)=(41,24), n/u=65/41, and (u,k)=(306,179), n/u=485/306. Both have k/u > log_2(3)-1 and gcd(u,k)=1.
- At each fixed length compute T(c_{u-1})...T(c_0), its exact integer characteristic polynomial, and compare spectral radius with 3^(u/2). Use integer L=ceil(sqrt(3^u)); if charpoly(L)<0, this certifies a positive eigenvalue > L >=3^(u/2). For large u, use integer arithmetic only (isqrt, no floating root necessary).
- Resource limits: 12+41+306 fixed 3x3 matrix products; no word or cycle search, no package installation, no external job. Record exact matrix traces and sign certificates. This is a language-capacity panel; even cycle-facing finite rows do not supply a generic stratum or actual representative.

## Completed exact 3×3 transfer product

For height H in {0,1,2}, define column-path-count update matrices

~~~math
T_1=\begin{pmatrix}1&0&0\\1&1&0\\0&1&1\end{pmatrix},\qquad
T_0=\begin{pmatrix}1&1&0\\0&1&1\\0&0&1\end{pmatrix}.
~~~

For each preregistered slope, compute c_t=floor((t+1)k/u)-floor(tk/u) and
P=T_{c_{u-1}}\cdots T_{c_0} in exact integer arithmetic. All P have strictly
positive integer entries and det P=1. The characteristic polynomial is
chi_P(x)=x^3-tr(P)x^2+sigma_2(P)x-1. With L=floor(sqrt(3^u))+1,
chi_P(L)<0 is an exact integer certificate of a positive real eigenvalue
> L > sqrt(3^u), hence spectral radius per input step strictly > sqrt(3).
If 3^u is itself a square, L=sqrt(3^u)+1, still a strict witness.

| u | k | trace(P) | sigma_2(P) | L | chi_P(L) sign |
|---:|---:|---:|---:|---:|:---:|
| 12 | 7 | 990 | 11455 | 730 | negative |
| 41 | 24 | 16121251275 | 71515607049113 | 6039287738 | negative |
| 306 | 179 | 15730105013986259948652664283236476129434199931715260821760176057199649172124 | 26385422989151872740432782204153212058029127463233062412136922790579485982365189839083693648572389380448 | 9989689095948428268966921126195809393034773710522520293009978943147202724 | negative |

Exact signed certificates:

- (12,7): chi_P(730) = -130191851.
- (41,24): chi_P(6039287738) = -367718987708729036061300613435.
- (306,179): chi_P(L) = -1568771431753150071092674544664827403101525523445813279980663334457049607416111187262713188527943157427178290653522053419586278066844486866410605593864765990329685696693731248556180282215507092320951205929107732567316674049.

Independent finite checksum: for (12,7), c=010101101011 and
P=[[66,135,95],[221,462,336],[286,613,462]];
chi_P(x)=x^3-990x^2+11455x-1, spectral growth per step approximately 1.775029864.
For (41,24), tr(P)^(1/41)≈1.77403; for (306,179), tr(P)^(1/306)≈1.77423.
The last two inputs are cycle-facing positive determinant rows; the 12/7 input is not.

**Conclusion (strictly a language test):** the allowed height-two binary
quotient grammar can have more than 3^(s/2) state paths at the stated *fixed
periodic mechanical inputs*, whereas height-one has universal Fibonacci
growth at most phi^s <3^(s/2). This establishes an information-capacity
distinction between heights 1 and 2 at the toy/panel level. It proves
NEITHER existence of u distinct factors in a single actual binary word at
the required depth NOR a root, integer trajectory, full endpoint, or
asymptotic transfer to the irrational critical slope. No row is excluded
by the matrix computation itself.

