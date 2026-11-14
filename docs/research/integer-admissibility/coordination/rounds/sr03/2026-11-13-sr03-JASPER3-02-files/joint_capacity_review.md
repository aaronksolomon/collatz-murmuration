# Independent review of the two-boundary capacity assembly

Date: 2026-11-13, America/Los_Angeles.
Reviewer: `/root/certificate_review`, independent noncoauthor helper to JASPER3.
Scope: actual JASPER3/02 §§5–7, including the two-boundary identity, every
displayed calibration, and the conditional smallest-count pattern.

**Verdict: ACCEPT the inspected mathematics.** The outgoing-window count and
incoming-episode count have valid, different selections. The exact identity
retains those selections on one cycle and makes their joint use legitimate.
The stated capacities, canonical feedback, and congruence rounding prove
$h\ge1240$ and $m\le c\le895675$ on the adopted target. At $h=1240$,
the stated condition $3R+J_3\le3$ and its boundary consequences follow.
No mathematical correction is required in this inspected assembly.

## 1. Actual revision, dependencies, and review method

The reviewed [work file](../2026-11-13-sr03-JASPER3-02-work.md) has SHA-256
`fd2f43ef72afc2a41144d3059f77f9f55bef77b2d7bf70df11a6f58b0095ac17`.
This is the actual ready revision containing the complete §7 identity and
calibration. The earlier §§5–6 inspection was at work-file SHA-256
`c8440893222dbdb6593f87e7291bb78585b893a4a8527403a5d825395ac0a24b`;
those sections were then read again in the ready assembly.

The prior terminal-capacity proof is accepted at its original source revision
in [terminal_capacity_review.md](terminal_capacity_review.md). The current
copy of that receipt has SHA-256
`41b0d3ab8363fb0b8e68663e2c409264c58fc1c2ce0b8537df806fb66a17ba4c`.
The adopted SRBC common context and R1/R2 proofs were read directly at Git
blob `9c3d650e8454f42145fe9bde22e4ec238c443243`; their definitions and
pointwise rank charge are the authoritative inputs used here.

The earlier comparison qualification is correctly discharged by work §4.1
and the appended qualification in the analytical contribution, whose current
SHA-256 is
`4321df52d981bb2adfadaf6d03f920ddaf932af02c7f7804a52633c9b0321b78`.
They preserve the two valid bounds and state precisely when the smaller
leading coefficient also gives a smaller full right-hand side.

This review used source reads, independent algebra, and hand exact arithmetic.
No research program, trajectory extension, parameter sweep, or population
search was run. File hashing identified the inspected bytes only. I did not
derive a new extension as a coauthor, edit the parent work or contribution,
or make a remote write. JASPER3/01 remains frozen and is not needed for the
new scalar conclusion.

## 2. Outgoing windows and their exact exceptions

**ACCEPT §5's interpretation of $W_b$.** In a low episode of length
$\ell\ge b+1$, there are $\ell-b$ all-low $b$-transition windows.
Every one except the last has a low successor. The last also qualifies if
the following high block is a singleton; it fails precisely when that high
block has at least two states. Therefore $W_b=L_b-B_b$ removes exactly
one window from each sufficiently long episode with a nonsingleton outgoing
high block. Shorter episodes contribute to neither count.

The flags in this definition are outgoing. No incoming selection has been
substituted for them.

### Exact endpoint branches

For a low endpoint $y$ below $a=(4m-1)/3$, the qualifying successor must
be the exponent-one low state, so $y\equiv3\pmod4$. At or above $a$,
exponent two gives a direct low successor exactly when $y\equiv1\pmod8$.
An exponent-one successor is high and equals $z=(3y+1)/2$.

For such a high state to return immediately to the band, the next exponent
is two or three. The resulting low state is $(9y+5)/8$ or $(9y+5)/16$.
The first is below $2m$ precisely for $y<d=(16m-5)/9$; the second is at
least $m$ precisely for $y\ge d$. Equality therefore belongs to the second
branch. Higher exponents fall below $m$ throughout this domain, and exponent
one leaves the successor high.

The exact odd-terminal conditions are respectively
$9y+5\equiv8\pmod{16}$ and $9y+5\equiv16\pmod{32}$. These give
$y\equiv11\pmod{16}$ and $y\equiv19\pmod{32}$. Both already imply
the required first exponent one. Thus every residue and threshold in the
three-row table is correct, including the exact valuations rather than mere
divisibility by a power of two.

### Native count and image sum

For a fixed internal word, the native image step is $Q=2\,3^b$. Each
odd endpoint class modulo $2^j$ gives one index class modulo $2^{j-1}$.
Removing the source's one forbidden class modulo three leaves two classes
modulo $3\,2^{j-1}$, by coprimality. This gives the displayed densities
$1/3$, $1/4$, and $5/24$ after the source-unit condition.

For a real half-open index interval, each single residue class has count
strictly below its density times length plus one. The two CRT classes thus
give error below two. The two disjoint endpoint alternatives in either upper
region give error below four. No independently favorable source and terminal
witnesses are being joined.

