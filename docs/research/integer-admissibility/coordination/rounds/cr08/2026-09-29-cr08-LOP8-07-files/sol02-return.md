---
fingerprint: sha256:e79d7f2c782f09faa3f6eb489610118c813c9d2b617cdfa1482ee326492cf338
generated_at: '2026-09-29T23:32:29Z'
model: gpt-5.6-sol
prompt_key: cr08_theory
prompt_version: '1.0'
schema_version: '2.0'
tnh_scholar_generated: true
trace_id: 00b1e3f523764ce8adf19d579dc0aa3d
---

## Disposition

**O4, O6, the numerical arms of O7, and O8.7–O8.16 are correct under the inherited ORCA-SP0/R0 bounded-carrier hypotheses.** O5’s conclusion is also correct, but its invocation of RR-R19 does not cover the terminal case \(r=u-1\); a short direct argument repairs it. O7/O8 should explicitly retain \(1\le m\le m_*\): without that bound, O8.11 is false as a first-period statement.

The decisive obstruction is not a formula error but a missing firing theorem. RR-R56 supplies no lower bound on \(U\), \(V\), or \(V_{\rm ex}\). The adverse assignment

\[
U=V=0,\qquad F=m_*
\]

is compatible with every supplied prior and every O4–O8 inequality. In that branch O6 and O7 Arm B never fire, O7 Arm A is merely a vacuous survivor upper bound, and O8.15 reads \(0\le\sum_v|\mathcal B_v|\). O8.16 may type some members of the already maximal complement, but there is no supplied upper budget on those failures. Thus the advertised support optimization cannot by itself yield exclusion or even force a nonempty survivor population.

The strongest unconditional numerical consequence remains RAVN7/02’s audited global-complement charge O8.1/O8.5. O4–O8 add correct conditional local structure, not a row exclusion.

---

## 1. O4: boundary layer, rounding, and CRT capacity

Write

\[
\alpha:=\frac QD=q_*+\theta,\qquad 0<\theta<1.
\]

Because \(A=\max\{q_*+1,R+1\}\), the layer in O4.4 is the consecutive integer interval

\[
I(S)=[A,B_S]_{\mathbb Z},\qquad
B_S:=\min\left\{m_*,\left\lfloor \alpha+S\right\rfloor\right\},
\]

with

\[
N(S)=(B_S-A+1)_+.
\]

This handles all endpoint cases correctly. In particular, if \(\alpha+S\) is an integer, that endpoint is included because O4.4 uses \(m-\alpha\le S\). Empty and upper-clipped layers cause no problem.

For a downward survivor, O1 and RR-R59 give

\[
\frac{M_m}{D}
=m-\frac QD
\ge
\frac{2^v3^{u-1-r}}D.
\]

Since \(j_r=v+2\) and \(j_r\ge r\), one has \(r\le v+2\), hence

\[
m-\frac QD
\ge
\frac{2^v3^{u-v-3}}D
=
\frac1{27\delta_3}\left(\frac23\right)^v.
\]

Thus O4.3 is valid. If \(m\in I(S)\), then

\[
\left(\frac23\right)^v\le 27\delta_3S,
\]

or equivalently

\[
v\ge
\log_{3/2}\frac1{27\delta_3S}.
\]

Since \(v\ge0\) is integral, this is exactly \(v\ge k(S)\) with O4.5. Equality at a logarithmic boundary is handled correctly by the ceiling.

For \(k=k(S)\), the two conditions

\[
2^k\mid m,\qquad m-G\not\equiv-x_0\pmod3
\]

leave exactly two residue classes modulo \(3\cdot2^k\). Each fixed residue class modulo \(M\) occupies at most \(\lceil N/M\rceil\) points of an arbitrary interval of \(N\) consecutive integers. Therefore

\[
\#\bigl(\mathscr S_b^{\ne0}(L)\cap I(S)\bigr)
\le
\min\left\{
N(S),
2\left\lceil\frac{N(S)}{3\cdot2^{k(S)}}\right\rceil
\right\},
\]

and O6.2 is the correct set-typed version of O4.9.

The strict inequality in O4.11 is necessary. At

\[
S=\frac1{27\delta_3}\left(\frac23\right)^{k-1}
\]

a valuation-\((k-1)\) survivor is not excluded by O4.3, because equality is possible. Thus O4.11 is correct as written for \(k\ge1\), but not with \(<\) replaced by \(\le\).

**Qualification.** When \(k(S)=0\), this is only the existing ternary two-of-three capacity. Small \(\delta_3\) enlarges the formal scale but does not guarantee \(I(S)\ne\varnothing\): the layer can be removed by the lower endpoint \(A\), clipped by \(m_*\), or absent in rows without the selected mass window.

---

## 2. O5: legal completion and the terminal repair

