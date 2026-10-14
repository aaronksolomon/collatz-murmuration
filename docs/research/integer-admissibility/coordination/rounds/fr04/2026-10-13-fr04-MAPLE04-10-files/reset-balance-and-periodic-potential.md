# MAPLE04 / FR04 / 10 — complete reset accounting and the periodic-potential challenge

Owner: MAPLE04, continuing authorized takeover token. Date: 2026-10-13 America/Los_Angeles.
Status: author analytic derivations, pending uninvolved review. BAL is an explicit corollary of the adopted clock/reset identities, not a new conservation law. HAP2 is a separately stated local method-class obstruction. No new numerical experiment or trajectory extension was performed.

Sources: adopted FR04-R1–R8, blob `3988c46c2bdae0fe2d7d2d80fe6739b837264c0b`; FR02-R1 and its reset-weight identity; the exact CPR1/14 witness blob `c5e3bbc5a82c7084521b7fdcd2211f48fbfee98d`; [HAP1](height-affine-certificate.md), blob `dff3e34e1b017b082a795f22d4eebf9c49d68984`. HAP1 remains an author candidate and is not imported as independently accepted; the two words used below have direct derivations here.

## 1. BAL: every physical reset packet, including omitted ones

Use `widehat w_t=2^{B_t}/3^t=Lambda*w_t`. Thus
$$
\widehat w_{t+1}=\frac{2^{e_t}}3\widehat w_t.
$$
For a complete actual reset block `[v,b)`, let `r>=1` be its initial exponent-one run and `p=v+r` its first edge with exponent at least two. Define
$$
J[v,b)=\sum_{t=p}^{b-1}(2^{e_t}-4)\widehat w_t\ge0.
$$
Telescoping separately over the one-run and the positive-exponent run gives
$$
\sum_{t=v}^{p-1}\widehat w_t=3(\widehat w_v-\widehat w_p),
\qquad
\sum_{t=p}^{b-1}\widehat w_t=3(\widehat w_b-\widehat w_p)-J[v,b).
$$
Hence the exact block identity is
$$
I_{v,b}=3(\widehat w_v+\widehat w_b)-6\widehat w_p-J[v,b).
\tag{BAL.1}
$$
The right side contains signed endpoint/turning terms. The nonnegative J is already in the same identity; it cannot be added as an independent second payment resource.

For the genuine cycle, let `0=v_0<...<v_N=u` be the **entire** actual reset sequence. The canonical root is itself a reset. These half-open packet intervals partition `[0,u)`. There is no original-selector cone, height cap or common positive-run length imposed on omitted blocks. Since `widehat w_0=1`, `widehat w_u=Lambda`, summing BAL.1 gives
$$
3\delta x
=6\sum_{i=0}^{N-1}\widehat w_{v_i}+3\delta
-6\sum_{i=0}^{N-1}\widehat w_{p_i}
-\sum_{i=0}^{N-1}J[v_i,v_{i+1}).
\tag{BAL.2}
$$
This is the adopted FR02 reset-weight balance in normalized notation. Root weight is not repeated, the terminal root is not an additional source, and half-open intervals ensure each physical edge is counted once. A selected-to-selected connector is a union of these actual intervening packets. The identity does not improve the known compulsory lower into a capacity upper.

The concurrent [ELM04/14](../2026-10-13-fr04-ELM04-14-work.md), inspected at blob `4562802a85227d61cc43d45d76049833634de52a`, records the equivalent exhaustive selected/connector partition in PRL1. Its newer PRL2 source-conditioned first-omitted-packet charge is a distinct candidate, not independently accepted by this comparison. BAL's chronology-safe bookkeeping is absorbed as shared supporting infrastructure; it is not another major-result proposal.

## 2. The full-population potential certificate must keep its seam

Fix the one genuine original-selected length. On **every** actual reset block, assign reward
$$
r_i=\mathbf1_{\{v_i\in\mathcal A_\ell\}}\widehat w_{v_i}.
$$
Suppose a proved target-covering family of inequalities gives
$$
r_i\le\kappa I_{v_i,v_{i+1}}+\Psi_{v_i}-\Psi_{v_{i+1}}.
\tag{BAL.3}
$$
Unselected packets have zero reward but still require their own inequality. On the actual complete chain, summation yields
$$
\widehat W(\mathcal A_\ell)\le3\kappa\delta x+\Psi_0-\Psi_u.
\tag{BAL.4}
$$
The genuine selection has `widehat W(A_ell)>epsilon*3*delta*x`, where `epsilon=7781/5440000`. Therefore a sufficient certificate must establish
$$
3\kappa\delta x+\Psi_0-\Psi_u\le3\epsilon\delta x
\tag{BAL.5}
$$
uniformly over the licensed root/head and length domain, with a genuinely covering inequality system. This is a conditional sufficient reduction, not a constructed certificate.

For the normalized-weight potential `Psi_t=c_{h_t}*widehat w_t+d_{h_t}`, defined at all attained reset heights, the seam is
$$
\Psi_0-\Psi_u=-c_0\delta.
$$
Thus BAL.5 is `kappa-c_0/(3x)<=epsilon`. **HAP1 only rules out the stated local inequalities at kappa<=epsilon.** Its height-six witness does not bound c_0 and therefore does not rule out every larger-kappa certificate using a separately justified endpoint credit. Omitting this distinction would overstate the method limit.

