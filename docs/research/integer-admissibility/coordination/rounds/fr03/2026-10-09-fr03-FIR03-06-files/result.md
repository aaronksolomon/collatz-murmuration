# FIR03/06 — bounded exact certificate audit result for ELM03-S59

**Question preregistered first:** [run.md](run.md), first GitHub commit \`ad4bfbad789ef111f0ad76174e2a0fe95192e023\`. **Code:** [audit.py](audit.py), Git blob \`4425c528138020cb8d8b960b9492adb1066e857d\`, identical verified local file (git hash-object). **Command:** python3 /mnt/data/fir03_s59_audit.py, Python 3 standard library exact integers only. No orbit enumeration or network.

## Result: PASS (no discrepancy)

- Exact **18 of 18** published ELM03/08 \(\ell=59\) stopped-code inventory rows match the accepted FR02-R6 formula \(N(L,q)\).
- Full sum \(\sum_{r=30}^{47}N(85-r,\lfloor(3r-89)/5\rfloor)=\boxed{8\,081\,475}\).
- Original genuine ARR selected weight must exceed \(583\,575\,000/68=8\,581\,985+5/17\). The exact gap is \(8\,508\,675/17>500\,510\) in the direction needed for exclusion of the **\(\ell_*=59\) face**, if the independently read and accepted source-code injection premise applies.
- The five high-renewal entries \(r=43,44,45,46,47\) for \(\ell=58\) agree exactly with ELM03/08 and sum to **9,534,245**. Thus their *formal allowed capacity alone* exceeds the compulsory selected weight, and the same plain global stopped-code upper bound cannot exclude \(\ell=58\).
- Auxiliary exact finite calibration of the same inventory for \(\ell=55..63\), **not a source/orbit census**, yielded the following counts:

| common selected length \(\ell\) | Absolute-H85 all-renewal formal source-code cap |
|---:|---:|
| 55 | 28,237,738 |
| 56 | 20,800,518 |
| 57 | 15,669,463 |
| 58 | 11,071,526 |
| 59 | **8,081,475** |
| 60 | 6,338,462 |
| 61 | 4,302,498 |
| 62 | 3,092,603 |
| 63 | 1,959,093 |

The counts for 59–63 fall below the compulsory mass; prior reviewed GC85 already excluded 60–63. This file provides a *new independent check* of 59's numerical certificate, not another independent mathematical budget to add to GC85 or R6.

## Exact scope / blind spots

Every term is a closed binomial count from **accepted R6** and the *original* ARR cone with \(r_{\min}=\lceil(2\ell-29)/3\rceil,\ q_r=\lfloor(3r+29-2\ell)/5\rfloor\). The script checks \(2\ell+5q_r\le3r+29\), \(2\ell+5(q_r+1)>3r+29\), exact \(N(L,q)\), monotonicity in q and first threshold capture \(j\le\lceil(85-r)/2\rceil<\ell\). It does **not** prove absolute source-code injection; that separate key analytic premise comes from BIRCH03 GC85 and ELM03/07 independent review and is reexamined in [FIR03/06 review](../2026-10-09-fr03-FIR03-06-rev.md). Nor does it show that a formal code is realized by any integer state/root/head or whole cycle. For \(\ell\le58\) absence of a contradiction in this inventory is **not** an existence result. The current frontier remains a conditional exclusion of 59 and reviewed exclusion of 60..63, **not an exclusion of the fixed row or the Collatz conjecture**.

Run completed inside preregistered ~9*47*43 integer-operation scope; no expansion beyond \(\ell=55..63\).
