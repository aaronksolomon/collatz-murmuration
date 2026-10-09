# ASH03 / FR03 / 22 — completed independent exact CWT1 arithmetic verification

- **Date / owner:** 2026-10-09 America/Los_Angeles, ASH03, original immutable claim in ASH03/01.
- **Independently reviewed mathematical object:** [BIRCH03/29 CWT1-r1](../2026-10-09-fr03-BIRCH03-29-work.md), its exact same genuine original ARR-selected source/full-word/actual reset endpoint weight upper, finite lengths $\ell=27..34$ and high-excess captured mass.
- **Prerecord:** [run.md](run.md) published and remotely verified with Git blob aa66c5d5c15d741c859818ab99eb092a72d75d93, commit 087bee2000c9367ef6c14c4a61e2e7c105b1e2ca. **Code:** [audit_cwt.py](audit_cwt.py) published before execution at commit 9cf529778c7a8fec2b8b02dcf350ff563d8afcfe, Git blob 8783235662965e04940c31374ab093dff5551380; executed local Git hash **identical**; SHA256 of executed source 85cc0bf4ee3a1e8f9bd89539fd6a017961a176023f5e3a644f3061844e5cfdba.
- **Exact executed command:** python3 audit_cwt.py --ell-min 27 --ell-max 34 --max-display 8.
- **Execution:** CPython3 standard library Fraction, math, json; local Linux container, exit code 0; elapsed 0.56 seconds, max RSS 96,024 KiB, exactly 1,221 formal $(\ell,Q,r)$ contributions. Resource limits (120 seconds, 512 MiB) observed. No trajectory/orbit generator, root scan, packages, internet execution, installation, external or paid job.
- **Output:** full local JSON stdout SHA256 **597a9739ba0fb314eb48376648853ab602e5d762adef35887f659db7239f622a**. All outputs regenerate from the committed independent checker. This file preserves all decisive exact rationals and comparison outcomes.
- **Independence test:** Two algebraically reindexed implementations agreed **on every exact $\ell$, every $Q$-stratum and every term count**. First enumerates $r=1..47$ with the original ARR cone $2\ell+5Q\le3r+29$, $\alpha=3^{r+\ell}/2^{r+2\ell+Q}$. Second enumerates total exponent $E$ with transformed cone $3E\ge8(\ell+Q)-29$, $\alpha=3^{E-\ell-Q}/2^E$. Both use the one physical reset terminal mod-four multiplicity $\mu(E)=2^{\max(0,83-E)}$ and weight $\min(1,\alpha)$, not independent phases or reset images.

## 1. Reproduced exact eight-length CWT1 result

Original ARR compulsory selected weight lower threshold $F=145893750/17=8,581,985.294117\ldots$.

| Genuine selected $\ell$ | Upper $B_\ell(34-\ell)$ (approx) | Exact $F-B_\ell$ (approx) | Physical high-Q compulsory mass forced? |
|---:|---:|---:|:---:|
| 27 | 108,303,344.364594 | -99,721,359.070476 | No |
| 28 | 27,804,248.778128 | -19,222,263.484011 | No |
| **29** | **5,956,764.986748** | **+2,625,220.307370** | **Yes, $Q\ge6$** |
| **30** | **1,031,169.278901** | **+7,550,816.015217** | **Yes, $Q\ge5$** |
| **31** | **138,304.742179** | **+8,443,680.551938** | **Yes, $Q\ge4$** |
| **32** | **13,474.759111** | **+8,568,510.535007** | **Yes, $Q\ge3$** |
| **33** | **848.105899** | **+8,581,137.188219** | **Yes, $Q\ge2$** |
| **34** | **25.881101** | **+8,581,959.413017** | **Yes, $Q\ge1$** |

The exact $\ell=28$ nonfiring and $\ell=29$ first-firing values **match BIRCH's independently published fractions byte-for-byte**:

~~~math
\begin{aligned}
B_{28}(6)&=\frac{8604998206174127154792734759364345}
{309485009821345068724781056}>F,\\
B_{29}(5)&=\frac{3687058940854002325907030785432609}
{618970019642690137449562112}<F.
\end{aligned}
\tag{ASH22-res.1}
~~~

Further exact independently generated fractions:

~~~math
\begin{aligned}
B_{30}(4)&=\frac{638262868816200078467048992697553}
{618970019642690137449562112},\\
B_{31}(3)&=\frac{42803244491657848570033176569779}
{309485009821345068724781056},\\
B_{32}(2)&=\frac{4170235955695454860492094853047}
{309485009821345068724781056},\\
B_{33}(1)&=\frac{4199616997632952175345120423859}
{4951760157141521099596496896},\\
B_{34}(0)&=\frac{128157004435511582212317709115}
{4951760157141521099596496896}.
\end{aligned}
\tag{ASH22-res.2}
~~~

For the first firing $\ell=29$, the six exact $Q=0..5$ contributions are, respectively, approximately $1776.685609735$, $7783.405377201$, $30210.202623379$, $133014.466682781$, $828143.254819670$ and $4955836.971634756$. Every term satisfies BIRCH's claimed coarser integer ceilings $(1777,7784,30211,133015,828144,4955837)$, whose sum is $5,956,768<F$. This is a **separate coarse exact upper crosscheck** not relying on equality of the huge full rational fraction.

The displayed decimals are for human comparison; all decisions, including first nonfiring and exact BIRCH equality, use Python Fraction arithmetic.

## 2. Mathematical interpretation and audit limitation

On a genuine original selected $\ell=29$ cycle, subtraction on the **same compulsory original set** yields

~~~math
\boxed{W(\mathcal A_{29}\cap\{Q\ge6\})
>F-B_{29}(5)>2\,625\,220.}
\tag{ASH22-res.3}
~~~

Every actual selected member of that subset has $\ell+Q\ge35$, so its genuine cone forces $E=r+2\ell+Q\ge84$. Its complete reset word supplies an actual source congruence modulo $2^{E+2}\ge2^{86}$, larger than the **uniform source upper** $2^{85}+2^{45}<2^{86}$ across all permitted roots. Thus that fixed *entire outgoing word* determines at most one positive **root-independent integer source candidate**, and actual phase/full word/R5 output, genuine incoming54 ancestry, one shared HP35 root head and integer gaps remain necessary *for that same source*. This is not a positive integer-cycle counterexample or a proof of real candidate occupancy.

The original selected $\ell=27,28$ capacity tests remain **nonfiring**, and all original shorter $\ell\le28$ plus the longer selected faces $\ell\le44$ remain to be covered for any row exclusion. The finite result does not assert that the 16 S129 head classes are 16 integer roots, or that an artificial word's 3-adic incoming congruence is sufficient for a physical integral predecessor path.

**Disposition:** Independent exact numerical check **PASSED** on all registered lengths; mathematical source and target inclusion proof in [ASH03/22](../2026-10-09-fr03-ASH03-22-rev.md), with final consolidated noncoauthor acceptance and stronger-prior correction reserved for the new ASH03 successor. No peer file edited.
