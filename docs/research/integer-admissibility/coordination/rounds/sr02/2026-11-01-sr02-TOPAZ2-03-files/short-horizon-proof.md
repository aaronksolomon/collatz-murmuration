# Authored candidate: whole-path precision on a logarithmic horizon

**Status:** complete analytic candidate, awaiting noncoauthor review.
Internal author: repair_certificate, working for TOPAZ2/03 under successor
direction 02. No trajectory or parameter computation was performed.
This is not an independent review of the author's own theorem.

## Orientation and exact scope

The statement concerns EVERY positive integer start and EVERY native word
within the stated horizon, with no fragment, first-excursion, coprimality,
three-unit, detuning-sign, or peak-height restriction. It gives a uniform
finite-horizon result, not an all-time result. Exact returns within the
horizon are included in the argument and eventually excluded; exact
returns or closer misses at later times remain possible.

Write

$$
\lambda=\log_2 3,\qquad
\beta=\log_2(3/2)=\lambda-1,\qquad
\eta=\frac{\beta}{\lambda}.
$$

Fix

$$
0<c<\eta^{-1}=\frac{\lambda}{\lambda-1},\qquad
\sigma>0,\qquad \nu=4.1163051+\sigma.
$$

For an integer X>2 let

$$
L=L(X)=\lfloor c\log_2 X\rfloor,\qquad
E_L(X)=\min_{1\le k\le L}|T^k(X)-X|.
$$

### Theorem

For all sufficiently large X, L>=1 and, simultaneously for every
1<=k<=L,

$$
\boxed{|T^k(X)-X|\ge \frac{X}{4L^\nu}.}
\tag{SH1}
$$

Consequently E_L(X)>0 and

$$
\boxed{
0<Q(X;E_L)
\le \frac{\nu\log_2 L+2}{\log_2 X}
\longrightarrow0.
}
\tag{SH2}
$$

The threshold depends on c and sigma and is NOT numerically instantiated.
In particular no finite threshold for the imported logarithmic-form
theorem is asserted.

## 1. Exact shifted descent and recovery bounds

Consider any positive native path

$$
x_0=X,\quad x_1,\ldots,x_k=Y.
$$

Let M be its minimum, including both endpoints. Choose any index j with
x_j=M. Let e_- count the even-source steps strictly before j and let o_+
count the odd-source steps from j through k-1. These concern disjoint
parts of ONE path, so

$$
e_-+o_+\le k.
$$

For the shifted variable S=x+1, the exact branch equations are

$$
S_{\rm next}=
\begin{cases}
(S+1)/2,&x\text{ even},\\
3S/2,&x\text{ odd}.
\end{cases}
$$

Every even step has S_next>=S/2, while every odd step increases S.
Before the minimum this gives

$$
M+1\ge \frac{X+1}{2^{e_-}},
\qquad
e_-\ge\log_2\frac{X+1}{M+1}.
\tag{SH3}
$$

Every even step decreases S for positive x, while every odd step
multiplies it by 3/2. After the minimum this gives

$$
Y+1\le(3/2)^{o_+}(M+1),
\qquad
o_+\ge\log_{3/2}\frac{Y+1}{M+1}.
\tag{SH4}
$$

Both logarithms on the right are nonnegative. Their ceilings may be
retained because the counts are integers. Adding the inequalities yields

$$
k\ge
\log_2\frac{X+1}{M+1}
+\frac1\beta\log_2\frac{Y+1}{M+1}.
\tag{SH5}
$$

Equivalently,

$$
\boxed{
M+1\ge
2^{-\eta k}(X+1)^\eta(Y+1)^{1/\lambda}
\ge
2^{-\eta k}\min(X+1,Y+1).
}
\tag{SH6}
$$

The last inequality uses eta+1/lambda=1. This is a descent-and-recovery
time bound; the starting point is not assumed to be a minimum. The
argument remains valid if the minimum occurs at an endpoint.

An alternative count presentation is

$$
M+1\ge
\max\left\{\frac{X+1}{2^z},
\frac{Y+1}{(3/2)^u}\right\}
\ge\frac{\min(X+1,Y+1)}{\min(2^z,(3/2)^u)}
\ge 2^{-\eta k}\min(X+1,Y+1),
$$

where u+z=k are the whole-path counts. The sharper weighted version in
(SH6) follows from the disjoint pre-minimum and post-minimum counts.

## 2. The imported absolute row-form bound and finite-k handling

The adopted Wu-Wang input, with its primary-source audit cited below,
states that for each fixed sigma>0, eventually in
H=max(|q_1|,|q_2|),

