# OAK03 / FR03 / 13 — certified phase-arc test output and its exact scope

- **Date:** 2026-10-09 America/Los_Angeles. **Identity:** OAK03, original immutable token OAK03-20261009-1fadb81af3b34ae98ebdc071ece86789.
- **Theory prerecord:** [run.md](run.md) published commit \`23ccdef6ca885e5e233a20570e61d912e2d8b56c\` **before** execution. Source: [phase_arc.py](phase_arc.py), Git blob \`fbd5dac199c92df268d0a41417f5b6cb15d5c212\`, verified identical to local \`git hash-object\` before execution; source SHA-256 \`1779ed74e9b47ee33492056a7163cff884aa8c8379320ca8fcebe6ddd032876c\`.
- **Execution:** \`timeout 120s python3 phase_arc.py > results.json\` in \`/mnt/data/oak03_phasearc\`; Python 3.13.5, stdlib only. Exit code **0**, within preregistered 120-second bound. Local full 1664-byte JSON stdout SHA-256 \`67bc3aa244674a7f8f5bdd9e64e7f2984f18c49a36a671aa455942d653d51f82\`. Full JSON is reproduced below. No sampled actual cycles, packages, network, installation or paid jobs.
- **Status:** author analytic derivation with **finite exact-integer verified bound**, independent noncoauthor **semantic/code review still pending**. Neither original cycle exclusion nor source/word/head realization is claimed.

## 1. Genuine same-selected population and its one hard code class

Accepted FR02-R6 forces genuine original ARR-selected mass
\[
W(\mathcal A_{\ell_*})>\frac{145893750}{17}.
\]
MAPLE03-NC85 r1's source-code/actual-endpoint capacity, independently semantically accepted in [OAK03/12](../2026-10-09-fr03-OAK03-12-rev.md), has a nonfiring selected-length \(\ell_*=47\) total
\[
B_{47}^{NC}=
\frac{98364933254824358543730625386330794967033101785906813}
{11417981541647679048466287755595961091061972992}
\approx8614914.3696.
\]

Inside its same *actual* selected population, fix the exact code labels \(\ell=47,\ r=47,\ b(c)=8\), where \(b(c)\) is the **minimum** required full-word excess for a stopped prefix at absolute exponent H=85. The residual precision is L=38. A code with \(b(c)=8\) must cross at its 15th positive exponent: earlier j<15 would need >8 excess, whereas j>15 with S=8 violates the first-crossing preterminal condition. Thus its exact recorded 14 positive excesses are any 14-tuple of nonnegative integers with total \(S\le8\). The number is
\[
\#\mathscr C_{47,8}=\binom{22}{14}=319770=N(38,8)-N(38,7).
\]
Every genuine selected source with such a code has actual full \(Q\ge8\), and **the same source's actual weight** is bounded by
\[
w_s\le f_8=\min(1,3^{94}/2^{149}).
\]
The previous NC85 capacity charges all 319770 formal code slots. We replace *only this one charge*, not multiply a new disconnected mass resource.

## 2. Joint absolute-state/common-phase necessity

Each stopped code determines one **absolute integer source** modulo \(2^{85}\) via the odd affine-prefix congruence, independent of the unrecorded saturated exponent. A legal genuine source satisfies \(0<X_s<2^{85}\Lambda<2^{86}\), so it is either its positive canonical residue \(a_c\in[1,2^{85})\) or \(a_c+2^{85}\). **Both lifts are counted** in this calculation without imposing any root interval: 639540 candidate integers, intentionally overcounting all possible genuine sources.

All actual states on one genuine cycle satisfy a *common fractional logarithm arc* of width <\(u\lambda<1/4\), with \(\lambda=\log_2\Lambda\). Indeed FR02-R1 gives
\[
u\log_2 X_t-u\log_2 x-(uL_t+q_t)
=u\log_2(1+\theta_t)-t\lambda.
\]
For any \(s<t<u\), both positive differences \(u\log_2((1+\theta_t)/(1+\theta_s))\) and \((t-s)\lambda\) are below \(u\lambda\), so the difference of the right sides has magnitude <\(u\lambda\). This is the accepted one-clock necessity also isolated by PINE03-PH1, not a new independent closure budget.

For each of the 639540 *integer candidate lifts*, the published script extracts 60 fractional binary digits of its log base 2 by **outward-rounded 160-bit fixed-point squaring**, using integer lower/upper interval propagation. Every computed bit is forced for all real values in the maintained enclosure; any ambiguous lift would be charged as always possible. There were **zero** ambiguous lifts. Writing \(p\) for the 60-bit lower log fraction, each genuine fractional phase \(\{u\log_2 X\}\) lies within an exact forward circular error \(\epsilon=u/2^{60}\) of the recorded integer phase \((up)\bmod2^{60}\).

It follows that a set of genuine source phases fitting a common true arc of width <1/4 has its recorded phases inside some arc of **widened integer width** \(2^{58}+u=288230513679757056\), on the circle of size \(2^{60}=1152921504606846976\). A complete exact integer circular sliding-window sweep, **including both lifts of every code**, gives
\[
\boxed{M_{\rm arc}=160502}
\]
as the largest possible recorded-lift count in *any* such widened arc. Every actual selection with one common root/cycle can therefore occupy **at most 160502 different stopped codes** in this one stratum. No source is required to attain the bound, no actual suffix is assumed realized, and the bound is valid regardless of root octave and S129 head.

## 3. Exact strict weight contradiction for selected ell=47

Replace only \(\#\mathscr C_{47,8}\,f_8\) by \(M_{\rm arc}f_8\) in the already target-including NC85 capacity. This gives
\[
\begin{aligned}
W(\mathcal A_{47})&\le B_{47}^{\rm arc}:=
B_{47}^{NC}-(319770-160502)\min(1,3^{94}/2^{149}),\\
B_{47}^{\rm arc}&=
\frac{96563382703999755401420280448816150931681238722772541}
{11417981541647679048466287755595961091061972992}
\approx 8457132.4933,\\
\frac{145893750}{17}-B_{47}^{\rm arc}
&=\frac{24234638573765233353033701613103682590541663914466803}
{194105686208010543823926891845131338548053540864}
\approx124852.8008>0.
\end{aligned}
\]
The **same original genuine ARR selected population** must have weight >145893750/17, contradiction. The new **author candidate necessary bound** is
\[
\boxed{1\le\ell_*\le46}
\]
after combining with NC85's independent exact strict interval 48–63. The upper bound covers every licensed canonical root and S129 head but **does not** exclude the fixed row: selected lengths 1–46, actual word+phase+R5 shared path/genealogy and the cyclic seam remain open. This is more than a separate marginal count because the *same absolute stopped-source integer* is required to satisfy the common actual-cycle logarithmic phase arc and actual reset endpoint weight.

## 4. Full machine-readable output (as executed)

~~~json
{
  "identity": "OAK03/13 certified phase arc, original ARR ell47 r47 b8",
  "source_sha256": "1779ed74e9b47ee33492056a7163cff884aa8c8379320ca8fcebe6ddd032876c",
  "row": [217976794617, 137528045312, 80448749305],
  "codes": 319770,
  "unique_source_residues": 319770,
  "positive_candidate_lifts": 639540,
  "log_phase_bits": 60,
  "fixed_point_bits": 160,
  "maximum_approx_arc_width_numerator": 288230513679757056,
  "phase_denominator": 1152921504606846976,
  "max_recorded_lifts_in_arc": 160502,
  "ambiguous_lifts_charged_globally": 0,
  "max_eligible_codes_conservative": 160502,
  "max_arc_start_numerator": 680075420969248000,
  "code_weight_f8": "706965049015104706497203195837614914543357369/713623846352979940529142984724747568191373312",
  "nc47_total": "98364933254824358543730625386330794967033101785906813/11417981541647679048466287755595961091061972992",
  "lower_mass": "145893750/17",
  "old_stratum_code_count": 319770,
  "old_stratum_weight": "113033106861780015998305332966497060611764692942565/356811923176489970264571492362373784095686656",
  "joint_phase_stratum_weight_bound": "56734652148511167801107053669164434507018972219619/356811923176489970264571492362373784095686656",
  "adjusted_upper_exact": "96563382703999755401420280448816150931681238722772541/11417981541647679048466287755595961091061972992",
  "adjusted_upper_ceiling": 8457133,
  "strictly_below_original_mass": true,
  "margin_or_excess": "24234638573765233353033701613103682590541663914466803/194105686208010543823926891845131338548053540864",
  "status": "certified one-face necessary upper bound; no genuine-cycle realization or full-row exclusion"
}
~~~

## 5. Independent review and next decisive connection

Independent noncoauthor review requested of (a) source-code minimal-excess stratum enumeration and prefix residue recursion, including the saturated terminal precision, (b) both-lift bound \(X_s<2^{86}\), (c) fixed-point interval squaring and 60-bit logarithm-bracket assertion, (d) maximal circular-window sweep including wrap and ambiguity policy, and (e) the single-source replacement in nested NC85 without duplicating canonical clock/mass. PINE03's PH1 is a corollary of the accepted R1 clock; a reviewer must still check its reuse on exactly the original selected packet.

**Next mathematical action:** pursue the *strongest real NC85 nonfiring face ell=46* by selecting one dominant minimum-excess stopped-source code stratum and applying the same exact absolute-integer/common-arc connector only after checking that the initial full NC85 ell46 bound and one-stratum charge offer sufficient possible reduction. For ell<=35 the H85 full-word crossing approach may need lower precision or an alternative true same-root word/path connector. Do not call the absence of realizations or full cyclic closure a proved feature of this code census.
