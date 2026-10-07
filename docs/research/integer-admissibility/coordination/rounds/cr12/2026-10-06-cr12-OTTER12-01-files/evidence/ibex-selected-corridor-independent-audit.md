# OTTER12 private independent audit — IBEX12/06 selected corridor

## Receipt and scope

- Auditor: OTTER12 internal independent-structure helper. No separate reserved
  identity was claimed; no remote writes were made.
- Task: the final changed-source audit of IBEX12/06 I12–I15 and the exact
  relationship to OTTER's integer-window selector gap.
- Intake head supplied by root:
  116a5b79d3e461643a4fa149777c1e5f324a262f.
- IBEX source: otter-peer-ibex6.md, author cutoff
  cf4edaae473a515a8a461db707f72e77e2f3dab2; its I9–I11 dependency was
  checked in otter-peer-ibex4.md.
- RAVEN source: otter-peer-raven4.md, pinned blob
  7198a93c9d6e4abc4eee90fb4d48ef088d4e1873, R12-EC5–7.
- IBEX06 has damaged TeX escapes. The interpreted formulas are written
  explicitly below.
- Method: theoretical source and proof audit only. No scans, numerical
  execution, decoder research, new head search, or external publication.

**Verdict.** I12–I15 are accepted on the displayed domain. They force a
linear population of selected exponent-one edges and an orientation
dichotomy. They do **not** prove a positive selected population in RAVEN's
finite low corridor. One additional narrow consequence of I13–I14 is valid:
at least one selected event is within two steps of the numerical minimum,
with third-shell height at most one and source at most $(3R+1)/2$. That
is a wider finite window for one event; it supplies neither the linear
low-corridor population nor two selected witnesses.

## IC-A1. Common witness and definitions

Retain one actual positive odd integer cycle of least period $u$, with


```math
2^{e_t}X_{t+1}=3X_t+1,\qquad e_t\ge1,\qquad
n=\sum_t e_t,\qquad z=n-u,\qquad g_t=e_t-1.
```


Thus $\sum_tg_t=z$, and $D=2^n-3^u>0$. The licensed basin floor is
more than sufficient for the assumptions $X_t\ge7$ in I12 and
$X_t\ge33$ in I13–I14.

All temporal sets below refer to these same actual phases and exponents.
Using the numerical minimum as index zero is only a cyclic reindexing for
the proof. It does not replace the canonical root or identify a numerical
shell height with canonical height $L_t$.

Let


```math
\beta=\log_2(3/2),\qquad
\ell_t=\log_2\frac{3X_t+1}{2X_t}=\beta+\delta_t.
```


For a stable I10 magnification $m$, put
$p_m=\lfloor m\beta\rfloor$ and
$D_m=\{t:d_t^{(m)}=1\}$. I10 gives


```math
|D_m|=h_m=mz-p_mu.
```


## IC-A2. I12 is an exact population intersection

For an integer $q\ge1$, let $B_q=\{t:g_t\ge q\}$. Then


```math
q|B_q|\le\sum_{t\in B_q}g_t\le z,
\qquad |B_q|\le\lfloor z/q\rfloor.
```


Consequently,


```math
\#\{t\in D_m:e_t\le q\}
=\#(D_m\setminus B_q)
\ge \bigl(h_m-\lfloor z/q\rfloor\bigr)_+.
\tag{IC1}
```


There is no independence assumption. The surplus budget and the event
count belong to the same cycle.

At $m=3$, $p_3=1$. The bound $X_t\ge7$ gives
$1/2<\ell_t<2/3$, so
$3\ell_t-1\in(0,1)$, which supplies the required stability. Therefore


```math
h_3=3z-u,\qquad
S_3:=\{t:d_t^{(3)}=1,\ e_t=1\},\qquad
|S_3|\ge 2z-u>0.
\tag{IC2}
```


Here $D>0$ implies $z/u>\beta>1/2$. This is a valid generic
low-exponent selector on the retained CR12 domain. It is not, by itself,
a selector into a bounded state interval, residue capacity, or canonical
height band.

