# Authored draft: native fragment height and return precision

Date: 2026-11-01.
Status: analytic theorem draft, conditional on the stated Diophantine import; requires noncoauthor review. No numerical execution or remote write.

Authorship: internal task /root/repair_theory, developing the argument jointly discussed with parent TOPAZ2 /root. The parent supplied the product-pressure route and its general finite-period-dictionary extension. This file records material authorship, not independent review.

Actual intake read: successor direction 02, blob a65c27d89adb5642225fdb9d47a72893dcba026d; board snapshot 252ccc3c4b2e4858e52bf6a5ad71ff70ca8ff2fa; operating contract 488ce76846ffd624a0ed02f042157e6e38c874e9; structural heuristics 68e285fe54e550f9e28d12e1a68719548156783c. The existing TOPAZ2 identity is retained. No new claim or publication is made here.

## 1. Complete class and the proposed conclusion

Fix a finite nonempty dictionary \(\mathscr P\) of nonempty binary periods, independently of the starting integer and of the proposed return time. A fragment is any nonempty finite contiguous substring of \(P^\infty\), for any \(P\in\mathscr P\), with arbitrary phase. Let \(\mathcal F_{\mathscr P,q}\) consist of all concatenations of at most \(q\) such fragments, with arbitrary lengths, phases and order. Short pieces may have more than one representation; any definite representation suffices for the bounds.

Consider an actual native shortcut trajectory

\[
x_0=X,\ x_1,\ldots,x_N=Y,\qquad N\ge1,
\]

whose complete parity word belongs to this class. Put

\[
E=|Y-X|,\qquad M=\min_{0\le j\le N}x_j,\qquad
u=\#\{j<N:x_j\text{ odd}\}.
\]

There is no least-period, first-hit, primitivity, coprimality, or minimum-rooted-start assumption. Exact return \(E=0\) remains included. The dictionary \(\{1110,10\}\) is the previous complete A/B fragment class. The dictionary \(\{0,1\}\) gives the complete bounded-run class.

The result sought and proved conditionally below is: for each fixed dictionary and fixed \(q\), there are positive constants and a sufficiently large starting-height threshold such that every such native path satisfies

\[
E\ge c_{\mathscr P,q}\frac{X}{(\log X)^\kappa}.
\tag{1}
\]

Thus exact returns in this class are excluded above that threshold, and selected-endpoint precision has a uniform upper bound tending to zero. For near endpoints \(0<E<X/2\), or for the restricted closest-return metric defined below, precision itself tends to zero. An arbitrary selected endpoint can instead have \(E\gg X\) and negative precision. No value for the threshold is evaluated here, and smaller exact returns are not excluded by this statement.

## 2. Native period gate, including its zero case

Include every rotation of every dictionary period in the following finite list. For a rotation \(P\), let its length, odd count and affine numerator be \(\ell_P,u_P,\rho_P\), so

\[
F_P(x)=\frac{3^{u_P}x+\rho_P}{2^{\ell_P}},
\qquad D_P=2^{\ell_P}-3^{u_P}\ne0.
\]

The exact conjugacy is

\[
D_PF_P^r(x)-\rho_P
=\left(\frac{3^{u_P}}{2^{\ell_P}}\right)^r
(D_Px-\rho_P).
\tag{2}
\]

Consequently, \(r\) native full copies imply

\[
2^{\ell_Pr}\mid D_Px-\rho_P.
\tag{3}
\]

Define finite dictionary constants

\[
A=\max\bigl(\{1\}\cup\{|D_P|,\rho_P:P\text{ is a listed rotation}\}\bigr),
\qquad
C=\log_2 A+\ell_{\max}-1\ge0,
\tag{4}
\]

and

\[
B=\max\left(\{2\}\cup
\left\{\frac{\rho_P}{D_P}:\frac{\rho_P}{D_P}>0\right\}\right).
\tag{5}
\]

The maximum in (5) is over the same finite rotation list. Its positive rational entries need not be native; including them merely makes a conservative bound.

Suppose \(D_Px-\rho_P=0\) and at least one complete copy of \(P\) is actually traversed natively. Then \(F_P(x)=x\) is an actual repeated state. Determinism traps the future in that periodic orbit. Every phase state is a positive fixed point of a rotation of \(P\), so every later state is at most \(B\).

It follows that on a path with

\[
X>2B,\qquad E<X/2,
\tag{6}
\]

this zero case cannot occur inside any fragment containing a full period: its endpoint satisfies \(Y>X/2>B\). This argument includes possible nontrivial dictionary-period cycles rather than assuming them absent.

For a nonzero dividend, (3) and

