# BOBCAT12 / 14 bounded exact arithmetic preregistration

Status: preregistered before execution.

## Purpose

Test BOBCAT12-C40's rational-rotation collision criterion on PINE02's six
exact \(k=2\) return rungs.  This is a bounded arithmetic discriminator on
the active fixed-row object, not a cycle/state/word enumeration.

## Domain

Exactly:

- rung index \(j=0,\ldots,5\);
- \((T,E,c)=\)
  \((347,550,232)\),
  \((400,634,267)\),
  \((453,718,303)\),
  \((506,802,338)\),
  \((559,886,373)\),
  \((612,970,409)\);
- \(h=0,\ldots,6\);
- \(r=1,\ldots,47\);
- only no-wrap triples \(c\,2^h<2^{r+2}\).

No other winding shell, row, root, word, state or cycle is scanned.

## Exact quantities and predicate

For each rung:
\[
H=2^E-3^T,\qquad\beta=H/2^E.
\]

For each allowed \((j,h,r)\):
\[
N=
\left\lceil
\frac{j+1}{300}\,2^{h+74-r}
\right\rceil,
\qquad
\varepsilon=c\,2^{h-r-2}.
\]

Compute
\[
\mu(N)=\min_{1\le q\le N}\|q\beta\|
\]
from the exact continued fraction of \(H/2^E\), and compare
\[
\mu(N)\ge\varepsilon
\]
with integer arithmetic.

Record the exact good \(r\)-sets for every \((j,h)\), including holes if any,
and the smallest terminal threshold when the good set is a suffix.

## Method

Python 3 standard-library integer arithmetic only:

1. Euclidean algorithm / exact continued fraction for six rationals;
2. exact convergents;
3. select the record denominator not exceeding each \(N\);
4. compare the exact residual
   \`abs(q*H-p*2**E)\`
   with
   \`c*2**(E+h-r-2)\`.

No loop over all \(q\le N\) except the checkpoint below.

## Limits

- 6 rational inputs;
- 7 heights;
- 47 renewal lengths;
- at most 1,974 triples before no-wrap filtering;
- source integers at most 971 bits;
- only the finite Euclidean algorithm for each source rational.

## Checkpoints / stopping rules

1. Verify every \(H\) is positive and odd.
2. Reconstruct every source rational exactly.
3. Verify convergent denominators strictly increase and terminate at \(2^E\).
4. For every applicable table case with \(N\le10000\), cross-check the record
   minimum by direct exact residue scan; stop on any mismatch.
5. Stop if C40's index-span or no-wrap domain differs from the declared input.
6. Append exact outcomes and compact threshold tables here before using them
   in a later theorem.

Environment: local Python 3, standard library only.


## Outcomes

Execution completed inside the preregistered six-rational box.

Integrity:

- every \(H=2^E-3^T\) was positive and odd;
- every continued fraction reconstructed its source rational exactly;
- all convergent denominators strictly increased and terminated at \(2^E\);
- no applicable table case had \(N\le10000\), so the direct-scan checkpoint
  had no case to execute;
- no mismatch, exception, or nonmonotone good set occurred.

Continued-fraction lengths for the six \(k=2\) rungs were

\[
310,\ 364,\ 429,\ 465,\ 532,\ 559.
\]

The exact collision-free threshold table is

\[
\boxed{
\begin{array}{c|ccccccc}
T&h=0&1&2&3&4&5&6\\ \hline
347&38&39&40&41&42&43&44\\
400&39&40&41&42&43&44&45\\
453&38&39&40&41&42&43&44\\
506&39&40&41&42&43&44&45\\
559&38&39&40&41&42&43&44\\
612&39&40&41&42&43&44&45
\end{array}}
\]

where an entry \(r_0\) means every \(r\ge r_0\) in the declared domain is
collision-free.  Equivalently:

\[
\boxed{
\begin{array}{c|c}
T&\text{collision-free threshold}\\ \hline
347&r\ge h+38\\
400&r\ge h+39\\
453&r\ge h+38\\
506&r\ge h+39\\
559&r\ge h+38\\
612&r\ge h+39.
\end{array}}
\]

Each good set is exactly the displayed suffix through \(r=47\); there are no
holes.

No cycle, state, word or root enumeration was performed.
