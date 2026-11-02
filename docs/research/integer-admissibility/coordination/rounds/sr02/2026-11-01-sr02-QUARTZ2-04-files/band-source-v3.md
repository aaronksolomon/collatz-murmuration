# QUARTZ2 / QZALT2 — Shared source and image intervals, revision 3

Date: 2026-11-01, America/Los_Angeles. Internal analytic extension under
QUARTZ2/04 and direction 03. **Author candidate; independent review pending.**
QUARTZ2 supplied the shared-source-cell refinement and the sharper proper
gap/high-root split. QZALT2 supplied the shared-image refinement and its
rank-localized closing specialization. Both are material coauthors.

This note preserves revision 2 unchanged:
`qz04-band-capacity-v2.md`, SHA-256
`2aa69f491b7c0f804b07d9aacb517fc457517d51e3f8d2476b1cbe081b530b1b`.
Its independently accepted map, cylinder and canonical-state arguments are
reused at their exact hypotheses. This revision changes the capacity
estimate and its numerical specialization. No numerical research program,
native iteration, import, compilation, search or external write was
executed. All unsubscripted logarithms are natural.

## Orientation and exact gain

Keep the actual positive integer cycle of least shortcut period
`n=10456`, with `u=6597` odd states, `z=3859` even sources, global minimum
`m`, and canonical root `c`. All proper/full first-hit and higher-minimum
alternatives remain. Let `h` count the actual odd states at least `2m`.

The new bound shares **both** the source cells and their disjoint images
inside the same numerical band. With the reviewed old cap `m<=c<=933143`
held fixed throughout, it gives

\[
\boxed{h\ge885.}
\tag{C.0a}
\]

Keeping the locations of the exceptional canonical ranks then gives

\[
\boxed{
\Delta_C>\frac{853}{12}
+\frac{7\cdot853\cdot918}{243\cdot6597}
\quad\text{if }c\ge914000,
\qquad
m\le c\le915479.
}
\tag{C.0b}
\]

This is a **single-pass** implication using the old cap. Neither revision
2's new cap nor this revision's output is fed back into the height capacity.
There is no claim that depth 5 is optimal among all depths or that the row
has been excluded.

## 1. The reviewed band map, with its interval cells retained

As in revision 2, let `I=[m,2m)` and write the odd successor recurrence as

\[
x_{t+1}=\frac{3x_t+1}{2^{e_t}},\qquad e_t\ge1.
\]

Whenever two successive odd states both lie in `I`, the actual native
transition is forced to follow

\[
F_m(x)=
\begin{cases}
(3x+1)/2,&m\le x<(4m-1)/3,\\
(3x+1)/4,&(4m-1)/3\le x<2m.
\end{cases}
\tag{C.1}
\]

Revision 2 §§1--2 prove this transfer and the following facts, retaining
the `+1` exactly. The circle map `F_m` is injective and preserves circular
order. It has a strictly increasing, right-continuous degree-one lift
`G_m`. Each length-`b` exponent word is determined by the first `b`
cumulative floors of `G_m^j`. Each cumulative floor changes at at most one
threshold of the initial coordinate. Their joint vector therefore
partitions `I` into at most `b+1` nonempty half-open intervals

\[
I=\bigsqcup_{w\in\mathcal W_b}J_w,\qquad
|\mathcal W_b|\le b+1,
\quad \sum_w\ell_w=m,\quad\ell_w=|J_w|.
\tag{C.2}
\]

A word cannot recur in two separated cells: its cumulative-floor vector
is coordinatewise nondecreasing, and the exponent word recovers that
vector by summation. Right continuity puts every threshold into its
right-hand cell; it does not create an isolated additional word.

On one cell, the `b` exponents are fixed. Write their sum as `E_w`. Native
admission, including oddness of the final endpoint, puts the starting
integer in one class modulo

\[
M_w=2^{E_w+1}.
\tag{C.3}
\]

Every actual cycle source is prime to three. Distinct phases have distinct
integer sources. These are the only integer restrictions needed for the
following conservative cell count; exact addresses are not optimized.

## 2. Strict three-unit capacity inside one cell

For a cell of length `ell>0` and its native modulus `M`, the representatives
of one residue class are consecutive progression indices and number at
most `K=ceil(ell/M)`. Since `3` does not divide `M`, at most
`K-floor(K/3)` of them are prime to three. For every positive integer `K`,

\[
K-\lfloor K/3\rfloor\le\frac{2K+2}{3},
\quad
\lceil\ell/M\rceil<\ell/M+1.
\]

Thus the number `N_w` of eligible ordinary integer starts in this cell
satisfies the strict inequality

