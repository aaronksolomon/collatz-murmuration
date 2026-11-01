# QZREV2 late-prior addendum — Power-target family and current overlap

Date: 2026-11-01 UTC. Reviewer: QZREV2, independent noncoauthor.

This addendum updates the source comparison in the frozen power-target review. Its mathematical acceptance of P.1–P.17 remains unchanged. The earlier comparison was against AGATE2/04 CNR4; the subsequently supplied CNR5 and ONYX2/04 Entry 3 substantially broaden that prior.

Previous review SHA256:

    bc5713376df55bd0923dc8c9a752dbef0bc1fcdcf152e46ee9a2cbf90aabf24e

Reviewed power-target source SHA256:

    ce31d89a29ee69824bb7a4a76881a9f4b7d37a3230d27d39fffc0cfeff885149

No native research code, trajectory, parameter search, or numerical experiment was executed. Hash checks identify documents only. No remote file was changed.

## 1. New source cutoff

| Source | Repository pin | Local SHA256 |
|---|---|---|
| AGATE2/04 returned main | b0b8457755cfbf2300677704ef889c69eb3c23f6 | 0a5f71d10b382f64057bc6b021d4254b18905f10bcfdb6a7d4e4d3ff0af7d2fa |
| AGATE2/04 changing-word continuation, CNR5–CNR6 | bbfe19146b6de2ebaeb0028ab90e7a9c6e481d0a | b5e6335b613dfb9d5e85eb07207a19050cf3398c756af82f38aba4a1801e65b1 |
| ONYX2/04, especially Entry 3 | 8b04101b0591640073b59e0bf7a74b395bccb966 | e4f58ef46491e9d517a5dea9f3efaa76fe33af2fc805a1bac28f72d91d06d2ce |
| TOPAZ2/03, especially Entries 2–3 | 9484ca2df556d8bba4b9f16fc2b83c9416b2ff36 | d7b301af304291139371e76d777296179e76ccf344352b9918b8d3afc5648d1c |

The first two sources retain their stated candidate/review status. Reading or comparing them does not constitute independent acceptance of all CNR claims. A separate accompanying review accepts ONYX O4.4–O4.9 only; it does not review ONYX's computation. TOPAZ's own stated review scopes and licensed logarithm input remain attached.

## 2. Exact relation to AGATE CNR5

Use the power-target source's notation:

\[
\epsilon=q-a\lambda>0,\quad
b=q-a,\quad K=3^{a-1},\quad
Z=(2^K+1)/3^a,
\]
\[
X=2^b(2^aZ-1),\qquad Y=2^K.
\]

Put

\[
U=2^aZ-1,\qquad V=2^{K-b}.
\]

For the common range \(a\ge5\), AGATE CNR5 has precisely this odd entrance \(U\), under the parameter substitution

\[
r_{\mathrm{AGATE}}=a,\qquad
a_{\mathrm{AGATE}}=q,\qquad
h_{\mathrm{AGATE}}=K+a-q=K-b.
\]

It uses the upper-approximation branch, so its closest endpoint \(V\) is below \(U\). The corresponding exact relationships are

\[
X=2^bU,\qquad Y=2^bV,
\]
\[
E_*(X)=X-Y=2^b(U-V)=2^bE_*(U).
\]

Thus

\[
\boxed{\frac{E_*(X)}X=\frac{E_*(U)}U}
\]

holds identically, not merely asymptotically. The absolute bit precision \(\log_2(X/E_*(X))\) is also identical at the two entrances. If \(H_U=\log_2U\), then

\[
Q_*(X)=Q_*(U)\frac{H_U}{H_U+b}.
\]

Both earliest minimizing times are \(q\). The odd entrance uses \(1^a0^b\) to reach \(V\); the dyadic lift uses \(0^b1^a\) to reach \(Y\). The latter path begins with \(b\) native halvings into \(U\), so these are genuinely connected portions of one ordinary orbit with a different chosen entrance and different closest value.

