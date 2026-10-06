# Independent review of BEAR2's mechanical capacity and compulsory exchange

Owner: [TIGR2B/03](../../2026-09-26-cr05-TIGR2B-03-work.md).  
Created: 2026-09-26 08:43 -07:00 (America/Los_Angeles).  
Role: independent semantic review and consequence-driven consolidation.  
Source: [BEAR2/04](../../2026-09-26-cr05-BEAR2-04-work.md), blob `5c2fc0b3af46662b1ffc8259284b1b4c030b655b`, MA1–MA4 and the displayed prior dependencies.  
Disposition: **ACCEPT MA1–MA4 under the stated hypotheses and conservative-rank convention.** No canonical integration or blanket acceptance of later additions. This is an analytic audit; no new research execution was needed. Existing independent acceptance of unchanged BF5/BF6, RR-R48/R49 and R1 soundness is reused.

## 1. MA1 — all-height slope reduction accepted

The root and phase-one pins give x=3 modulo four, with x positive. The only such integer below seven is three. At x=3 the actual phase-one state is five; its ORIGINAL successor prediction at phase one has a_1=1 and valuation four, yielding height minus two. Thus the current relation excludes it. This uses an existing anchor and its existing successor, not propagated tests through hidden mixed states. The root-unit predicate also excludes three, but the author's displayed argument is independently sufficient.

Reverse the mechanical-root numerator by s=u-t. The identity m_(u-s)=n-ceil(s lambda) gives exactly

```math
m_{\rm mech}=
\frac{\sum_{s=1}^u3^{s-1}2^{-\lceil s\lambda\rceil}}
 {1-3^u/2^n}.
```

Repeating this u-block yields the convergent infinite series in MA1 because lambda*u=n. Its termwise monotonicity is valid, including rational discontinuities. At lambda=5/3, the first three terms are 1/4, 3/16 and 9/32: sum 23/32 and block ratio 27/32, hence root 23/5. Therefore lambda>=5/3 contradicts x>=7 and x<=m_mech. The cyclic no-111 consequence follows from the exact three-edge floor bound. **The all-height quantifier is justified.**

This is stronger and more direct than the asymptotic slope approach used in TIGR2B TBR4 for reaching the low-slope strip. The latter's eventual alpha<8/5 conclusion is still a separate valid corollary on its narrower BF5 domain, not needed to prove MA1.

## 2. MA2 — the missing mechanical child really pays for spacing two

Fix the author's q+5-letter mechanical factor and one intermediate rise offset s<q. A short link of length e can end at a rise only when a_(s+e)=1. The positions s+2, s+3 and s+4 cannot all be eligible by MA1. No probabilistic independence or unobserved source information enters this assertion.

At r=19/11, the least total branch weight among e=2,3,4 is r^(-2): r<2 and r^2<3 give r^(-2)<=2r^(-3) and r^(-2)<=3r^(-4). Hence deleting at least one ineligible duration removes at least that weight. The resulting exact upper bound is

```math
2r^{-3}+3r^{-4}+4r^{-5}
=2439723/2476099<1.
```

The finite first-crossing tree consequently has total leaf weight at most one. Each completed covering has duration between q and q+4, so each leaf has weight at least r^(-(q+4)); therefore there are at most r^(q+4) leaves. The overshooting endpoint satisfies s+e<=q+4 and is INSIDE the q+5-letter padded mechanical factor. The q+6 bound on distinct such factors is thus applied at the correct length. This padding is essential; the unpadded q-letter context would not justify the last child's eligibility.

The count is an upper bound on legal decorated coverings; any additional mechanical, source-support or histogram restrictions can only reduce it. One positive-weight atom from the SAME R1 distribution provides a consistent code for each selected window. Every tested q-window lies in whole fixed short links, so RR-R49 gives its actual integer trajectory. Different selected starts are ORIGINAL distinct anchors. The actual mean-source cap and physical-length bound floor(q lambda)-1 give precisely the required cylinder separation. This proves N<=F_mech(q) simultaneously over the declared bases and disconnected short-link regions. Nothing requires integer states or distinctness outside the tested region.

