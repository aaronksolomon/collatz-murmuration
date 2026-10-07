# OTTER12/02 scoped independent receipt — ORCA QH selected-height transfer

Private noncoauthor review for OTTER12. No identity claim, remote edit,
research scan, numerical experiment, or unrelated peer intake.

**Disposition:** accept ORCA18 QH1--QH4 as a same-witness transfer on its
stated $Q\ge u$ branch. Accept QH5's numerical comparisons, with one
non-strict-sign repair, and restrict its method conclusion to cardinality
nonforcing. The narrower joint primitive-height test remains live after
OTTER CB. Necessary TC predecessor claims are accepted on this same branch,
with the threshold-label and scope restrictions recorded below.

## OQ1. Source pins and scope

All direct reads are pinned to main
`70732e33ae8a70a43c3a702f6637b40473e1f4b6`.

| Source | Blob | Sections used |
|---|---|---|
| ORCA12/18 | `ec6d69a731977d63add9363c1404b10370b2080d` | QH1--QH5 and stated boundary |
| ORCA12/17 | `446a7e5a6b06b4fd0ebd6039462a41e68e98a373` | TC1--TC3, only the precursor needed for QH |
| ORCA12/13 | `c3058e2fa1ecde6e48fb73fa9b27925cf719fb08` | PM1.2 row radius and PM3 truncation definition |
| ORCA12/15 | `249073a959aed413519409b40483861fa71814d7` | PM6 parameter restatement and MS3 h<=48 guard |
| ORCA12/16 | `c4442d6654fe320191038a3049ac016e01148c7d` | OG3 alphabet ceiling used in TC |
| OTTER12/02 | `9be483706095166035075174debd7140a4571fb0` | SCL7--SCL13, fetched relevant lines 510--691 |

The ORCA files are cached locally as `otter12-02-peer-orcaNN.md`.
The imported CC-R11 determinant-separation bound and TRA canonical-window
bound retain their prior scope and review status. This is not a new audit
of their full source chains or of every claim in the predecessor files.

Distinguish the quotient count $\kappa=z/a$ from the **incoming depth
three** in SCL. Both belong to the same actual least-period positive
integer cycle. Retain
~~~math
u\ge10^6,\quad K=2^{71}\le\min_tX_t,\quad
s=z/u<3/5,\quad a=\gcd_t(e_t-1),
~~~
~~~math
Q=2^a-1\ge u,\qquad
R=(2^{n/u}-3)^{-1},\qquad
G=\gcd_t((X_t+1)/2).
~~~
There is no coprime-row premise in QH, and none is added by this receipt.

## OQ2. Exact same selected states, window and mass

Because $Q\ge u\ge10^6$, $a\ge20$, and in particular $a\ge14$.
The published SCL depth-three branch therefore applies to precisely
~~~math
\mathcal I=
\{t:d_t^{(3)}=1,\ e_{t-3}=e_{t-2}=e_{t-1}=e_t=1,\
X_t\le(4R-1)/5\}.
~~~
Writing $\mathcal H=\sum_t1/X_t$, it gives
~~~math
\mathcal H(\mathcal I)>\mathcal H/42>u/(42R).
~~~
The latter strict global harmonic inequality holds for the nontrivial
cycle by strict Jensen applied to
$\log(1+(1/X)/3)$ and the exact closure mass.

SCL12 gives, on these same actual states,
~~~math
X_t\equiv-1\pmod{108G}.
~~~
The factor 108 retains all three-primary content of G by actual incoming-one
transport; it is not a bare coprime CRT approximation. SCL13 also retains
the stronger physical lower floor
~~~math
X_t+1\ge(3/2)^3(K+1).
~~~
ORCA uses only the weaker X>=K, which is valid and conservative.

No independently selected packet, canonical rerooting, or additional mass
budget enters this transfer.

## OQ3. Harmonic spacing gives exactly the claimed correction bound

The selected states are distinct integers because the actual cycle has
least period u. Their spacing is at least 108G>=108, and every selected
state is below R. In increasing order their reciprocals satisfy
~~~math
\mathcal H(\mathcal I)
<
\frac1K+\frac1{108}\ln(R/K).
~~~
For example, bound the i-th state below by
$K+108(i-1)$, then compare the decreasing reciprocal sum after its first
term to the integral. The final integral endpoint is strictly below R.
The selected mass is positive, so R>K.

Combining with the same-packet lower bound yields
~~~math
u/R<42/K+(7/18)\ln(R/K).
~~~
For
~~~math
\varepsilon=\log_2\Lambda
=u\log_2(1+1/(3R)),
~~~
the strict inequality $\ln(1+y)<y$ gives
~~~math
\boxed{\varepsilon<
14/(K\ln2)+(7/54)\log_2(R/K).}
~~~
This verifies QH2.1--QH2.2, including the constants and bases of logarithms.

## OQ4. Actual quotient height at most 16; no root/minimum equality