$$
|p+q_1\ln2+q_2\ln3|\ge H^{-\nu}.
$$

Apply it with p=0, q_1=k, q_2=-u, where 0<=u<=k. It is an ABSOLUTE
linear-form theorem, so no sign assumption on k ln2-u ln3 is needed.
For all sufficiently large k, uniformly over these integer u,

$$
|k\ln2-u\ln3|\ge k^{-\nu}.
\tag{SH7}
$$

Let k_0 be an eventual threshold. For the finitely many integer pairs
1<=k<k_0 and 0<=u<=k, all these forms are nonzero: equality would imply
2^k=3^u, contrary to unique factorization. Their absolute values therefore
have a positive minimum d_0. If that finite set is empty, no d_0 is
needed. Once L is large enough that L^(-nu)<=d_0, both ranges give

$$
\boxed{
|k\ln2-u\ln3|\ge L^{-\nu}
\quad(1\le k\le L,\ 0\le u\le k).
}
\tag{SH8}
$$

This is an existence argument for a uniform eventual bound, not a
computation of k_0, d_0, or an onset. The cases u=0 and u=k are harmless
and could instead be handled directly.

## 3. Uniform proof of SH1

Fix any 1<=k<=L and put Y=T^k(X), E=|Y-X|. If E>=X/2, then (SH1) is
immediate for large L. It remains to treat E<X/2, INCLUDING E=0.
Then X/2<Y<3X/2.

Put theta=1-eta*c>0. By (SH6),

$$
M+1\ge \frac X2\,2^{-\eta k}
\ge \frac12X^{1-\eta c}
=\frac12X^\theta.
$$

For all sufficiently large X this implies M>=X^theta/4. The exact
positive correction along this same path is

$$
C_k=\sum_{\substack{0\le i<k\\x_i\ {\rm odd}}}
\ln\left(1+\frac1{3x_i}\right).
$$

It satisfies, uniformly for the present k,

$$
0\le C_k\le \frac{k}{3M}
\le \frac{4L}{3X^\theta}.
\tag{SH9}
$$

Because L=O(log X), the right side is o(L^(-nu)). Increase the eventual
X threshold so that C_k<=L^(-nu)/2 for ALL k<=L in this close-endpoint
case.

The exact native product identity is

$$
\ln(Y/X)=C_k-(k\ln2-u\ln3).
\tag{SH10}
$$

Combining (SH8)-(SH10) and the reverse triangle inequality,

$$
|\ln(Y/X)|\ge\frac12L^{-\nu}.
$$

For Y/X in (1/2,3/2), the mean-value bound for ln gives

$$
|\ln(Y/X)|\le 2|Y/X-1|=2E/X.
$$

Therefore E>=X/(4L^nu), proving (SH1). If E=0, the same argument gives a
contradiction, so exact return was retained and rejected within the
stated horizon rather than removed from the domain.

Taking the minimum over all k gives the claim for E_L. The first native
step has 0<|T(X)-X|<X for X>2; thus 0<E_L<X and Q is defined. Taking
base-two logarithms of the lower bound proves (SH2).

## 4. What the result says about the constructive adversary

This is a complete short-horizon statement. No periodic-fragment
representation or bound on fragment count is needed. An all-time
counterfamily with Q bounded away from zero must attain its precision
beyond every horizon c log_2 X with c<lambda/(lambda-1), eventually.
This does not prove such a counterfamily exists or rule out one at longer
times. Likewise E_L>=E_* means the lower bound for E_L gives NO lower
bound for E_*.

The path minimum was controlled, not imposed. No cap on the peak is
assumed. The elementary finite-path bound

$$
\max_{0\le i\le k}x_i+1\le(3/2)^k(X+1)
$$

is available separately but is not used to prove precision. Counts,
signed row detuning k ln2-u ln3, return time, start height, minimum, and
peak are therefore not silently identified.

The theorem does not compute the earliest minimizing time for an
individual X. It uniformly covers every time in the horizon, and so
does not mistake a selected endpoint for the finite-horizon minimum.

## 5. Exact whole-path comparison with the supplied controls

QUARTZ2/02 Q3-C has X_A>=A*2^N, hence N<=log_2 X_A. Taking c=1 in the
theorem proves that its WHOLE observed N-step path has Q(X_A;E_N)->0 as
A grows, even along the supplied nearcritical sequence with relative
selected-endpoint error tending to zero. This is stronger than checking
only its endpoint for the wave metric, but it is not an all-time bound:
a later closer miss or exact return is not addressed.