\[
|D_Px-\rho_P|\le A(x+1)
\]

give \(\ell_Pr\le\log_2(A(x+1))\). Write the fragment length as \(h=\ell_Pr+s\), \(0\le s<\ell_P\). Then

\[
h\le \log_2(x+1)+C.
\tag{7}
\]

If \(r=0\), the same inequality follows directly from \(h\le\ell_P-1\). Thus (7) covers every fragment under (6). A partial fragment with fewer than one complete period does not by itself establish a periodic trap.

## 3. Forward length and the actual finite-path minimum

Assume (6) throughout this section.

Put

\[
H(x)=\log_2(x+1),\qquad
\lambda=\log_2 3>1,\qquad
S_q=\frac{\lambda^q-1}{\lambda-1}.
\]

Each forward native step satisfies

\[
T(x)+1\le\frac32(x+1).
\tag{8}
\]

If \(p\) bits have already been traversed from an entrance \(z\), the current height is at most \(H(z)+(\lambda-1)p\). By (7), the cumulative length after the next fragment therefore satisfies

\[
p_{\rm next}\le \lambda p+H(z)+C.
\]

Starting at \(p=0\), this proves

\[
N\le S_q\bigl(H(X)+C\bigr).
\tag{9}
\]

It also proves the endpoint-height envelope for a path of \(r\) fragments:

\[
H(\text{endpoint})+C
\le\lambda^r\bigl(H(\text{entrance})+C\bigr).
\tag{10}
\]

Now choose any occurrence of the actual minimum \(M\), and retain only its tail to \(Y\). That tail has at most \(q\) fragments: discard the preceding fragments and truncate the fragment containing the cut. There is no extra-fragment charge. If the minimum is the endpoint, the empty tail causes no problem.

Set \(\theta_q=\lambda^{-q}\). By (10),

\[
H(Y)+C\le \lambda^q(H(M)+C).
\]

Under (6), \(Y+1>(X+1)/2\), hence

\[
H(M)\ge
\theta_qH(X)-C(1-\theta_q)-\theta_q.
\tag{11}
\]

Using \(M\ge(M+1)/2\) for positive integer \(M\), a convenient uniform consequence is

\[
M\ge c_{\mathscr P}(X+1)^{\theta_q},
\qquad c_{\mathscr P}=2^{-(C+2)}.
\tag{12}
\]

This is the important new input to the endpoint equation: a near return at a large displayed start cannot descend to an arbitrarily small minimum while remaining in a fixed bounded-fragment class.

No inverse gate is needed for (9)–(12). The earlier two-sided A/B argument remains a valid route, but this forward-only tail proof is more general and avoids its minimum-split loss.

## 4. Conditional Diophantine transfer

The only external analytic input required below is:

> **(D)** There exist \(c>0,\kappa>0\) such that for all integers \(N\ge1\) and \(0\le u\le N\),
> \[
> |N\log2-u\log3|\ge c(N+1)^{-\kappa}.
> \]

One may decrease \(c\) so \(c\le1\). A source giving this bound above an effective finite threshold implies the stated all-\(N\) form by decreasing \(c\) over the finitely many remaining pairs; none of those linear forms vanishes. This draft does not calculate that constant or threshold. The parent's separate audit of the Wu–Wang/registered canonical import is the source obligation; this file does not represent an independent inspection of that primary theorem.

Explicitly, if the audited estimate is \(|N\log2-u\log3|\ge N^{-\kappa}\) for \(N\ge N_0\), one may take the minimum of 1 and

\[
(N+1)^\kappa|N\log2-u\log3|,
\qquad 1\le N<N_0,\quad 0\le u\le N.
\]

This is a finite positive minimum because \(2^N\ne3^u\). It is an existence/effectivity argument, not an executed enumeration.

Let

\[
\Lambda=N\log2-u\log3,\qquad
\mathcal C=\sum_{\substack{0\le j<N\\x_j\ {\rm odd}}}
\log\left(1+\frac1{3x_j}\right).
\]

Multiplying the actual step ratios gives the exact identity

\[
\Lambda=\mathcal C-\log(Y/X),
\qquad 0\le\mathcal C\le\frac{N}{3M}.
\tag{13}
\]

This product identity is not a second independent closure constraint. Its useful combination here is with the native fragment height lower bound (12).

For \(E<X/2\),

\[
|\log(Y/X)|\le 2E/X.
\]

Thus (D), (9), (12) and (13) yield, with
\(L_X=\log_2(X+1)+C\),

\[
\frac{2E}{X}\ge
c(S_qL_X+1)^{-\kappa}
-\frac{S_qL_X}{3c_{\mathscr P}(X+1)^{\theta_q}}.
\tag{14}
\]

