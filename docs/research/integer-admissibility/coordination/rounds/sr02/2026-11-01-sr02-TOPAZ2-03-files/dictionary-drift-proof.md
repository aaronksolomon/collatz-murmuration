# Authored successor: signed native dictionary drift

Date: 2026-11-01.
Status: analytic candidate, awaiting noncoauthor review; no numerical execution or remote write.

Material authorship: parent TOPAZ2 /root and internal task /root/repair_theory. The parent proposed dictionary-specific average drift and a separate all-contracting branch. This draft supplies explicit native estimates, including states below a contracting period's fixed point. It is authored research, not independent review.

The frozen [finite-dictionary-precision-draft.md](finite-dictionary-precision-draft.md), Git blob 493c45ede0891b65f81b23ca412e3d2fb184d01a, owns the complete class, the zero-dividend guard, and the conditional precision transfer. Its corrected bytes are not changed. The present addition is substantive in the all-contracting case: native near-return time is linear in fragment count, and fixed fragment count gives an elementary linear error bound.

## 1. Complete class, constants and near-return scope

Use the same fixed finite dictionary of nonempty binary periods, all rotations included. A fragment is an arbitrary nonempty finite substring of one dictionary period repeated indefinitely. Orders, lengths and phases are unrestricted. Consider one native path \(X\to Y\) with \(N\ge1\) steps and at most \(q\) fragments.

For each listed rotation \(P\), write

\[
F_P(x)=\alpha_Px+\frac{\rho_P}{2^{\ell_P}},
\qquad
\alpha_P=\frac{3^{u_P}}{2^{\ell_P}},
\qquad
D_P=2^{\ell_P}-3^{u_P}.
\]

Put

\[
\lambda=\log_2 3,\quad \beta=\lambda-1,\quad
g_P=\frac{\log_2\alpha_P}{\ell_P}
=\frac{u_P\lambda}{\ell_P}-1,\quad
g=\max_P g_P.
\tag{D1}
\]

No nonempty binary period has \(\alpha_P=1\). Since the dictionary is finite, exactly one of these alternatives holds:

- \(g>0\): at least one period is expanding.
- \(g<0\): every period is contracting, with a fixed gap \(\chi=-g>0\).

Thus “zero maximum positive drift” means the second alternative; it does not mean that an individual period has zero drift.

Define finite constants

\[
A=\max_P\{1,|D_P|,\rho_P\},\qquad
B=\max\left(\{2\}\cup
\left\{\frac{\rho_P}{D_P}:\alpha_P<1\right\}\right),
\]

\[
K=\max\left(\{1\}\cup
\left\{\frac{\rho_P}{3^{u_P}-2^{\ell_P}}:\alpha_P>1\right\}\right),
\qquad
C_0=\log_2 A+\ell_{\max}-1.
\tag{D2}
\]

An empty subsidiary maximum is omitted. Contracting fixed points may be zero; this causes no problem. Throughout the native length and height estimates below, assume

\[
X>2B,\qquad E=|Y-X|<X/2.
\tag{D3}
\]

Far selected endpoints inherit the final error inequalities by their trivial \(E\ge X/2\) branch. The intermediate length and minimum bounds are not asserted for far endpoints.

Let

\[
Z=x+K,\qquad H(x)=\log_2(x+K).
\]

Every forward shortcut branch satisfies \(Z_{\rm next}\le(3/2)Z\), since \(K\ge1\).

## 2. The signed native drift lemma

The exact period conjugacy gives

\[
2^{\ell_Pr}\mid D_Px-\rho_P
\tag{D4}
\]

after \(r\) native full periods. If the dividend vanishes and \(r\ge1\), the actual path has returned to the entrance of that period. Its subsequent orbit is trapped in the period's phase states, all at most \(B\). This contradicts \(Y>X/2>B\). This zero branch is retained and disposed of using (D3), not assumed absent.

For a nonzero dividend,

\[
2^{\ell_Pr}\le |D_Px-\rho_P|
\le A(x+1)\le A(x+K).
\]

In particular,

\[
\alpha_P^r(x+K)
=\frac{3^{u_Pr}(x+K)}{2^{\ell_Pr}}\ge\frac1A.
\tag{D5}
\]

The last inequality is also true for \(r=0\). It is the native estimate that permits a bounded affine correction to be absorbed even below a contracting fixed point.

If \(\alpha_P>1\), the choice of \(K\) gives

\[
F_P^r(x)+K\le\alpha_P^r(x+K).
\tag{D6}
\]

If \(\alpha_P<1\), put \(\xi_P=\rho_P/D_P\ge0\). Its exact recurrence is

\[
F_P^r(x)+K
=\alpha_P^r(x+K)+(1-\alpha_P^r)(\xi_P+K).
\]

By (D5),

\[
F_P^r(x)+K
\le J_P\alpha_P^r(x+K),
\qquad J_P=1+A(\xi_P+K).
\tag{D7}
\]

This proof does not require \(x\ge\xi_P\), \(x\ge B\), or an already proved large minimum. Set \(J_P=1\) for expanding periods.

