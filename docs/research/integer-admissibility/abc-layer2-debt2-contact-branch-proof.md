# ABC Layer 2 — Debt 2 Contact-Branch Proof Sequence

Date: 2026-07-06

Canonical name: **IAP-L2-D2CB-FP**.

This document is a standalone formal proof sequence for the exact-contact
branch of the Layer 2 Debt 2 boundary-orientation problem.  It is not a full
proof of Debt 2.  It isolates the finite endpoint-contact obstruction and
proves that reflected exact contacts cannot contribute a strict reverse
cross-arc obstruction.  The proof is by terminal selected-rank reduction and
terminal AB block geometry.

Formal dependencies:

- **IAP-L1-FP** — ABC Layer 1 Formal Proof.  Supplies the support-gap rotation
  coding, determinant parent address, positive-defect determinant ray, and
  parent-anchor interface.
- **IAP-L2-FP** — ABC Layer 2 Formal Proof Draft.  Supplies the rooted AB
  skeleton, the lower-mechanical coordinate convention, Lemma P, and the
  reflected parent-anchor phase.
- **IAP-ABM-FP** — AB Minimax Formal Proof.  Supplies the AB row object and
  AB first-return skeleton.

Published dependencies:

- **Morse--Hedlund 1940**, **Lothaire 2002**, **Pytheas Fogg 2002**, and
  **Berstel et al. 2009** for Sturmian, mechanical, Christoffel, and
  first-return word facts.
- **Hardy--Wright 2008** for primitive row and continued-fraction parent facts.

---

## D2-C0 — Scope and Notation

Fix a parent $P/Q_{\mathrm{par}}$ and a determinant-one baseline row
$(n,u)$:

```math
Q_{\mathrm{par}}n-Pu=1.
```

Fix an admissible positive defect $\Delta\ge1$ and put

```math
U=u_\Delta=u-\Delta,
\qquad
L=n-U,
\qquad
s=\frac{L}{U},
\qquad
\tau=\tau_\Delta=1-s=\frac{U-L}{U}.
```

The Layer 2 AB regime is

```math
\frac{11}{7}<\frac nU<\frac85.
```

Equivalently,

```math
\frac47<\frac LU<\frac35.
```

Define the positive-defect AB skeleton parameters

```math
m=2n-3U,
\qquad
k=8U-5n.
```

Then

```math
L=3m+k.
```

The gap-2 support window is

```math
W=[\tau,1).
```

It has exactly $L=n-U$ orbit hits among the $U$ support indices.  The AB
first-return skeleton on these gap-2 hits has $m$ selected $A$-returns and
$k$ exceptional length increments.

The contact branch studies only exact boundary orbit contacts.  Boundary
representatives that are not orbit points are assigned to the separate
mesh-clearance branch.

---

## D2-C1 — Gap-2 Rank Formula

For $0\le j<U$, define the support-gap rotation point

```math
\theta_j=\left\{\frac{jn}{U}\right\}.
```

Define the gap-2 rank before $j$ by

```math
\ell_W(j)=\#\{0\le a<j:\theta_a\in W\}.
```

**Lemma.**

```math
\boxed{
\ell_W(j)
=
\left\lfloor\frac{jn}{U}\right\rfloor-j
=
\left\lfloor\frac{j(n-U)}{U}\right\rfloor
=
\left\lfloor\frac{jL}{U}\right\rfloor.
}
```

**Proof.**

1. Let

   ```math
   q_j=\left\lfloor\frac{jn}{U}\right\rfloor.
   ```

2. The support-gap word from **IAP-L1-FP** has gap values $1$ and $2$.
   Therefore the cumulative support position is

   ```math
   q_j=\sum_{a<j}g_a.
   ```

3. Since every gap contributes at least $1$,

   ```math
   q_j=j+\#\{0\le a<j:g_a=2\}.
   ```

4. By the support-gap coding, $g_a=2$ iff $\theta_a\in W$.

5. Hence

   ```math
   q_j=j+\ell_W(j),
   ```

   so

   ```math
   \ell_W(j)=q_j-j.
   ```

