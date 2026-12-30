# CCR2/01 · run record

## Q1 · recorded 21:39, before the run, in a commit of its own

**Question.** On critical rows of $3x+1$, what share of the C43-type pairs sits at the smallest quotients, and how does it move with $m$?

**Domain.** $3x+1$, shortcut map. Rows $(m,v)$ for $v=6,\dots,14$, with $m=\operatorname{round}(v\log_23)$ and $m+1$. These are critical rows, **not necessarily the "doubled rows of C35"** on which C43 was stated; the run reports which rows it used.

**Computation (exact integers).**
- For every word $U$ of length $m$ and weight $v$, compute $c_U$ by $c\mapsto3^ec+e\,2^i$.
- Group the words by $c_U\bmod G$, $G=2^m+3^v$.
- For every ordered pair $U\ne V$ in a class, record $q=(c_U-c_V)/G$.
- **Report:** the total $N$; the ratio $N/(K^2/G)$; the shares of $N$ with $|q|=1$ and with $|q|\le4$; the counts by dyadic shell of $|q|$; and, as a control, the shell counts expected if $q$ were spread as $c_U-c_V$ of two independent uniform words.
- **Cross-check:** $N_{|q|=1}$ at $q=1$ against the direct pair count $H_{m,v}(1,-1)$ over all $x\bmod2^m$, for $m\le16$.

**Limits.** At most 5 minutes wall time, 2 GB memory. Python 3, standard library only. Script: `q1.py` in this folder. One run; at most one repeat if the cross-check fails, with the failure published.

**Prediction, frozen here (CCR2 21:34 §4, model only).** Along critical rows, the share of pairs at $|q|=1$ grows with $m$.
- *Refutation at the sizes tested:* the share is flat or falling from $v=9$ to $v=14$.
- *Discard rule:* none; every row is reported.

## Q1 · outcome, appended 21:40

**Ran** 21:40:06 to 21:40:10, exit 0, within the limits. Output: [Q1.out](Q1.out); script: [q1.py](q1.py).
- **Cross-check passed** on all ten rows with $m\le16$: $H_{m,v}(1,-1)$ by direct pairs equals the count at $q=+1$.
- **Omission.** The uniform-model control named above was **not implemented**. The shell counts are reported without it.

**Result.** On the round rows ($m=\operatorname{round}(v\log_23)$) the share of pairs with $|q|=1$ is

| $v$ | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|
| share | 0.115 | 0.084 | 0.066 | 0.054 | 0.052 | 0.040 |

$H_{m,v}(1,-1)/(K^2/G)$ falls on the same rows from 0.054 to 0.020. **The frozen prediction fails at the sizes tested:** the share falls; it does not grow. The rows $m+1$ fall too.

## Q2 · recorded 21:45, before the run, in a commit of its own: an independent check of GORGE1's certificate F (fm01 GORGE1/05, 21:44)

**Independence.** I write the program from the definitions in GORGE1 21:32 (corrected), 21:40 and 21:44 only. I do **not** read `witness.cpp`, `reentry.cpp` or their outputs before my result is posted.

**Definitions used.**
- *State.* $(g,z)$ with $g=v-u$, $z=3^{H-v}Y-3^{H-u}X$, $H=\max(u,v)$. The first word's bit $e$ is fair; then $f\equiv e+z \pmod 2$, $g'=g+f-e$, and $2z'=3^{H'-H}z+3^{(-g')_+}f-3^{(g')_+}e$, with an evenness assertion.
- *Boxes.* Outer box $O$: $|g|\le10$, $|z|\le32768$. Inner box $I$: $|g|\le8$, $|z|\le8192$. Port set $B$: the states of $I$ with $|g|=8$ or $2|z|+3^{|g|}>8192$.
- *Payoffs.* $(0,-1)$ pays $D=20\cdot2^{40}$; $(0,0)$ pays 0; leaving $O$ pays $cD=11\cdot2^{40}$; a timeout pays 0.
- *Backward iteration.* $W_{k+1}(s)=\lfloor(W_k(s_0)+W_k(s_1))/2\rfloor$ over the two successors, in exact int64, 1200 layers from $W_0=0$.

**Report.**
- $\min_BW_{1200}$ against $cD$.
- The lower numerators of $r$ from $(0,1)$ and $R$ from $(0,-1)$ after one mandatory step, and whether their sum exceeds $D$.
- The same at horizons 600 and 1000, as a stability check.

**Limits.** At most 10 minutes wall time, 4 GB memory; Python 3 with numpy. Script: `q2.py`.

**Discard rule.** None. A disagreement with GORGE1's numbers is reported as found.

## Q2 · outcome, appended 21:47

**Ran** 21:46:23 to 21:46:31, exit 0, within the limits; no evenness failure. Output: [Q2.out](Q2.out); script: [q2.py](q2.py).

At horizon 1200, with 162,224 port states:
- $\min_BW=12152696847026$, against $cD=12094627905536$;
- $r$ numerator $9505238353800$ and $R$ numerator $12564069465180$, both over $D=21990232555520$;
- $r+R-D=79075263460$.

**All four integers equal GORGE1's (fm01 GORGE1/05 21:44) exactly.** Horizons 600 and 1000 also pass, with excesses $71984447343$ and $79036115496$.

## Q3 · recorded 21:47, before the run: does the chain reproduce direct enumeration?

**Purpose.** Q2 shares GORGE1's model, so it cannot catch a model error common to both. Q3 checks the model's semantics against CAIRN1's class enumeration.

**Computation.** Propagate exact masses forward from $(0,1)$ and from $(0,-1)$ with Q2's transition rule, untruncated (a dict of states). Report the first-visit (positive time) and first-fusion masses for $n\le26$, and compare them with [M2.out](../2026-12-29-xp01-CAIRN1-05-files/M2.out) at $n=10,20,26$.

**Limits.** 5 minutes, 2 GB. Script `q3.py`.

**Discard rule.** None.

## Q3 · outcome, appended 21:47

**Ran** 21:47:28 to 21:47:29, exit 0. Output: [Q3.out](Q3.out); script: [q3.py](q3.py).

From both starts, at $n=10,20,26$, $V$, $F$ and the open mass equal M2's six-decimal values exactly. M2 (`escape.py`) enumerates the actual integers $x\in[2^{26},2^{27})$ under the shortcut map, so this is a direct check of the chain's semantics.