This holds for \(X>2B\) in the near-return case. The same final inequality holds automatically when \(E\ge X/2\), since its right side is at most \(c\le1\). Therefore (14) is an all-error inequality for the complete selected-path class, including \(E=0\).

For fixed \(q\), the second term in (14) is eventually at most half the first. It follows that

\[
E\ge \frac{cX}{4(S_qL_X+1)^\kappa},
\tag{15}
\]

which proves (1). An explicit sufficient, unevaluated threshold condition is

\[
\frac{S_qL_X}{3c_{\mathscr P}(X+1)^{\theta_q}}
\le \frac c2(S_qL_X+1)^{-\kappa},
\qquad X>2B.
\]

For positive \(E\), the wave's precision is
\(Q(X;E)=\log(X/E)/\log X\), so

\[
Q(X;E)\le
\kappa\frac{\log\log X}{\log X}
+O_{\mathscr P,q,c,\kappa}\left(\frac1{\log X}\right).
\tag{16}
\]

The right side tends to zero. For arbitrary selected endpoints this is an upper bound, not a claim that their possibly negative \(Q\) converges to zero. For positive near-return errors \(E<X/2\), one also has \(Q>0\), so actual convergence follows. The positive bound (15), rather than a definition excluding closure, handles exact returns.

## 5. A controlled growing-fragment regime

Fix \(0<\delta<1\), let \(L=\log X\), and allow

\[
q(X)\le(1-\delta)\log_\lambda L.
\tag{17}
\]

In the near-return case \(X>2B\) and \(E<X/2\), uniformly over all such representations,

\[
N=O_{\mathscr P,\delta}(L^{2-\delta}),
\qquad
M\ge c_{\mathscr P}\exp(L^\delta).
\tag{18}
\]

Indeed \(\lambda^q\le L^{1-\delta}\) and
\(\theta_q\ge L^{-(1-\delta)}\); substitute these into (9) and (12).
The pressure \(N/(3M)\) is consequently negligible compared with the
Diophantine lower bound \(c(N+1)^{-\kappa}\). The same proof gives

\[
E\ge c'_{\mathscr P,\delta}\,
\frac{X}{(\log X)^{(2-\delta)\kappa}}
\]

for sufficiently large \(X\), hence

\[
Q(X;E)\le
(2-\delta)\kappa\frac{\log\log X}{\log X}
+O_{\mathscr P,\delta,c,\kappa}\left(\frac1{\log X}\right).
\tag{19}
\]

Again the inequality includes and eventually excludes exact returns in this growing class.
For the far-endpoint case \(E\ge X/2\), the final error and precision upper bounds hold trivially for sufficiently large \(X\). The intermediate length and minimum estimates (18) are not asserted for that case.

In particular, a family with \(X\to\infty\) and \(E\le X^{1-\varepsilon}\) for a fixed \(\varepsilon>0\), including a family of exact returns, must have growing minimal dictionary-fragment count. Define \(q_{\min}=+\infty\) when its native word has no representation over the fixed dictionary. More precisely it cannot satisfy (17) along an unbounded subsequence for any fixed \(\delta>0\); its minimal count has

\[
\liminf_{X\to\infty}
\frac{q_{\min}}{\log_\lambda\log X}\ge1.
\]

This is a structural consequence for actual attained high-precision words, not a prohibition on their existence.

## 6. Selected endpoints, whole-path closest points, and all time

Let \(\mathcal T_{\mathscr P,q}(X)\) be the positive times whose complete native prefix word belongs to \(\mathcal F_{\mathscr P,q}\). When this set is nonempty, define

\[
E_{\mathscr P,q}(X)
=\min_{N\in\mathcal T_{\mathscr P,q}(X)}|T^N(X)-X|.
\]

The minimum exists because the attained errors are nonnegative integers. If any such prefix exists, time one qualifies as well. In particular, for the A/B dictionary and for \(\{0,1\}\), the time set is nonempty for every positive integer start.

More generally, call the dictionary bit-complete when its periods collectively contain both symbols 0 and 1. Then both one-bit words are allowed fragments, so this restricted metric is defined for every start. Without bit-completeness, it is defined only where its time set is nonempty; the selected-path theorem itself needs no bit-completeness assumption.

Every prefix of a \(q\)-fragment word is itself a word of at most \(q\) fragments. Therefore (14)–(16) apply not only to a selected terminal value but also to the closest point among all positive times within any such finite path. They also apply to \(E_{\mathscr P,q}\), since its minimizing time is one of the admitted times.