6. Substitute the definition of $q_j$:

   ```math
   \ell_W(j)=\left\lfloor\frac{jn}{U}\right\rfloor-j.
   ```

7. Since $j$ is an integer,

   ```math
   \left\lfloor\frac{jn}{U}\right\rfloor-j
   =
   \left\lfloor\frac{j(n-U)}{U}\right\rfloor.
   ```

8. Because $L=n-U$, this gives the displayed formula.

---

## D2-C2 — Boundary Representatives

Let the baseline support boundary be

```math
\tau_0=\frac{2u-n}{u}.
```

The only first-return boundary representatives that can occur in the contact
branch are

```math
\xi_{r,e}=e-rs\pmod1,
\qquad
r\in\{0,1,2,3\},
\qquad
e\in\{\tau,\tau_0\}.
```

The bound $r\le3$ is the AB first-return bound: in the Layer 2 AB regime each
selected block has form

```math
B^{2+c_i}A,
\qquad
c_i\in\{0,1\}.
```

Thus a first-return cylinder can have no relevant preimage depth exceeding
$3$ before the selected $A$-return.

---

## D2-C3 — Moving-Boundary Exact Contacts

Consider the moving boundary side $e=\tau$.

**Lemma.**  For $r=0,1,2,3$, the representative $\xi_{r,\tau}$ is always an
orbit point, and its support index is

```math
j(r,\tau)=U-(r+1).
```

**Proof.**

1. Compute in integer coordinates:

   ```math
   U\xi_{r,\tau}
   \equiv
   U\tau-rUs
   =
   (U-L)-rL.
   ```

2. Since $n=U+L$, this is congruent modulo $U$ to

   ```math
   U-(r+1)L
   \equiv
   -(r+1)L
   \equiv
   -(r+1)n
   \pmod U.
   ```

3. Therefore

   ```math
   U\xi_{r,\tau}\equiv -(r+1)n\pmod U.
   ```

4. The support index $j$ satisfies

   ```math
   jn\equiv U\xi_{r,\tau}\pmod U.
   ```

5. Since the row is primitive, $\gcd(n,U)=1$, so multiplication by $n$ is
   invertible modulo $U$.

6. Thus

   ```math
   j\equiv -(r+1)\pmod U.
   ```

7. With $r=0,1,2,3$ and $U>4$ in the Layer 2 regime, the representative in
   $[0,U)$ is

   ```math
   j=U-(r+1).
   ```

---

## D2-C4 — Fixed-Boundary Contacts Are Absent

Consider the fixed baseline boundary side $e=\tau_0$.

**Lemma.**  If the row is primitive and $0<\Delta<u$, then no representative
$\xi_{r,\tau_0}$ is an exact support-orbit contact.

**Proof.**

1. Exact contact requires

   ```math
   U\xi_{r,\tau_0}\in\mathbb Z.
   ```

2. Since $Us=rL$ is integral for integer $r$, this is equivalent to

   ```math
   U\tau_0\in\mathbb Z.
   ```

3. Substitute $U=u-\Delta$ and $\tau_0=(2u-n)/u$:

   ```math
   U\tau_0
   =
   (u-\Delta)\frac{2u-n}{u}.
   ```

4. The integer condition is

   ```math
   u\mid (u-\Delta)(2u-n).
   ```

5. Since $u\mid u(2u-n)$, this is equivalent to

   ```math
   u\mid \Delta(2u-n).
   ```

6. The primitive row condition gives

   ```math
   \gcd(u,2u-n)=\gcd(u,n)=1.
   ```

7. Hence exact contact requires $u\mid\Delta$.

8. This is impossible for $0<\Delta<u$.

9. Therefore the fixed boundary $\tau_0$ contributes only non-contact
   boundary representatives, which belong to the mesh-clearance branch.

---

## D2-C5 — Terminal Gap-2 Ranks

For the moving boundary contacts, D2-C3 gives $j=U-a$ with
$a=r+1\in\{1,2,3,4\}$.

**Lemma.**  Their gap-2 ranks are exactly

```math
\mathcal T
=
\left\{
L-\left\lceil\frac{aL}{U}\right\rceil:
a=1,2,3,4
\right\}.
```

