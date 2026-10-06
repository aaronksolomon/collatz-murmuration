My read: the reduction is not superficial. L1–L4 appear to have turned the integer-cycle problem into a much narrower compatibility problem. But L5-main is still sitting exactly where Collatz-like difficulty would naturally concentrate: a forced dyadic parity-cylinder phase must miss a narrow AB/mechanical window. The key question is whether the single-cone miss is genuinely forced, or whether the proof must use multiple contacts / global consistency rather than one local mismatch.

Some relevant background: the one-to-one relation between finite parity vectors and residues modulo powers of 2 is classical in the Terras/Lagarias/Rozier line of work, so the triangular-address/suffix-residue object is not ad hoc. Recent work also continues to focus on parity vectors and accelerated-map residue structure, though not apparently in your AB/mechanical frame.   The AB word side is naturally close to Christoffel/mechanical-word balance theory, where balanced words discretize rational rotations.   That pairing — dyadic parity cylinder versus mechanical/Christoffel extremizer — is where your genuinely new structure seems to be.

1. The most important pressure point

The current L5 target is:

0 < \Gamma_t
=
3^o\rho^A_t-D(2^\ell r_2(s)-c_v)
\le D3^o\mathcal B,
\qquad
\mathcal B=O(m_A/n).

Equivalently, the exact singleton suffix residue must land just below the AB coordinate at the first positive mismatch.

I would not try first to prove the uniform one-cone bound

\Delta_t/(D m_A)\ge c_0>0

in isolation. It is probably too strong unless every symbol in “legal low-entry singleton hard survivor” is used. The local cone alone may allow synthetic alignments. The better proof target is likely:

\text{hard-band survivor}
\Longrightarrow
\text{two or more independent low-credit contacts},

then use the incompatibility of their transported residue equations.

That gives a stronger object than a single \Gamma_t.

2. A concrete new route: two-contact elimination of r_2(s)

Suppose the hard band gives two low-credit / active contacts, indexed i and j, each with a transported equation of the form

0<\Gamma_i
=
3^{o_i}\rho^A_i
-
D(2^{\ell_i}r_2(s)-c_i)
\le
D3^{o_i}\mathcal B,

0<\Gamma_j
=
3^{o_j}\rho^A_j
-
D(2^{\ell_j}r_2(s)-c_j)
\le
D3^{o_j}\mathcal B.

Now eliminate the singleton phase r_2(s). Multiply the first equation by 2^{\ell_j}, the second by 2^{\ell_i}, and subtract:

2^{\ell_j}\Gamma_i-2^{\ell_i}\Gamma_j
=
2^{\ell_j}3^{o_i}\rho^A_i
-
2^{\ell_i}3^{o_j}\rho^A_j
+
D(2^{\ell_j}c_i-2^{\ell_i}c_j).

This is useful because the unknown dyadic singleton residue disappears. The right side is now an AB/mechanical numerator relation plus known transported offsets. If both contacts are hard-band small, then the left side is also small:

\left|
2^{\ell_j}\Gamma_i-2^{\ell_i}\Gamma_j
\right|
\lesssim
D\mathcal B
\left(
2^{\ell_j}3^{o_i}
+
2^{\ell_i}3^{o_j}
\right).

So the problem becomes:

\left|
2^{\ell_j}3^{o_i}\rho^A_i
-
2^{\ell_i}3^{o_j}\rho^A_j
+
D(2^{\ell_j}c_i-2^{\ell_i}c_j)
\right|
\text{ cannot be that small.}

This is a different kind of obstruction from the one-cone gap. It is no longer asking whether one transported residue hits one interval. It asks whether the same singleton phase can make two AB active cells simultaneously small.

That feels much more promising.

Why: single residue-window hits are often hard to rule out. But simultaneous hits, after eliminating the hidden phase, can produce a rigid determinant-like obstruction.

I would make this the next serious spike.

Experiment to run

Search synthetic hard-band records where one \Gamma_t is small. Then measure whether a second active contact exists and compute the eliminated quantity

\Xi_{i,j}
=
2^{\ell_j}3^{o_i}\rho^A_i
-
2^{\ell_i}3^{o_j}\rho^A_j
+
D(2^{\ell_j}c_i-2^{\ell_i}c_j).

Track

\frac{|\Xi_{i,j}|}
{D m_A(2^{\ell_j}3^{o_i}+2^{\ell_i}3^{o_j})}.

