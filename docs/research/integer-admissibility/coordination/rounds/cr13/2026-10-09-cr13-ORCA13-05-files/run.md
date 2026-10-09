# ORCA13 / CR13 / 05 — absorbing-Mersenne construction probe prerecord

- **Owner:** ORCA13, immutable claim `ORCA13-20261009-7Z4K1P8D6R3M9Q2N`. Active resumed invocation. Date 2026-10-09 America/Los_Angeles.
- **Hypothesis/predicate:** A fixed-row (a=3,Q=7,R=1) legal binary-quotient word can simultaneously have (a) exact weight (k) and canonical backlog, (b) high global length-(s_g) factor diversity, (c) short distinct past factors at the two designated low-height boundary blocks, (d) positive rational cyclic roots in the permitted physical window and (e) a nonempty one-root two-sided local odd-integer CRT cylinder, with **nonzero** global closing defect. Experiment probes finite nonemptiness and falsifies candidate block rules; it cannot establish asymptotic existence, genuine integer cycle, or generic exclusion.
- **Row generator/domain:** (20\le m\le5000), (u=6m, k=\lfloor\beta m\rfloor+1, \beta=2(\log_2 3-1)), retain at most three nearcritical upper candidates with (0<k-\beta m<1/m). For each verify (n=u+3k, 0<3k<u, D=2^n-3^u>0, 7\mid D) with exact integers. No prime-D family is assumed or sought. Prefer rows (u\ge300); if no qualifying rows in this bounded domain, report absence and use fixed (u=6m) examples as calibration with labels.
- **Fixed-weight randomized block generator:** (B=\lceil (\ln u)^3\rceil), partition length (u) into blocks with lengths in ([B,2B]) when feasible, quotas (k_i^0=\lfloor kt_i/u\rfloor-\lfloor kt_{i-1}/u\rfloor); first quota decreased, final quota increased by (h=\lfloor(k/u)B/4\rfloor). Sample blocks uniformly among exact-quota bit strings with deterministic seed. Canonical rotation at maximum of centered prefix deviation. Enumerate at most **64** sampled words per retained row, stop at first passing all checks or record strongest survivor/falsifier.
- **Checks:** actual binary weight/quotas and gap gcd 3, canonical (H\ge0), (D\bmod7=0); (s_g=\lceil12\ln u\rceil) distinct cyclic length-(s_g) factors; (s_b=\lceil(7/4)\ln u\rceil) distinct cyclic **past** factors ending at boundary-original first/last blocks; interior physical (H\ge h/2-1) (if false record first violation); same word's full rooted numerator (\rho), rational (M=\rho_{\rm mech}/D), exact ending residue and root bounds. Test prefix/suffix cylinder of length (d=\min(3,\lfloor(\ln u)/10\rfloor)) with CRT modulus (2^{E_d+1}3^{d+1}), using exact integer arithmetic, and report number of roots in ([M/4,M/2]), actual local integer/parity checks, `rho-Dx` for first candidate.
- **Tools/command:** Python 3 stdlib only, deterministic `random.Random(130513)`, `python3 check.py` from owned optional files directory; bounded source preserved as `check.py`. No installation, network, external execution, paid calls or large search. At most 3*64=192 sampled words, length at most 30,000 and 5,000 row-candidate scans; at most 60 seconds. Use exact integer floor inequalities when checking D and endpoint; floating logs only choose candidate m/s lengths, disclosed as calibration.
- **Decision branches:** whole-word success in this finite relaxation -> candidate construction corroboration, not endpoint success; root cylinder empty -> exact row/window obstruction to present generator, not global proof; low-band factor duplicate -> smallest offending phases/window and route redesign; high-bound interior failure -> first violating prefix and repair. All negative and positive checks preserved. Do not condition the root domain on endpoint attainment.
- **Status:** preregistered; no experiment executed when written.


## First completed finite calibration (2026-10-09)

