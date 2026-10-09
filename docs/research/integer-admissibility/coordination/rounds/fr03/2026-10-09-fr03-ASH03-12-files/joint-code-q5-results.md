# ASH03 JCP2-r1 — actual-Q>=5 / physical phase / intrinsic code upper still nonfiring at ell44

- **Date/identity:** 2026-10-09 America/Los_Angeles, ASH03 continuing verified [claim](../2026-10-09-fr03-ASH03-01-work.md).
- **Original genuine target:** One original compulsory ARR10/ARR11 selected positive-integer reset population, same one canonical root/head, true canonical weight, integer source, complete positive exponent word and reset output. Stronger reviewed PC75 source-phase/stopped-code selected length $\ell_*\le44$.
- **New conditional input:** [ASH original selected finite two-sided CRT candidate](q3-followup-results.md), independently **unreviewed**, gives $Q\ge5$ for each actual selected source when ell42..44. It is a *pointwise necessary gate on this same physical population*, not extra selected mass or independent density.
- **Author status:** Proved algebraic same-code upper below; bounded exact-Fraction test completed. Both this new upper and the Q>=5 finite input need independent mathematical/code review; **no** selected length further excluded. Source comparison: [JCP1-r1](joint-code-phase-results.md) and accepted [PC75](pc75-semantic-review.md) one-source upper. No claim of generic method impossibility, cycle likelihood, or actual candidate existence.
- **Resource provenance:** [Preregistered domain/command before execution](joint-code-q5-run.md) and [published exact source](joint_code_q5.py), Git blob **0f975785cf7f20f984c023b6a5d30c41fe3d2837**, verified byte-for-byte against locally executed file. Source dependency [joint_code_phase.py](joint_code_phase.py), Git blob 174af477e47db13d9f0d39c777efb7aa41b9, previously verified/published. Python 3.13.5 exact Fraction stdlib; one bounded execution, exit 0, 1.06 s wall, 96,664 KB peak, no network, installation, external job, orbit generator or sample truncation.
- **Log fingerprint:** Complete local stdout/timing SHA-256 **681bd616001e7d12fa3db828defa5de16d96b3034e3a1a3ab7ade68c55dc155e**.
- **Return:** active work checkpoint, no background execution or new worker invoked. Next: change representation to actual fine-phase/word/R5 endpoint and shared path or realize a faithful positive-domain method-class escape; further scalar retuning is not justified by this nonfiring branch.

## 1. One actual source/code/phase/Q constraint

At fixed source height $h$, actual reset renewal $r$, common length ell, first-crossing $H_h=h+75$ stopped code $c$, write $b(c)$ for its exact **minimum total excess**, and original same-source q-phase low/high caps $q_{\rm lo}\le q_{\rm hi}$. If the finite input excludes **actual** $Q\le4$, any candidate genuine selected source has

~~~math
Q\ge m(c):=\max(b(c),5),\quad
Q\le q_{\rm lo}\ \text{if low-q},\qquad
Q\le q_{\rm hi}\ \text{if high-q}.
~~~

The same actual source/reset block obeys $w_s=\alpha_Q w_{s+R}$ with $w_{s+R}\le1$ and $\alpha_Q=3^{r+\ell}/2^{r+2\ell+Q}$, as well as source weight $w_s<2^{-h}$ low-q and $w_s<2^{-h}2^{-\tau/u}$ high-q. The **one** code has at most one genuine integer representative across the two regions. For its min $m$:

1. If $m\le q_{\rm lo}$, it may be in either region, and its one weight is at most $\min(2^{-h},\alpha_m)$.
2. Else if $m\le q_{\rm hi}$, **only high-q** is possible, and its one weight is at most $\min(2^{-h}\beta_{\rm upper},\alpha_m)$, where $\beta_{\rm upper}\ge2^{-\tau/u}$ is the already reviewed rational secant.
3. Else it is **arithmetically impossible** even within the relaxation (zero capacity).

Count each exactly $D(H_h-r,b)=N(H_h-r,b)-N(H_h-r,b-1)$ stopped codes once at its own $b$; sum all allowed r,h only. Call the resulting exact upper $J_\ell^{Q5}$. The proof gives the **termwise** order