**Proof.**

1. Apply D2-C1 to $j=U-a$:

   ```math
   \ell_W(U-a)
   =
   \left\lfloor\frac{(U-a)L}{U}\right\rfloor.
   ```

2. Expand:

   ```math
   \frac{(U-a)L}{U}
   =
   L-\frac{aL}{U}.
   ```

3. Since $L$ is an integer,

   ```math
   \left\lfloor L-\frac{aL}{U}\right\rfloor
   =
   L-\left\lceil\frac{aL}{U}\right\rceil.
   ```

4. This proves the displayed set.

**Corollary.**  In the Layer 2 AB regime,

```math
\mathcal T\subseteq\{L-1,L-2,L-3\}.
```

**Proof.**

1. The AB regime gives

   ```math
   \frac47<\frac LU<\frac35.
   ```

2. Therefore

   ```math
   0<\frac LU<1,
   \qquad
   1<\frac{2L}{U}<2,
   ```

   so

   ```math
   \left\lceil\frac LU\right\rceil=1,
   \qquad
   \left\lceil\frac{2L}{U}\right\rceil=2.
   ```

3. Also

   ```math
   \frac{12}{7}<\frac{3L}{U}<\frac95,
   ```

   hence

   ```math
   \left\lceil\frac{3L}{U}\right\rceil=2.
   ```

4. Finally,

   ```math
   \frac{16}{7}<\frac{4L}{U}<\frac{12}{5},
   ```

   hence

   ```math
   \left\lceil\frac{4L}{U}\right\rceil=3.
   ```

5. Substituting these four ceiling values gives only

   ```math
   L-1,\quad L-2,\quad L-3.
   ```

---

## D2-C6 — Selected AB Return Ranks

Let the lower-mechanical AB increment word be

```math
c_i\in\{0,1\},
\qquad
\sum_{i=0}^{m-1}c_i=k.
```

Choose the gap-2 rank origin so that the first AB block begins at rank $0$.
Define

```math
b_0=0,
\qquad
b_{i+1}=b_i+3+c_i
\pmod L.
```

The selected $A$-return rank of block $i$ is

```math
a_i=b_{i+1}-1=b_i+2+c_i\pmod L.
```

Let

```math
C_i=\sum_{r<i}c_r.
```

Then, for the lifted representatives $0\le a_i<L$,

```math
a_i=3i+2+C_{i+1}.
```

**Proof.**

1. Since $b_0=0$ and $b_{i+1}=b_i+3+c_i$,

   ```math
   b_i=3i+C_i.
   ```

2. The selected $A$-return is the final gap-2 rank in the block
   $B^{2+c_i}A$:

   ```math
   a_i=b_i+2+c_i.
   ```

3. Substitute $b_i=3i+C_i$:

   ```math
   a_i=3i+2+C_i+c_i.
   ```

4. Since $C_{i+1}=C_i+c_i$, the formula follows.

---

## D2-C7 — Lemma P Tail-Index Reduction

Normalize the lower-mechanical coordinate by

```math
q(i)\equiv q_0+ki\pmod m,
\qquad
0\le q(i)<m.
```

The increment word is

```math
c_i=1
\iff
q(i)\ge m-k.
```

Lemma P from **IAP-L2-FP** gives the reflected index $i_h$ by

```math
q(i_h)=m-1.
```

**Lemma.**  The reflected selected rank $a_{i_h}$ lies in the terminal set
$\{L-1,L-2,L-3\}$ iff

```math
i_h=m-1.
```

**Proof.**

1. Since $q(i_h)=m-1$, and $m-1\ge m-k$ for $k\ge1$,

   ```math
   c_{i_h}=1.
   ```

2. Therefore

   ```math
   C_{i_h+1}=C_{i_h}+1.
   ```

3. Define terminal distance

   ```math
   d_i=L-1-a_i.
   ```

4. By D2-C6,

   ```math
   d_i=L-1-(3i+2+C_{i+1}).
   ```

5. Since $L=3m+k$,

   ```math
   d_i=3(m-1-i)+k-C_{i+1}.
   ```

