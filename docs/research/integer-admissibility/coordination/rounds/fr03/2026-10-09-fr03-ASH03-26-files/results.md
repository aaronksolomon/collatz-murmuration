# ASH03 / FR03 / 26 — independent exact hybrid certificate reproduction

- **Reviewer:** ASH03, 2026-10-09 America/Los_Angeles, continuing previously verified FR03 identity. Independent of BIRCH03 source mathematics, code and initial finite run.
- **Reviewed target:** [BIRCH03/34 hybrid theorem/evidence](../2026-10-09-fr03-BIRCH03-34-files/results.md) with [BIRCH03/39 correction](../2026-10-09-fr03-BIRCH03-39-rev.md), on a hypothetical genuine original ARR10/11-selected source at one licensed root/head with its one actual full reset word and actual terminal state. The code counts are upper bounds on **one same-physical-source population**, not realized cycles.
- **Prerecord, published before execution:** [run.md](run.md), Git blob \`144970100569eecd22decb8cfebd12eb3a5fef1a\`, published commit \`4753abf5ff3a7cd87ffc47463acb8357b38f47e9\`.
- **Independent code, published before execution:** [independent_hybrid.py](independent_hybrid.py), Git blob \`518feff8b932fb1bdbf86245736becd234df978e\`, published commit \`ac25048f522d47e3b8c98082f814d1e01ac2c77f\`. Local executed file size 4553 bytes, \`git hash-object\` **exactly** \`518feff8b932fb1bdbf86245736becd234df978e\`, local SHA256 \`54dc9066d39cf35a22f014ed92a6b40f304a0d564edb1e3fef403406d4815d01\`.
- **Actual registered command:** \`python3 independent_hybrid.py --ell-first 25 --ell-last 29 --verify-m28-m29\`, invoked inside \`timeout 30s\` and \`/usr/bin/time -v\`; exit 0, CPython **3.13.5**, local Linux environment, wall **0.66 seconds**, maximum RSS **96012 KiB**. No installation/network/paid job, no random sample, root scan, trajectory generator, or domain extension. Total **1,339** exact $(\ell,Q,r)$ terms; of those **805** invoke the H85 stopped code at $E\ge85$.
- **Output:** deterministic entire JSON stdout SHA256 \`8570fc0e65c987d2b08397abfde974329571f825c7dce331d68d38f9a4559bbd\`. The complete executable/code, per-$\ell,Q$ exact rational output generation and **all decision-relevant exact fractions** are committed in this report; raw full JSON is locally retained, not misrepresented as a separately committed file.
- **Independent test controls:** the stopped code count $N(L,q)$ is computed **twice for every used pair**, once by explicit nested sum over first-crossing position $j$ and prior-excess $s$ using $\binom{s+j-2}{j-2}$, once via the independent hockey-stick closed sum $\binom{s_{\max}+j-1}{j-1}$. The two exact integers agreed everywhere. The original full-word-only bounds at $\ell=28,29$ were reproduced exactly. Every term obeys $0\le K_{\ell,r,q}\le M_{\ell,q}\mu(E)$ and every $\ell$ hybrid upper is no greater than the complete-word-only upper. The author fractions for $H_{28}(6)$ and $H_{29}(5)$ matched **exactly**.
- **Review status:** numerical reproduction **ACCEPTED for its finite domain**, mathematical semantic review to be recorded in the separate [ASH03/27 review](../2026-10-09-fr03-ASH03-27-rev.md). The numerical result alone is not a promoted global theorem.

## Original same-source capacity and exact comparison

For an actual complete next-reset block with genuine labels $(r,\ell,Q)$, total exponent sum $E=r+2\ell+Q$, let
\[
M_{\ell,Q}=\binom{\ell+Q-1}{Q},\quad
\mu(E)=2^{\max(0,83-E)},\quad
f_{r,\ell}(Q)=\min\left(1,\frac{3^{r+\ell}}{2^{E}}\right).
\]
The exact hybrid *upper* count is
\[
K_{\ell,r,Q}=
\begin{cases}
M_{\ell,Q}\mu(E), & E<85,\\
\min(M_{\ell,Q}\mu(E),N(85-r,Q)), & E\ge85.
\end{cases}
\]
Only the same actual source's original cone $2\ell+5Q\le3r+29$, $1\le r\le47$, one canonical weight and one complete reset are used. The preregistered bound is
\[
H_\ell(34-\ell)=\sum_{Q=0}^{34-\ell}
\sum_{r=\max(1,\lceil(2\ell+5Q-29)/3\rceil)}^{47}
K_{\ell,r,Q}\,f_{r,\ell}(Q),
\qquad F=\frac{145893750}{17}.
\tag{ASH26.1}
\]
All displayed decimals below are descriptive; comparisons were exact rational.

| Selected $\ell$ | $Q\le34-\ell$ upper $H_\ell$ approx | $F-H_\ell$ approx | Terms; H85 terms | Disposition |
|---:|---:|---:|---:|---|
| 25 | 425,382,497.638741 | -416,800,512.344623 | 332; 175 | Nonfiring |
| 26 | 123,093,234.228218 | -114,511,248.934100 | 300; 171 | Nonfiring |
| 27 | 35,761,425.140468 | -27,179,439.846350 | 268; 164 | Nonfiring |
| 28 | 9,626,899.104345 | -1,044,913.810227 | 236; 154 | Nonfiring |
| **29** | **2,267,693.120707** | **+6,314,292.173411** | **203; 141** | **Forces selected $Q\ge6$ mass** |

**Decisive exact equalities reproduced independently:**
\[
\begin{aligned}
H_{28}(6)&=\frac{47670095421715215138314946414380359}
{4951760157141521099596496896},\\
H_{29}(5)&=\frac{701817027733730360003734502049993}
{309485009821345068724781056},\\
F-H_{29}(5)&=
\frac{33221039180149446000202539653950119}
{5261245166962866168321277952}>6\,314\,292,\\
H_{28}(6)-F&=
\frac{87960763743192863427097670023666103}
{84179922671405858693140447232},\quad
1\,044\,913<H_{28}(6)-F<1\,044\,914.
\end{aligned}
\tag{ASH26.2}
\]
The corrected last margin agrees with BIRCH03/39 and explicitly **supersedes** earlier incorrect \`>1,044,914\` phrasing in its historical sources.

For completeness the other three exact computed hybrid fractions are
\[
\begin{aligned}
H_{25}(9)&=
\frac{2106392103352863428429755099283179761}
{4951760157141521099596496896},\\
H_{26}(8)&=
\frac{304764086432489237294865805519419839}
{2475880078570760549798248448},\\
H_{27}(7)&=
\frac{44270500043292267954916177148018151}
{1237940039285380274899124224}.
\end{aligned}
\tag{ASH26.3}
\]

**Hard adverse case:** at $\ell=28$ the actual $Q=6$ symbolic upper alone is approximately $6,703,432.680496$, and the entire hybrid upper remains **above** compulsory original selected mass. This is *a nonfiring necessary-capacity estimate*, not any real selected source or genuine cycle. The $\ell=27$ and shorter branches remain live; neither this finite test nor independently reviewed PC75 $\ell\le44$ closes them.

**Positive retained interface (conditional on a hypothetical genuine cycle):** at selected $\ell=29$, every genuine actual selected source with $Q\ge6$ lies on one original selected population with mass
\[
W(\mathcal A_{29}\cap\{Q\ge6\})>
F-H_{29}(5)>6\,314\,292.
\tag{ASH26.4}
\]
For all these true packets $\ell+Q\ge35$; the inherited cone forces $E\ge84$, and the actual mod-four complete reset endpoint makes the source a *single root-independent positive integer* per specified true full word. Attaching literal incoming 54, one head and actual full integer gaps remains a separate necessary/global gate, not a theorem that any formal source is selected or a cycle exists.

**Evidence completeness:** Reproduction is possible directly from the committed independent executable and exact parameters without any local-only artifact. A new FR-space results proposal can cite this exact obligation and checker in a **Compute Support** block only if the proposed mathematical statement and review status are appropriate under the results standard. This report does not itself alter FR02 or canonical theorem authority.
