# OAK03 / FR03 / 12 — exact ell47 hard-source residue/height certificate

**Prerecord:** [run.md](run.md) committed first at \`34afc243143e0eaa1007a6691228115be2cb31dd\`. **Source:** [ell47_r47_b8.cpp](ell47_r47_b8.cpp), Git blob \`db1808fd6fff009438f10d767852d23c04df44c9\`, verified identical to compiled local \`git hash-object\`. SHA-256 \`d75e2ee51fd161b0143b0a6550df7adc05087e1872bc35723e498981f77f872d\`. **Raw output:** [results.txt](results.txt), SHA-256 \`82e86137a24ae9e35a94e6a2237a20e6ce75e4ae70578dfe5491dddcacbee45a\`. Environment local GCC C++17 O2, Python 3.13.5 Fraction postprocessing; no external job or installation. Executed after original prerecord/source publication. Exit zero.

## Exact finite H85 stratum

Enumerated every first-crossing H85 code of **minimum** excess \(b(c)=8\) at \((\ell,r)=(47,47)\). The accepted NC85 inventory predicts \(\Delta N(38,8)=N(38,8)-N(38,7)=319770\); program returned exactly 319770 codes in 1009242 recursive nodes. Every code's absolute source residue \(a(c)\bmod2^{85}\) is computed using its true initial exponent-one prefix and preterminal positive letters, inverting the odd power \(3^{r+j}\) modulo \(2^{85}\). No crossing exponent overshoot is assumed or enumerated as an independent source. The same code cannot support two physical sources inside any one root's global width-\(<2^{85}\) interval.

| Necessary source's minimum height (safe envelope) | Code count |
|---:|---:|
| 0 | 609 |
| 1 | 574 |
| 2 | 1,243 |
| 3 | 2,455 |
| 4 | 5,033 |
| 5 | 10,063 |
| 6 | 20,184 |
| 7 | 39,930 |
| 8 | 79,955 |
| 9 | 159,702 |
| possible near-\(2^{85}\) second lift | 0 |
| physically below allowed root min (discard) | 22 |
| **Total** | **319,770** |

The source residue fingerprint is \`0xe0e17ef72039271e\` (deterministic FNV-1a on low/high 64 bits). Every height count is an **upper possibility**, not proof of an actual fine phase, full word, reset endpoint, S129 head, or original selected membership.

## Coarse two-height rigor already closes ell47

Let \(f_8=\min(1,3^{94}/2^{149})=3^{94}/2^{149}\), with \(1/2<f_8<1\) by exact integer comparisons. NC85 counts these 319770 code slots within its ell47 original-population capacity as \(319770f_8\). All **actual** selected sources from those codes necessarily have their *own* weights bounded by \(f_8\) from their true next-reset blocks. Moreover a true source of canonical height zero must satisfy simultaneously
\[
2^{71}-2^{31}<X_s<2^{76}+2^{36},
\]
because \(x\in[2^{71}+3,2^{75})\), \(\Lambda<1+2^{-40}\), and the same true source has \(A_s<2^{h+1}\). Each H85 code fixes \(X_s\pmod{2^{85}}\), with possible lifts \(a\) or \(a+2^{85}\) only; the second can never have height zero. The above exhaustive interval count shows **at most 609** of the 319770 code slots could represent height-zero sources, on *any* licensed root/head. For every other code any actual source has height \(\ge1\) and hence canonical weight \(w_s<1/2\) (or is not physically realizable). Consequently the **one-source** replacement of this one NC85 component has the rigorous upper bound
\[
609f_8+\frac{319770-609}{2}
=160183.81744\ldots,
\]
instead of \(319770f_8=316786.23812\ldots\). This is a single-source *minimum* of two genuine necessary caps, not the product of independent phase/count capacities.

Using OAK03/11's separately verified **complete** NC85 capacity for every other \((r,b)\) slot,
\[
\begin{aligned}
B_{47}^{\rm new}
&\le B_{47}^{NC}-(319770-609)(f_8-\tfrac12)\\
&=\frac{96576849706091908658438737912525012016076157266998125}
 {11417981541647679048466287755595961091061972992}\\
&< 8\,458\,312
<\frac{145893750}{17}<W(\mathcal A_{47}).
\end{aligned}
\]
This directly contradicts the compulsory original ARR10/11 selected mass for \(\ell_*=47\) on **every licensed root/head**, if the genuine hypothetical cycle existed. Thus original selected \(\ell_*=47\) is impossible. All other selected lengths remain as in OAK03/11; we have not replaced their witnesses.

The full ten-height histogram improves the formal upper further to \(B_{47}^{\rm refined}<8\,301\,517\), but **the two-height certificate above alone suffices** and uses only the smallest auditable computed count (609), reducing reliance on a highly tuned phase-penalty.

## Adversarial audit and remaining domain

- Includes **all** 319770 stopped codes of minimum excess 8, not just sources in an arbitrarily chosen root octave. The root input range and height inequalities are global one-sided relaxations covering every licensed root and all sixteen S129 heads. It includes unrestricted positive letters and unknown terminal overshoots; no fixed-word suffix is assumed realizable.
- A code from the stratum may have actual total positive excess \(Q>8\); then the true reset-end ratio is at most \(f_8\), so the replacement remains valid. It cannot consume a second independent code slot by also occurring in Q=9.
- The source residue/hight bounds are necessary **for the same source** under the original selected packet's actual word and canonical phase field. No phase or word is freely reassigned after counting; failure to realize only makes capacity smaller. This is not a claim that the observed H85 residues occur on a cycle.
- **Scope of resulting restriction:** jointly with reviewed NC85 \(\ell_*\ge48\), any hypothetical genuine fixed-row cycle has original common selected length \(1\le\ell_*\le46\). The fixed row itself remains unexcluded; its \(1\le\ell_*\le32\) branch and all other true original ARR genealogy/root/phase/path conditions remain. No arbitrary positive run is bounded by 46.
- **Independent review pending for this new residue-height calculation and mathematical transfer.** Review should independently implement (or mechanically scrutinize) the stopped-code source residue numerator/inversion, b=8 *exact* code filter, source-lift partition, the 609 height-zero count, the root-uniform height-zero interval, and the one-slot replacement inequality. A noncoauthor audit is needed before declaring this fixed-row selected-length improvement accepted.