6. For $i=i_h$, step 2 gives

   ```math
   d_{i_h}=3(m-1-i_h)+k-C_{i_h}-1.
   ```

7. Because $C_{i_h}\le k-1$,

   ```math
   k-C_{i_h}-1\ge0.
   ```

8. Therefore

   ```math
   d_{i_h}\ge3(m-1-i_h).
   ```

9. By D2-C5, membership in the terminal contact set
   $\{L-1,L-2,L-3\}$ requires

   ```math
   d_{i_h}\in\{0,1,2\}.
   ```

10. Combining steps 8 and 9 gives

    ```math
    m-1-i_h=0.
    ```

11. Hence terminal contact implies $i_h=m-1$.

12. Conversely, suppose $i_h=m-1$.

13. Since $c_{i_h}=1$, the final increment is $c_{m-1}=1$.

14. The total number of ones is $k$, so

    ```math
    C_{m-1}=k-1.
    ```

15. By D2-C6,

    ```math
    a_{m-1}=3(m-1)+2+C_m.
    ```

16. Since $C_m=k$,

    ```math
    a_{m-1}=3m-1+k=L-1.
    ```

17. Thus $a_{i_h}=L-1$, which lies in the terminal set.

18. This proves the equivalence.

---

## D2-C8 — Congruence Form of the Tail Obstruction

Since $q(i_h)=m-1$, the tail condition $i_h=m-1$ is equivalent to

```math
q(m-1)=m-1.
```

Using

```math
q(m-1)\equiv q_0-k\pmod m,
```

the tail condition is equivalent to

```math
q_0-k\equiv -1\pmod m,
```

or

```math
\boxed{
q_0\equiv k-1\pmod m.
}
```

Thus exact endpoint collision in the contact branch is equivalent to the
single origin-sensitive lower-mechanical congruence above.

---

## D2-C9 — Parent-Anchor Phase Form

Let the Lemma P reflected phase be

```math
q_h\equiv p+\Chi_{\mathrm{rab}}-h\pmod n,
\qquad
p=P+2.
```

Let

```math
phase\_to\_index[q_h]=i_h.
```

Let the rooted list of `A -> B` transition phases be

```math
q_0^{AB},q_1^{AB},\ldots,q_{m-1}^{AB},
```

in the cyclic AB-boundary order used by **IAP-L2-FP**.

Assume the parent-anchor rooting convention

```math
q_0^{AB}=p.
```

Then

```math
i_h=m-1
\iff
q_h=q_{m-1}^{AB}
\iff
q_h=\operatorname{pred}_{AB}(p).
```

Equivalently, if

```math
\delta_{AB}^{-}(p)
=p-\operatorname{pred}_{AB}(p)\pmod n,
```

then tail collision is

```math
\boxed{
h\equiv \Chi_{\mathrm{rab}}+\delta_{AB}^{-}(p)\pmod n.
}
```

**Proof.**

1. By definition of `phase_to_index`, $i_h=m-1$ iff $q_h$ is the final element
   of the rooted AB-boundary list.

2. Since $q_0^{AB}=p$, the final element $q_{m-1}^{AB}$ is the predecessor of
   $p$ in the same cyclic AB-boundary order.

3. Thus

   ```math
   i_h=m-1
   \iff
   q_h=\operatorname{pred}_{AB}(p).
   ```

4. Substitute $q_h\equiv p+\Chi_{\mathrm{rab}}-h$:

   ```math
   p+\Chi_{\mathrm{rab}}-h
   \equiv
   \operatorname{pred}_{AB}(p)
   \pmod n.
   ```

5. Rearranging gives

   ```math
   h\equiv
   \Chi_{\mathrm{rab}}+
   p-\operatorname{pred}_{AB}(p)
   \pmod n.
   ```

6. This is the displayed congruence.

---

## D2-C10 — Terminal Selected Rank and Contact Depth

The tail obstruction has a stable selected-rank form, but its support-index
representative is convention-sensitive.  The invariant statement is

```math
i_h=m-1
\iff
a_{i_h}=L-1.
```

The exact moving-boundary contact representatives are independently indexed by
preimage depth

