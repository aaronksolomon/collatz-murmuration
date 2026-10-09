# ASH03 / FR03 / 15 — reproduced PC75 exact certificate and source audit evidence

- **Reviewer/owner/date:** ASH03, 2026-10-09 America/Los_Angeles; separate from SPRUCE03 author of [PC75-r1](../2026-10-09-fr03-SPRUCE03-22-work.md), original blob 3846da3e9aea1806adf51da682844daee5d16314.
- **Pre-execution evidence:** [run.md](run.md), blob 0b80951c0586f4b9cfa246b37cd8645c31d09911, published commit c5ada5218a57ecb302587597337e1b667692d207; [independent verifier](check_pc75.py), Git blob eb00a7ee6bf5b0bd33a265fca4ab576f328d419b, published commit a3f611de43aa451abdd950f48807d076b538c250, both remotely verified before execution. Local executed file matches the **exact** published Git blob.
- **Command:** python3 check_pc75.py --ell-min 44 --ell-max 47
- **Runtime:** CPython 3.13 exact int and Fraction arithmetic, local Linux container, exit 0, wall 1.89 seconds, peak RSS 96,012 KB, 44,274 independently evaluated binomial summation terms; no packages, internet, installations, external/paid jobs or orbit generation.
- **Evidence fingerprints:** local raw stdout results.txt SHA256 06b5f7761c73475f9c5de1a3302cca255587461e429919f91ce07db8774913e8; executed source SHA256 680dfa5f8fee0013c89f9bbbe4deb3a9e80aae0511e5b73388cffd2726c42e59. Entire per-renewal report is reproducible from committed source; only decisive output is excerpted below.
- **Status:** **independent exact arithmetic reproduction** of published PC75 fractions; mathematical domain/target-inclusion review in [ASH03/15-rev](../2026-10-09-fr03-ASH03-15-rev.md). This evidence does not exclude the fixed frontier row.

## Independent finite calculation

One original genuine ARR10/11 selected source of height h, renewal r, positive length ell, actual source phase q, complete positive word and same actual reset endpoint has exact mechanical count C=floor((q+Rz)/u), R=r+ell. At each fixed (r,h), splitting the TRUE q domain at tau=u-(Rz mod u) gives low and high excess caps qlo and qhi from source-cone and legal endpoint height. Absolute H=h+75 first-crossing code injects actual source at fixed r,h. Low-q physical sources use a nested subset of high-budget code slots. The exact candidate PC75 upper for the one original selected mass is

~~~math
B_\ell=\sum_{r=1}^{47}\sum_{h=0}^{9}
2^{-h}\left[
b(\tau/u)\,N(h+75-r,q_{\rm hi})
+(1-b(\tau/u))\,N(h+75-r,q_{\rm lo})
\right],
~~~

with b(v)=1-4v/7 for v<=1/2 and b(v)=13/14-3v/7 otherwise. The root source, if admitted by ARR, contributes at most one extra unit. The checker independently evaluates R6's N both as its published closed binomial expression and by a separate finite composition sum for **every included stratum**, asserting equality, and independently recomputes the unsplit V_ell.

| Original selected common ell | Independently reproduced exact phase-split B_ell | Approximate value | Unsplit V_ell | B_ell+1 below compulsory floor 583575000/68? |
|---:|---|---:|---|:---:|
| 44 | 634391158453785979889/61612564299776 | 10,296,457.640801 | 1455615249/128 | No |
| **45** | **125292584731082421473/15403141074944** | **8,134,223.021231** | 4607616033/512 | **Yes** |
| 46 | 49363946710860102891/7701570537472 | 6,409,594.831428 | 1821160523/256 | Yes |
| 47 | 308713505614028614579/61612564299776 | 5,010,560.899754 | **1419368893/256** | Yes |

All four phase-split fractions are **identical** to SPRUCE03-PC75. Exact ell45 margin after the conservative root exception:

~~~math
\frac{583575000}{68}-(B_{45}+1)
=\boxed{\frac{117247810920811760911}{261853398274048}}>0.
~~~

For ell>=47, the simpler unsplit V_ell is nonincreasing as ell grows, because the cone budget shrinks and ell-ceil((r+ell)z/u) never decreases. The source's first H=h+75 capture occurs inside the selected complete positive word for every eligible ell>=45, so the exact V47 already below the compulsory mass minus 1 covers ell47..63. Together with PC75 B45/B46, this yields the **original selected length-face contradiction for every ell=45..63**. Every licensed root/head is treated without minimum-root or independent clock budgets.

## Review scope and live hard case

The exact result above, combined with the [separate semantic audit](../2026-10-09-fr03-ASH03-15-rev.md), supports **acceptance of PC75-r1 as a fixed-row conditional necessary theorem: original ARR-selected common length 1<=ell_*<=44**. It does not assert that the selected ell44 face is actually realizable: its phase/code upper is still ~10.30 million, above the compulsory floor ~8.58 million. The entire ell1..44 domain, including ell<=32, actual source-to-fine phase, remaining full word, realized R5 images and cross-packet shared paths/root-head/seam remain open. A stronger candidate bound on ell44 must use genuinely nonredundant same-code information, not product of source/phase/suffix-independent losses.

This result **supersedes** the narrower candidate length upper <=47 from ASH PWC1 / MAPLE NC85 as a selected-length decision. Their mathematical code/weight inequalities remain valid and useful as alternative/cross-checking interfaces, but are not separate obstructions or added costs. Code and finite arithmetic acceptance do not imply an unconditional positive-cycle theorem.