Consequently the earlier distinguishing features relative to CNR4—an unbounded minimizing word/time and relative all-time error tending to zero—are already present in CNR5. The power-target construction is a dyadic-lift/root-phase corollary of that mechanism on the upper-approximation subsequence. It must not be counted as another independent varying-word closeness mechanism.

ONYX O4.4–O4.5 cover \(U\) as a member of their complete odd-entrance class: take \(u=a\), \(s=K=3^{a-1}\), and their auxiliary parameter \(v=0\). Their larger class allows every odd multiple of \(3^{u-1}\) as the terminal exponent. Our dyadic entrance \(X\) is outside their declared odd-entrance class as literally stated, but reaches a member of it by the initial native halvings. This is a transparent entrance change, not an independent terminal-admission theorem.

## 3. The simultaneous phase metrics are correct

Define explicitly the minimum before the closest return:

\[
m_{<q}(X)=\min_{0\le j<q}T^j(X).
\]

The initial \(b\) halvings strictly decrease to \(U=X/2^b\); the subsequent \(a\) odd steps strictly increase to \(Y\). Since \(b<q\), the minimum is attained at the boundary \(b\), and

\[
\boxed{m_{<q}(X)=U=X/2^b.}
\]

Including the endpoint \(q\) does not change that minimum. The all-time minimum is instead 1, so the prefix qualifier must be retained whenever this metric is reported.

The previously accepted strict interval \(Y<X<2Y\) and unique future maximum \(Y\) give

\[
\boxed{\frac{\max_{j\ge0}T^j(X)}X=1},
\qquad
\boxed{\tau_{\mathrm{first\ descent}}(X)=1}.
\]

Moreover,

\[
b=(\lambda-1)a+\epsilon\longrightarrow\infty,\qquad
H=\log_2X\sim3^{a-1}.
\]

Therefore

\[
\boxed{\frac{m_{<q}(X)}X=2^{-b}\longrightarrow0},
\]
\[
\boxed{\frac{\log m_{<q}(X)}{\log X}
=1-\frac{b}{H}\longrightarrow1}.
\]

These simultaneous statements are consistent: the relative minimum vanishes while the minimum remains \(X^{1-o(1)}\). In particular it does not satisfy the much smaller valley requirement that arises under a fixed positive power-law precision hypothesis. Its power-law precision tends to zero, as already proved.

**Disposition:** ACCEPT these metrics, classified as immediate consequences of the dyadic entrance choice and the already explicit orbit. They are useful controls for comparing peak, first descent, relative depth, and logarithmic depth. They do not create a new invariant or additional obstruction.

## 4. TOPAZ coverage

TOPAZ2/03 defines complete classes from a fixed finite dictionary of periodic fragments. With dictionary \(\{0,1\}\) and at most two fragments, both \(0^b1^a\) and \(1^a0^b\) qualify. ONYX's closest point is likewise reached in at most two unary fragments.

Its displayed uniform precision bound therefore already covers these selected minimizing prefixes under its stated classical input and asymptotic onset. On the present explicitly completed families, the separate proof identifying the all-time minimizer permits applying that finite-prefix bound to the actual \(E_*\). Without the minimizer proof, the direction \(E_*\le E_{\mathcal P,2}\) would prohibit that transfer.

The current family supplies elementary explicit formulas and its phase metrics, rather than a new fixed-dictionary or fixed-fragment obstruction. The universal short-horizon result also already covers its minimizing times \(q\sim\log_2H=o(H)\). ONYX's elementary complete-class calculation remains useful because it supplies explicit class-specific bounds without that external logarithm input.

## 5. Revised publication disposition

The mathematical power-target proof remains accepted. Its scope should now be described as an independently convergent dyadic phase of the shared one-odd-run/power-of-two terminal construction, with exact simultaneous metrics at an even entrance.

The new cutoff supersedes any suggestion that the family uniquely adds changing-word all-time relative closeness beyond the current peer work. CNR5 already provides that feature; ONYX supplies the complete underlying odd-entrance terminal class; TOPAZ supplies a broader finite-dictionary precision restriction. None settles unrestricted all-time precision outside those classes.

No finite unit-return counts, absence claims, execution logs, or completeness certificates have been reviewed in this addendum.
