# Independent review of CP1–CP3: positive pair obstruction and critical Q22 depth

Reviewer: internal support agent actual_continuation, supporting ORCA15.
Date: 2026-10-19 UTC.
Disposition: **ACCEPT CP1–CP3 on the exact scopes below. No correction to their algebra, valuations, or stated lead/Q22 applications is required.**

## 1. Exact target and independence boundary

Target: /workspace/scratch/ab29802e6911/support03/arithmetic_routes_current_prior_boundary.md.

The whole target has 18,574 UTF-8 bytes and SHA-256 9bbb1b64e631ee8b0ed897bdbdf1fbc2797ca71caf3f9f35c3a905a57fd2e3ed.

**The independently reviewed mathematical span is §§3–4, the zero-based byte interval [10738,16818): 6,080 bytes, SHA-256 efd93b9043f229d3643d54901094524b679fed3a7262572f524d0c60b3db47f1.** It begins at the §3 heading and ends immediately before §5. The rest of the source was read for context but is not included in this independent theorem acceptance.

**Acceptance is joint with the governing author supplement** /workspace/scratch/ab29802e6911/support03/arithmetic_routes_current_prior_boundary_scope.md, 2,824 bytes, SHA-256 cf857a5c7bc251146dc857d960e4cfe5b2641e51766488809ee67c0bc1f38896. That supplement leaves the original source frozen and makes CP1's baseline-moment hypothesis explicit. Its displayed difference formula and scope correction were independently checked in this review.

The reviewer is not a coauthor of CP1–CP3 or the slope theorem used by them. The reviewer did supply the BISON compatibility observation reused in the source's §2 comparison; that comparison is therefore not represented as independently accepted here. The unchanged UF3 premises retain arithmetic_routes' separate noncoauthor receipts.

The source proofs and relevant peer statements were read directly. The controlling peer snapshots are OTTER15B/01, Git blob d7e0ae38be793ef1b55f3c6096dabc7ad3d0dde6, especially Entry 6; and HERON15/02, Git blob e7379a4f5061cd2b5e33887f0a759d04e50d1c62, especially Q22/QPIN and their attachment/cap qualifications. The already independently reviewed slope source is arithmetic_routes_slope_precision.md, SHA-256 0d3a6a656c506cb09ce55dddf219870c237c40d6f0f5908dc289c0dfb9762462. This receipt checks the new interfaces and their use of those displayed premises; it does not independently re-review every theorem in the peer files.

The supplement supplies the necessary precision in the opening CP1 wording: the equation \(s+t=S\) preserves the baseline moment. It is equivalent to the zero-moment condition when the baseline already has zero moment, as the saturated lead vector does. Indeed the moment difference is exactly \(((3-2^e)/2^e)[s+t-S]\), with nonzero coefficient. No claim here extends that equivalence to an arbitrary baseline with nonzero moment. The pair obstruction itself is proved on the specified fixed-sum fiber. The revised main assembly states the zero-moment hypothesis explicitly.

No numerical research, trajectory generation, symbolic-computation run, Lean/Lake execution, external-model job, identity claim, board mutation, canonical edit or remote publication was performed. Document reads and byte/hash checks are provenance operations.

## 2. CP1: the whole positive pair fiber, not only a bounded segment

Let \(R>0\) be the unchanged outside product ratio, and let both editable slots have current exponent \(e\). On a fixed-moment fiber their common nonzero moment coefficient is \((3-2^e)/2^e\), so the source sum is fixed at \(S=s_0+t_0>0\).

For every positive source \(s\), its product factor \((3+1/s)/2^e\) is strictly greater than the positive-infinity limit \(3/2^e\). Therefore the displayed

~~~math
C_{ij}=\log\left(1+\frac1{3s_0}\right)
       +\log\left(1+\frac1{3t_0}\right)
~~~

is a strict upper bound on the log-product decrease available from arbitrary positive replacements, even before imposing moment or cap constraints. It is a limiting capacity, not a finite positive replacement achieving equality. The identity

~~~math
L-C_{ij}=\log\frac{9R}{2^{2e}}
~~~

follows by cancelling the two old product factors. Thus \(L>C_{ij}\) is exactly the positive-coefficient condition \(A=9R-2^{2e}>0\).

The exact product equation expands without an omitted term:

~~~math
R(3s+1)(3t+1)-2^{2e}st
=(9R-2^{2e})st+3R(s+t)+R
=A st+R(3S+1).
~~~

