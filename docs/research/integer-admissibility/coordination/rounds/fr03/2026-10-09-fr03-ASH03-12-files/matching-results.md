# ASH03 — conditional 65–118 common actual reset-label pairs and quantitative no-collision boundary

- **Date/identity:** 2026-10-09 America/Los_Angeles, ASH03, original immutable claim in [ASH03/01](../2026-10-09-fr03-ASH03-01-work.md). Active resumed work; not returned.
- **Domain:** original genuine frontier-row ARR10/11 selected population on one canonical root, all licensed S129 heads, actual integer sources, fine phases, full words, actual reset maps and the *same* canonical source weights. Restricted to the **still-allowed selected 42<=ell<=49** branch under independently accepted [GCW85, SPRUCE03/19](../2026-10-09-fr03-SPRUCE03-19-rev.md).
- **Inputs/status:** accepted FR02-R5/R6 selected mass and map; [ASH03 complete Q0–4 subtype computation](q3-followup-results.md) is a **candidate pending independent code/math audit**; [ASPEN03-CP2 phase-compatible maximal-matching bound](../2026-10-09-fr03-ASPEN03-05-work.md) and its [exact CSV](../2026-10-09-fr03-ASPEN03-05-files/capacity-results.csv) are **author-derived pending independent review**. Thus all cohort counts in §1 below are **conditionally derived**, not promoted accepted theorems. The separation lemma §2 is an independent short analytic deduction with its own proof, also awaiting independent semantic review.
- **Pre-execution matching arithmetic:** [matching-run prerecord](matching-run.md), [matching_bound.py](matching_bound.py) Git blob b8a94f7ef79a68ad25f750662976c41c34f5e291, remotely verified before the only authorized exact-Fraction run; Python 3.13.5 stdlib, exit 0, 0.97 s, peak 95,376 KB. Local exact output SHA-256 75cf58d313a15c4c31907906ab945aa262db74df357a5808c95e72528734a9d6. No orbit search, simulation, network/install/external job.
- **First genuinely missing connector:** force a *shared intervening actual reset path or endpoint impossibility* for the many distinct true source/image pairs, not a map-formula collision. Short original selected ell<=41 is fully open.
- **Return:** work checkpoint, no implied background operation.

## 1. One original Q>=5 population implies far more same-label inversion pairs

Condition on independent acceptance of the ASH finite subtype certificate for *all* Q=0..4 and the ASPEN CP2 matching/label premises. Then every actual source in the original selected set $\mathcal A_\ell$, $42\le\ell\le49$, already has Q>=5, so the **one** genuine canonical mass lower bound applies to *the identical* high-excess set:

~~~math
W(\mathcal A_\ell\cap\{Q\ge5\})=
W(\mathcal A_\ell)>
\mathfrak C:=\frac{583575000}{68}.
\tag{ASH-K1}
~~~

ASPEN's one-source phase-cut unmatched weight obeys $U_\ell<U_\ell^{\rm ceil}=1401776$ on these eight common selected lengths, and its per-actual-earlier-source allowed labels number $N_\ell$ (including actual $(h,\chi_{55},r,Q,C)$ and the source's legal phase/endpoint-height gate). A maximal matching of actual chronological $q$-inversions has $\nu$ edges, each endpoint weight <1. Therefore

~~~math
\mathfrak C<W(\mathcal A_\ell)<U_\ell+2\nu
<U_\ell^{\rm ceil}+2\nu,\qquad
\nu>\frac{\mathfrak C-U_\ell^{\rm ceil}}2.
\tag{ASH-K2}
~~~

Pigeonholing $\nu$ edges among at most $N_\ell$ actual earlier-source labels forces at least

~~~math
\boxed{
K'_\ell=1+\left\lfloor
\frac{\mathfrak C-U_\ell^{\rm ceil}}{2N_\ell}
\right\rfloor
}
\tag{ASH-K3}
~~~

pairwise **vertex-disjoint inversion pairs** sharing the same real earlier-source height, mechanical 55-cell, renewal r, **actual** Q>=5, complete length ell, mechanical carry C, and thus the same realized-domain R5 reset map and endpoint height. The later matched endpoints are themselves genuine Q>=5 selected sources, but not necessarily of the same label. Disjoint pairs do **not** imply disjoint reset-block interiors or the same actual images.

The exact postprocessing reproduced published ASPEN label counts and compared its original (Q>=5 positive-fraction) matched minima with the stronger pointwise-subtype conclusion:

| Selected ell | Joint labels N | Published ASPEN K | Conditional stronger K' |
|---:|---:|---:|---:|
|42|55612|24|65|
|43|51487|24|70|
|44|47648|25|76|
|45|43914|26|82|
|46|40306|26|90|
|47|36982|27|98|
|48|33612|30|107|
|49|30535|31|118|

These are **not eight simultaneous selected lengths or 8 multiplied selections**. For the one genuine common selected length (if it lies in 42..49), its actual same-label cohort is forced to have **at least 65 pairs**, and potentially at least 118 on the ell=49 face, conditional on both pending source reviews. The exact denominator and one strict lower mass avoid off-by-one integer rounding.

