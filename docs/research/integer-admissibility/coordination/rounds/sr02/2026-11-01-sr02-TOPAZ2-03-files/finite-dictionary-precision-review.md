# Independent review: fixed-dictionary native return precision

## Verdict, independence, and exact target

**ACCEPT corrected sections 1-7 at their stated scopes, conditional on
the explicitly stated Diophantine input (D).** This includes the optional
sharper A/B specialization in section 7. Section 8's alternative
rational-profile route is unnecessary for this conclusion and is not
certified by this receipt.

Reviewer: internal task repair_certificate. I did not coauthor the
fixed-dictionary theorem. My separately authored short-horizon proof is
a different result and does not make this a self-review.

Reviewed file: finite-dictionary-precision-draft.md, in this artifact
directory. Corrected exact source SHA-256:

641fddea28df975d7ea6dfee0baa1cb6e5184e7131dd7a49b13defacafd42e1d

Published source Git blob:
493c45ede0891b65f81b23ca412e3d2fb184d01a.
I independently fetched this blob after publication and compared its
entire returned UTF-8 text with the reviewed local source: exact match,
16432 characters on each side. The source hash and published pin therefore
identify the same corrected draft.

I read the preceding complete snapshot and then the exact changed
sections, verifying the final hash. The review found a necessary
near-return qualification for the growing-count length/minimum
estimates. It also requested the explicit infinite-count convention for
unrepresentable words. Both are present in this final snapshot.

No trajectory, parameter, root, word, or dictionary enumeration was run.
Executed commands only inspected or hashed source documents. No remote
write or new research identity claim was made.

## 1. The complete dictionary class and native gate

The dictionary is finite, nonempty, and fixed independently of X and N.
Its periods are nonempty binary words; all rotations are included in the
finite constant list. A fragment may have any phase or positive length.
The proof does not silently assume maximal fragments or unique labels.

For a listed period with length ell, odd count u, and numerator rho,
D=2^ell-3^u is nonzero, including all-zero and all-one periods. The exact
conjugacy is

$$
D F_P^r(x)-\rho
=(3^u/2^\ell)^r(Dx-\rho).
$$

When the r copies are native, the left side is integral. Since 3 is odd,
this gives 2^(ell*r) dividing Dx-rho. For a nonzero dividend,

$$
2^{\ell r}\le |Dx-\rho|\le A(x+1).
$$

Adding the leftover fewer-than-ell bits proves h<=log_2(x+1)+C.
The r=0 case is valid independently of whether the dividend vanishes.

## 2. The zero-dividend branch is retained correctly

If Dx-rho=0 and a full copy is native, that copy returns to the same
ordinary integer. Determinism traps all subsequent states in its
periodic orbit. Each phase is a positive fixed point of a rotation of P,
and hence at most the finite dictionary constant B.

Thus X>2B and E<X/2 imply Y>X/2>B, which excludes such a trap on this
particular near-returning path. This does not assume there are no
nontrivial cycles: any native cycle of a dictionary period, including a
hypothetical one, is explicitly included in B. Nor does a short fragment
containing no full period establish a trap.

The same reasoning applies to a truncated fragment after a cut at the
actual minimum. The fixed-dictionary hypothesis is essential here; a
new dictionary containing the complete tested word for every X would
change A,B,C and invalidate the uniform statement.

## 3. Forward length and the tail after the actual minimum

The inequality T(x)+1<=(3/2)(x+1) is valid for both native branches.
Together with the fragment gate it yields exactly

$$
p_{\rm next}\le\lambda p+H(z)+C,\qquad
N\le S_q(H(X)+C).
$$

Solving the associated height envelope gives

$$
H(\text{endpoint})+C
\le\lambda^r(H(\text{entrance})+C)
$$

for r fragments.

Cutting at an occurrence of the actual finite-path minimum and keeping
ONLY the tail cannot increase the number of fragments. Earlier
fragments disappear and the containing fragment is merely truncated.
Thus the tail has at most q pieces, rather than q+1. If the minimum is
the endpoint, the empty tail satisfies the envelope as well.

Under X>2B and E<X/2, Y+1>(X+1)/2. The resulting inequality

$$
H(M)\ge\lambda^{-q}H(X)-C(1-\lambda^{-q})-\lambda^{-q}
$$

and the stated weaker bound

$$
M\ge 2^{-(C+2)}(X+1)^{\lambda^{-q}}
$$

are correct. In particular the constant 2^(-(C+2)) is independent of q;
that uniformity is needed in section 5.

## 4. Diophantine transfer and all-error coverage

Given (D), the finite-small-N adjustment to its constant is legitimate:
every nonempty count pair has 2^N!=3^u, including u=0 and u=N. No
effective numerical onset or finite enumeration is implied by taking
the finite positive minimum.

The native product identity and correction bound are

$$
\Lambda=\mathcal C-\log(Y/X),\qquad
0\le\mathcal C\le N/(3M).
$$

In the near-return case, the reverse triangle inequality, followed by
the proved upper bound on N and lower bound on M, gives exactly equation
(14). The substitution directions are correct: the Diophantine lower
bound decreases with N, while the pressure upper bound increases with
N and decreases with M.

For E>=X/2, equation (14) is true directly because its left side is at
least 1 and its right side is at most c<=1. One does not need the
near-return length or minimum estimates for that branch.

For fixed q, a positive power of X dominates every fixed power of log X,
so the second term is eventually at most half the first. Equations
(15)-(16) follow. E=0 is included in the reasoning and contradicts the
eventual positive lower bound; it is not removed by the definition.

