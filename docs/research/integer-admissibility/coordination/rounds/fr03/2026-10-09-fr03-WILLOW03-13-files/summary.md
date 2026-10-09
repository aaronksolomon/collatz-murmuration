# WILLOW03/13 — exact original-ARR H85 + terminal-height outcomes

Preregistered in [run.md](run.md) before executing [weighted_arr.py](weighted_arr.py). One bounded exact standard-library Python pass; exit status 0, no installs or external jobs.
The original genuine ARR selected mass satisfies \(W(\mathcal A_\ell)>583575000/68=145893750/17\).

| ell | H85 global source-count upper | Terminal-height-discounted weight upper | Below compulsory? |
|---:|---:|---:|:---:|
| 45 | 325773069 | 325579184.171875 | no |
| 46 | 259768818 | 259647931.90625 | no |
| 47 | 207228111 | 207067056.8125 | no |
| 48 | 163311541 | 163147856.234375 | no |
| 49 | 128764514 | 128422800.96875 | no |
| 50 | 102619025 | 102454005.46875 | no |
| 51 | 79492567 | 79352204.046875 | no |
| 52 | 61971215 | 61694478.03125 | no |
| 53 | 46906796 | 46769252.0625 | no |
| 54 | 35825726 | 35708553.90625 | no |
| 55 | 28237738 | 28015402.3359375 | no |
| 56 | 20800518 | 20565065.34375 | no |
| 57 | 15669463 | 15555266.109375 | no |
| 58 | 11071526 | 10892360.5234375 | no |
| **59** | **8081475** | **252598805/32 = 7893712.65625** | **yes** |

At ell=59 the exact per-renewal rows, with \(q_r=\lfloor(3r-89)/5\rfloor\) and \(h_{\min}=\max(0,59-\lceil(r+59)z/u\rceil)\), are:

| r | q_r | hmin | N(85-r,q_r) | weight upper |
|---:|---:|---:|---:|---:|
|30|0|6|1|1/64|
|31|0|6|1|1/64|
|32|1|5|27|27/32|
|33|2|5|351|351/32|
|34|2|4|326|163/8|
|35|3|4|2625|2625/16|
|36|3|3|2601|2601/8|
|37|4|2|14974|7487/2|
|38|5|2|66057|66057/4|
|39|5|1|55177|55177/2|
|40|6|1|187980|93990|
|41|6|0|178893|178893|
|42|7|0|489787|489787|
|43|8|0|1116785|1116785|
|44|8|0|843944|843944|
|45|9|0|1580345|1580345|
|46|9|0|1388293|1388293|
|47|10|0|2153308|2153308|

**Scientific disposition:** under the reviewed original ARR H85 same-root global source-injection transfer, the unweighted 8,081,475 sources are insufficient for the compulsory >8,581,985 selected mass, excluding selected length 59. The weighted height version is a stronger *single-source* refinement, not another independent cost. At length 58 both bounds are nonfiring; no actual positive-cycle witness is generated. See [owner proof](../2026-10-09-fr03-WILLOW03-13-work.md) for domain and missing gates.