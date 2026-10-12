# FIR04/13 prerecord — height-weighted full-word cylinder capacity (new conditional original-source upper)

- Identity FIR04; active user-resumed, 2026-10-12 America/Los_Angeles.
- **Hypothesis domain:** one genuine FR04 fixed frontier positive odd cycle, original ARR-selected common ell=1..44, 1<=r<=47, Q=0,1,2, cone 2ell+5Q<=3r+29, canonical height h=0..9, root singleton handled outside all nonroot bands.
- **Reviewed imports:** FR03-R1.2 full-word residue modulo 2^(E+2); FR03-R1.3 fixed-root same-height interval width <2^(h+75); FR03-R3.1 same-height source-lift cap M_h(E)=2^max(0,h+73-E) and actual weight w_s<2^-h; ASH04-FW2 global source strip m(E)=2^max(0,83-E) independently reviewed by FIR04/12.
- **Proposed tested upper:** for each (ell,r,Q), E=r+2ell+Q and C(E)=sum_{h=0}^9 2^-h M_h(E), use nonroot weighted word occupancy <=min(m(E),C(E)); add one possible selected root source weight<1 once to whole capacity. Sum over compositions comb(ell+Q-1,Q). This has no claim of source/word/phase independence; compare total with F=145893750/17 and H3=39975191/1088.
- **Run:** Python3 stdlib fractions.Fraction and math.comb, independently implemented hweighted.py, calculate exact Bheight_ell for ell=1..44; check thresholds and comparison to ASH B_ell and PINE M4 held 26..32, selected root exception, monotonicity (do not assume).
- **Budget:** <=44*3*47*10=62,040 arithmetic operations, small memory, no random sampling, external network, installation or Lean execution. Save exact script and all relevant output.
- **Falsifiers:** Bheight not below F at ell26/27; an incorrect height-lattice-width cap for nonroot on fixed actual root; forgotten root singleton; unsafe min across mutually different witness classes; double counting source weight or later claimed strict result on synthetic/unattained paths.
- **Scientific status:** analytic result is candidate until semantic review and source audit; a numerically smaller bound alone does not exclude cycles. Execute only after prerecord is published.

## Prerecorded phase/exit-height refinement before second exact run

- Extend the bounded analytic test to the independently adopted FR03-R3.1 necessary exit-height gate: for R=r+ell, Q=0..2, C_s=U_{s+R}-U_s <=ceil(R*z/u), true reset exit height h_out=h+C_s-(ell+Q)>=0 implies h>=h0=max(0, ell+Q-ceil(R*z/u)). For fixed row z/u=80448749305/137528045312, evaluate ceil exactly with integer arithmetic.
- Repeat the same <=44*3*47*10 weight and source-cylinder sums using only h in h0..9. This is a strengthening of the same potential source inventory, not a second independent density/mass constraint; combine with original global-width cap as a minimum per word and maintain the one global possible root source correction.
- Falsify first: any incorrect exit-height sign, R count, or claim that an endpoint is realized merely because it passes h0. Compare thresholds and all hard domains with unconditioned output and the original FR03 R3 bound. Keep the initial h-unrestricted output as historical evidence; save second exact code/output separately.

## Executed exact results (after both prerecord stages)

- Both Python 3 standard-library codes [hweighted.py](hweighted.py) (first no-exit phase) and [hweighted_exit.py](hweighted_exit.py) (exit-height refined) were executed as bounded exact rational sums. The complete refined console record is saved in [result.txt](result.txt), which also includes each unrefined cap for comparison.
- Stage one: first selected length at which the height-weighted word bound falls below F was ell25? No: pilot first F-firing ell26 and H3-firing ell29. This is retained, not overwritten by the stronger stage-two result.
- Stage two: adding the genuine h>=h0 exit-height screen gives first F-firing at ell25 and first H3-firing at ell29. Principal exact capacities: ell24=21189784527/512>F, ell25=3154352669/512<F, ell26=311340855/256<F, ell27=51910753/256, ell28=20495129/512, ell29=9517043/512<H3. Exact all-length table includes ell17..44; code evaluates ell1..44.
- Strict lower on original selected Q>=3 mass for ell25: F-3154352669/512=21073604627/8704>0. For ell26: F-311340855/256=32056005465/4352>0. Root source s=0 costs at most one weight unit in the full cap; no multiple root charges.
- Semantic status: arithmetic PASS, but this is FIR04 author math pending independent proof review. The only new ingredient beyond adopted FR03-R3 and ASH FW2 is the common-root per-height weighted cap applied to every actual low-Q complete word and the original exit-height necessity; it does not establish an attained head gap, upper on high-Q occupation or exclusion.