If this ratio is bounded away from zero in all legal or near-legal records, then L5 may want a two-contact phase-separation lemma, not a single-cone lemma.

3. Strengthen the hard-band geometry: force recurrence, not one contact

Your current pipeline uses:

1. global low-credit trough;
2. first mismatch after trough;
3. first mismatch is positive child;
4. one-cone residue miss needed.

The risk is that this turns a global condition into a single local obstruction. Collatz-like systems often defeat single local obstructions by delayed compensation.

A better structural lemma would be:

G_A^-(w)\le C/n,
\quad
M/m_A=1+O(1/n)

forces not merely one low-credit trough, but a sequence of active troughs whose spacing is controlled by the AB/mechanical wells.

Something like:

\#\{t: 0\le A_t-q_t\le K m_A/n\}
\ge c n

or weaker,

\text{there exist two such contacts separated by a nontrivial AB phase gap.}

Even two contacts may be enough, because of the eliminated equation above.

The current one-sided centered defect G_A^- is an obstacle: positive overshoots can be hidden. So the useful intermediate target might be:

\text{one low-credit trough + one positive child}
\Longrightarrow
\text{either upper-scale escape or another low-credit trough}.

That would convert the shielding problem into a recurrence/contact-generation theorem.

4. The pure low-address starvation theorem is probably too broad

The proposed pure theorem

\min\{R(w): |w|=n,\ |w|_1=u\}\ge 2^{cn}

has the right entropy heuristic, but it looks perilously close to a deterministic finite-time stopping-density theorem.

Reason: R<2^B means that a small integer realizes a long prescribed parity vector. So a pure row-count starvation result is essentially saying:

No small integer can sustain near-critical odd density for n accelerated steps.

That is a Collatz-hard-looking assertion. Tao-style results show strong “almost all” descent behavior, but deterministic exceptional-orbit exclusion is a much harder category; recent distributional work still frames this kind of mixing/equidistribution as conjectural or unresolved in related forms.

So I would not spend main proof energy on the pure version.

The AB-conditioned version is much better:

\text{low triangular address}
+
\text{near-critical row}
+
\text{AB-centered hard band}
\Longrightarrow
\text{damage or scale escape}.

That has a chance because the AB condition supplies a mechanical phase, not just a parity count.

5. A better coordinate: rotation discrepancy plus dyadic carry

The current objects alternate between:

* AB/mechanical phase;
* dyadic residue r_2(s);
* affine shadow q_t;
* slack G_t=q_t-A_t.

I would try to put AB and dyadic phase into one coordinate pair:

\Phi_t := n S_t-u t

or, locally,

\phi_t := S_t-\frac{u}{n}t.

For the AB/Christoffel word, \Phi_t lives in a bounded balanced corridor. For a general word, deviations of \Phi_t measure mechanical phase drift.

Now pair it with a dyadic carry coordinate from the suffix residue construction. Define the integer shadow by

q_{b+k}
=
\frac{3^{S_k}r_2(s)+c_k}{2^k}.

The exact integer condition says the numerator has the required 2^k-divisibility at every step. Define the carry-normalized coordinate

K_k
:=
3^{S_k}r_2(s)+c_k
-
2^k A_{b+k}.

Then

\frac{K_k}{2^k}
=
q_{b+k}-A_{b+k}.

Hard-band contact means K_k/2^k is small and negative. The first positive mismatch is a forced sign/carry event in this coordinate.

This may be cleaner than \Gamma_t, because it tracks the entire suffix evolution, not only the transported endpoint. The goal would be a carry-energy inequality:

K_k \text{ cannot remain in a thin negative corridor}

when the mechanical discrepancy \Phi_k is balanced and the dyadic address has a long zero tail.

This is essentially a skew-product system:

(\text{mechanical rotation phase},\ \text{dyadic carry phase}).

That is the unified algebraic object I would look for.

6. Signed-kernel route: likely useful, but needs a non-cancellation theorem

The reset-free identity

(1-\lambda)G_r
=
\sum_i C_{i+1,r+n}\sigma_i(A_i+1/2)

is attractive because it globalizes the problem. But the hard branch precisely allows narrow cancellation.

The route would close if one proves something like:

\left|
\sum_i C_{i+1,r+n}\sigma_i(A_i+1/2)
\right|
\ge
c(1-\lambda)m_A.

This is not merely an analytic inequality. It needs an ordering theorem for signs \sigma_i relative to AB ridge/well structure.

A possible refinement: do not try to bound the whole signed sum. Split it by AB phase:

\sum_{\text{AB low wells}}
+
\sum_{\text{AB middle}}
+
\sum_{\text{AB ridges}}.

Then try to prove that cancellation requires a forbidden transport pattern in the dyadic carry coordinate. In other words, use the signed-kernel identity as the second-contact generator, not as the final contradiction.

7. Possible hidden weakness: L3 growth versus cap choice

L3 says singleton follows if L>2B, using q_B<2^{2B}. If B is linear, this forces roughly

B < n/3

up to suffix deficits.

But L2B needs m_A<2^B. So one important consistency check is:

\log_2 m_A < B < n/3.

This is not merely bookkeeping. If the AB minimum scale sometimes requires B too close to n, the singleton regime may fail exactly where the proof needs it.

So I would isolate a theorem-facing inequality:

\log_2 m_A \le \beta n
\quad\text{with}\quad
\beta<1/3-\text{margin}.

Or improve the crude q_B<2^{2B} bound. Since q_B follows accelerated dynamics from a low entry, a sharper row-aware bound should be possible:

q_B
\lesssim
2^B \max_{0\le k\le B} \frac{3^{S_k}}{2^k}
+
O(2^B).

If the prefix has near-critical density, the multiplier maximum may be much smaller than 2^B. A sharper singleton condition could become:

L > B + O(\max\text{prefix log multiplier}),

instead of L>2B. This may enlarge the usable low-entry regime and reduce finite-front pressure.

8. What I would deprioritize

I would not rely on:

Raw parity/Sturmian agreement

You already found this false. The correct derived itinerary is not raw w_t-\alpha_t, but probably one of:

\operatorname{sign}(A_t-q_t),
\quad
\operatorname{sign}(K_t),
\quad
\text{active-cell label},
\quad
\text{carry/no-carry label}.

Single nearest odd-point arguments

Your visual already shows the parity-only nearest odd point can be much closer than the actual transported singleton residue. So any proof using only local parity is likely too weak.

Pure entropy nonconcentration

It is a useful diagnostic, but a deterministic proof from row count alone probably asks for too much.

9. My best candidate theorem to try next

I would formulate the next theorem as:

Two-contact hard-band incompatibility.
For sufficiently large positive-denominator rows, a legal low-entry singleton suffix satisfying

G_A^-(w)\le C/n,
\qquad
M/m_A=1+O(1/n)

cannot contain two active contacts i,j whose transported windows both satisfy

0<\Gamma_i\le D3^{o_i}\mathcal B,
\qquad
0<\Gamma_j\le D3^{o_j}\mathcal B,

unless the centered defect already exceeds C/n or the floor scale escapes.

Then prove hard-band recurrence:

\text{one active contact}
\Longrightarrow
\text{two active contacts or centered damage}.

Together these would replace the single-cone wall with a two-stage global argument.

10. Immediate coding-agent tasks

The most useful experiments now are not larger random searches, but structural falsification.

1. Synthetic one-cone feasibility.
    Generate formal (t,v,s) candidates satisfying small \Gamma_t without full legality. If many exist, the single-cone theorem is too strong.
2. Two-contact elimination test.
    For every near-hard synthetic or real record, compute \Xi_{i,j} for pairs of active contacts. Check whether the eliminated obstruction is much stronger than each single \Gamma.
3. Contact recurrence test.
    Starting from a global low-credit trough, measure whether the first positive child forces either:
    * second low-credit contact;
    * fixed upper-scale excursion;
    * centered AB defect.
4. Carry-coordinate plots.
    Plot
    K_k
    =
    3^{S_k}r_2(s)+c_k-2^kA_{b+k}
    against mechanical discrepancy
    \Phi_k=nS_k-uk.
    Look for forbidden regions or consistent phase drift.
5. Improved singleton bound.
    Replace q_B<2^{2B} with a row-aware multiplier bound and see whether the allowed cap B improves significantly.

Bottom line

The work looks potentially original because the AB/mechanical extremal comparison is not just another parity-vector restatement. But the present L5 form is probably still too local. The most promising shift is:

\text{single-cone miss}
\quad\leadsto\quad
\text{multi-contact residue incompatibility}.

The algebraic move I would pursue first is eliminating r_2(s) between two transported \Gamma-inequalities. That converts the crux from “why does one dyadic phase miss one AB window?” into “why can one dyadic phase not shadow multiple AB active wells?” — which is a more proof-facing rigidity problem.