For an actual child \(K\) with first edit \(r\),

\[
K_t=L_t\quad(t<r),\qquad K_r\le L_r-1.
\]

For every \(r<t<u\), legality gives directly

\[
K_t\le K_r+U_t-U_r
\le L_r-1+U_t-U_r,
\]

and of course \(K_t\le L_t\). Hence

\[
K_t\le
K_t^+:=
\min\{L_t,L_r-1+U_t-U_r\}.
\]

This proves the needed maximal-completion comparison without requiring RR-R19 at the terminal endpoint. Moreover,

\[
\begin{aligned}
L_t-K_t^+
&=
\left(L_t-L_r+1-U_t+U_r\right)_+\\
&=
\left(
1-\sum_{i=r}^{t-1}
(a_i+L_i-L_{i+1})
\right)_+\\
&=
\left(1-\sum_{i=r}^{t-1}g_i(L)\right)_+.
\end{aligned}
\]

This establishes O5.2 for \(r<t<u\). RR-R19 justifies the same profile as the legal maximal completion when \(r+1<u\).

The original proof citation misses \(r=u-1\), because then \(\ell=r+1=u\), outside RR-R19’s hypothesis \(\ell<u\). The conclusion nevertheless remains true: there are no later editable columns, and the first edited top cell alone gives O1.

A clean endpoint-safe definition is

\[
p_r:=\min\{i\in[r,u-1]:g_i(L)>0\},
\qquad
\zeta_r:=p_r-r.
\]

This minimum exists because

\[
\sum_{i=r}^{u-1}g_i(L)
=z-U_r+L_r>0.
\]

Thus \(g_r,\ldots,g_{r+\zeta_r-1}=0\), while \(g_{r+\zeta_r}>0\), with the empty zero run allowed when \(\zeta_r=0\). O5.2 then forces the top cells in columns

\[
r,r+1,\ldots,r+\zeta_r
\]

into every filter with first edit \(r\). This includes \(r=u-1\), where necessarily \(\zeta_r=0\).

Along a zero-gap run,

\[
j_{t+1}-j_t=1+g_t=1,
\]

so the cell masses have ratio \(2/3\). Their sum is

\[
\begin{aligned}
M_m
&\ge
\sum_{s=0}^{\zeta_r}
2^{j_r+s-2}3^{u-1-r-s}\\
&=
2^v3^{u-1-r}
\sum_{s=0}^{\zeta_r}\left(\frac23\right)^s\\
&=
3\cdot2^v3^{u-1-r}
\left(1-\left(\frac23\right)^{\zeta_r+1}\right).
\end{aligned}
\]

Hence O5.3 is correct after this terminal-case repair.

---

## 3. O6: consecutive support and leading-class isolation

The sequence \(j_t\) is strictly increasing, with

\[
j_{t+1}-j_t=1+g_t(L)\ge1.
\]

If valuation \(k\) is represented at phase \(r_k\), so \(j_{r_k}=k+2\), and \(k+1\) is also represented, then the corresponding \(j\)-values differ by one. Strict integral increase forces

\[
r_{k+1}=r_k+1,\qquad g_{r_k}(L)=0.
\]

Thus O5 forces at least the first two top cells into the valuation-\(k\) survivor’s filter.

For \(k=k(S)\ge1\), put

\[
a_k=\frac1{27\delta_3}\left(\frac23\right)^k.
\]

The ceiling definition gives exactly

\[
a_k\le S<\frac32a_k.
\]

The first two forced cells give

\[
m-\frac QD
=\frac{M_m}{D}
\ge
\left(1+\frac23\right)a_k
=\frac53a_k
>\frac32a_k>S,
\]

contradicting \(m\in I(S)\). Therefore O6.7 is correct.

This conclusion is conditional on the existence of a valuation-\(k\) nonempty survivor in the selected layer. It does not force such a survivor, and it does not itself produce a bounded multiplier of valuation \(k+1\).

---

## 4. O7: exact first-disagreement typing

Let \(1\le m\le m_*\) and \(v=\nu_2(m)\). Put

\[
s=v+2.
\]

Since \(4m\) has exact binary valuation \(s\),

\[
x_0+4m\equiv x_0\pmod{2^s},
\qquad
x_0+4m\not\equiv x_0\pmod{2^{s+1}}.
\]

Parity-prefix coding is bijective modulo powers of two, so the trial and parent share their first \(s\) physical parity bits and differ at position \(s\).

The inherited large-row bound is stronger than O7.1 records:

\[
m\le m_*<\frac{2^{n-2}}3<2^{n-3}.
\]

Consequently \(v\le n-4\), and hence

\[
s\le n-2,\qquad s+1=v+3\le n-1.
\]

Thus every relevant first disagreement occurs strictly before the complete length-\(n\) word. This is what excludes terminal-mismatch typing for these sources.

