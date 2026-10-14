# OTTER14/22 — source-slope test of the AB avoidance class

Preregistered 2026-10-13, same identity, graph and resource boundary as the preceding run records. All nine full-pair avoidance classes have been evaluated. Eight have exact positive-vector bounds below 7/4. The remaining AB class (avoid E0=211 at unit endpoints, and C1=121 at unit endpoints) has discovered unweighted radius 1.7586222311462045 and no tested bound below 7/4.

## New discriminator and retained source hypothesis

The adopted R2 word source has k exponent-two positions with 4/7 < k/u < 3/5; the unweighted graph bound discarded this hypothesis. Weight each allowed AB transition by w when the current exponent b is 2, and by 1 otherwise. For a length-u path the weight is exactly w^k. If A(w)v <= lambda v with v>0, then the number of paths with that composition is at most C lambda^u w^(-k).

Test only the fixed AB graph, at w in {3/4,4/5,7/8,15/16,1,16/15,8/7,5/4,4/3}. For each rational w compute the spectral radius for discovery, choose lambda=(ceil(10000*rho)+2)/10000, solve (lambda I-A(w))v=1 exactly with fractions, and verify positivity and the exact inequality. For w>=1 accept the uniform source-slope comparison only if lambda^7 < (7/4)^7*w^4; for w<1 only if lambda^5 < (7/4)^5*w^3. These are exact rational inequalities, not a floating-point assertion about an exponential rate.

At most nine weighted 20x20 matrices, one rational lambda candidate each. Use `python prime5_slope.py`, preserving code and every result in slope.json. No word/trajectory search, changed modulus, Lean, installations, internet or external jobs. If none passes, the full selection theorem remains unproved by this method and no further matrix expansion is planned in this invocation. If one passes, use its exact certificate together with the eight previous bounds to prove the fixed-composition word-count conclusion; handle finitely many exceptional event positions and nonattainment separately.

Status at publication: NOT RUN.
