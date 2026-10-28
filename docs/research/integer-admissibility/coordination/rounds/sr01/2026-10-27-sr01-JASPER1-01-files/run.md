# JASPER1/01 exact arithmetic preregistration — fixed mod-11 four-swap family

Date: 2026-10-27, America/Los_Angeles. Owner: JASPER1.
Target: (n,u,z)=(10456,6597,3859). Status: **preregistered before execution**.
Parent: [JASPER1/01](../2026-10-27-sr01-JASPER1-01-work.md); candidate J1, source file and arithmetic tests only.

## Domain and limits

Only the **16 predeclared** words W_S = (1110)^1369 followed by 2490 two-bit blocks, with block 10 replaced by 01 at any subset S of J={0,1,3,4}. No additional position, prime, row, word, start, height, length or branch may be explored by this run. This is a fixed-parameter exact integer arithmetic check of already derived formulas, **not** an exhaustive row/cycle census, trajectory search, E64 rebuild, native integer prefix expansion or rational phase enumeration.

Command: Python 3 standard library only, run verify_spectrum.py, no installation and no network. Expected operations: under 100 modular/power calculations on integers of at most 10,500 bits, exactly 16 subset cases, no search loops beyond these; CPU bound under one minute and output at most 3 KB. Any failing assertion is a STOP and a documented correction task, **not** a license to widen the probe. Program and output are to be preserved in this matching pair.

Exact inputs:
- r=1369, s=2490, n=4r+2s=10456, u=3r+s=6597, J=(0,1,3,4), D=2^n-3^u.
- P_Ur=19 sum_{k=0}^{r-1} 27^(r-1-k)16^k; P_Vs=4^s-3^s; P_W=3^s P_Ur +16^r P_Vs.
- Delta P_j=2^(4r+2j)*3^(s-1-j); P_S=P_W+sum_{j in S}Delta P_j.
- Tests D>0, D mod121 =55, P_W mod11 =6, four Delta mod11=(3,4,1,5), 16 residues surject Z/11, 1650*D<P_S<1651*D, 0<=max(P_S-P_W)<D/1,000,000; exact AGATE source bound x_empty in (1650.936778695,1650.936778696); 1000*D>2^n. Closed-form determinant walk test checks d_4r=-687238 and each modified midpoint remains negative. True-minimum argument remains analytic and is **not mechanically certified** by this check.

Success: retain exact assertion PASS, short JSON receipt of 16 scalar residues and peak root-shift numerator, without a new exclusion or independent review. Nonfiring/failure: keep the first failed assertion; do not cherry-pick a passing subfamily or infer that no full-D zero exists. If root bounds fail, restrict the construction's height/nonintegrality claims until repaired. If modular coverage fails, record the smaller supported subset and lose the saturation claim. All outcomes leave the ordinary-integer/root genealogy and full-D divisibility gates unpaid.

No Lean/Lake, paid service, expanded search, or imported basin/period floor.


## Execution outcome — 2026-10-27

Executed the preregistered source file **verify_spectrum.py** directly with Python **3.13.5**, Linux x86_64. Verified that the executed source's Git blob SHA is **ede4e9819b525546aae9a6a6aef90ed348100c03**, equal to the published repository blob; source SHA-256 **9d646f25696ef2e56705e4127f190ac24ee5d7ac3054eb294088b5802ab9699e**.

Command: python3 verify_spectrum.py (local copy of verified exact Git blob). Exit **0**, standard error **empty** (SHA-256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855). The exact stdout (1,023 bytes including terminal newline, SHA-256 **f2e6765a0e80fc7403d69b9a9fe9beb1bc3c6b4e5aa2b75c98862fd5a8c5461d**) is preserved in [stdout.json](stdout.json).

Result **PASS** for all 16 predeclared subsets. D bit length 10447; D mod 121=55; base numerator mod11=6; four changes mod11=(3,4,1,5); resulting residues cover exactly 0,...,10. The exact narrow rational-root bound, sixteen integer bracketing bounds, full determinant lower margin, and modified proper-prefix levels passed. No other word/row/prime was tested; the true-minimum proof and claims of novelty are **analytic**, not outputs of this checker.

No physical trajectory, parity-native integer root, 64-bit history, E64 rebuild, word census beyond the sixteen preregistered formulas, external job, or Lean check was executed. These passing author checks do not constitute independent semantic review or full-row exclusion.