```math
j(r,\tau)=U-(r+1),
\qquad
r=0,1,2,3.
```

Their gap-2 ranks are

```math
\ell_W(j(r,\tau))
=
L-\left\lceil\frac{(r+1)L}{U}\right\rceil.
```

In the Layer 2 AB window this gives the contact-depth table

```math
\begin{array}{c|c|c}
r & j(r,\tau) & \ell_W(j(r,\tau)) \\
\hline
0 & U-1 & L-1 \\
1 & U-2 & L-2 \\
2 & U-3 & L-2 \\
3 & U-4 & L-3
\end{array}
```

Thus terminal selected rank $a_{i_h}=L-1$ coincides in rank with the immediate
moving-boundary contact $r=0$.  However, repository support-phase maps used in
some nonzero-$h$ smoke panels can report the reflected phase with a different
support representative, e.g. $j_h=U-2$ for $h=3$, while still having
$i_h=m-1$.  Therefore the proof must not use the blanket convention-sensitive
claim

```math
i_h=m-1\iff j_h=U-1.
```

The convention-stable facts are:

```math
i_h=m-1
\iff
a_{i_h}=L-1,
```

and exact contacts are classified by the finite depth set

```math
r\in\{0,1,2,3\}.
```

The terminal orientation problem must therefore be handled at the selected-rank
seam, rather than by excluding terminal cases or by identifying a single support
representative.

**Probe note.**  The first terminal seam probe on the pinned final-debt panel
found six cases with

```text
i_h=m-1, j_h=U-1, r=0, theta_{U-1}=tau, orientation=endpoint_tie,
reverse_cross=false.
```

A broader adversarial scan over all available `l2r28*_rows.csv` panels with
Lemma P fields found 27 terminal rows and no `reverse_cross=true` cases, but
falsified the stronger endpoint-seam invariant in 12 nonzero-$h$ smoke rows.
Those failures were concentrated in
`l2r28_orbit_intersection_nonzero_h_smoke_20260706_rows.csv`, with examples at
$h=2,3,5,8$ and $h=3$ mapping to $j_h=U-2$ / depth $r=1$ under the current
support-phase map.

Status: selected-rank terminality is stable; final-support identification is
not.  The exact-contact clearance is proved below by terminal AB block
geometry.

---

## D2-C11 — Terminal Seam Nonreverse Lemma

The reverse cross-arc relation used in the ballot obstruction is strict:
endpoint ties do not count as reverse crossings, and two ranks contained in
the same closed AB block are not reverse cross-arc.  A reverse cross-arc pair
requires endpoints in opposite open arcs in the bad direction.

**Lemma.**  Suppose an active reflected exact-contact collision has terminal
selected rank

```math
a_{i_h}=L-1,
```

equivalently $i_h=m-1$.  Then every moving-boundary exact-contact rank
associated with this terminal collision lies in the terminal AB block

```math
B_{\mathrm{term}}=[L-4,L-1].
```

Consequently the terminal exact-contact presentation is endpoint-tie,
same-arc, or good-cross; it is not a strict reverse cross-arc ballot
obstruction.

**Proof.**

1. Since $i_h=m-1$, D2-C7 gives

   ```math
   c_{m-1}=1.
   ```

2. By D2-C6, the lifted AB block start coordinates satisfy

   ```math
   b_i=3i+C_i.
   ```

3. Since $\sum_i c_i=k$, one has

   ```math
   C_m=k.
   ```

4. Since $L=3m+k$,

   ```math
   b_m=3m+C_m=3m+k=L\equiv0\pmod L.
   ```

5. The terminal selected rank is

   ```math
   a_{m-1}=b_m-1=L-1.
   ```

6. Because $c_{m-1}=1$, the last AB block has length

   ```math
   3+c_{m-1}=4.
   ```

7. Therefore its lifted start is

   ```math
   b_{m-1}=b_m-4=L-4.
   ```

8. Hence the terminal AB block is precisely

   ```math
   B_{\mathrm{term}}=[L-4,L-1].
   ```

9. By D2-C5, the possible moving-boundary exact-contact ranks are

   ```math
   L-1,\qquad L-2,\qquad L-3.
   ```