## IC-A3. I13's third-shell tiling and I14's step types check

Write


```math
y_t=\{3\log_2X_t\},\quad d_t=d_t^{(3)},\quad a_t=3\ell_t-1.
```


The recurrence is


```math
y_{t+1}=y_t+a_t-d_t.
```


For $X_t\ge33$, the source's exact integer comparisons prove


```math
\frac34<a_t<\frac45.
\tag{IC3}
```


The lower comparison is $3^{12}>2^{19}$; the upper one is
$50^5<8\cdot33^5$. The following exclusions are correct:

- Two zeros would increase $y$ by more than $3/2$.
- Five ones would decrease $y$ by more than one.
- Two zeros with $k=1$ or $k=2$ intervening ones give a net change
  greater than $(k+2)3/4-k$, which is at least one.

All contradict $0\le y<1$. Zeros exist because a cyclic all-one word
cannot have average increment below one; an all-zero word is also
impossible. Thus the cyclic word consists of $1110$ and $11110$.
The inventories


```math
A=9u-15z,\qquad B=12z-7u
```


follow from the two counts of symbols and tiles. Summing (IC3) gives
$7/12<z/u<3/5$, so both inventories are positive.

At a numerical minimum $X_0=m_0$, define


```math
H_t=\lfloor3\log_2X_t\rfloor-\lfloor3\log_2m_0\rfloor\ge0.
```


The exact lifted recurrence is


```math
H_{t+1}-H_t=1+d_t-3g_t.
\tag{IC4}
```


For $g_t=0$, the step is $+1$ or $+2$; for $g_t\ge1$, it is
negative. The selected set $S_3$ is exactly the set of $+2$ steps.
These assertions preserve the actual exponent genealogy.

## IC-A4. I15 transfers a dichotomy, not its low alternative alone

Set


```math
R=\frac1{2^{n/u}-3},\qquad
L_R=\frac{4R-1}{5},\qquad U_R=\frac{6R+1}{5}.
```


For an exponent-one edge, $Y=(3X+1)/2$, and direct algebra gives


```math
Y\ge U_R
\quad\Longleftrightarrow\quad
X\ge\frac{2U_R-1}{3}
=L_R.
\tag{IC5}
```


Thus the RAVEN alternative
$X\le L_R$ or $Y\ge U_R$ is exactly the low-source/high-source
orientation split of that same edge. At the weak-inequality boundary
the alternatives overlap; choosing the source whenever it qualifies
resolves the tie, as in RAVEN's witness rule. No count depends on
ignoring a possible tie.

Restricting that witness rule to $S_3$ is legitimate. For a fixed
exponent class, two distinct edge witnesses cannot collide at a temporal
vertex: a collision of adjacent edges would require that middle state
to be simultaneously at most $L_R$ and at least $U_R$, whereas
$L_R<U_R$. Least period supplies distinct actual state values when
passing from temporal witnesses to integer packing.

Let


```math
N_-=\#\{t\in S_3:X_t\le L_R\},\qquad
N_+=\#\{t\in S_3:X_{t+1}\ge U_R\}.
```


The valid conclusion is


```math
N_-\ge\left\lceil\frac{2z-u}{2}\right\rceil
\quad\text{or}\quad
N_+\ge\left\lceil\frac{2z-u}{2}\right\rceil.
\tag{IC6}
```


It is not a conclusion that $N_->0$. The displayed pigeonhole
inequality permits $N_-=0$, with the required count supplied on the
high side. Neither this observation nor the audit constructs an actual
integer cycle realizing that branch.

The incoming-one states counted by $N_+$ have selected predecessors;
their own third-shell bit or outgoing exponent need not be selected.
An incoming capacity must preserve this predecessor selection if the
argument needs it.

The high predicate in (IC6) carries no upper state bound. This is a
boundary of the stated capacity argument, not a claim that fixed
$(n,u)$ admits actual cycles of arbitrarily large height. Other
same-cycle restrictions remain in force.