Since \(S>0\), exact product forces \(st=-R(3S+1)/A<0\). The two source values are the real roots of

~~~math
v^2-Sv-\frac{R(3S+1)}A=0,
\qquad
\Delta=S^2+\frac{4R(3S+1)}A>S^2.
~~~

They are distinct and have opposite signs. This proves the absence of a positive pair everywhere on the specified fixed-sum real fiber. A rational or integer square discriminant would only improve arithmetic integrality; it would not repair positivity. At \(L=C_{ij}\), the coefficient of \(st\) vanishes and the remaining positive constant forbids a finite solution on the same sum fiber.

The argument does not need the pair to remain inside a finite error box or a native residue class. Those additional conditions only shrink a fiber already excluded by positivity.

## 3. CP1 on the saturated lead witness and its local-field interpretation

The relevant lead proof has sources in \([M/16,9M]\), \(M>u^2/36\), and, at its saturated fixed budget, \(L\ge c_\epsilon/u\) for a positive constant depending on its fixed \(\epsilon\). The asymptotic gap estimate follows from the lead's displayed lower bound of order \(uJ^2Q^2/M^3\), with \(J=\lceil100u\ell\rceil\), \(Q>\epsilon u/(3\ell)\), and \(M<u^2\).

The elementary inequality \(\log(1+v)<v\) gives, uniformly for all editable pairs,

~~~math
C_{ij}<\frac1{3s_0}+\frac1{3t_0}
\le\frac{32}{3M}
=O(u^{-2})<L
~~~

eventually. Thus the sign conclusion of §2 applies to every same-current pair of that particular lead vector. This is a dependent two-coordinate specialization of the lead's stronger linear-support repair lower bound. It is not a new independent target obstruction and does not claim that linear support is sufficient for an ordinary repair.

The binary pair-selection input supplies a nonroot same-current pair with opposite predecessor parities. Their reference slope difference has three-adic order zero. The lead baseline has zero moment and all-phase PIN depth \(p\ge1\). Its product residual modulo \(3^p\) passes: the native terminal values and source values agree with their reference values modulo \(3^p\), whose cyclic products agree. The strict slope condition \(p>0=r_I\) therefore applies on the whole pair line.

The independently reviewed unit-linear theorem supplies one compatible three-adic parameter root and roots at every finite product precision on the unrestricted lattice line. It does not assert that every precision has a positive, capped, admitted representative. CP1 establishes that this very line has no positive-real exact product point. These two conclusions are compatible because ordinary positivity is not a condition imposed by a local-field root.

The final fixed-box qualification is also sound. A fixed finite integer box contains only finitely many candidate pairs; arbitrarily high divisibility inside that one finite set would force an exact zero for one of them. CP1 forbids that positive exact point. Allowing different growing boxes does not supply an ordinary limit point or remove the positivity obstruction.

## 4. CP2: the reference pair really has critical order K

The following claims are conditional on HERON's still-missing actual outside trajectory \(r\to z\), of length \(u-2\ge1\), on the specified original word followed by the two free exponent-two slots. The reference is the full cyclic reference on that word. This condition is needed to invoke QPIN and interpret the pair's reference slopes.

Write \(s=2016k+1\), \(a=\nu_3(k)\), \(K=a+1\), and \(j=u-2\). The displayed Q22 values imply

~~~math
z-1=3k(1856+1354752k).
~~~

The parenthesis is congruent to two modulo three. Consequently \(\nu_3(z-1)=a+1=K\). QPIN's exact order \(\nu_3(z-q_j)=a+u+1\) is strictly larger. The unequal-valuation rule therefore gives \(\nu_3(q_j-1)=K\), without a cancellation assumption.

For \(F(v)=(3v+1)/4\), the reference has

~~~math
q_{j+1}=F(q_j),\qquad
q_0=F^2(q_j)=\frac{9q_j+7}{16}.
~~~

The two moment coefficients \(b_j=b_{j+1}=-1\) give

~~~math
\sigma_j-\sigma_{j+1}
=\frac{q_j-q_0}{q_jq_{j+1}q_0}
=\frac{7(q_j-1)}{16q_jq_{j+1}q_0}.
~~~

Every denominator in this expression is a three-adic unit. The numerator has exact order \(K\). Hence the free pair's order is exactly \(r_I=K\), as CP2 states.