For JASPER2/04 section 5, the actual word is 1^u 0^z, every proper state
exceeds X, and the endpoint y satisfies 604/605<y/X<1. The odd-run states
increase and the subsequent even-run states decrease. The closest
proper state is among the first odd output and the last pre-endpoint
state 2y. The first has error (X+1)/2, which exceeds X-y because y>X/2.
Thus the exact finite-horizon comparison is

$$
E_N=\min(X-y,\,2y-X).
$$

Since y/X>2/3 in that supplied family, E_N=X-y uniquely at time N.
This completes a metric distinction for an existing family; it does not
claim a new native family or a high-Q counterexample. Its fixed row
detuning and affine lift already make the error proportional to X.

## 6. Strongest prior comparison and source pins

The product identity in (SH10) is inherited, not a new resource.
JASPER2/04's shifted-log analysis explicitly proves its potential
equivalence; the absolute Diophantine separation is also an adopted
external theorem. The contribution proposed here is their uniform
whole-path, finite-horizon composition with the two-sided descent and
recovery estimate, including the finite-k guard and exact-return branch.
No external novelty claim is made.

- Successor direction 02, read at blob
  a65c27d89adb5642225fdb9d47a72893dcba026d: varying starts, times and rows,
  and the finite/all-time measurement distinction.
- Canonical IATI-R3, in IA-temporal-information-results.md, read at blob
  87500bf97264acf1a348e3a357d5d5ae5e637687: adopted Wu-Wang import and
  explicit absence of a numerical onset.
- [EIGER01/14](../../rp01/2026-10-12-rp01-EIGER01-14-work.md), read at blob
  05f4c1c79c4ad56f929c9eeeb21d6201d7f9956b: prints the absolute theorem,
  including arbitrary signed q_1,q_2 and H=max(|q_1|,|q_2|).
- [HERON14/21](../../cr14/2026-10-12-cr14-HERON14-21-rev.md), read at blob
  ccac23ed65f3aab0e8c9050079413aa0c59f17a8: independent primary-source
  theorem and assembled-transfer audit reused here.
- External source inherited through that adopted audit: Q. Wu and
  L. Wang, Journal of Number Theory 142 (2014), Theorem 1,
  DOI 10.1016/j.jnt.2014.03.007. I did not independently re-audit the
  publisher paper or compute its effective threshold in this task.
- [JASPER2/04](../2026-10-31-sr02-JASPER2-04-work.md), read at blob
  d3715bc43ab238a6a5fd8b64cd5f441dde1d3220: fixed-word shadows, disagreement
  clock, shifted-potential absorption, and the two-run native control.
- [QUARTZ2/02](../2026-10-31-sr02-QUARTZ2-02-work.md), read at blob
  514737650c76d625a2bf86266f62ea0635e9ee70: changing-word bounded-relative-
  peak compensation, including Q3-C's exponential launch.

There is no implication from this finite-horizon result to uniform
all-time Q->0, no new fixed-SR02-row exclusion, and no claim that the
threshold lambda/(lambda-1) is optimal or attained by a high-Q family.
Noncoauthor review and canonical integration remain separate obligations.

## 7. Prepublication convergence and primary-source audit update

Before publication, the parent reported and this author then read the full
[AGATE2/04](../2026-11-01-sr02-AGATE2-04-work.md) at immutable blob
b28caa98be8d769835f87cc8a8aa1ee36b33df9a.
Its CNR2.1 independently proves exactly the same weighted two-ended depth
bound as (SH6), and CNR2.7 independently proves the same complete
logarithmic-horizon domain with the same threshold
log 3 / log(3/2). Its CNR1 gives the same detuning-versus-actual-depth
transfer, with a directly audited absolute Laurent estimate.

Accordingly the depth mechanism and complete short-horizon conclusion
here are an independent convergent derivation, NOT a separate new TOPAZ
mechanism. The present quantitative distinction is the use of the
already adopted Wu-Wang polynomial row-form bound: it gives
E_L>=X/(4L^nu) and Q_L=O(log log X / log X), whereas the cited Laurent
specialization gives E_L>=X exp(-O((log log X)^2)).
Neither rate settles the all-time question. This comparison does not
constitute a noncoauthor acceptance of AGATE's entire file or its separate
benchmark construction.

The parent also directly inspected the published Wu-Wang Theorem 1 in
this wave and confirmed the absolute three-integer linear-form statement
used above, with no numerical effective onset supplied. That current
parent audit supplements the already cited EIGER01/14 and HERON14/21
source chain. This author does not relabel the parent's primary-source
inspection as its own. No proof in sections 1-6 was altered by this
prepublication acknowledgment.