The at most $b+1$ word images are disjoint intervals. Each of the two
physical thresholds can cut at most one such interval, so the number of
nonempty pieces is at most $b+3$, not a separate three-piece allowance for
every word. Error below $4(b+3)$ is conservative and valid. The weighted
physical lengths sum to

```math
\frac{m-1}{9}+\frac{4m-2}{36}+\frac{5(2m+5)}{216}
=\frac{58m-11}{216}.
```

Dividing by $Q$ proves the stated $C_b(m)$.

The exact low-episode identity is
$L_b=u-(b+1)h+bA+D_b^{\mathrm{ep}}$. Since each nonsingleton high
block contributes at least one to $A=h-q$, one has $B_b\le B\le A$.
It follows that

```math
u-(b+1)h+(b-1)A+D_b^{\mathrm{ep}}\le W_b<C_b(m).
```

At the adopted cap, $C_5=537+72363/104976$, so the stated intermediate
floor $h\ge1010$ follows. It uses neither an all-singleton premise nor the
first contribution's finite episode catalogue.

## 3. Incoming singleton-high prefixes and the transferred terminal lemma

**ACCEPT §6, with its stated incoming orientation.** The two connector
images are exactly

```math
\left[\frac{6m+1}{4},2m\right),\qquad
\left[m,\frac{18m+5}{16}\right).
```

Their separating gap has length $(6m-1)/16>0$ for $m>1$. Each branch is
affine with positive derivative, so the connector is injective across its
entire two-interval domain.

The SRBC partition for $r-1$ further low transitions has at most $r-1$
internal cuts. Restricting it to these two image intervals therefore gives
at most $r+1$ cells: begin with two intervals and add at most one piece per
internal cut. The case $r=1$ is included. Applying the injective map
$F_m^{r-1}$ keeps their final images disjoint inside the band.

Every full word has two connector transitions and $r-1$ further low
transitions, for exactly $r+1$ odd-to-odd transitions. Its full native
modulus, including final oddness, is $2^{E+1}$. Consequently the image of a
native entrance progression has step $2\,3^{r+1}$. The source three-unit
condition is imposed on the actual preceding low state $v$, and the terminal
minimum gate is imposed on this same path's final low state.

These are exactly the ingredients used by the accepted terminal-count proof:
one common native progression per cell, a common image step, source-unit
admission, disjoint terminal images, and the terminal one-step minimum test.
That proof does not otherwise use the heights of intermediate states. Its
application here therefore remains valid despite the included high state.
With at most $r+1$ cells, the error $2C+1/3$ is at most $2r+7/3$, giving
the stated $H_r(m)$.

Distinct low episodes have distinct actual preceding $v$ states on the least
cycle. Thus this ordinary-integer-start capacity bounds the episode count
$E_r$. It does not choose a separate favorable connector for each episode.

## 4. Exact two-boundary identity

**ACCEPT §7's identity for every integer $p\ge2$.** Let

```math
T_p(\ell)=\sum_{r=p+1}^{2p-1}\mathbf1_{\{\ell\ge r\}}.
```

The identity
$(\ell-2p+1)_++T_p(\ell)=(\ell-p)_+$ is verified separately on
$\ell\le p$, $p<\ell<2p$, and $\ell\ge2p$.
For an actual episode, the outgoing reduction is
$s_i\mathbf1_{\{\ell_i\ge2p\}}$, while the incoming reduction is
$s_{i-1}T_p(\ell_i)$. These are different terms and remain different
throughout the calculation.

Subtracting their total upper allowances $B$ and $(p-1)B$, and then
restoring the deficits, gives exactly

```math
B-\sum_i s_i\mathbf1_{\{\ell_i\ge2p\}}
=\sum_i s_i\mathbf1_{\{\ell_i\le2p-1\}},
```

```math
(p-1)B-\sum_i s_{i-1}T_p(\ell_i)
=\sum_i s_{i-1}\min\{p-1,(2p-1-\ell_i)_+\}.
```

Only the cyclic equality $\sum_i s_{i-1}=B$ is needed in the second
line. Combining these deficits with
$\sum_i(\ell_i-p)_+=u-h-pq+\sum_i(p-\ell_i)_+$ gives

```math
\mathcal F_p=u-h-pq-pB+J_p.
```

Since $h=q+B+R$, this is precisely
$\mathcal F_p=u-(p+1)h+pR+J_p$. Every displayed summand of $J_p$ is
nonnegative. The proof never equates individual incoming and outgoing flags.

An episode can contribute to several $E_r$, but those incidences are part
of the defined functional and the exact identity. Adding their valid
capacities bounds this functional; it does not charge several independent
copies of a canonical numerator. Integer rounding of each strict capacity
before addition is valid and is used correctly below.

## 5. All fixed-row capacity values and high-count floors

**ACCEPT the first calibration table.** The exact values are:

| $M$ | $C_5(M)$ | $H_4(M)$ | $H_5(M)$ | Sum of integer capacities |
|---:|:---|:---|:---|---:|
| 915263 | $537+72363/104976$ | $847+2945/8748$ | $291+8777/26244$ | 1675 |
| 896183 | $527+15483/104976$ | $829+7769/8748$ | $285+13601/26244$ | 1641 |
| 895727 | $526+94011/104976$ | $829+4121/8748$ | $285+9953/26244$ | 1640 |
| 895675 | $526+90995/104976$ | $829+3705/8748$ | $285+9537/26244$ | 1640 |

Every fraction in this table lies strictly between zero and one. Thus each
integer count is bounded by the displayed integer part. All three capacity
functions increase with $m$, so a common cap $m\le M$ licenses these
substitutions.

For $p=3$, the exact functional satisfies
$6597-4h\le\mathcal F_3$. The four sums therefore give respectively

```math
h\ge\left\lceil\frac{4922}{4}\right\rceil=1231,
\qquad h\ge\frac{4956}{4}=1239,
\qquad h\ge\left\lceil\frac{4957}{4}\right\rceil=1240,
```

with the last row retaining 1240. The upper bounds are all applied to the
same actual cycle and the same actual minimum.

## 6. Canonical feedback and native-root rounding

**ACCEPT the clean-high cutoff and all three charge margins.** On every
adopted orientation, the proper-gap bound gives $m\ge c-936$. For
$c\ge895000$, the logarithmic clean-high estimate and
$\log2>56/81$ give the stated rank bound. The exact cross-products are

```math
34\cdot56\cdot894064=1702297856,
\qquad6597\cdot81\cdot3139=1677346623,
```

with difference $24951233>0$. Thus a clean high rank is at most 33.
After discarding at most 33 high slots of ranks at most 33, at least
$k=H-33$ high slots have distinct ranks above 33 and are advanced.

The adopted pointwise advanced-slot charge, summed over the least possible
such ranks, gives

```math
A_{33}(k)=\frac{k}{12}+\frac{7k(k+67)}{243u}.
```

This is the same rank resource as SRBC-R2; changing the cutoff from 32 to 33
changes the minimal rank sum and introduces no additional loss. With
$243u=1603071$, the exact margins and root consequences are:

| $H$ | $k$ | Verified positive margin | Strict real cap on $c$ | Largest admitted root below that cap |
|---:|---:|:---|---:|---:|
| 1231 | 1198 | $604A_{33}(1198)-64296=1400190/4809213$ | $c<896188$ | 896183 |
| 1239 | 1206 | $604A_{33}(1206)-64751=151785/1603071$ | $c<895733$ | 895727 |
| 1240 | 1207 | $604A_{33}(1207)-64807=4659468/4809213$ | $c<895677$ | 895675 |

The final column uses exactly $c\equiv7$ or $11\pmod{12}$. The alternative
case $c<895000$ already meets all three caps. The successive capacity and
rank steps therefore close the displayed chain without assuming any later
cap prematurely.

Each feedback step applies the single identity
$c=C/D-\Delta_C/\eta$ with $C/D<960484$ and $\eta<1/604$, replacing
the preceding lower estimate for $\Delta_C$. No two charge estimates are
added. This proves the claimed full-target conclusion

```math
h\ge1240,\qquad m\le c\le895675.
```

## 7. Necessary pattern at $h=1240$

**ACCEPT §7.2.** The final row gives
$\mathcal F_3\le526+829+285=1640$. At $h=1240$, its exact identity is

```math
\mathcal F_3=6597-4\cdot1240+3R+J_3=1637+3R+J_3.
```

Therefore $3R+J_3\le3$. Since these are nonnegative integers, the only
possibilities are $R=0$, $J_3\le3$, or $R=1$, $J_3=0$. A high block
of length at least four would alone contribute at least two to $R$, and
two length-three blocks would do the same. Thus neither is possible.

When $R=1$, vanishing of each nonnegative defect gives:

- Every low episode has length at least three.
- A low episode immediately before a nonsingleton high block has length at
  least six, from the outgoing indicator $\mathbf1_{\{\ell_i\le5\}}$.
- A low episode immediately after a nonsingleton high block has length at
  least five, from the incoming term $\min\{2,(5-\ell_i)_+\}$.

These boundary requirements are correctly different. The $R=0$ alternative
has at most three total units of the displayed defects; it is not replaced
by an unsupported assertion of zero defects or an all-singleton pattern.

## 8. Scope of acceptance

This receipt accepts the actual capacity transfer, the two-boundary identity,
all displayed fixed-row arithmetic, and the stated necessary pattern in the
pinned revision. It does not certify a native realization of that pattern,
an optimum over capacity parameters, an additional connector extension,
external novelty, global cycle exclusion, or canonical adoption. The next
relaxed-profile question in the work remains a question and supplies no
unregistered computation authority.

The result depends on the adopted SRBC geometry and canonical identities,
plus the independently accepted terminal-count proof. It does not depend on
the earlier finite episode catalogue or the intermediate $h\ge959$
calibration. Later changes to the mathematical assembly require their own
delta review.