Now inspect the bit at \(s\).

* If \(s\) is a zero-position of \(w(L)\), the trial flips it to one. At prefix length \(s+1\), it exceeds the parent upper barrier.
* If \(s=j_t(L)\) and \(L_t=0\), then

  \[
  s=t+U_t=\left\lfloor\frac{tn}{u}\right\rfloor.
  \]

  Since \(\gcd(n,u)=1\) and \(1\le t<u\),

  \[
  t<
  \frac{(s+1)u}{n}
  <t+1.
  \]

  Hence the descendant lower barrier at length \(s+1\) requires \(t+1\) ones, while the flipped trial has only \(t\).
* If \(s=j_t(L)\) and \(L_t>0\), then

  \[
  s+1=t+U_t-L_t+1\le t+U_t
  =\left\lfloor\frac{tn}{u}\right\rfloor,
  \]

  so the trial still satisfies the lower barrier after deleting that parent one. The first disagreement itself is legal.

Therefore, for the bounded carrier,

\[
v\notin\mathcal V_L
\quad\Longrightarrow\quad
\operatorname{FirstBad}_L(m)=v+3<n.
\]

This proves O7.2–O7.5 and O8.11 in their intended bounded scope.

### Cylinder typing

At the selected depth \(b\):

\[
v+3\le b
\]

means that \(m\) is already outside every legal depth-\(b\) cylinder. It is an initially prefix-illegal source, not a member of any \(\mathscr F_P\).

If instead

\[
b<v+3<n,
\]

then \(m\) lies in the unique legal cylinder determined by its first \(b\) bits and belongs to that cylinder’s \(\mathscr F_P\).

Thus O8’s typing clarification is correct, but the global count generally splits across many cylinders. It cannot be inserted into one fixed RR-R55 count.

These failures are not complete terminal mismatches and cannot be the empty-child source: they leave the legal corridor before completion. Nevertheless, the same integer multiplier may be a landing target of another source, so source-failure and landing-target counts remain non-additive.

### O7 capacities

Arm A follows because all layer survivors then have valuation at least \(k+1\), giving two CRT classes modulo \(3\cdot2^{k+1}\).

In Arm B, O6 gives \(k+1\notin\mathcal V_L\), so the entire bounded exact-valuation class contributes

\[
N_{k+1}(m_*)
=
\left\lfloor\frac{m_*}{2^{k+1}}\right\rfloor
-
\left\lfloor\frac{m_*}{2^{k+2}}\right\rfloor
\]

global first-disagreement failures. O7.6 correctly separates exact valuation \(k\), which occupies two classes modulo \(3\cdot2^{k+1}\), from valuations at least \(k+2\), which occupy two classes modulo \(3\cdot2^{k+2}\).

A finite firing caveat is essential: \(N_{k+1}(m_*)\) can be zero if \(2^{k+1}>m_*\). Thus Arm B’s geometric support deletion need not have any bounded source cost. O7.9’s \(m_*/8+O(1)\) is an asymptotic description, not a uniform positive lower bound.

Without the inherited bound \(m\le m_*\), O8.11 would not be valid: if \(2^n\mid4m\), the first \(n\) parity bits agree with the parent, so no first-period failure follows even though \(\nu_2(m)\) lies outside the finite support. The bounded qualifier should therefore be displayed explicitly.

---

## 5. O8 support runs and exact candidate capacity

For \(v\in\mathcal V_L\), strict increase of \(j_t\) makes the representing phase \(r_v\) unique. If

\[
v,v+1,\ldots,v+\ell_v-1\in\mathcal V_L,
\]

then successive represented \(j\)-values differ by one, hence

\[
r_{v+s}=r_v+s,\qquad
g_{r_v+s}(L)=0
\quad(0\le s<\ell_v-1).
\]

Therefore \(\zeta_{r_v}\ge\ell_v-1\), and O5 forces at least \(\ell_v\) top cells. For a downward survivor of valuation \(v\),

\[
\begin{aligned}
m-\frac QD
&=\frac{M_m}{D}\\
&\ge
\frac{2^v3^{u-1-r_v}}D
\,3\left(1-\left(\frac23\right)^{\ell_v}\right)\\
&\ge
\frac1{27\varepsilon}\left(\frac23\right)^v
\,3\left(1-\left(\frac23\right)^{\ell_v}\right),
\end{aligned}
\]

because \(r_v\le v+2\). Thus O8.10 is correct, including terminal support runs.

The sets \(\mathcal B_v\) are genuine integer sets, not relaxed histograms. Exact valuation \(v\) specifies one residue modulo \(2^{v+1}\), while the return-unit gate leaves two residues modulo three; CRT therefore gives two residue classes modulo \(3\cdot2^{v+1}\), intersected with the explicit threshold interval. Every exclusive downward nonempty survivor lies in the corresponding \(\mathcal B_v\), so