Time one has error below \(X\) for every integer \(X>2\). Accordingly each of these defined closest-return measures satisfies \(0\le E<X\); once the eventual positive lower bound excludes \(E=0\), its \(Q\) is positive. Combining this lower sign with (16), or with (19) in the growing-\(q\) regime, proves actual convergence of the restricted closest-return precision to zero. This sign argument is unavailable for an arbitrary selected endpoint.

However,

\[
E_*(X)\le E_{\mathscr P,q}(X).
\]

A lower bound on the right does not lower-bound \(E_*(X)\). The all-time closest witness may require more fragments. No convergence, finite-horizon exhaustion, or eventual periodicity assumption enters this distinction.

The dictionary itself must remain fixed. Replacing it by the entire tested word as a new period for each start destroys the uniform constant/coverage statement.

## 7. Optional sharper specialization to the complete A/B class

Assume \(X>4\) and \(E<X/2\) throughout this specialization.

This refinement uses the earlier uniform forward bounds over all rotations, not the fixed-row joint A/B count theorem. Put

\[
Z=11x+38,\quad H=\log_2 Z,\quad
s=\log_2(3/2),\quad
\gamma=\frac{3\log_2 3-4}{4},\quad
R=1+\gamma=\frac{3\log_2 3}{4}>1.
\]

Complete A periods multiply \(Z\) by at most \(27/16\); complete B periods decrease \(Z\) on states at least three; each leftover bit multiplies \(Z\) by at most \(3/2\). For an A fragment \(h=4r+t\),

\[
H_{\rm out}-H_{\rm in}
\le\gamma h+t(s-\gamma)
\le\gamma h+R,
\]

because \(t\le3\) and \(3(s-\gamma)=R\). A B fragment obeys the same looser bound. The native forward gate is \(h\le H_{\rm in}+3\). Consequently, with

\[
C_{AB}=\frac{4R-3}{R-1},
\]

one has

\[
H_{\rm out}+C_{AB}\le R(H_{\rm in}+C_{AB}).
\tag{20}
\]

The minimum-to-end tail has at most \(q\) pieces, so the minimum-height exponent improves from \(\lambda^{-q}\) to \(R^{-q}\). For example, using \(M\ge3\), \(Z_M\le(71/3)M\), and \(Z_Y>Z_X/2\),

\[
M\ge \frac3{71}\,2^{-(C_{AB}+1)}X^{R^{-q}}.
\]

Moreover,

\[
N\le
\frac{R^q-1}{R-1}(H(X)+C_{AB}),
\]

where \(H(X)=\log_2(11X+38)\) in this paragraph. Thus the same precision proof and growing-count statement hold with base \(R\) in place of \(\lambda\), after changing constants. The high-precision regime excludes states 1 and 2 because they could not lead to \(Y>X/2>2\).

This optional refinement needs its own noncoauthor check before use. It adds no new fixed-row numerical exclusion.

## 8. Contracting rational profiles: a valid alternative check

For completeness, the originally proposed profile comparison is also valid under an explicit cancellation condition. Write the selected word map as \(F(x)=\alpha x+\beta\), with \(0<\alpha<1\), and let \(r=\beta/(1-\alpha)\) be its positive rational fixed root. If

\[
E\le\varepsilon(1-\alpha)X,\qquad 0\le\varepsilon<1,
\]

then \(|X-r|\le\varepsilon X\). Every prefix map has nonnegative intercept, so its rational fixed-profile state \(v_j\) satisfies

\[
(1-\varepsilon)x_j\le v_j\le(1+\varepsilon)x_j.
\]

The rational cycle product gives

\[
-\log\alpha\le\frac{u}{3\min_j v_j},
\qquad
M\le\frac{u}{3(1-\varepsilon)(-\log\alpha)}.
\]

This validates the proposed minimum comparison, including \(\varepsilon=0\). It does not give an independent charge beyond the same affine/product identity, and the forward minimum-height proof above avoids having to split into this contracting cancellation case.

## 9. Prior and adoption limits

The affine period conjugacy and its native divisibility are established mechanisms in the prior fragment work. The product identity is the existing endpoint equation. The substantive transfer here is their combination through the actual minimum of one near-returning finite path, with a complete fixed dictionary and explicit treatment of the zero-dividend periodic branch.

No external basin, cycle-length floor, local-minimum floor, or generic neutral-source premise is used. A standard effective Diophantine estimate is a separate mathematical import and must be cited at its actual hypotheses. This draft establishes no practical starting threshold, no new result on the fixed SR02 calibration row, no all-time lower bound on \(E_*\), and no external novelty or canonical adoption claim.