10. Therefore every such rank is contained in

    ```math
    \{L-1,L-2,L-3\}
    \subset
    [L-4,L-1]
    =
    B_{\mathrm{term}}.
    ```

11. Thus the exact-contact presentation is either an endpoint seam contact or
    a contact internal to the same terminal AB block.

12. By the strict orientation convention at the start of this section, neither
    a seam endpoint tie nor two ranks in the same closed terminal AB block can
    be a reverse cross-arc pair.

13. Hence a terminal exact-contact collision is not a strict reverse cross-arc
    ballot obstruction.

---

## D2-C12 — Exact-Contact Clearance Theorem

**Theorem.**  Every active reflected collision with an exact
compression-boundary contact in the Layer 2 Debt 2 contact branch is
nonreverse: it is endpoint-tie, same-arc, or good-cross, and not a strict
reverse cross-arc ballot obstruction.

**Proof.**

1. By D2-C4, the fixed boundary $\tau_0$ gives no exact orbit contact for
   admissible primitive positive defects.

2. By D2-C3, the only exact contacts come from the moving boundary $\tau$ with
   depths

   ```math
   r\in\{0,1,2,3\},
   \qquad
   j(r,\tau)=U-(r+1).
   ```

3. By D2-C5, their gap-2 ranks lie in

   ```math
   \{L-1,L-2,L-3\}.
   ```

4. A reflected collision can occur only if the reflected selected rank
   $a_{i_h}$ lies in this terminal set.

5. By D2-C7, this is equivalent to

   ```math
   i_h=m-1.
   ```

6. By D2-C7 again,

   ```math
   i_h=m-1
   \Longrightarrow
   a_{i_h}=L-1.
   ```

7. Thus every active reflected exact-contact collision has terminal selected
   rank.

8. By D2-C11, every terminal selected-rank exact-contact collision is contained
   in the terminal AB block/seam and is not strict reverse cross-arc.

9. Therefore all exact-contact reflected collisions in this branch are
   nonreverse.

---

## D2-C13 — Contact Branch Output

The exact-contact branch is closed by the following chain:

```text
reflected collision with exact boundary contact
=> terminal selected rank a_i_h=L-1
=> reflected tail index i_h=m-1
=> c_{m-1}=1
=> terminal block [L-4,L-1]
=> all terminal exact-contact ranks lie in that block
=> not strict reverse_cross.
```

Thus the exact endpoint-contact part of Debt 2 is no longer a continuum
boundary problem and no longer has a terminal-orientation proof debt.  Terminal
cases are real in the current convention; they are handled as terminal
AB-block/seam cases, not excluded or collapsed to a single final-support
representative.

The non-contact boundary representatives remain assigned to the mesh-clearance
branch:

```math
\operatorname{mesh}<\operatorname{dist}_{\mathrm{rot}}
\bigl(\zeta_h,\partial(P_\Delta\cup M_\Delta)\bigr).
```

Combining exact-contact clearance with the mesh-clearance branch gives the
boundary-orientation clearance needed to rule out reverse cross-arc ballot
pairs.

---

## References

**Morse--Hedlund 1940.**  M. Morse and G. A. Hedlund, "Symbolic dynamics II:
Sturmian trajectories," *American Journal of Mathematics* 62 (1940), 1--42.

**Lothaire 2002.**  M. Lothaire, *Algebraic Combinatorics on Words*,
Cambridge University Press, 2002.

**Pytheas Fogg 2002.**  N. Pytheas Fogg, *Substitutions in Dynamics,
Arithmetics and Combinatorics*, Lecture Notes in Mathematics 1794, Springer,
2002.

**Berstel et al. 2009.**  J. Berstel, A. Lauve, C. Reutenauer, F. Saliola,
*Combinatorics on Words: Christoffel Words and Repetitions in Words*, CRM
Monograph Series Vol. 27, AMS, 2009.

**Hardy--Wright 2008.**  G. H. Hardy and E. Wright, *An Introduction to the
Theory of Numbers*, 6th ed., Oxford University Press, 2008.
