# MAPLE02 / checkpoint 1 — independent analytic audit

Reviewer: internal non-coauthor support /root/verify_maple_identity.
Owner/publication: MAPLE02; no additional round identity was claimed.
Date: 2026-10-06 (America/Los_Angeles).
Objects: MAPLE02/01 EV-r1 and PV-r1.
Method: analytic proof checking only; no research enumeration or numerical experiment.
Disposition: accepted with the scope restrictions below; canonical adoption remains separate.

## 1. Positive-variation potential and root coverage — accepted

For a_g=2^{g+1}, q_g=3/a_g, f_g=-1/(a_g-3), the proposed
H_1=144/115 and H_g=453/115-3/(a_g-3) for g>=2 obey
q_g H_g+3(f_h-f_g)_+ <= H_h for every positive g,h.

The equality edges are exactly 1->h (h>=2) and 2->1.
For g>=2,h=1 the slack is
(a_g-8)(144a_g-639)/(115 a_g(a_g-3)).
For h>g>=2 the slack is (453a_g-1704)/(115a_g)>0.
For 2<=h<=g, q_g H_g<=H_1<H_h; at g=h=1 the slack is36/115.

Starting from F=0 gives F<H at every finite step. The terminal coefficients
C_1=798/115, C_g=3+1704/(115a_g), and B_g=q_g H_g are correct.
The maximum B_g is144/115 at g2.

A repeated1->2->1 pair maps F to(9/32)F+9/10, with fixed point144/115.
Appending1->h gives sharpness for every coordinate. Any supersolution K
must satisfy K2>=3K1/4+12/5 and K1>=3K2/8, forcing K1>=144/115 and
then all remaining coordinates. Thus H is componentwise least.

Positive terms occur only within positive-gap blocks or at their terminal
drop to gap0. Completed blocks end at nonroot valleys. The final block
contributes internal terms only, since the root seam is omitted; B_G is the
correct boundary coefficient. A root C_G charge would be incorrect.

This sharpness is local to unrestricted finite positive-gap words, not an
assertion of full canonical integer-cycle saturation.

## 2. Stronger ordinary mass bound — accepted; scalar gain absorbed

With S=sum omega_t, the geometric zero-run and positive-run sums give
```math
S<\sum_{v\in\mathcal V}(3+12/a_{g_{v-1}})\omega_v
+3/\Lambda+12/a_G.
```
The signed identity mu=S-3/Lambda-3/(a_G-3) yields D_g=3+12/a_g and
R_G=9(a_G-4)/(a_G(a_G-3))<=9/10.
The exact gaps C_g-D_g=B_g-R_g are108/115 for g1 and324/(115a_g) for g>=2.

Consequently the signed-mass/valley scalar bound from positive variation is
pointwise weaker. It implies a valid low-valley count, but that count is not
new strength over full-anchor mass. The bound on positive variation itself
remains a distinct sharp operator result.

## 3. Marked incidence — accepted

For beta=z/u in(0,3/5), c=3-2beta and v1=0,v(g>=2)=beta-1,
```math
c\mathbf1_{g<h}\le h-\beta+v(g)-v(h)
```
holds for all positive g,h. The boundary
g_t-beta-v(g_t)+v(g_last) is nonnegative. Hence
cm<=sum(g-beta)=Lt-Ls+{t beta}-{s beta}<H-Ls+1,
and r(1-beta)<=sum(g-beta)<H+1. At H9, m<=5 and r<=24.

Heights do not increase along positive gaps, so each low B maps forward to a
low valley on its actual suffix. Under CEDAR's mixed effective-height convention,
A uses successor height and B uses source height. Thus A9 equals the number
of nonroot low valleys, exactly; no bound on an A predecessor's height is needed.
The root receives at most five B events and no A. The weighted-by-height
multiplicity table and N_9^+ <= 6 V_{<=9}+5 are valid with the manuscript's notation.

An earlier reviewer thought about an all-source-height convention is withdrawn:
that convention is not the source definition retained here.

## 4. Exact excess identity and B charge — accepted

Let U=sum over positive gaps, Z=sum over zero gaps, V and P be the manuscript's
nonroot-valley and peak weight sums, and E=sum(a_g-4)omega over positive gaps.
Then
U+E=3(V+1-P), Z=3(V+1/Lambda-P).
Adding and applying CRF-R58 gives
```math
\mu=6V-6P-E+\kappa_G,\quad \kappa_G=3-3/(a_G-3).
```
For B g<h, with a=a_g,b=a_h,
p=3(1/(a-3)-1/(b-3))omega_next <=(3/5)(b-4)omega_next.
The ratio is maximal at a4,b8, so equality is precisely gaps1->2.
Distinct destinations give R_E=E-(5/3)P_B>=0 and
```math
6V=\mu+6P+\tfrac53P_B+R_E-\kappa_G.
```
R_E vanishes iff every gap at least2 is2 preceded by1. The binary gap
alphabet{0,1} satisfies this vacuously. No positive B fraction is forced.

## 5. Saturation grammar and incoming congruence — accepted

Five B rises in one low suffix force Lt9,Ls0 and total potential slack
sigma<10beta-5<1 for beta in(1/2,3/5). After excluding transitions of
defect at least1, the exact slack is
```math
\sigma=\beta\,\#(2\to3)
 +(1-\beta)\bigl(\#(1\to1)+\mathbf1_{\{\text{last gap}=1\}}\bigr).
```
Two2->3 transitions are impossible because2beta>1.
A2->3 transition plus any extra1 is impossible because beta+(1-beta)=1.
There are no leading extras because the suffix begins at its first B event.

Without a2->3 transition there are five(1,2) blocks and at most two extra1s
in five after-block slots:1+5+15=21 words.
With a2->3 transition there is one(1,2,3) block and three(1,2) blocks:
four block orders, no extras. No omitted words or terminal cases were found.

| Family | Count | Length r | Exponent total F |
|---|---:|---:|---:|
| One triple and three pairs |4|9|24|
| Five pairs, no extra1 |1|10|25|
| Five pairs, one extra1 |5|11|27|
| Five pairs, two extra1s |15|12|29|

The sharper slack additionally requires beta>6/11 for one extra1,
beta>7/12 for two extras, and beta>5/9 for the triple. These strengthen the
necessary grammar; they do not refute its at-most25 count.

Affine composition gives2^F X_s=3^r X_t+C_gamma, hence the stated residue
mod3^r. At the valley v2(3X_s+1)=1, equivalently X_s=3 mod4.
Together these are short congruences, not an exact decoder. All phase placement,
integer attachment and full-cycle constraints remain.

## Scope and acceptance limits

No result above proves QC membership, compulsory sixfold fibers, a compulsory
positive B fraction, an impossible integer spectrum, or row exclusion.
Novelty must be assessed against the strongest source statements, separately
from correctness. The scalar positive-variation gain is explicitly absorbed.