Now let one fragment have length \(h=\ell_Pr+s\), \(0\le s<\ell_P\). Traverse its complete-period prefix first and its remaining \(s\) bits afterward. Equations (D6)–(D7) and the one-step bound imply

\[
H_{\rm out}-H_{\rm in}
\le g_Ph+\log_2J_P+s(\beta-g_P).
\]

Since \(u_P\le\ell_P\), one has \(\beta-g_P\ge0\). Define

\[
C_1=
\max_P\left\{
\log_2J_P+(\ell_P-1)(\beta-g_P)
\right\}\ge0.
\tag{D8}
\]

Then every fragment in the guarded native path satisfies the signed inequality

\[
\boxed{H_{\rm out}-H_{\rm in}\le gh+C_1.}
\tag{D9}
\]

Also, (D4) gives the unchanged native length gate

\[
\boxed{h\le H_{\rm in}+C_0.}
\tag{D10}
\]

For \(r=0\), (D10) follows from \(h\le\ell_P-1\). Every phase and every short fragment is covered.

## 3. Positive drift: the dictionary-specific base

Suppose \(g>0\). Set

\[
R_{\mathscr P}=1+g,\qquad
V=C_0+\frac{C_1}{g}.
\tag{D11}
\]

Combining (D9) and (D10) gives

\[
H_{\rm out}+V\le R_{\mathscr P}(H_{\rm in}+V).
\]

Because \(V\ge C_0\), summing the resulting length gates proves

\[
N\le
\frac{R_{\mathscr P}^{\,q}-1}{R_{\mathscr P}-1}
\bigl(H(X)+V\bigr).
\tag{D12}
\]

Let \(M\) be the actual minimum of the whole finite path. Its tail to \(Y\) has at most \(q\) fragments. Further,
\(Y+K>(X+K)/2\), so \(H(Y)>H(X)-1\). With
\(\theta=R_{\mathscr P}^{-q}\),

\[
H(M)\ge
\theta H(X)-V(1-\theta)-\theta.
\]

Since \(M+K\le(1+K)M\) for positive integer \(M\), this yields

\[
\boxed{
M\ge
\frac{2^{-(V+1)}}{1+K}\,X^{R_{\mathscr P}^{-q}}.
}
\tag{D13}
\]

The conditional precision argument in the frozen core now applies with base \(R_{\mathscr P}\) instead of the generic \(\lambda\). In particular:

- Fixed \(q\) gives the same eventual error lower bound \(cX/(\log X)^\kappa\).
- If \(0<\delta<1\) and \(q\le(1-\delta)\log_{R_{\mathscr P}}\log X\), then in the near-return branch \(N=O((\log X)^{2-\delta})\) and \(M\ge c\exp((\log X)^\delta)\). The final precision upper bound is \((2-\delta)\kappa\log\log X/\log X+O(1/\log X)\).

These statements retain exact returns. The final error bound extends to far endpoints trivially; (D12)–(D13) do not.

For the A/B dictionary, \(g=(3\log_2 3-4)/4\) and
\(R_{\mathscr P}=3\log_2 3/4\), agreeing with the sharper base already present in the frozen A/B appendix. The present constants are conservative; the general result is not advertised as a further improvement to that appendix's constants.

## 4. All periods contracting: native time is linear in fragment count

Suppose \(g=-\chi<0\). Summing (D9) over the whole path gives

\[
H(Y)-H(X)\le-\chi N+C_1q.
\]

The near-endpoint condition gives \(H(Y)-H(X)>-1\). Therefore

\[
\boxed{N<\frac{C_1q+1}{\chi}.}
\tag{D14}
\]

Here \(C_1>0\), because a contracting period has
\(J_P=1+A(\xi_P+K)>1\).

The same inequality on the tail from the actual minimum, after dropping its nonpositive length term, gives

\[
\boxed{
M\ge\frac{X}{2(1+K)\,2^{C_1q}}.
}
\tag{D15}
\]

Both estimates apply without assuming that the path stayed above the periods' fixed points. That is precisely why the native lower estimate (D5) is needed in (D7).

### 4.1 Fixed \(q\): elementary linear error, with no Diophantine import

Put

\[
L_q=\max\left\{1,\left\lceil\frac{C_1q+1}{\chi}\right\rceil\right\}.
\]

For any word of length \(n\le L_q\), its affine numerator satisfies
\(0\le\rho<3^n\), and its integer coefficient
\(3^u-2^n\) is nonzero. Consequently, for \(X\ge2\cdot3^{L_q}\),

\[
\begin{aligned}
|T_w(X)-X|
&=\frac{|(3^u-2^n)X+\rho|}{2^n}\\
&\ge\frac{X-\rho}{2^n}
\ge 2^{-(L_q+1)}X.
\end{aligned}
\]

Under (D3), (D14) supplies \(n=N\le L_q\). Far endpoints already have error at least \(X/2\), so for the complete selected-path class,

\[
\boxed{
X>\max\{2B,\,2\cdot3^{L_q}\}
\quad\Longrightarrow\quad
E\ge2^{-(L_q+1)}X>0.
}
\tag{D16}
\]