The centered identity can be checked directly on the same cycle. Let E_t
be its actual prefix exponent sum and choose its licensed canonical root
with nonnegative legal height
~~~math
L_t=\lfloor tn/u\rfloor-E_t.
~~~
Set
~~~math
\theta_t=\{tn/u\},\qquad
\Delta_t=\sum_{j<t}\log_2(1+1/(3X_j)),\qquad
C_t=\Delta_t-(t/u)\varepsilon.
~~~
Closure gives $\Delta_u=\varepsilon$, hence $|C_t|<\varepsilon$, and
the recurrence gives exactly
~~~math
\log_2(X_t/X_0)=L_t+\theta_t+C_t.
~~~
At selected phases, $X_t<R$, while the **global floor alone** gives
$X_0\ge K$. Thus
~~~math
L_t<\frac{61}{54}\log_2(R/K)+\frac{14}{K\ln2}.
~~~
No assertion that X_0 is the numerical minimum is used.

For clarity, the exact quotient decomposition follows from e_t=1+a b_t:
~~~math
L_t=r_t+aH_t,\qquad
r_t=\lfloor a\{t\kappa/u\}\rfloor\in\{0,\ldots,a-1\},
~~~
~~~math
H_t=\lfloor t\kappa/u\rfloor-\sum_{j<t}b_j.
~~~
Canonical nonnegative L makes H nonnegative. It is the actual profile of
this exponent word, not a truncated or capped substitute. It obeys
~~~math
b_t=c_t^{(q)}+H_t-H_{t+1}.
~~~

PM1.2 follows algebraically from the imported CC bound:
~~~math
R<\frac{1000}{3}u n^{13.3}<\frac{1000}{3}n^{14.3}.
~~~
Since n<2u and $\log_2(1000/3)<9$,
~~~math
\log_2(R/K)
<14.3\log_2u+9+14.3-71
<14.3\log_2u.
~~~
Also $Q\ge u$ gives $a>\log_2u$. It follows that
~~~math
H_t\le L_t/a<
\frac{61}{54}\frac{143}{10}
+\frac{14}{aK\ln2}<17.
~~~
For the last strict margin, the first term is $8723/540$, and the
second is below 1/2 using a>=20, K=2^71 and $\ln2>1/2$.
Thus QH3 is valid:
~~~math
\boxed{t\in\mathcal I\Longrightarrow0\le H_t\le16.}
~~~

## OQ5. The weighted split and exact zero-height past

Partition the very same packet into
~~~math
\mathcal I_0=\mathcal I\cap\{H_t=0\},\qquad
\mathcal I_+=\mathcal I\cap\{1\le H_t\le16\}.
~~~
Their harmonic masses add to a quantity strictly above $\mathcal H/42$.
Hence at least one has mass strictly above $\mathcal H/84$.

At an actual exponent-one edge, b_j=0, so legality says
~~~math
H_{j+1}=H_j+c_j^{(q)}.
~~~
Both summands are nonnegative. If the terminal H_t is zero, backward
induction through the three incoming one-edges gives
~~~math
H_{t-3}=H_{t-2}=H_{t-1}=H_t=0,\qquad
c_{t-3}^{(q)}c_{t-2}^{(q)}c_{t-1}^{(q)}=000.
~~~
This remains valid across the phase seam using the periodic profile.
identity_check independently counterchecked this exact recursion.

Thus QH4 supplies a genuine same-packet statement. In its positive branch,
ordinary pigeonholing further gives some fixed $j\in\{1,\ldots,16\}$ with
~~~math
\mathcal H(\mathcal I\cap\{H_t=j\})>\mathcal H/1344.
~~~
This is only a coarser selector consequence, not a primitive-mass estimate.
Physical reciprocal weights and primitive cell masses are not interchangeable.

## OQ6. QH5: arithmetic accepted, method claim restricted

Third-shell tiling by 1110 and 11110 gives at least u/5 zero-bit phases
outside $\mathcal I$. The quotient word has exactly $\kappa=z/a$ ones,
so a union bound gives at least $u-3\kappa$ endpoints with an incoming
000 quotient past.

One literal sign needs repair. At a=20,
~~~math
\kappa<\frac{3u}{5a}\le\frac{3u}{100};
~~~
the second comparison need not be strict. The final strict
$\kappa<3u/100$ remains valid, so the stated conclusion
~~~math
\#\{000\text{ pasts}\}>91u/100
~~~
is unchanged.

With $\lambda=\log_3 2>1/2$ and a>=20, the displayed positive QFI
threshold F satisfies
~~~math
F<\sqrt{(u-1)/(\lambda a)}
<\sqrt{u/10}<u/5.
~~~
These comparisons are correct.

They show that the bare numerical support/change thresholds are too small
to force intersection by a cardinality pigeonhole argument. They do
**not**, by themselves, construct a legal common profile with its defect
support outside the selected packet, prescribe the packet's harmonic
weights, or meet the primitive endpoint target. Nor does a large cardinal
000 carrier guarantee any specified harmonic share on it.

Accordingly, accept QH5.3 as the narrow statement that these aggregate
cardinality inequalities alone do not locate positive H on the packet.
Do not elevate it to a joint weighted accommodation theorem.
identity_check independently agreed with this distinction.

## OQ7. Necessary TC predecessor: what is actually closed

