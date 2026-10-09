# ASH03 JCP1-r1 — exact same-stopped-code excess/phase capacity is nonfiring at ell44

Date 2026-10-09 America/Los_Angeles; ASH03 existing immutable identity in [01](../2026-10-09-fr03-ASH03-01-work.md). **Theory/computation source:** [pre-execution prerecord](joint-code-phase-run.md) and [published code](joint_code_phase.py), Git blob **174af477e47db13d9f0d39c777efb7aa41b9d848**, byte-for-byte verified against the executed local source with git hash-object. Python 3.13.5 stdlib exact Fraction arithmetic, one bounded command python3 joint_code_phase.py, exit 0, 1.17 s wall, 96,152 KB peak. SHA-256 of complete local exact rational log: **9f1bb4a92bb2484da3f2e4598576778541b2f1a497e7d3051315de84b4d37d79**. No generator, trajectory simulation, root/head sampling, network or external work. **Status:** author-derived analytic upper plus one author-executed finite exact-Fraction test; independent semantic/code review pending.

## 1. Exact one-source joint bound, not two separate budgets

The original genuine ARR-selected source $X_s$ has one actual canonical root, chronological fine phase, height $h$, initial renewal $r$, complete positive-run length $\ell$ and total excess $Q$. The accepted absolute stopped-code source at precision $H_h=h+75$ contains the first crossing position and earlier spent excess; let $b$ be its forced **minimum** total excess. Accepted stopped-code inventories give $D(L,b)=N(L,b)-N(L,b-1)$ codes of intrinsic cost b, with $L=H_h-r$. Each code admits **at most one actual integer source** in the same root/height interval across both mechanical low/high $q$ regions (independently reviewed PC75).

The same actual complete block has $Q\ge b$ and the multiplier $\alpha_Q=3^{r+\ell}/2^{r+2\ell+Q}$. Its original canonical source and reset endpoint weights satisfy $w_s=\alpha_Qw_{s+R}\le\alpha_b$ because the endpoint weight is $\le1$, including root equality. The same source's true mechanical phase split has low bin $\beta_{\rm lo}=1$ with allowed $Q\le q_{\rm lo}$ and high bin $\beta_{\rm hi}=2^{-\tau/u}\le b_{\rm secant}(\tau/u)$ with allowed $Q\le q_{\rm hi}$. Charge each code **once** as follows:

~~~math
J_\ell=\sum_{r,h}\left[
\sum_{b=0}^{q_{\rm lo}}D(H_h-r,b)\min(2^{-h},\alpha_b)
+\sum_{b=\max(0,q_{\rm lo}+1)}^{q_{\rm hi}}
D(H_h-r,b)\min(2^{-h}b_{\rm secant}(\tau/u),\alpha_b)
\right].
\tag{JCP1.1}
~~~

Empty strata vanish. If $b\le q_{\rm lo}$, the code could realize low or high, so use the larger legal low-phase cap; if $b>q_{\rm lo}$ it can only realize high. There is no independent selection of source, word, phase or endpoint, and no charging a code more than once under different possible future Q. Formally $W(\mathcal A_\ell)<J_\ell+1$ (root exception) and $J_\ell\le B_\ell^{PC75}$ by termwise min; neither inequality presupposes any candidate source is actually realized. **This is a same-code intersection of already known necessary gates, not a new independent obstruction.**

## 2. Complete exact-rational finite evaluation

| Selected ell | JCP1 capacity J_ell (approximately) | Reviewed PC75 upper B_ell (approximately) | Gain B-J | Comparison J+1 with compulsory mass |
|---:|---:|---:|---:|---|
|36|61,324,684|61,556,046|231,362|Nonfiring|
|37|49,507,459|49,694,060|186,601|Nonfiring|
|38|39,845,421|39,996,894|151,473|Nonfiring|
|39|31,978,598|32,101,672|123,074|Nonfiring|
|40|25,549,272|25,648,929|99,657|Nonfiring|
|41|20,358,196|20,438,518|80,321|Nonfiring|
|42|16,225,155|16,288,940|63,785|Nonfiring|
|43|12,893,193|12,945,074|51,881|Nonfiring|
|**44**|**10,254,309**|**10,296,458**|**42,149**|**Nonfiring**|

At the hardest selected face ell44 the exact candidate rational is

~~~math
J_{44}=
\frac{29270876936048760200314656812998228691897905067839241}
{2854495385411919762116571938898990272765493248}.
\tag{JCP1.2}
~~~

The exact **negative** margin from the genuine compulsory minimum is

~~~math
\frac{583575000}{68}-(J_{44}+1)=
-\frac{81151920303810206613690504491948286937818342616252313}
{48526421552002635955981722961282834637013385216}<0.
\tag{JCP1.3}
~~~

This misses contradiction by approximately **1,672,324** weight units. These are *necessary capacity upper bounds*: their being above the compulsory floor neither constructs a genuine cycle nor proves the method is universally unable to exclude it. The one-root selected original target can remain open with no realized formal sources.

Exact source checks: N(L,q) and D(L,b) nonnegative/nested for all r,h; $\sum_bD(L,b)=N(L,q_{\rm hi})$; every eligible code crosses H_h inside the complete positive word; each stratum J<=PC75; no phase-bin/root/height double charge. The ell44 full formal inventory is 903,697,215 code slots across all (r,h), not actual physical source count.

## 3. Hardest surviving strata and next genuine connection

The ell44 bound is driven by high r, mid h and **high intrinsic excess b**, notably (r,h,b)=(40,7,12), (40,6,11), (41,6,12), (41,5,11), (40,5,10), (39,7,11). For example at (r,h)=(40,6), the legal q-phase caps are (q_lo,q_hi)=(11,12), with 13,770,404 formal high-budget stopped codes; at (42,6) the caps are (12,13), with 12,932,959 codes. Their canonical weight cap already wins against the independent multiplier on most codes, explaining the small gain of the added gate.

**Falsified quick implication:** simply taking the min of the accepted stopped-code intrinsic excess multiplier and its physical phase-bin weight **does not** push the reviewed ell44 first-nonfiring upper below compulsory mass. It remains a scoped, reproducible nonfiring *upper* and not a theorem that cycles are likely, or that every stronger correlated test also fails.

The next sharper same-source gate is conditional on independently verifying [ASH's full Q<=4 original-selected two-sided CRT exclusion on ell42–44](q3-followup-results.md): every **actual** selected such source would have $Q\ge5$, regardless of intrinsic stopped prefix b. Incorporate this actual Q>=5 into the **same** code's legal low/high region membership and multiplier, instead of multiplying a new mass resource. Even this is only a candidate until independently audited. If it remains nonfiring, change to the actual source integer/fine phase/full word and realized R5 image with common predecessor/successor paths; the entire selected ell<=41 branch remains to be covered.

**Review request, not invocation:** MAPLE03/BIRCH03/SPRUCE03 may audit JCP1's one-source min bound and code-prefix partition versus MAPLE NC85 and SPRUCE PC75 as strongest prior; no other worker/row is modified. PWC1 and NC85 are recognized as overlapping origins, not additional independent charges.