Python 3.13.5, stdlib, seed 130513; \`python3 check.py\` returned in 0.058 seconds. Source checksum SHA256 \`66f26cea4ebdaaec7a1f0c6dd07c1c61aac5ed69c51deb9d31084737d8695805\`. Exactly one retained upper-nearcritical row with \(m\ge200\) appeared for \(20\le m\le5000\): \((m,k,u,n,a)=(306,358,1836,2910,3)\), \(D>0\), \(7\mid D\), \(\eta\approx0.008848675957\); \(B=425,h=20\), 4 blocks, global \(s_g=91\), boundary \(s_b=14\). All 64 sampled exact-weight words had distinct **global** length-91 factors; 63 retained the stated canonical interior-height corridor; **none** had distinct boundary length-14 past factors. A representative has \(H_{\max}=30\), interior minimum \(16\), duplicated boundary window starts \(10,19\), and \(\lfloor M\rfloor=72058\). The exact full numerator residue was nonzero, so this candidate has no integer cyclic endpoint. At this sole row the preregistered \(d=\min(3,\lfloor\ln u/10\rfloor)=0\), hence **no finite root-cylinder test ran**; empty initial arms output is not evidence of an empty CRT class. The asymptotic boundary-language promise is untested at its true scale; finite non-firing is a meaningful limitation.

### Supplemental prerecord, *before* a finite CRT correction run

On precisely the same deterministic first sample of the above row, calculate the single selected length-\(d=2\) forward and backward congruence cylinder and its integer roots in the exact interval \([M/4,M/2]\), verify positive odd two-step local histories from the same \(x\), and record \(\rho-Dx\) exactly for the first representative (or prove the interval empty). This repairs the original vacuous \(d=0\) diagnostic only. Command: standard-library deterministic replay of seed 130513 first sample and the already preregistered CRT predicate with \(d=2\). No added rows, random words, broader search or paid jobs; <30 seconds, one big-integer numerator evaluation. Preserve positive and negative findings.


## Supplemental \(d=2\) CRT calibration outcome (completed)

On exactly the first seed-130513 sample \((u,n,k,a)=(1836,2910,358,3)\), its canonical rotation is 11 and \(H_{\max}=30\). Using the stated \(\rho(e)\), \(D=2^{2910}-3^{1836}\), and \(M=\rho_{\rm mech}/D\), the interval \([M/4,M/2]\cap\mathbb Z\) is **[18015,36029]**. The first two prefix and last two suffix exponent congruences give

~~~math
x\equiv7\pmod{72},\quad 250\text{ integer representatives in the interval}.
~~~

The first is \(x=18079\); the exact positive odd forward states at lengths \(0,1,2\) are \((18079,27119,40679)\), and the exact backward integer states at lengths \(0,1,2\) are \((18079,96421,514245)\). The exact defect is

~~~math
\mathfrak d(e,18079)
=\sum_{t=0}^{1835}2^{t+3\sum_{i<t}b_i}3^{1835-t}
-18079(2^{2910}-3^{1836})<0,\quad
|\mathfrak d|\text{ has 2917 binary bits},
~~~

with \(b\) the uniquely reproducible first generated/rotated seed-130513 word. It is nonzero. **Important guard failure:** \(514245\) is divisible by \(3\): the two-step backward boundary has no asserted predecessor beyond its oldest retained state. This experiment verifies only two positive odd *local* histories, not the theorem's stronger guarded nondivisibility claim. It is also missing the finite short boundary factor test and is **not** an all-observation AB1 witness.

### Additional prerecord — backward predecessor guard, before execution

On the **same single first sample**, \(d=2\) forward steps and **three** backward steps (one additional predecessor guard), calculate the exact \(2^{E_2+1}3^3\)-CRT cylinder in \([M/4,M/2]\), take its first positive representative, and verify all states at \(-2,\ldots,2\) are odd, positive, **not divisible by three**, and have pairwise distinct values. Report precise root/modulus, number of candidates and exact nonzero defect; report failure if any. Python 3 stdlib exact arithmetic, same seed/code, no new sample/row, <30 seconds; results appended after execution.


### Supplemental prerecord — *actual* finite R4 band test, before execution

The boundary-short test is deliberately stronger than required on a finite word: a pair of repeated 14-bit past factors need not occur in the same low-height population or at that population's exact \(s_h\). On **only the same first seed-130513 \(m=306,k=358,u=1836\) word** (no new random samples), calculate every physical canonical height \(L_t=\lfloor tn/u\rfloor-E_t\), and for each \(0\le h\le L_{\max}\) calculate the exact integer depth \(s_h=\min\{s\ge1:3^sD\ge2^{h+1}\rho_{\rm mech}\}\). At all phases \(t\) with \(L_t\le h\), check whether their cyclic *past* length-\(s_h\) factors are distinct, and record the **first violating height and phase pair** if any. Also report the maximum height and min/max \(s_h\). Python 3 stdlib, seed 130513, one word, at most \(L_{\max}+1<500\) depths and fewer than 500000 window/phase comparisons; bounded under 30s. This is an extra same-word falsifier test, not a new numerical search or a claim of integer endpoint attainment.


## Exact first-word all-height test (completed)

On the seed-130513 first sample \((u,n,a,k)=(1836,2910,3,358)\), the canonical rotation is 11, \(H_{\max}=30\), physical \(L_{\max}=90\), and exact injection depths \(s_h\) range from \(11\) at \(h=0\) to \(68\) at \(h=90\). **90 of 91** actual TRA-S136/IAQH-R4 height-band factor-injection predicates pass. The **only failure** is \(h=8\): among 64 selected phases, \(s_8=16\) and the length-16 *past* factors at canonical phases \(15,24\) coincide (their window starts \(1835,8\)). This is a **precise remaining necessary-condition falsifier**, not an integer-cycle certificate. The earlier boundary-short failure by itself overstated the finite obstruction; the properly scoped predicate is much closer to passing.

### Additional prerecord — finite 64-word population for *the exact band predicate*, before execution

Replay **only the same 64 deterministic quota-compatible words** already sampled at \(m=306,k=358,u=1836,n=2910,a=3\), no new rows or random seed. For each compute canonical \(L_t\), exact \(s_h\) using \(3^{s_h}D\ge2^{h+1}\rho_{\rm mech}\), and verify all cyclic past factors are distinct among phases \(L_t\le h\) for **every** \(0\le h\le L_{\max}\); record the number passing, the first nonpass's precise \((h,s_h,t,t')\), and any passing word's exact \(D,\rho\bmod D,M\), first root's \(d=2\) forward/\(d+1=3\) backward CRT counts and local states. Compare its \(C_q\) and rotation-shadow lower bound on the same word. Python 3 stdlib, at most 64 words and 500 depth checks per word, deterministic source/seed, under 30 seconds. This is an explicit stronger-filter rerun **within** the previously declared finite row/sample population, not unlimited search; preserving a full-band pass would calibrate a method-class survivor but **not** prove asymptotic coverage or integer endpoint attainment.


### Additional prerecord — same-root local-jet aliases among the four exact-filter passers

Restrict to precisely the four passing indices \(\{2,38,39,41\}\) already found in the preregistered 64-word \(m=306\) sample. Compare the **same** first-two-exponent and last-three-exponent labels, the resulting \(2^{E_2+1}3^3\) CRT class, and the first root in \([M/4,M/2]\). For each, compute its exact \(\rho(e)\bmod D\), \(\mathfrak d(e,x)\), \(C_q\), and checks of the retained five actual integer local states, under the original fixed sample/word/root. Report any indistinguishable two-jet pair with distinct full endpoint residues or that no such pair exists. This checks whether the *full height-band factor-injection conclusions* plus the stated local jets can still admit different middle completions without globally reconstructing the endpoint; it is **not** an actual Collatz-cycle counterexample. Only four fixed words, Python 3 stdlib, exact integers, <30s; no new random draws or parameter searches. Preserve the smallest pair and all negatives.


## Completed preregistered guarded and all-band reruns (2026-10-09)

Python 3.13.5 standard library, deterministic seed 130513, exact bigint arithmetic, no packages/network/external compute. The complete 64-word generator and exact-height-band check, including the guarded CRT, are preserved in [check.py](check.py) (Git blob 85c32961a0273ca8395f66680e4be7804b3c6b4d). Run with Python 3; no experiment exceeded its prerecord.

**Guarded sample #0:** On the same first word, first two forward and last *three* backward exponent constraints give x congruent to 7 mod 216, exactly 83 integer candidates in the licensed interval [18015,36029]. The least is x=18151 with the same-word observed odd integer states at phases -2,-1,0,1,2 equal to (516293,96805,18151,27227,40841). All five are positive, distinct and nonzero modulo 3; the oldest backward state is now guarded by an actual earlier odd predecessor. The exact defect rho(e)-18151D is negative with 2917 binary bits. Sample #0 is **not** an all-band survivor because of its h=8 past-factor violation.

**Exact actual R4/TRA-S136 height bands (same original 64-word sample):** At each h=0,...,Lmax, use exact s_h=min{s>=1:3^s D>=2^(h+1) rho_mech} and test distinct cyclic length-s_h *past* factors at precisely the phases with physical L_t<=h. **Four words pass every band: indices 2, 38, 39, 41.** The other 60 each have at least one failure. Sample #0 fails exactly h=8, s_h=16, at selected phases 15 and 24. These are checks of the *necessary factor-injection conclusion*, not actual integer-state injection or global cyclic closure.

**First full-band survivor #2:**
- (u,n,k,a)=(1836,2910,358,3); Q=C=7 and R=1; full D composite, divisible by 7.
- Canonical rotation 53, Hmax=26, physical Lmax=78, Cq=584, distinct global cyclic length-91 factors; exact gcd a=3 and primitive e=1+3b.
- Canonical b SHA256: a0f94d16a52bbfb5ecd51d1040685c70d67313f100472d6cd4ae221fb9ae4863
- Numerator is nonzero modulo full D; numerator-residue SHA256: b7431db538439b2273f023d134731ca8910d772451ea8d37d3bc5c5e7f5be2e6.
- Ordinary mechanical M=floor 72058 plus fractional part. CRT x=7 mod 216 has 83 roots in [18015,36029]; least x=18151. Retained observed local integer states in phase order -2,-1,0,1,2 are (516293,96805,18151,27227,40841); corresponding physical L=(4,2,0,0,1). All observed physical caps y_t<2^(L_t+1)M pass.
- Exact global defect at x=18151 is negative and has 2917 bits; magnitude SHA256: 9a904cd853152f8b8152aef4af3b2a5116672201c04afe8a87fa4f0cd8f6045b.

**Four-witness same-root boundary comparison, as preregistered:**

| Sample | First 2 / last 3 exponents | CRT class mod 216 | Least root | Cq | SHA256 of exact rho mod D |
|---|---|---|---|---|---|
| 2 | (1,1)/(1,4,4) | 7 | 18151 | 584 | b7431db538439b2273f023d134731ca8910d772451ea8d37d3bc5c5e7f5be2e6 |
| 38 | (1,1)/(1,1,4) | 199 | 18127 | 570 | 3650816c201eaf6d7f91255a704d132fb24b635d2491e3f323bdc84dc21a1930 |
| 39 | (1,1)/(1,4,4) | 7 | 18151 | 586 | 64fc4820ca72b5f625e24b5b57d44c42cd389400a8ef37b6e88936f45067f376 |
| 41 | (1,1)/(1,4,4) | 7 | 18151 | 596 | ab0b88035935110273d9aa90add56c7797a9ee56edf71f6771c6fc80f3bcb079 |

Indices **2,39,41** share the same forward-2 and backward-3 exact exponent labels, exact CRT root x=18151, and exactly the same five local integer states; each passes *every* actual past-factor height-band test, but their numerators have three distinct **nonzero full-D** residues. This is a finite, same-root boundary/middle ambiguity; the full exact completion does not match the observed jets, and these are NOT actual positive integer cycles. Sample 38 is a separate-boundary control and does not share that root.

The finite u=1836 profiles are below the genuine target basin K=2^71: this is calibration of the construction, NOT a cycle-scale survivor. The AB1–AB2 author proofs supply a separate asymptotic nonemptiness argument subject to independent review; finite pass counts do not prove an asymptotic frequency among genuine integer cycles.

**Discriminator:** every named necessary factor-language conclusion plus positive odd local history does not force full middle integer genealogy or distinguished endpoint equality. A true single-zero exclusion requires an independently licensed zero-specific completion/obstruction, not another residue-distance budget. No additional numerical runs are authorized by this record.

The four-witness same-root comparison is also preserved as [compare_jets.py](compare_jets.py), GitHub blob a4b94c5a1597252752194ef8862589ad8a5d5e4f. Execute from this files directory with Python 3; it imports check.py and reproduces the three-root-alias conclusions with exact modular integers.
