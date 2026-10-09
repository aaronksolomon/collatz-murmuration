# FIR03/09 — exact H85 stopped-code/residue/canonical-weight audit on ell = 55, 56, 57

**Scientific status:** Author-controlled deterministic finite arithmetic certificates, **noncoauthor semantic and independent code review pending**. These are *candidates* excluding only the three original ARR10/ARR11-selected common lengths \(\ell_*=55,56,57\), not a fixed frontier row, an actual integer cycle, or all positive-run lengths.

**Published prerequisites and reproducibility:** [run.md](run.md) committed **before execution** at \`ba50ab442402b585463a8efecfe63316d8e2c81d\`; [C++17 exact source](enumerate.cpp), commit \`06b4074eef328d42d33ce4259b315e5af32ce91c\`, **Git blob \`39a36e9547a053697b693232e570657895976742\`** verified identical to the locally compiled source with git hash-object. Compile \`g++ -O2 -std=c++17 /mnt/data/fir03_ell55_57.cpp -o /mnt/data/fir03_ell55_57\` and run \`/usr/bin/timeout 90s /mnt/data/fir03_ell55_57\`. Output was preserved locally as \`/mnt/data/fir03_ell55_57_result.json\`; the *full scientific per-renewal data* follow in this permanent report. Exit 0.

## I. Genuine target transfer and exact upper resource

Accepted FR02 R1 and R6 give one **actual original compulsory ARR-selected source** at common \(\ell\) with height \(0\le h\le9\), renewal \(r\le47\), positive excess \(Q\ge0\), \(2\ell+5Q\le3r+29\) and one physical weight \(w_s=(\Lambda A_s)^{-1}\). From the *same integer/weight*, \(w_sX_s=x(1+\theta_s)/\Lambda\le x<2^{75}\). For its reviewed absolute first-H85 stopped code \((r,\sigma)\), the actual source belongs to the one residue \(a_{r,\sigma}\pmod{2^{85}}\); since \(X_s>0\), its least positive odd residue satisfies \(a_{r,\sigma}\le X_s\). Therefore
\[
w_s< \min(1,2^{75}/a_{r,\sigma})
\le 2^{-20}\min\left(2^{20},\left\lceil 2^{95}/a_{r,\sigma}\right\rceil\right).
\tag{FIR09.1}
\]
The *one-root global* source interval over all heights has diameter strictly less than \(2^{85}\), so one \((r,\sigma)\) supports at most one genuinely selected integer, **across all mechanical cells and heights**, never one per cell. Hence the **single original selected weight** is at most the sum of this conservatively upward-rounded upper over every *formal* allowed stopped-code label. No independence of code, weight, height, fine phase or full-word completion is assumed. See [FIR03/07](../2026-10-09-fr03-FIR03-07-work.md) and independent [FIR03/08 ELM09 audit](../2026-10-09-fr03-FIR03-08-rev.md).

For each \(\ell\in\{55,56,57\}\), with \(L=85-r\) and \(q_r=\lfloor(3r+29-2\ell)/5\rfloor\), enumerate the accepted R6 prefix-stop grammar: capture positive exponent index \(j\) in \(\lceil(L-q_r)/2\rceil\ldots\lfloor(L+1)/2\rfloor\), all earlier \(j-1\) excess vectors \(d_i\ge0\) with total \(\sum d_i\le\min(q_r,L-2j+1)\). Their exact composed numerator \(\rho_{r+j}\) excludes the saturated crossing exponent, and \(a=-3^{-(r+j)}\rho_{r+j}\pmod{2^{85}}\) is calculated with 128-bit exact modular arithmetic. These **formal** codes include every genuinely selected positive word in the specified length face; the calculation never purports to realize any of them.

## II. Exact observed totals

| One original selected length \(\ell\) | Enumerated codes = accepted closed N-total | Odd least positive residues \(\le 2^{75}\) | Root-uniform upward weight units / \(2^{20}\) | Strictly below compulsory weight? |
|---:|---:|---:|---:|:---:|
| 55 | **28,237,738** | 27,487 | **229,072,945,758 / 1,048,576** \(\approx218,460.984953\) | YES |
| 56 | **20,800,518** | 20,173 | **168,682,415,720 / 1,048,576** \(\approx160,868.087502\) | YES |
| 57 | **15,669,463** | 15,169 | **127,082,561,190 / 1,048,576** \(\approx121,195.374670\) | YES |

**All three formal families:** 64,707,719 code leaves and 164,749,628 recursive nodes, below preregistered 250m-node/90-second limits; **zero code count, odd residue, exact initial \(v_2(a+1)=r+1\), or root-weight unit consistency assertions failed**. All per-r codes independently matched the separately accepted FR02-R6 closed binomial \(N(L,q)\); all three face totals matched the independent [FIR03/06 N census](../2026-10-09-fr03-FIR03-06-files/result.md). All integers stayed in 64bit or modular unsigned128 domain as programmed; exact ceiling rounded **up**, not down.

Original compulsory selected canonical weight is
\[
W(\mathcal A_{\ell})>\frac{583575000}{68}
=8\,581\,985+\frac5{17}
\quad\text{for each genuine original selected length face}.
\]
Thus all three conservative exact *candidate* uppers are smaller by factors \(>39\), \(>53\), and \(>70\), respectively. **If** source-grammar/absolute-residue implementation is independently verified, these certify that none of \(\ell_*=55,56,57\) can be the common selected length of a genuine fixed-frontier cycle, uniformly across licensed heads and roots. Together with separately reviewed 58–63, the *provisional* remaining original selected common length would satisfy \(1\le\ell_*\le54\). **No fixed-row or full cycle exclusion follows.**

### Reproducible per-renewal integer certificate

The units are numerators measured in \(2^{-20}\) weight increments; summing each face's printed renewal rows exactly gives the total table above. Formal code counts are integers, not densities.

| ell | r | N(L,q) codes | Upward weight units |
|---:|---:|---:|---:|
|55|27|1|4,878|
|55|28|1|7,316|
|55|29|28|175,191|
|55|30|28|223,617|
|55|31|378|1,712,961|
|55|32|3,277|30,066,543|
|55|33|2,951|25,169,876|
|55|34|17,876|134,493,741|
|55|35|17,575|139,733,234|
|55|36|81,031|646,081,491|
|55|37|298,334|2,441,293,011|
|55|38|243,157|1,993,131,856|
|55|39|712,977|5,862,231,573|
|55|40|668,680|5,475,662,027|
|55|41|1,606,572|12,978,700,087|
|55|42|3,268,233|26,404,703,674|
|55|43|2,424,289|19,654,881,984|
|55|44|4,112,704|33,293,239,021|
|55|45|3,541,601|28,633,123,448|
|55|46|5,028,503|40,802,252,032|
|55|47|6,209,542|50,556,058,197|
|56|28|1|7,316|
|56|29|1|1,348|
|56|30|28|223,617|
|56|31|378|1,712,961|
|56|32|352|3,957,544|
|56|33|2,951|25,169,876|
|56|34|2,926|23,596,308|
|56|35|17,575|139,733,234|
|56|36|81,031|646,081,491|
|56|37|68,104|560,257,926|
|56|38|243,157|1,993,131,856|
|56|39|232,277|1,910,197,824|
|56|40|668,680|5,475,662,027|
|56|41|1,606,572|12,978,700,087|
|56|42|1,225,258|9,920,554,110|
|56|43|2,424,289|19,654,881,984|
|56|44|2,151,448|17,378,472,391|
|56|45|3,541,601|28,633,123,448|
|56|46|5,028,503|40,802,252,032|
|56|47|3,505,386|28,534,698,340|
|57|29|1|1,348|
|57|30|28|223,617|
|57|31|27|93,250|
|57|32|352|3,957,544|
|57|33|351|4,070,277|
|57|34|2,926|23,596,308|
|57|35|17,575|139,733,234|
|57|36|15,251|110,057,006|
|57|37|68,104|560,257,926|
|57|38|66,057|525,013,023|
|57|39|232,277|1,910,197,824|
|57|40|668,680|5,475,662,027|
|57|41|524,997|4,234,244,287|
|57|42|1,225,258|9,920,554,110|
|57|43|1,116,785|9,078,923,396|
|57|44|2,151,448|17,378,472,391|
|57|45|3,541,601|28,633,123,448|
|57|46|2,532,359|20,549,681,834|
|57|47|3,505,386|28,534,698,340|

## III. Strongest prior, adversarial audit and exact limitations

- **Prior:** BIRCH03 GC85/ELM03/07 first-H85 absolute source cylinder and FR02-R6 accepted stopped-code language; FIR03/07 RCW1 weighted-integer source bound and distinct ELM03/09 UH85-58 height/lift alternative independently reviewed by FIR03/08. This /09 repeats **the RCW1 mechanism on three new selected-length faces**, not an independent mathematical constraint to multiply by prior capacities.
- **Independent noncoauthor review still needed for 55–57:** inspect the correct original R6 prefix-code inclusion at each \(\ell\); the *exact* first-capture numeral \(-3^{-(r+j)}\rho\) rather than postzero/shifted X; all r/Q cone and terminal saturated overshoots; code per-renewal counts and upward \(a_C\)-dependent canonical weight ceilings; 250m recursion accounting; odd exact \(v_2(a+1)\); and one-root interval injection across heights and cells. A second implementation could audit totals by alternative first-crossing variable-length recursion. The author test and earlier same-agent implementation do not constitute independent review of these three new numeric cases.
- **Remaining original selected lengths:** \(\ell_*=1,\ldots,54\) are **not** addressed by /09, even if reviewed. The selected mass and integration still require all S129 head candidates and true canonical roots, full unrestricted positive exponent words, actual fine phases, original ARR multi-change incoming genealogies, shared integral reset paths and cyclic closure. A formal stopped code with low residue may have no genuine phase representative; *including it* only overestimates weight. No positive cycle, likelihood or infinite-cycle asymptotic follows from these finite checks.
- **Decisive next experiment/theory choice:** review /09's genuinely target-including same-source bound; then extend a **separately preregistered** and independently audited finite study toward \(\ell=54,\ldots\) while resource limits remain bounded, or pivot to root/path correlation if exact count grows too large. Do not silently extrapolate the 55–57 upper to \(\ell\le54\) or claim whole-row closure.

**Resource receipt:** preregistered one-shot executable and scientific results preserved; no installs, network/external compute, random orbits or unregistered continued run.