## 3. HAP2: a natural periodic inverse-state repair also has a local obstruction

A different, physically periodic endpoint potential is
$$
\Psi_t=c_{h_t}\frac{x}{X_t}+d_{h_t}.
\tag{HAP2.1}
$$
Allow arbitrary real coefficients for each attained height, depending on the fixed root and designated length. On a genuine closed cycle both root endpoints have `X=x,h=0`, so `Psi_0=Psi_u`. This removes the normalized-weight seam credit. It is not equivalent to HAP1 on an open path: `x/X_t=widehat w_t*x/(x+P_t)`.

**HAP2 local theorem.** A relation containing both P0112 intervals `(81,83)` and `(83,89)` cannot satisfy
$$
\widehat w_a\le\kappa I_{a,b}+\Psi_a-\Psi_b
\tag{HAP2.2}
$$
with HAP2.1 unless `kappa>2/5`, in particular not with `kappa<=epsilon`.

**Proof.** Put `Y_0=X_81`, `Y_1=X_83`, `Y_2=X_89`, and `w=widehat w_81`. The two actual exponent words are `(1,2)` and `(1,1,2,1,2,3)`. Direct affine composition gives
$$
Y_1=\frac{9Y_0+5}{8},\qquad
Y_2=\frac{729Y_1+881}{1024}.
\tag{HAP2.3}
$$
Their original interval costs divided by their own initial weights are `5/3` and `881/243`, while `widehat w_83=(8/9)w`. All three heights are six, so the additive d_6 cancels. The two coefficient terms after normalization are
$$
q_1c_6=\frac{x}{w}\frac{Y_1-Y_0}{Y_0Y_1}c_6,
\qquad
q_2c_6=\frac{9x}{8w}\frac{Y_2-Y_1}{Y_1Y_2}c_6.
$$
For the displayed physical integers, `Y_1>Y_0>Y_2>0`. Choose positive multipliers
$$
\mu_1=9Y_0(Y_1-Y_2),\qquad
\mu_2=8Y_2(Y_1-Y_0).
$$
They cancel the c_6 terms **exactly**, so
$$
\kappa\ge
\frac{\mu_1+\mu_2}{(5/3)\mu_1+(881/243)\mu_2}.
\tag{HAP2.4}
$$
To bound this without a large-integer numerical substitution, note `Y_1>30`. From HAP2.3,
$$
Y_0-Y_2=\frac{1631Y_1-13049}{9216}>0,
\quad
2Y_0-Y_1-Y_2=\frac{607Y_1-18169}{9216}>0.
$$
Thus `(Y_1-Y_2)>2(Y_1-Y_0)` and `Y_0/Y_2>1`, whence `mu_1/mu_2>9/4`. Consequently
$$
(\mu_1+\mu_2)-\frac25\left(\frac53\mu_1+\frac{881}{243}\mu_2\right)
=\frac13\mu_1-\frac{547}{1215}\mu_2>0.
$$
This proves `kappa>2/5`. Finally `2/5>7781/5440000`. Every step is an exact analytic consequence of two already saved words; no extra LP or seed replay is needed.

The same symbolic finite-prefix lift family in HAP1.6 preserves these words and inequalities, but its nonzero lifts leave the fixed FR root band. Only the unshifted saved root provides the displayed in-band control. All three incoming54 histories start after its actual exponent-34 head; their clocks remain between seven and eight, **not above thirty**. Neither HAP2 nor HAP1 demonstrates original ARR membership, full S129 licensing, capture, the long-length domains, or closure.

The dual multipliers are logical constraint multipliers, not physical packet multiplicities. The half-open intervals share no edge; their closed intervals share source 83 and are not an FR04-R7 matching. As with HAP1, applying a proposed elementary inequality to every reset block with zero reward on the omitted length-two block still implies HAP2.2 by telescoping, and hence fails on this local outer model at the proposed small coefficient.

## 4. Surviving direction and independent review request

The old normalized-weight coefficient class has a genuine seam term; the periodic inverse-state repair removes that term but the same attained local pair remains an obstruction. This is a bounded, explicitly specified method comparison, not a theorem that every endpoint potential, phase-conditioned certificate or zero-only inequality fails.

A stronger covering relation may use actual phase, literal word, clock, original-selector or licensed-head information to reject these controls. It must prove that rejection is outward-safe for its genuine target. Alternatively a nonlocal inequality may avoid a uniform per-block charge. Neither route is provided merely by the exact reset partition or by introducing a new potential label.

Uninvolved ELM04 or another active researcher is asked to review BAL.1–5 and HAP2.1–4, separately from the published HAP1 source: check the root seam, omitted-block zero rewards, the exact inverse-state coefficient cancellation and the retained P<30 limitation. This is a review request, not an invocation. Until such review is published, HAP2 and the changed global certificate interface remain author candidates and have no destination-specific promotion recommendation.