\[
V_{\rm ex}\le\sum_{v\in\mathcal V_L}|\mathcal B_v|
\]

is correct. It remains a one-sided capacity bound: membership in \(\mathcal B_v\) does not realize a legal child or survivor, and \(V_{\rm ex}\) omits downward sources in the possible sign-overlap region.

Similarly, the exact valuation classes partition the bounded carrier, so O8.16 follows from the first-disagreement result:

\[
F_{\rm first}\ge
\sum_{\substack{0\le v\le\lfloor\log_2m_*\rfloor\\v\notin\mathcal V_L}}
N_v(m_*).
\]

O8.1–O8.5 are also correct: every complete block of six in \(J\) contains exactly two \(J_{\rm new}\) residues. O8.6 has only the stated unclipped meaning. The reciprocal-excess scale can disappear when \(R+1\) raises the lower endpoint, \(m_*\) clips the upper endpoint, or \(J\) is empty.

---

## 6. The adverse empty-survivor branch

Suppose the bounded nonempty-child survivor population is empty:

\[
U=V=0.
\]

Then exactly

\[
F=m_*.
\]

The consequences are:

1. For every layer,

   \[
   |\mathscr C_b^{\ne0}(L)\cap I(S)|=N(S),
   \]

   so O4’s lower bound is true but weaker than the known exact value.
2. O5 has no survivor witness to which its surcharge can be applied.
3. O6’s antecedent is false.
4. Every O7 layer is in Arm A, with

   \[
   0\le
   2\left\lceil\frac{N(S)}{3\cdot2^{k+1}}\right\rceil.
   \]

   Arm B and its typed failure class do not fire.
5. O8.15 becomes

   \[
   0\le\sum_v|\mathcal B_v|.
   \]

6. O8.16 may still identify unsupported valuation classes as first-disagreement failures, but its sum is at most \(m_*=F\) and has no conflicting upper budget.

This branch also permits the separately typed empty-child source: \(U=V=0\) means no **nonempty-child** survivor, not that every candidate fails its parity prefix. The rest of \(F\) can consist of initial prefix failures, later prefix failures, terminal mismatches, and at most the exceptional empty child.

It is compatible with the reviewed global bounds. In particular, if

\[
c_R:=\left\lceil\frac{2R}{3}\right\rceil,
\]

then \(J_{\rm new}\) is contained in the downward residues not already removed by the ternary gate, so \(|J_{\rm new}|\le c_R\). Hence

\[
m_*-2c_R+|J_{\rm new}|\le m_*,
\]

and RAVN7/02’s O8.1 is satisfied by \(F=m_*\). The global ternary-pruning conclusion \(F\ge h_*\) for \(m_*\ge16\) is also automatically satisfied.

Accordingly, the sentence in O8 suggesting that O8.15 might become “too small to meet the survivor demand left by RR-R56” is inaccurate under the supplied imports: RR-R56 leaves no survivor demand. Such a demand would require an independent upper bound on \(F\), or a lower occupancy theorem for \(U+V\) or \(V_{\rm ex}\).

---

## Correctness, novelty, and exclusion usefulness

* **Correctness:** O4, O6, O7, and O8 are valid with the bounded-carrier and typing qualifications above. O5 is valid after repairing the \(r=u-1\) proof gap.
* **Novelty:** O4–O6 are legitimate same-filter compositions of O1, RR-R19, and RR-R59. O7’s first-disagreement mechanism is substantially a valuation-class extraction from RR-R23/R24 rather than a new parity principle. O8 is a useful integer packaging of those conditional statements.
* **Exclusion usefulness:** No exclusion follows. The strongest unconditional count remains RAVN7/02’s O8.1/O8.5. O4/O8 can sharpen survivor capacities, and O7 can type failures when its leading-class arm fires, but neither occupancy nor a failure-capacity contradiction is supplied. Tall or irregular parents do not invalidate the formulas; they remain part of the nonfiring freedom. Finite no-window rows and depth-specific RR-R55 gaps also remain uncovered.

## Next discriminators

1. **Sharpest:** prove an upper bound on the global nonempty-survivor complement \(F\), or an explicit lower bound on \(U+V\) or \(V_{\rm ex}\), strong enough to exclude \(U=V=0\).
2. Establish a same-parent resource bound on the union of O8.16 first-disagreement classes, explicitly separating failures before depth \(b\), failures distributed among legal cylinders, terminal mismatches, the empty child, and multiplier reuse as landing targets.
3. Only after such a firing theorem, optimize the exact \(\mathcal B_v\) endpoint counts and support runs, including the sign-overlap interval omitted by \(V_{\rm ex}\); support optimization alone cannot change the present disposition.