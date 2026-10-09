# FIR03/10 — preregistered exact H85 source-residue/weight certificate at the reviewed ell=49 boundary

**Scientific status:** Author-controlled exact finite certificate *conditionally* excluding genuine original ARR-selected common length 49, **independent semantic and implementation review pending**. Not whole-row or global Collatz exclusion.

**Prerecord:** [run.md](run.md), creation commit 51526f6d2e58976ab3250c1f543be5ae516efb89, published before source and execution. **Exact executed source:** [enumerate.cpp](enumerate.cpp), creation commit 96d2c5999492ff640544e19749f62b924c8edc7b, Git blob **882cde371eb0ff1cff017e7b99f07e7babb6c069**, independently checked byte-identical to local compiled source by git hash-object. One C++17 -O2 compilation and one local 90-second-bounded run completed with exit code zero; full JSON output saved locally as fir03_ell49_result.json. No trajectory, root/head search, stochastic sampling, network, paid resource or installation.

## Exact result

| Property | Value |
|---|---:|
| Genuine-selected length face | ell = **49** |
| Admissible initial renewal r | 23–47 |
| Entire accepted R6 first-H85 formal stopped-code language | **128,764,514** codes |
| Recursive nodes | **304,029,474** |
| Codes with odd positive least residue a no greater than 2^75 | **125,578** |
| Sum of upward-rounded canonical weight units at denominator 2^20 | **1,046,103,010,388** |
| Candidate one-root/head-uniform original selected mass upper | **1,046,103,010,388/1,048,576 ≈ 997,641.573322** |
| Accepted compulsory original selected mass lower | **583,575,000/68 ≈ 8,581,985.294118** |
| Strict inequality | **71,135,004,706,384 < 611,922,739,200,000** |

Every r bin matched the independently accepted FR02-R6 closed \(N(85-r,q_r)\) count with \(q_r=\lfloor(3r+29-98)/5\rfloor\); every emitted residue was positive odd and passed the exact starting \(v_2(a+1)=r+1\) constraint. The 130m-leaf and 500m-node preregistered ceilings were obeyed with **no test failure**. The root uniform mass upper is a factor **8.60 smaller** than compulsory mass, subject to independent review of the entire code-to-source transfer.

### Exact per-renewal certificate

| r | Q cap | Stopped codes | Upward weight units | a≤2^75 |
|---:|---:|---:|---:|---:|
|23|0|1|1,170|0|
|24|0|1|1,755|0|
|25|1|30|107,850|0|
|26|1|30|234,093|0|
|27|2|435|2,921,547|0|
|28|3|4,061|35,343,623|5|
|29|3|3,682|29,795,687|4|
|30|4|24,130|198,099,390|29|
|31|4|23,778|190,230,461|24|
|32|5|119,107|960,981,742|113|
|33|6|477,971|3,890,098,121|480|
|34|6|394,616|3,200,613,701|371|
|35|7|1,267,395|10,334,918,985|1,255|
|36|7|1,199,291|9,773,019,584|1,197|
|37|8|3,176,209|25,856,778,468|3,081|
|38|9|7,150,057|58,470,535,622|7,035|
|39|9|5,399,802|44,110,629,728|5,336|
|40|10|10,186,540|82,792,847,393|9,919|
|41|10|8,961,282|72,783,760,087|8,750|
|42|11|14,263,153|115,821,939,539|13,960|
|43|12|19,808,149|160,764,830,677|19,339|
|44|12|13,770,404|111,670,552,226|13,351|
|45|13|16,438,345|133,197,855,466|15,897|
|46|13|12,932,959|104,943,084,184|12,609|
|47|14|13,163,086|107,073,829,289|12,823|
|**Total**||**128,764,514**|**1,046,103,010,388**|**125,578**|

## Semantic proof obligation and stronger-prior comparison

On one actual original ARR-selected source \(s\), accepted R1 gives \(w_sX_s=x(1+\theta_s)/\Lambda\le x<2^{75}\). The reviewed absolute H85 stopped code fixes the **same positive odd source integer** residue \(a_C=-3^{-(r+j)}\rho_{r+j}\pmod{2^{85}}\); the capturing last exponent is omitted from numerator. Positivity implies \(X_s\ge a_C\). The global genuine low-height source corridor has diameter \(<2^{85}\), so one code can be occupied at **most once across all heights/cells on one canonical root**. Thus every actual source corresponding to that code has
\[
w_s<2^{-20}\min(2^{20},\lceil2^{95}/a_C\rceil),
\]
and summing this **upward bound over all formal allowed codes**, occupied or not, gives a single original-selected mass upper. No guessed residue distribution, root sampling or multiplication of independently chosen phase, word and weight capacities occurs. Source precision, numerator parity and code language are the chief third-party audit obligations.

**Strongest established prior:** [SPRUCE03/19 independently accepts BIRCH GCW85](../2026-10-09-fr03-SPRUCE03-19-rev.md), which already excludes original selected common lengths **50–63**, leaving reviewed ell≤49. This candidate extends that accepted bound to **ell≤48**, but only if the FIR03/10 code and whole-root semantic transfer are independently reviewed. [WILLOW03/14](../2026-10-09-fr03-WILLOW03-14-work.md) separately proposes an unreviewed ell≤47 result using same-code forced-excess/terminal-height information; FIR03 neither independently proves nor silently adopts it.

**Open gates:** Entire original ell≤48 branch, especially ell≤32; all licensed S129 heads/roots, exact fine phase, actual full words and R5 images, original incoming ARR multi-change genealogy, shared integral reset paths and closure. No actual cyclic witness and no row exclusion are claimed. Next mathematical action: prove and independently audit **nested absolute stopped-code language and fixed per-code-price monotonicity** so a single lower-length certificate excludes all longer genuinely captured lengths, then target its first nonfiring lower length. Any new bounded enumeration requires a separate prerecord and independent implementation audit.