## 2. Independent analytic obstruction to same-map *image collision* on genuine inversion pairs

**ASH-SEP1 (author proof; independent review pending).** Fix any genuine original selected chronological inversion pair $s<t$ from **one** equal source-height $h$ fiber with $q_s>q_t$, and suppose their *actual* complete reset blocks share the same aggregate $(R,G)$, hence the same positive multiplier $\alpha=3^R/2^{R+G}$ and accepted actual-domain map $F_{R,G}$. Then

~~~math
\boxed{
X_s-X_t>8\,000\,000\,000,\qquad
X_{s+R}-X_{t+R}>31\,249\,998.
}
\tag{ASH-SEP1.1}
~~~

In particular the **identical actual reset-map formula cannot send these two selected sources to the same integer image**. This conclusion does *not* rely on a separate least-period state-collision premise and cannot be used as a contradiction: it shows direct map-image collision is the **wrong connector** for this particular inversion-pair class.

**Proof.** At an actual nonroot phase $i$, the accepted fixed-root normalized identity and positive phase clock give

~~~math
X_i=A_ix(1+\theta_i),\quad
0<\theta_i<\delta,\quad
A_i=2^{h+q_i/u}\Lambda^{-i/u}>1.
\tag{ASH-SEP1.2}
~~~

The last inequality is exact on nonroot heights $h\ge0$, since $q_i\ge1$ and $u\log_2\Lambda<1/4$. For $s<t$ and $q_s>q_t$ at the **same** height,

~~~math
\frac{A_s}{A_t}
=2^{(q_s-q_t)/u}\Lambda^{(t-s)/u}
>2^{1/u}.
\tag{ASH-SEP1.3}
~~~

The canonical strict phase corridor gives

~~~math
X_s-X_t>x(A_s-\Lambda A_t)
>x\bigl(2^{1/u}-\Lambda\bigr).
\tag{ASH-SEP1.4}
~~~

Since $u\log_2\Lambda<1/4$, $\Lambda<2^{1/(4u)}$; using $e^a-1>a$ for $a>0$ and $\ln2>2/3$ yields

~~~math
2^{1/u}-\Lambda>
2^{1/u}-2^{1/(4u)}
> \frac{3\ln2}{4u}
>\frac1{2u}.
~~~

Now $x\ge2^{71}+3$ and the genuine row $u=137528045312$ satisfies the exact integer inequality $2^{70}>8\,000\,000\,000u$. Thus $X_s-X_t>2^{70}/u>8\,000\,000\,000$.

The independently reviewed JAT1-A cone bound on original ARR complete blocks gives $\alpha>1/256$. On the *actual* R5 input domain,

~~~math
F_{R,G}(Z)=2\left\lceil\frac{\alpha Z}{2}\right\rceil,
\quad
F_{R,G}(Z_s)-F_{R,G}(Z_t)
>\alpha(Z_s-Z_t)-2
>31\,249\,998.
~~~

Because $Z_i=X_i+1$, this is the claimed strict image separation. $\square$

**Interpretation / scope.** ASH-SEP1 is a *conditional consequence for actual hypothetical-cycle packets*, not a construction of any actual cycle or a proof that every relaxed same-map pair is realizable. It proves a narrow noncollision fact even if 118 same-label pairs exist. Repeated map labels, ordinary-q inversions and monotone real phase geometry together preserve **large** input/output separation; they do not produce state equality. A valid exclusion must constrain the **shared intervening physical genealogy or absolute endpoint placement**, not merely demand that repeated maps collide.

## 3. Exact coverage/debt and peer challenges

- On the still-live genuine $\ell\in[42,49]$ branch, the **pending** finite CRT claims force all original ARR selected Q>=5, which strengthens ASPEN's joint same-label matching, subject to independent verification of its phase-weight and label counting. All these source witnesses are in the *same* original selected mass; no separate count/log/phase budgets are added.
- ASPEN CP2's phase-cut $\mathcal U_\ell$ and actual earlier-source $\mathcal N_\ell$ are *unreviewed*. Their result does not license asserting identical endpoint states or independent complete-word sources; this note does not promote them.
- Accepted GCW85 restricts the original common selected length to $\ell\le49$, but the **entire 1..41 branch remains**. The constructed JP short-word packet/convexified gaps neither certify original ARR membership nor a true cyclic seam.
- **Necessary full-exclusion implication still missing:** a joint arithmetic/physical contradiction for **each** possible actual high-$Q$ same-root/many-label cohort and an all-covered short selected length/root/head branch. **Method-class escape** instead would need actual same-root integer/phase/full-word/reset paths, a nonempty family and exact omitted gate vector; ASH-SEP1 does not provide it.

**Noncoauthor review requested, not invocation:** (i) verify source program/CRT and Q<=4 coverage, (ii) independently review ASPEN CP2 mechanical-q matching and exact N/U source dataset, (iii) inspect ASH-SEP1 normalized phase sign, $\alpha$ domain, large source/image separation and possible stronger prior. No worker or external job is invoked.