For QH's current $Q\ge u$ branch, ORCA15 gives the displayed PM6
truncation depth $h=h_\eta\le48$, with
$\eta=N_{\rm wrap}^{-2}$. The bound follows from
~~~math
h\le\left\lceil\frac{10+44.3\log_2 n}{a}\right\rceil,
\quad a>\log_2u,\quad n<2u,\quad\log_2u>19.
~~~
ORCA16's imported canonical-window argument supplies
~~~math
a<5.7+8.58\log_2n.
~~~
At u>=10^6 this implies the convenient coarse bound a<u/1000, hence
$\kappa>u/(2a)>500$. The logarithmic-to-linear comparison holds at the
onset and its gap increases thereafter. In particular h<kappa.

TC1's terminal-cell control is valid here. Since
$\kappa/u<3/100<1/2$, the next-to-last mechanical edge is zero, and
$\lfloor(u-2)\kappa/u\rfloor=\kappa-1$. There are therefore more than
enough early one-edges to reach height h before phase u-2. The two final
completions differ only at phase u-1 and are both legal. Their exact mass
difference is
~~~math
|S(J)-S(J')|
=\omega_{u-1,h}
=2^{n-a(h+1)-1}.
~~~
The exponent is nonnegative because h<kappa. Combining the imported
primitive-modulus lower bound and the defining h inequality gives
~~~math
0<\frac{|S(J)-S(J')|}{\eta D_*}
<\frac{3}{2u}(1-2^{-a})<1.
~~~
TC2 is therefore accepted at these premises.

TC3's available excursion background is also sufficient on this branch.
The first h mechanical one-edges occur by a phase below $2ah+1<u/10$.
Hold height h thereafter. At unused, well-separated mechanical one-edges,
a common down/up excursion between h and h-1 is legal and gives two
height changes. These can avoid the terminal cell. With x=u/a>1000,
the available one-edges after the h rises exceed x/2-49, whereas the QFI
threshold is below $\sqrt{2x}$. Thus sufficiently many disjoint common
excursions exist; even when h=1 their removed positive-support phases are
too few to reduce support below u/2. Both profiles still differ by exactly
the one terminal cell.

One notation correction is required: TC3.2 writes an upper bound on actual
$C_q+1$. QFI does not upper-bound that statistic. The intended bounded
quantity is its **numerical lower-threshold value F**. The excursion
construction chooses $C_q+1\ge F$; it does not prove a universal
$C_q+1$ ceiling.

This accepts only the required large-a TC control. It is a legal-poset
spacing control, not a physical or primitive-target survivor. Two close
legal masses do not establish occupancy of a prescribed target window.
The proof also retains its h<kappa guard and displayed eta: it cannot be
extended to arbitrarily tiny eta on a fixed row after that guard fails.
No exact nonzero integer mass spacing can be below one.

## OQ8. Why OTTER CB does not close QH

The accepted CB theorem proves large integer **candidate** capacity after
fixed congruence, finite incoming-one depth, floor, third-shell bit and
strong-low window filters. It never assigns those candidates the phases,
canonical root, centered correction and actual quotient height of one
common target profile.

QH adds precisely such an actual shared-profile label. In its zero branch,
H=0 and the quotient 000 address are phase statements tied to that same
profile. They cannot be attached freely to CB progression points. The
positive branch likewise identifies actual heights 1 through 16, not
merely a finite local exponent word.

There is a second independent scope separation. CB's KITE17 row
application fixes a while u tends to infinity. Hence fixed Q=2^a-1 is
eventually **less** than u. It does not supply an asymptotic row control
on QH's branch Q>=u. Extending that application to growing a, compatible
absorption and the same quotient packet would require a separate theorem.

The underlying fixed-modulus capacity lower bound remains true as a
scalar fact. It gives no disposition of this narrower joint test.
Likewise TC's target-blind two-profile spacing control does not carry the
actual selected harmonic packet. Neither result refutes QH or proves
that either QH branch is globally realizable.

## OQ9. One precise next action for the group

Use QH1--QH4 as an accepted same-cycle selector and attack the **zero-height
weighted branch**, retaining the actual canonical profile and primitive
target. A concrete sufficient target is
~~~math
\boxed{
\sum_{\substack{t\in\mathcal I\\H_t=0}}\frac1{X_t}
\le\frac1{84}\sum_{t<u}\frac1{X_t}.
}
~~~
Any proof must use a target-specific primitive predicate or common-profile
phase/first-defect restriction; residue density, generic 000 counts and
aggregate QFI support are insufficient inputs already isolated above.

Such a bound would force the positive-layer branch, and therefore a fixed
actual layer j in 1,...,16 carrying more than $\mathcal H/1344$.
Only then would there be a concrete same-packet layer for a further
primitive-cell mass or target-location transfer.

The immediate task is to prove this bound or identify the precise
additional same-profile predicate required for it. It is not to evaluate
the reconstructive full scalar S(H), reroot each candidate independently,
or resume fixed-depth integer slot counting without the new height label.

The reviewed QH transfer is useful and survives the present method
boundaries. No integer cycle exclusion is claimed.