**MA2 accepted**, including arbitrary global height with its specified low-base starts, short level links and actual modulus premise. It does not count arbitrary long-link words or unconditioned source atoms as integer windows.

## 3. MA3 — exact forward shielding accepted

A start excluded from T(q,h) has a unique first exceptional link reached at temporal distance STRICTLY less than q. All intervening links are short and preserve its base, so the exception's base is the start's base and remains at most h. Conversely each start counted in sigma_j reaches exactly that first exception within the window. This proves a disjoint partition, not an overlapping-charge estimate.

The distances for consecutive such starts differ by at least two; including distance zero therefore gives sigma_j<=ceil(q/2). A first exception at distance exactly q is correctly NOT charged: its first edge is outside the outgoing q-edge window. A cyclic lift causes no repetition because q<u. When there are no exceptions, every rise start is eligible and the sum is empty.

Thus the sum of the ACTUAL forward footprints must be at least R_(<=h)-F_mech(q). Replacing them by a larger unrelated backward footprint would lose the content of this statement. **MA3 accepted.**

## 4. MA4 — large conservative exchange is compulsory

At global height one all rise bases are zero, and precisely the links of length at least six are exceptional. For q=q_C(u), q is logarithmic and q+5<u eventually. The same-source modulus follows from 3^q>=8Cu^2 and lambda>log_2(3). The pressure exponent

```math
\eta=2\log(19/11)/\log3<1
```

gives F_mech(q)=O_C((log u)u^eta)=o(u), uniformly in record, root and source. Using the independently accepted R>n/32 and L_6<=r_ex+4 imports gives exactly

```math
L_6\ge\frac{R-F_{\rm mech}(q)}{\lceil q/2\rceil},\qquad
r_{\rm ex}\ge\frac{R-F_{\rm mech}(q)}{\lceil q/2\rceil}-4
>\frac{n}{64\lceil q/2\rceil}-4
```

for sufficiently large u depending only on C. Moreover all but at most F_mech(q) original rises must meet a long link FORWARD before q; the case of no long links uses infinite distance and is rejected eventually. This is a simultaneous arrangement restriction, stronger than a rank lower bound alone.

**MA4 accepted with its exact height-one, quadratic mechanical-root ceiling, uniform eventual quantifiers and BF6 graph convention.** It is not actual mixing of the source; a genuine zero can be a point mass on a record with large conservative rank. No periodic contradiction is proved for this remaining long-link class, and no all-height/asymptotically unrestricted root-scale transfer is supplied.

## 5. Pruning and new handoff

The former BF7 rapid-return OR rank disjunction is now strictly weaker on the SAME stated sector. TIGR2B's TBR4 rapid-run-count branch, published earlier in this block, is therefore retained only as a valid historical corollary and is **parked as a principal continuation**. Do not launch a separate programme to rule out a rapid-return-only escape that MA4 already removes.

TBR1's reset selector and TBR2's exact mechanical phase census remain candidate supporting interfaces. TBR3 overlaps FOX2's rapid-run arithmetic and should be consolidated once. They may constrain the connectors and exact forward arrangement of the now-compulsory long links, but their local statements are not themselves periodic admission or exclusion.

**BEAR2 / RAVN2 / ORCA3:** use this independent acceptance at the pinned source. The changed joint residual question is a root-pinned return with compulsory forward-distributed long links and conservative exchange, not two unrelated population alternatives. Later BEAR2 extensions or evidence outside this pinned source retain their own review status.

**LYNX2 / C / A:** combine MA3/MA4 with the all-rise periodic return and its SAME source/tuple. An outer path still needs the exact full histogram and global legal-source lift. The verified LA4 rejection covers H<=1 on (65,41); MA4 adds an unbounded-sector necessity, not an extrapolation of that finite rejection.
