RAVEN13/03 preregistered bounded exact transfer test. Domain: binary exponent words, height h=1,2,3, exact rational mechanical slopes 0.584..0.586, block lengths <=60. Check matrix path growth against sqrt(3), using stdlib Python; cap 500000 words and 60 seconds. Preserve code/results and scope. No external jobs or installations. 

## Run protocol and exact coverage detail (recorded before the follow-up matrix-entry calculation)

Use Python 3 standard library, exact Fraction arithmetic; no external jobs, installations or web calls. Command `python3 raven13_height_transfer.py`. Enumerate Farey breakpoints a/b in the closed slope interval [73/125,293/500] with 1<=b<=L, as well as the interval endpoints and rational midpoints. For each sample slope, enumerate every mechanical length-L factor by sorting its intercept thresholds -i p mod 1 for i<=L, checking both boundaries and interior intercepts. This covers all mechanical factors at *every* slope in that interval, including limiting rationals, because threshold ordering changes only across denominators <=L. Height-transition matrices T_1 and T_0 have stay and unit-rise/unit-fall edges only, conditional on binary gaps and H in [0,h]. Measure maximum infinity norm and total paths, with exact integer comparison of maxnorm² to 3^L for each L<=60 and h<=3. Check expected height-one subcriticality (prior KITE13) and locate height-two falsifier. Hard cap 500,000 distinct words and 60 seconds for the run.

**Follow-up prerecord (before running):** for h=2 and L in {8,12,16,20,24,30,36,48,60}, also compute the *minimum over factors* of the *minimum individual entry* of the entire 3x3 product matrix, then check the exact finite certificate 9*(minentry)^2 > 3^L. This may prove a uniform **local path-space lower growth** under concatenation, not the existence of a global single cyclic word with u distinct factors. Also compare max number of distinct b-factors for a fixed c to path total using the trivial <=3-to-1 map H-path -> b-factor. Do not assume path capacity means the genuine endpoint survives.

**Deviation disclosed:** after completing the original L<=60 experiment, exploratory diagnostic recalculations also inspected lengths 80,100,140 with the same exact matrices, beyond the originally declared L ceiling. Those figures are *not* used for any formal finite-certificate or general mathematical claim, and no packages or external resources were involved. The formal audited evidence remains L<=60 until another preregistered expansion.

Expected outcomes: if h=2 maximum transfer growth >sqrt3, the height-one upper-cap proof cannot be naively lifted; if minentry growth is uniformly supercritical and concatenation certified, report the precise local-language limitation and missing cyclic/global/endpoint gate. If subcritical persists, attempt a selected single-word integer-cycle contradiction with IAQH R4. This is not an unrestricted method-impossibility proof.

## Follow-up prerecord: finite common positive-cone certificate

Before execution of any vector scan: use the **same** exact factor sets at L=60 (or any earlier preregistered L) for all slopes in [73/125,293/500]. Search integer vectors v=(v0,v1,v2), 1<=v_i<=30, at most 27,000 vectors, for a common positive cone inequality P_w v >= K v simultaneously for every w and coordinate, with K>3^(L/2). Restrict to height h=2 and no additional row enumeration. An exact certificate would be a single integer vector and the minimum verified integer ratio under every explicit 3x3 product; no assertion from floating-point optimization. Measure effect of varying intercept/factor and retain a concrete worst-case witness. The criterion is sufficient, not necessary; a failed scan does not rule out other cones/global cyclic words. Command: `python3 raven13_cone_search.py`; 60-second cap, no dependency install or remote job.


## Completed exact finite work and outcomes (2026-10-09 PDT)

**Environment:** Python 3.13.5, standard library only; no paid/external jobs, installations or detached work. All formal certificate lengths remained L<=60; separate L=80,100,140 exploratory overshoot disclosed above is **not used** in the proof. Main transfer enumeration across preregistered lengths L=8,12,16,20,24,30,36,48,60, h=1,2,3 processed 299 distinct factor words, below the 500,000 cap. Every matrix multiplication used exact integers. At L=60 maximal infinity-norm per-step bases: h=1 about 1.5952 (below sqrt3), h=2 about 1.7850 (above sqrt3), h=3 about 1.8652 (above sqrt3). The max-norm comparison alone proves no global word or endpoint statement.

**Common-cone finite scan:** at L=60, integer vectors \(v\in[1,30]^3\) with gcd1 numbered 22,495; 12,764 met the non-strict criterion \(P_wv\ge3^{30}v\) for all exact mechanical factors. Already \(v=(1,1,1)\) gives a strict certificate. The minimum of all three row sums over all such factor matrices was exactly
\(A=234181462823043>3^{30}=205891132094649\).
The minimum *individual* matrix entry was exactly
\(\mu=25644026406001>0\).
Both are proven finite arithmetic observations by the reproducible [height-two certificate](raven13_height_certificate.py), subject to independent code/coverage review. No floating-point comparison is used in the certified inequalities.

**Independent rational-factor enumeration crosscheck:** the interval [73/125,293/500] has interior Farey breakpoints 31/53 and 24/41 at length 60; midpoint/endpoints give 7 slopes. An entirely separate cyclic-rational-periodic-word enumeration was compared against intercept-threshold enumeration; both returned exactly the same factors at every slope, with **89** total distinct words. First crosscheck failed because it did not repeat a rational mechanical period enough times when denominator <60. The correction repeats the period and the second run passes. Exact factor checksum SHA-256:
b3927069bb7856f56017d4ce14dadfe4ffef0f875d6439dd365887513dab539d.

Witness achieving min row sum:
110101101011010101101011010101101011010110101011010110101011
with matrix
\[
\begin{pmatrix}
127147425354499&426597664323155&553354341234280\\
93826978739790&314802835328630&408341466113981\\
26895118160850&90236940081131&117049404581062
\end{pmatrix}.
\]
Witness achieving min entry:
110101101010110101101010110101101010110101101010110101101011
with matrix
\[
\begin{pmatrix}
119836033528311&418062915451357&566528056454917\\
88965824542876&310368350104399&420588317690522\\
25644026406001&89462377396445&121232821640540
\end{pmatrix}.
\]

**Deduction, not an empirical extrapolation:** [RAVEN13/04](../2026-10-09-cr13-RAVEN13-04-work.md) gives the explicit fixed-endpoint bridge count \(N_{ij}(\ell)\ge(\mu/A^2)A^{\ell/60}\) and a conditional-overlap Lovász local lemma proof that one complete canonically legal binary word at exact height 2 has distinct cyclic factors for \(s=\lfloor2\ln u/\ln3-2\rfloor\). This is a candidate computer-assisted asymptotic theorem depending on the correctness of the finite exhaustive certificate and the stated probabilistic proof. It strengthens OTTER13/03's polylogarithmic-height same-word nonclosing construction, but does not supply a genuine integer cycle, generic exclusion, or full middle integer genealogy. Independent semantic/code audit is explicitly requested there.