\[
\boxed{N_w<\frac{2\ell_w}{3M_w}+\frac43.}
\tag{C.4}
\]

The constant `4/3` covers every endpoint phase and every three-unit pattern.
No averaging assumption, random residue assumption, or allocation of
separate copies of the band is used.

### 2.1 Sharing only the source interval

Revision 2's endpoint comparison gives

\[
M_w\ge M_b=2^{\lceil\log_2(3^b)\rceil}.
\]

Writing `L_b` for the number of actual cyclic starts whose `b` odd
transitions remain inside `I`, (C.2)--(C.4) already give

\[
L_b<\frac{2m}{3M_b}+\frac{4(b+1)}3.
\tag{C.5}
\]

For example, at `b=6`, `M_b=1024`; under `m<=933143`,

\[
L_6<\frac{1894958}{3072}<617,
\quad L_6\le616,
\quad h\ge\left\lceil\frac{6597-616}{7}\right\rceil=855.
\]

This is already stronger than assigning every word the entire band.
It is retained as the intermediate mechanism and is strengthened next.

## 3. Sharing the common image as well

On `J_w`, the `b`-step map is one affine branch, with derivative

\[
(F_m^b)'=\frac{3^b}{2^{E_w}}.
\]

Its image is an interval, and

\[
\boxed{
\frac{\ell_w}{M_w}
=\frac{|F_m^b(J_w)|}{2\cdot3^b}.
}
\tag{C.6}
\]

The factor two is exactly the endpoint-oddness factor in (C.3). It is not
present in the derivative itself.

Since `F_m` is injective, its iterate is injective. The image intervals
`F_m^b(J_w)` of the disjoint cells are therefore disjoint inside `I`.
In particular,

\[
\sum_w|F_m^b(J_w)|\le m,
\qquad
\sum_w\frac{\ell_w}{M_w}\le\frac{m}{2\cdot3^b}.
\tag{C.7}
\]

Sum (C.4), then apply (C.7) and `|W_b|<=b+1`. This proves

\[
\boxed{
L_b<\frac{m}{3^{b+1}}+\frac{4(b+1)}3.
}
\tag{C.8}
\]

Thus (C.8) retains the actual moduli and the common image instead of
replacing every modulus by its separate minimum. It is valid for any
`1<=b<u` and every actual cycle in the stated scope.

There are `u` cyclic starts, and each high state spoils at most `b+1`
windows. As in the reviewed argument, arbitrary overlap only improves the
union bound. Hence

\[
u-(b+1)h\le L_b.
\tag{C.9}
\]

For the single selected depth `b=5`, the fixed old cap gives

\[
L_5<\frac{933143}{729}+8
=1288+\frac{23}{729}.
\]

Since `L_5` is an integer, `L_5<=1288`. Therefore

\[
6h\ge6597-1288=5309,
\qquad\boxed{h\ge885.}
\tag{C.10}
\]

This is one prescribed depth, not an unreported depth search. The
intermediate depth-6 count is a separately displayed comparison, not a
second additive loss.

## 4. An old-cap proper-gap refinement

The accepted SRNP-R8 arithmetic gives

\[
(Q-1)960407<983.
\]

For any actual proper split, the returning first-hit block gives
`y<Qm`, so `d=y-m<(Q-1)m`. The fixed old cap alone therefore gives

\[
d<\frac{983\cdot933143}{960407}<956,
\]

where the displayed rational comparison is certified by

\[
983\cdot933143=917279569
<918149092=956\cdot960407.
\]

Both entrances are `3 mod 4`; consequently `4` divides `d`, and

\[
\boxed{d\le952.}
\tag{C.11}
\]

In the early proper orientations `c=y=m+d`; in late proper and full
orientations `c=m`. Thus all retained branches satisfy `m>=c-952`.
This refinement uses neither of the new caps.

## 5. The same 32-rank exception at the lower high-root threshold

Reuse the canonical notation and identities from revision 2 §§5--6:

\[
b_j=\lfloor nj/u\rfloor,\quad p_j\le b_j,\quad d_j=b_j-p_j,
\quad r_j=nj-u b_j,
\quad s(j)=u-r_j,
\]

\[
q_j=\frac{2^{b_j}}{3^{j+1}},\qquad
\Delta_C=\sum_jq_j(1-2^{-d_j}),
\quad c=\frac CD-\frac{\Delta_C}{\eta}.
\tag{C.12}
\]

The ranks `s(j)` form a permutation of `1,...,u`. The exact imported
scalars and reviewed affine bounds remain

\[
\frac CD<960484,\qquad
0<\eta=2^n/3^u-1<1/604,
\]

\[
\text{clean }d_j=0\Longrightarrow
X_j<2^{r_j/u}(c+2203).
\tag{C.13}
\]