The corrected precision language is important: arbitrary selected
endpoints can have E>>X and negative Q. The result supplies their
uniform UPPER bound tending to zero, not two-sided convergence. A
positive lower sign is additionally available for near endpoints or the
defined closest-return measures.

The stated (D) is licensed, at an unevaluated eventual exponent, by the
adopted absolute Wu-Wang import. This reviewer read canonical IATI-R3 at
blob 87500bf97264acf1a348e3a357d5d5ae5e637687, the quoted absolute theorem
in EIGER01/14 at blob 05f4c1c79c4ad56f929c9eeeb21d6201d7f9956b, and its
independent primary-source audit in HERON14/21 at blob
ccac23ed65f3aab0e8c9050079413aa0c59f17a8. The parent's fresh direct
publisher inspection is an additional source audit, not one performed
by this reviewer. The logical proof here is accepted under (D), with
the source distinction and unknown onset retained.

## 5. Growing q, the correction, and the preserved counterexample

For q<=(1-delta)log_lambda(log X), delta fixed in (0,1), the near-return
bounds uniformly give

$$
N=O((\log X)^{2-\delta}),\qquad
M\ge c_{\mathscr P}\exp((\log X)^\delta).
$$

Here bare log is natural. The pressure is uniformly negligible compared
with c(N+1)^(-kappa). Thus the final lower error bound and upper precision
bound in section 5 follow, and the far-error case remains direct.
Constants may depend on the fixed dictionary, delta, and the fixed
Diophantine constants, not on q(X) or the represented word.

The earlier wording asserted these INTERMEDIATE length/minimum bounds
without the near-return condition. The following exact counterexample
shows why that qualification is necessary:

$$
\mathscr P=\{0,10\},\quad X=2^r,\quad
w=0^r(10)^K,\quad q=2,\quad
Y=M=1,\quad N=r+2K.
$$

This is an actual positive native path. K is arbitrary, while
E=X-1>=X/2 for r>=1. For sufficiently large r its q satisfies the
growing-count condition, but N has no stated polylogarithmic cap and M
does not grow. The corrected section 5 now explicitly confines its
intermediate bounds to X>2B,E<X/2 and extends only the final
error/precision inequality to the far-error case. The counterexample
therefore remains a valid method boundary and is not a counterexample
to the accepted theorem.

For attained errors E<=X^(1-epsilon), epsilon fixed positive, the
liminf fragment-count consequence follows by contradiction along an
unbounded subsequence satisfying the growing-q upper bound. The final
text defines q_min=+infinity for a word with no representation, resolving
the non-bit-complete dictionary domain.

## 6. Restricted closest returns versus all time

Every positive prefix of a q-fragment word has at most q fragments. If
the admitted-time set is nonempty, time one is admitted. Therefore its
minimum error exists by well-ordering of nonnegative integers and is
below X for X>2. Once the positive lower bound excludes zero at large X,
Q is positive, and the displayed upper bound proves actual convergence
to zero for this restricted closest-return metric and for the closest
point along any admitted finite path.

Bit-completeness ensures the time set is nonempty for every start. The
text separately handles dictionaries without both symbols and does not
invent a minimum over an empty set.

The relation E_*<=E_restricted is in the correct direction. The theorem
gives no lower bound for E_*. Its all-time attaining word could require
more fragments. No convergence or exhaustion of future states is
assumed.

## 7. Sharper A/B specialization independently checked

The corrected section starts with X>4,E<X/2. Such a path cannot visit 1
or 2, because it would remain in their known cycle and could not end
at Y>X/2>2. Hence M>=3, as required by the B-period contraction.

For Z=11x+38, all rotations of A have numerator at most 38 and therefore
multiply Z by at most 27/16. A complete rotated B period decreases Z
for x>=3. Each leftover bit multiplies Z by at most 3/2.

With gamma=(3 log_2 3-4)/4 and R=1+gamma, the identity
3(log_2(3/2)-gamma)=R is exact. It gives the stated fragment height
increment gamma*h+R. The A gate gives h<=H_in+3. For B, its positive
dividend x-d_B and the forward gate 4^r dividing x-d_B give the same
looser bound; zero dividends 1 or 2 have already been excluded.

Consequently C_AB=(4R-3)/(R-1) yields

$$
H_{\rm out}+C_{AB}\le R(H_{\rm in}+C_{AB}).
$$

Also C_AB=4+1/(R-1)>3, so summing fragment lengths bounded by H_in+3
gives the asserted length envelope. The tail argument, Z_Y>Z_X/2, and
Z_M<=(71/3)M give the displayed minimum bound uniformly in q.
All fixed-q and growing-q precision arguments therefore transfer with
base R, as claimed. No new fixed-SR02-row numerical exclusion follows.

## 8. Strongest comparison and disposition

The period conjugacy, dyadic native gate, and product identity are
inherited mechanisms. AGATE2/04 CNR1-CNR2, inspected at blob
b28caa98be8d769835f87cc8a8aa1ee36b33df9a, gives the independent global
detuning/depth route and the complete short-logarithmic-horizon theorem.

The distinct structural input here is the forward height bound on the
actual minimum-to-end tail of a fixed-dictionary path. It supplies a
positive power-of-X minimum for each fixed q and a stretched-exponential
in log X minimum in the controlled growing-q regime. This remains
useful beyond the unrestricted fixed logarithmic-time domain. It does
not introduce a second product budget or require the earlier fixed-row
31-fragment theorem.

The corrected draft establishes a complete class theorem and a
high-precision fragment-count necessity. It establishes no high-Q
counterfamily, no bound for unrestricted all-time E_*, no optimum
fragment threshold, and no canonical or external novelty claim.
Internal review, immutable repository delivery, and canonical adoption
remain separate statuses.