IBEX06 already states this unresolved orientation issue explicitly.
Its claim of cross-typing should be read as cross-typing into the
exponent-one genealogy, not as having proved the finite-low-corridor
selector.

## IC-A5. Additional narrow transfer: one selected event near the minimum

The third-shell tiling and nonnegative excursion do imply a finite-window
existence statement omitted from I15.

**Lemma.** Under the preceding actual-cycle assumptions, at least one of
the phases $0,1,2$, indexed from a numerical minimum $m_0$, belongs to
$S_3$. A selected phase can be chosen with


```math
H_t\le1,\qquad
X_t\le\frac{3m_0+1}{2}\le\frac{3R+1}{2}.
\tag{IC7}
```


**Proof.** Since $H_0=0$, (IC4) and nonnegativity force $g_0=0$.
If $d_0=1$, phase zero is selected.

Otherwise $d_0=0$, so $H_1=1$. The tiling gives
$d_1=d_2=1$, because a zero is followed by at least three ones.
Equation (IC4) at phase one gives


```math
H_2=3-3g_1\ge0,
```


so $g_1$ is either zero or one. If it is zero, phase one is selected,
at height one. If it is one, $H_2=0$; applying (IC4) at phase two
forces $g_2=0$, so phase two is selected, at height zero.

The possible selected states are, respectively,


```math
m_0,\qquad \frac{3m_0+1}{2},\qquad \frac{9m_0+5}{8}.
```


Because $m_0\ge33$, all are at most $(3m_0+1)/2$. Finally the
same-cycle product identity gives


```math
2^{n/u}
=\left(\prod_t(3+1/X_t)\right)^{1/u}
\le3+\frac1{m_0},
```


which is equivalent to $m_0\le R$. This proves (IC7). $\square$

The internal identity_check helper independently counterchecked this
lemma from the displayed tiling and excursion premises. That countercheck
was conditional algebraic review, not a separate full-source audit.
Root also checked the interpretation and scope.

The window in (IC7) is wider than the RAVEN low interval:


```math
\frac{3R+1}{2}-L_R=\frac{7(R+1)}{10}>0.
```


Therefore (IC7) does not eliminate the high alternative in (IC6). A
selected source could be simultaneously above $L_R$ and below the
bound in (IC7). The lemma guarantees one selected event, not a linear
population, a selected pair, or a canonical low-$L_t$ packet.

## IC-A6. Exact transfer to OTTER's final selector gap

The updated boundary has three separate, proved levels:

1. **Population with exponent type:** IBEX12 I12 forces at least
   $2z-u$ third-shell events on actual exponent-one edges.
2. **Large population in one of two orientations:** IBEX12 I15 and the
   pinned RAVEN injection put a linear selected population on either
   the finite low-source side or the high-successor side. Which side
   carries the large population is not settled.
3. **One event in a wider finite window:** (IC7) provides a selected
   event near the numerical minimum, with an explicit row-scale upper
   bound. This partially improves a statement that no selected event
   has any finite-window guarantee.

OTTER's remaining capacity requirement concerns a sufficient population,
or the actual selected pair occurrences used by its pair-transport and
valuation arguments, inside a common licensed integer window. None of
(IC2), (IC6), or (IC7) provides that joint inclusion. Their populations
and endpoint roles must not be exchanged or added as independent charges.

The shell counts, excursion, corridor split, and near-minimum lemma also
make sense for positive rational cycles with integer exponents and the
same size assumptions. Integer state spacing in a bounded interval is
the further condition that could make a capacity comparison effective.
This observation does not claim that every relaxed placement or
all-high assignment is realizable by a rational or integer cycle.

**Concrete handoff correction:** retain the finite-window selector gap,
but phrase it as the missing *large-population or selected-pair*
inclusion. Credit IBEX12/06 for the generic exponent-one selector and
RAVEN12/04 for the class-injective orientation transfer. Record (IC7) as
the small additional consequence of IBEX's tiling and nonnegative
excursion, with its limited one-event scope explicit.

This bounded audit is complete. No broader moment-circulation, decoder,
or height-forcing branch was opened.