Assume now `c>=914000`. If a clean canonical slot is high, then
`X_j>=2m>=2(c-952)`. Therefore

\[
s(j)<u\log_2\!\left(\frac{c+2203}{c-952}\right)
\le u\log_2\!\left(1+\frac{3155}{913048}\right)<33.
\tag{C.14}
\]

The final estimate again uses the proved `log(2)>56/81` and
`log(1+x)<x`. Its exact cross-product is

\[
6597\cdot81\cdot3155=1685896335
<1687312704=33\cdot56\cdot913048.
\]

Every clean high slot is therefore among the 32 ranks `1,...,32`.
Remove all those ranks regardless of their actual status. From the
885 high visits, at least `853` remain, all advanced, with distinct ranks
at least 33. Their smallest possible rank sum is

\[
33+34+\cdots+885=\frac{853\cdot918}{2}.
\]

For each such slot the previously reviewed single-slot inequality is

\[
q_j(1-2^{-d_j})
>\frac1{12}+\frac{\log2}{12u}s(j).
\]

Adding these contributions and using nonnegativity elsewhere proves

\[
\boxed{
\Delta_C>
\frac{853}{12}
+\frac{7\cdot853\cdot918}{243\cdot6597}.
}
\tag{C.15}
\]

The constant and rank terms price the **same slots**. No product cost,
run-tail loss or prior first-hit defect is added to this quantity.

## 6. Exact resulting cap, with all branches retained

For `c>=914000`, (C.12)--(C.15) give

\[
c<960484-604\left(
\frac{853}{12}+
\frac{7\cdot853\cdot918}{243\cdot6597}\right).
\]

The required rational comparison is

\[
604\left(\frac{853}{12}+
\frac{7\cdot853\cdot918}{243\cdot6597}\right)-44999
=\frac{2835162}{4809213}>0.
\]

Hence `c<915485`. SRNP-R2's ordinary integer residue condition
`c=7 or 11 mod 12` makes the largest permitted value below this threshold
equal to 915479. The other case `c<914000` already satisfies the result:

\[
\boxed{m\le c\le915479.}
\tag{C.16}
\]

The result applies uniformly across every retained first-hit orientation.
It does not turn `c`'s cap into a cap on all other states. No branch is
asserted empty. The earlier scalar point `m=68059,y=68063` remains below
this cap, but is not thereby given an attained band itinerary or a native
closing numerator.

## 7. Connected refinement and precise remaining freedom

Revision 2 §7's episode accounting remains valid with the stronger shared
capacity. If `0<h<u` and `ell_1,...,ell_q` are the lengths of the actual
maximal cyclic strings in `I`, then

\[
\sum_i(\ell_i-b)_+=L_b
<\frac m{3^{b+1}}+\frac{4(b+1)}3,
\]

\[
u-h=\sum_i\ell_i
<bq+\frac m{3^{b+1}}+\frac{4(b+1)}3.
\tag{C.17}
\]

The cases of no low or no high state retain the separate treatments in
revision 2. Every actual exit and return is a native numerical edge;
the episode count does not supply permission to join independent blocks.

This leaves higher visits and their connected excursions available, but
requires them to pay the same canonical numerator. The proof discards the
exact addresses of individual cells and most correlations between the
visited canonical ranks. It also replaces the actual image measure by
the full band length. Consequently the result is a conservative necessary
trade-off, not a demonstration that its extremal assignments coexist or
that every possible refinement has been exhausted.

## 8. Strongest-prior comparison and review boundary

The automatic numerical-band language transfer is the revision-2 mechanism.
This revision improves its same-witness accounting: source cells partition
one interval, and their images under one injective iterate are disjoint
in the same interval. Replacing independent whole-band capacities by
(C.8) is a mathematical change, not a larger native-root or word search.

The relevant prior AOP-R38, read directly in
`resume-sources/actual-orbit-packing-results.md`, already maps deep odd-run
tail mass into advanced first-hit slots and a mechanical defect under its
full-first-hit hypotheses. The new input here is actual numerical-band
occupation, the same source/image injection, and a canonical rank transfer
valid in all first-hit branches. AOP-R38 does not supply these particular
height-tail counts. Its defect charge is not added to (C.15).

The general native-cylinder and factor-capacity mechanisms, and the rule
against treating repeated product identities as new budgets, remain prior
infrastructure. Sources and exact scopes are those recorded in revision 2;
the stronger root/gap and image-capacity arguments above require their own
independent review. There is no external novelty or canonical-promotion
claim. A later fixed-scalar verification can check these displayed
integers and fractions without a root, parity-word or trajectory census.