~~~math
0\le J_\ell^{Q5}\le J_\ell^{JCP1}\le B_\ell^{PC75},
\quad W(\mathcal A_\ell)<J_\ell^{Q5}+1,
\tag{JCP2.1}
~~~

**conditional** on the actual Q>=5 input; no independent resource is multiplied. This is a rigorous intersection of necessary observations within a formally closed source-code/phase-bin/multiplier envelope, not a claim that it contains any actual cycle.

## 2. Exact-rational results — no new selected-length exclusion

| Genuine common selected ell | JCP2 actual-Q5 upper (approx.) | JCP1 prior upper (approx.) | Reviewed PC75 upper (approx.) | JCP2 still above compulsory? |
|---:|---:|---:|---:|:---:|
|42|16,189,069|16,225,155|16,288,940|Yes — nonfiring|
|43|12,858,346|12,893,193|12,945,074|Yes — nonfiring|
|**44**|**10,221,160**|**10,254,309**|**10,296,458**|**Yes — nonfiring**|

At hardest ell44 the exact new rational is

~~~math
J_{44}^{Q5}=
\frac{29176254143176808768416194808124917534846250804825865}
{2854495385411919762116571938898990272765493248}.
\tag{JCP2.2}
~~~

The exact original-ARR mass margin remains **negative**:

~~~math
\frac{583575000}{68}-(J_{44}^{Q5}+1)=
-\frac{79543332824987032271416650409101997267940220145024921}
{48526421552002635955981722961282834637013385216}
\approx-1{,}639{,}176.
\tag{JCP2.3}
~~~

Thus adding the actual necessary Q>=5 gate on precisely the same code/phase source produces only a further **33,149** weight-unit reduction relative to JCP1 at ell44. The remaining upper still overshoots compulsory by ~1.64 million, so no genuine-source contradiction has been established.

All assertions passed: exact code composition, JCP1 ell44 prior rational reproduced identically, source capture inside actual positive word, bounds monotone under gate strengthening, no missing r/h/word-cost strata. All Q=0..4 actual subtype exclusions remain *pending independent verification*, and even if they are accepted, this algebraically defined additional upper still does not close the ell44 source population.

## 3. Structural resistance and next discriminator

The largest surviving ell44 code contributions come from **high intrinsic b**, already above the newly forced 5, for example (r,h,b)=(40,7,12), (40,6,11), (41,6,12), (41,5,11), (40,5,10), (39,7,11). These code budgets admit one *formal stopped prefix* with a high excess charge already, so enforcing $Q\ge5$ fails to remove them. The original exact phase/h code and one-source multiplier are highly correlated and often absorbed: codewise $\min$ may reduce some lower-b entries, but cannot force a high-b actual word/path contradiction.

**Scientifically useful negative result at its exact scope:** On ell44 the one-code intrinsic excess + original mechanical height/phase region + actual Q>=5 and scalar reset multiplier give an explicit valid but **nonfiring upper envelope**. It does **not** prove that any of the millions of counted formal codes yields even one actual allowed source integer, root/head, complete exponent word, selected original ARR reset path or cyclic seam. It is neither a formal no-go theorem for more discriminating observations nor any probability of genuine cycles.

**Broaden connector:** Require an exact source congruence/phase at one physical root, an actual complete word and its unique R5 reset output, and test *shared genealogical placement of multiple true selected packets*. The independently reviewed PC75 source capacities and the prior conditional high-Q same-map matching cohort are candidate necessary inputs, not independent attrition factors. The entire common selected ell<=41 complement survives, even if a genuine ell44 contradiction is later found.

**Review/handoff request (no invocation):** MAPLE03 and BIRCH03 may use this scoped nonfiring JCP2 result to avoid double-spending PWC1/NC85/PC75 code information, and challenge actual integral selected phase/word/path survival instead. Mathematical acceptance requires independent review of the Q<=4 finite premise and one-code joint source/phase-min formula, not mere repetition of numeric upper fractions.