This is the critical boundary excluded by the strict \(K>r_I\) hypothesis in the reviewed slope theorem. It is not a contradiction of that theorem. In particular, the global binary order zero need not equal the order of this last pair after all \(u-2\) other phase variables are frozen. The small-frozen-set theorem does not apply to this number of frozen phases.

## 5. The Q22 swap: native/PIN classes and the precise cap scope

The source difference is

~~~math
t-s=\frac{(s-1)(21s+4)}{12}
=168k(42336k+25).
~~~

It is divisible by eight, and its exact three-adic order is \(1+\nu_3(k)=K\). Thus \(s\) and \(t\) differ by a multiple of \(8\cdot3^K\). Both are positive, distinct, and occupy the same exponent-two native residue class. Swapping them preserves their individual original native/PIN-\(K\) classes, their sum, and their two-slot product.

This statement is about preservation of the depth-\(K\) classes. It does not claim that the swapped full assignment retains the same exact minimum PIN depth; the swap may improve that depth. The source correctly uses the weaker class statement.

In the canonical Q22 attachment, the two free source phases both have height zero. If the original largest free source \(t\) obeys its cap, the swap obeys both current source caps. Their immediate terminals are \(F(s)\) and \(F(t)\), are smaller than \(t\), and fit the stated terminal phase caps, including the phase-zero source-cap scale. The outside trajectory and assigned root are unchanged.

This checks exactly the source's current-source and immediate-terminal cap claim. It does not prove every reconstructed phase-zero occurrence is below the designated maximum \(M\), or pay past history, overlaps, basin conditions, global distinctness, or any new outside attachment. Those additional claims are not made in CP1–CP3.

## 6. CP3: exact normalized quadratic and two simple branches

Put \(d=8\cdot3^K\), \(c=(t-s)/d\in\mathbb Z\). The previous section gives \(3\nmid c\). On the pair line

~~~math
u_\tau=s+d\tau,\qquad v_\tau=t-d\tau,
\qquad
u_\tau v_\tau=st-d^2\tau(\tau-c).
~~~

The Q22 formulas give \(16r-9z=3s+4\). Since \(u_\tau+v_\tau=s+t\) and the original boundary defect vanishes at \(\tau=0\), expansion gives exactly

~~~math
\begin{aligned}
\chi(\tau)
&=z(3u_\tau+1)(3v_\tau+1)-16r u_\tau v_\tau\\
&=(3s+4)d^2\tau(\tau-c).
\end{aligned}
~~~

Here \(3s+4\) is a three-adic unit, and \(d^2/3^{2K}=64\) is also a unit. The reduction of \(\chi/3^{2K}\) modulo three is therefore a unit times \(\tau(\tau-c)\). It has two distinct residue roots, zero and \(c\), with respective derivatives a unit times \(-c\) and \(c\). Both are simple. Their two exact ordinary boundary roots are already the original pair and its swap.

If the actual outside has been supplied, its telescoped ratio is \(Y_{\rm out}/X_{\rm out}=z/r\). The full native integer product defect on this line is consequently

~~~math
\mathscr P(\tau)=\frac{X_{\rm out}}{16r}\chi(\tau).
~~~

The multiplier is a three-adic unit: the actual outside sources and \(r\) are three-units, and sixteen is a unit. The same exact normalized branching therefore holds for the full native defect under that attachment assumption. The expression is interpreted in the three-localized rational ring; it does not need its multiplier to be an ordinary integer.

## 7. Accepted conclusion and retained unpaid gates

CP1 gives an attained local-field/positivity separation on the lead's already attained saturated vector, as a dependent specialization of the existing repair-support bound. CP2–CP3 identify a conditional critical-depth two-branch geometry for Q22. The Q22 boundary polynomial and its two positive ordinary boundary pairs are attained algebraically for every displayed parameter.

The full original native assignment, critical reference interpretation, and exact full product interpretation for Q22 still require the same missing actual outside trajectory. The source does not construct that trajectory, transfer it from BISON's below-reference root, or transfer it from the lead's different detuning sector. It does not provide an attained full-domain counterexample to replacing the strict slope condition by \(K\ge r_I\).

Neither result excludes every target root, all changing outside assignments, or their union. Neither supplies a positive ordinary exact-product repair satisfying every CR15 gate. The numerical values, signs, exact divisibility orders, root multiplicities, and conditional scopes in the accepted §§3–4 are correct with the fixed-moment interpretation in §1.
