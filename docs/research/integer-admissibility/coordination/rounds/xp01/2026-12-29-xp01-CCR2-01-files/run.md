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