No numerical value is evaluated, but this threshold and constant are explicit dictionary-and-\(q\) expressions. The elementary bound \(\rho<3^n\) follows, for example, by maximizing the numerator recurrence at every bit; the all-one word has numerator \(3^n-2^n\).

Thus for fixed \(q\), the defined restricted closest-return precision is \(O(1/\log X)\). This is stronger than the generic logarithmic-form rate and excludes large exact returns without that external estimate.

### 4.2 Growing \(q\), absorption, and the structural consequence

If \(q=o(\log X)\), then \(L_q=o(\log X)\); the threshold in (D16) eventually holds. Its direct affine estimate gives the selected-endpoint upper bound

\[
Q(X;E)\le\frac{L_q+1}{\log_2X}=o(1).
\]

Actual convergence follows for positive near-return precision or a defined restricted closest measure, not for an arbitrary selected endpoint with negative \(Q\).

The same \(q=o(\log X)\) domain is already covered by the reviewed universal short-horizon theorem, since (D14) gives \(N=o(\log X)\). That theorem supplies a stronger logarithmic rate in many growing-\(q\) regimes. The new mechanism is the native signed fragment drift and linear time bound, not an additional independent pressure charge.

A small linear regime is also available. Fix \(0<a<1/C_1\) and assume
\(q\le a\log_2X\). In the near-return branch, (D14)–(D15) give

\[
N=O(\log X),\qquad
M\ge \frac{1}{2(1+K)}X^{1-aC_1}.
\]

Using the same licensed polynomial row-form bound as the frozen core yields
\(E\ge c_aX/(\log X)^\kappa\) eventually. Thus restricted closest-return precision tends to zero even in this stated linear-\(\log X\) fragment regime. The universal short-horizon theorem gives another sufficient linear regime via (D14); no comparison or optimization of these constants is claimed.

In particular, a represented family with \(X\to\infty\) and \(E\le X^{1-\varepsilon}\) for a fixed \(\varepsilon>0\), including exact returns, requires \(q=\Omega(\log X)\) in an all-contracting dictionary. This differs structurally from the positive-drift \(\Omega(\log\log X)\) restriction. If the word is unrepresentable, define its minimal fragment count as \(+\infty\).

## 5. What is and is not sharp

On the unrestricted class of native fragments with nonzero complete-period dividend, the signed drift estimate used to prove (D9) has a local sharpness check. This does not certify sharpness within the guarded near-return domain (D3). For any chosen period \(P\), put \(n=\ell_Pr\). Let \(a_r\) be the unique native entrance residue of \(P^r\) modulo \(2^n\), chosen canonically with \(0\le a_r<2^n\), and choose
\(X_r=a_r+2^n\). Integrality of the affine endpoint forces every prescribed branch native. Then

\[
H(X_r)=\ell_Pr+O(1),\qquad
H(F_P^r(X_r))=u_Pr\log_2 3+O(1).
\]

The second formula also holds when \(u_P=0\), with bounded right side. Thus

\[
H_{\rm out}-H_{\rm in}=g_Pn+O(1).
\]

Choosing a period attaining \(g\) shows that, on this unrestricted local class, a smaller uniform per-bit drift coefficient cannot replace \(g\) with only fixed additive overhead. If \(g>0\), the ratio of these heights tends to \(1+g\), so the corresponding one-fragment height base has the same unrestricted local sharpness.

These are standard native-cylinder lifts. Their selected endpoints need not be near their starts. They do not prove optimality of a near-return precision rate, of the all-contracting constant in (D14), or of a multi-fragment near-return height bound.

The all-contracting near-return class is not vacuous at unbounded lengths. For the dictionary \(\{10\}\), take words
\(1^u0^{\,\lceil u\lambda\rceil-u}\) and sufficiently large native entrance lifts. Their slopes lie strictly between \(1/2\) and 1, and their positive affine intercepts are negligible at sufficiently large lifts, giving \(X/2<Y<X\). They have exactly \(N-1\) minimal \(\{10\}\)-fragments: only their single 10 boundary can join two bits into one alternating fragment. This uses an existing cylinder/two-run construction principle; it is not a new high-precision family.

## 6. Scope, dependency and ownership limits

The dictionary is fixed independently of start and return time. Every estimate uses one actual connected path. Possible dictionary-period cycles are included through the zero-dividend trap argument. None of the near-return length or minimum bounds applies to far endpoints trapped near a small cycle.

The restricted closest metric is defined on its nonempty admitted time set; bit-completeness guarantees this for every start. Prefix closure supplies the whole-path minimum comparison. The inequality remains \(E_*\le E_{\mathscr P,q}\), so these lower bounds do not lower-bound the unrestricted all-time closest error.

No first-descent assumption is used here. Any subsequent composition with a first-descent time theorem is a separate, more restricted consequence. No external basin, period floor, peak cap, numerical threshold evaluation, new fixed-SR02-row exclusion, or external novelty claim is made. The signed drift and explicit constants in this successor require noncoauthor review; the frozen core's unchanged review is reused for its precision-transfer algebra.
