# WILLOW03/28 — complete 44-length exact-rational summary

Pre-execution protocol: [run.md](run.md). Reproducible bounded script: [cap_terminal.py](cap_terminal.py).
Executed Python 3.13.5 standard library, one declared finite pass, exit status 0, no packages installed or external/paid service. Executed **local** script SHA256:
\`d96eda2ad4cbc3ad8bfa302efd8e282303dcfe162cb1a4e75e2ba6845c232c49\`;
full local output SHA256:
\`f3815692ae5a6fbc335aaac0d944f1cc043e5508956a2105646f64493a817639\`.
Full stdout is held in the model's working-data artifact; every exact fraction and all original \((r,Q,h)\) contributions are deterministically reproducible from the published code. No actual Collatz cycle was generated or sampled.

For each \(\ell\), these are **upper bounds** on the weight of *original selected genuine nonroot sources whose actual complete block exponent sum fails to reach the precise \(H_h=h+75\) stopped code*. The baseline upper is the same physical full-word count without terminal-height legality. The terminal bound additionally requires the *same* actual word to end at nonnegative canonical height.

| ell | Same-word terminal-height upper \(U_\ell^{term}\) | Unrestricted CAP-style full-word upper \(U_\ell^0\) | Mandatory positive H-captured mass? |
|---:|---:|---:|:---:|
| 1 | 23096557378667116330392587/512 | 24017029977662516376752219/512 | no |
| 2 | 1259234388485999461005285/64 | 1441288037729742096660461/64 | no |
| 3 | 4239485651983816316855851/512 | 5285204463535147604010347/512 | no |
| 4 | 394253848894741930929271/128 | 541339552710453909384327/128 | no |
| 5 | 600731313306608270190053/512 | 873471886011870847310757/512 | no |
| 6 | 6415156854540370005817/16 | 9883289469558910504907/16 | no |
| 7 | 28696232804554309626319/256 | 46557833003918665017711/256 | no |
| 8 | 2111742821525971334473/64 | 3544024277256733607057/64 | no |
| 9 | 4130820636564181589909/512 | 7115135755343499012757/512 | no |
| 10 | 139151783603951114743/64 | 246529646606907593375/64 | no |
| 11 | 127654339797613263995/256 | 232218119953133508251/256 | no |
| 12 | 6071175793121787771/64 | 11297120850201294371/64 | no |
| 13 | 5123628011724344543/256 | 9762960299697621695/256 | no |
| 14 | 15466392631976111/4 | 59842569434717195/8 | no |
| 15 | 97384330815410461/128 | 189618447690067245/128 | no |
| 16 | 4523198336881613/32 | 8821871111728641/32 | no |
| 17 | 13393563298470003/512 | 26309398334284179/512 | no |
| 18 | 311018558169121/64 | 618044909161785/64 | no |
| 19 | 3583191852727/4 | 14392026684645/8 | no |
| 20 | 662898639117/4 | 2688798093885/8 | no |
| 21 | 493419188641/16 | 1005860654235/16 | no |
| 22 | 91543752713/16 | 186839029695/16 | no |
| 23 | 2113866763/2 | 17268834435/8 | no |
| 24 | 193066811 | 3143219475/8 | no |
| 25 | 1105820001/32 | 2218405465/32 | no |
| **26** | **191899329/32** | **373253341/32** | **yes** |
| 27 | 3952293/4 | 14580805/8 | yes |
| 28 | 602147/4 | 2056589/8 | yes |
| 29 | 328891/16 | 509301/16 | yes |
| 30 | 38691/16 | 53505/16 | yes |
| 31 | 234 | 2299/8 | yes |
| 32 | 35/2 | 155/8 | yes |
| 33 | 115/128 | 119/128 | yes |
| 34 | 3/128 | 3/128 | yes |
| 35–44 | 0 | 0 | yes |

Checks: Baseline at ell=27 equals SPRUCE03-CAP27.11 exactly \(14580805/8\). For all ell>=27, independently simplified CAP27 closed formula matches direct full-word summation. Every test bound is nonnegative and \(U^{term}\le U^0\); all ell>=35 are fully captured before/at complete positive-run end.

**Strongest new exact consequence for a hypothetical genuine cycle at ell=26:**
\[
W(\mathcal A_{26}^{miss})<
191899329/32=5996854.03125,\qquad
W(\mathcal A_{26}^{cap})
>145893750/17-1-191899329/32
=\boxed{1406310863/544}>2.58\cdot10^6.
\]
The subtracted 1 conservatively protects a possible selected canonical root. At ell=25 the bound \(1105820001/32=34556875.03125\) exceeds compulsory mass; **nonfiring**. This does not prove any selected integer/source is physically realizable and does not eliminate any selected length or full cycle.

**Largest ell26 inventory contributions:** \((r,Q,h)=(16,5,6),(16,5,7),(16,5,8),(16,5,9)\) each cost exactly \(142506\) weight units under the full-word cylinder ceiling; \((21,8,7)\) costs \(3471039/32\). These are *upper-bound inventory slots*, not confirmed actual integers. The uncaptured high-Q/low-renewal strata therefore remain the most expensive model relaxations. A subsequent joint root/phase/word/path restriction, not another independent count, is the decisive test.

**Peer-audit status:** source-height/cylinder transfer and exact finite arithmetic are author analyzed; noncoauthor semantic review is pending. The full 1–25 genuine lower-length branch remains uncovered by strong H-capture. Work must preserve original ARR selection, one root/head, and actual interpacket paths.
