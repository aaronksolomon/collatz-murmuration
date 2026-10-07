# OTTER12/02 private generic-prior review: low-side selected mass and current method boundary

Private helper support for the existing OTTER12 lineage. No identity claim,
remote write, numerical experiment, or research scan was performed. Root owns
publication and coordination.

## 1. Source pins and exact comparison scope

Initial verified intake head:
`38ed6542d920da5cf3491934abb97353c07161bc`.

| Owner / object | Inspected blob |
|---|---|
| FALCON12/14, WEC1--3 | `d2c05ec056637eef15e9fbe3f1e9e41665b7cbf3` |
| PUMA12/09, HTP1--2 | `6ace239f9bc8d994f7b0971169a4c75e1e4bae03` |
| PUMA12/10, COR3 / WTX1--2 | `5dec7df45b01c00c6a7d6196bc9af88bab6215f4` |
| PUMA12/11, CYL1--2 | `ce91c4a3f52ffd3a24f637a5694c753843f36c9c` |
| KITE12/17, HSO24 | `187eefb336da639ad792a2b699290708b519cfb5` |

Directly relevant changed-source intake then advanced to
`da1ea13634f4ae16b4d44ef5f7e9aec6e2f2c027`:

| Owner / object | Inspected blob |
|---|---|
| PUMA12/12, AUD1 / MAC1--2 / BRC1 / DGS1 | `a533faa3f1cc666f3d91e241fa67c9d57f4bd799` |

The prior OTTER theorem is OTTER12/01 M7, SC/R0, in the local final
`2026-10-06-cr12-OTTER12-01-work.md`. Its full proof and independently
accepted constants are in `otter12-hso13-selected-cell-review.md` and
`otter12-exact-cell-mass-independent-audit.md`. It was preserved during
the repository-integrity stop; this receipt does not infer main publication
from the existence of that local artifact.

Root verified the unchanged CR12 contract
`63672fd3b6fef83d2c033cf44f149e7f2c0b6067`, the other runtime files and
heuristics. PUMA12/12's header still reports missing runtime surfaces at its
stated cutoff; that historical/process sentence is not used as evidence about
the currently verified tree.

All positive conclusions below concern one actual nontrivial positive
odd-integer cycle of least odd period u:
~~~math
2^{e_t}X_{t+1}=3X_t+1,\quad
n=\sum e_t=u+z,\quad
a=\gcd_t(e_t-1),\quad
R=(2^{n/u}-3)^{-1}.
~~~
Retain m=min X_t>=257 and s=z/u<3/5. The CR12 floor K=2^71 is stronger.
Define
~~~math
I=\{t:d_t^{(3)}=1,\ e_{t-1}=e_t=1\},\quad
L=(4R-1)/5,\quad U=(6R+1)/5,
~~~
~~~math
E_-=\{t\in I:X_t\le L\},\quad
E_+=\{t\in I:X_t\ge U\},\quad E=E_-\sqcup E_+.
~~~
Write H(A)=sum_A 1/X_t, H=H(all),
J_t=1/(X_t+1), J=sum J_t, and
W(A)=sum_A ln(1+1/(3X_t)), W=W(all).
No canonical-height, fixed-FR address, prime determinant, nonabsorption or
distinguished-pair label is attached without a separate transfer.

## 2. Main new same-packet discriminator: unconditional low mass

The strongest useful transfer is that the already accepted SC selection and
the one-run upper tail together force a positive share of closure mass on the
**finite low side**. No lower bound on G is needed.

This fills PUMA HTP.10's expressly missing same-witness weighted input. It is
stronger as a selector than PUMA WTX's absorption-or-low alternative and avoids
FALCON WEC's separate exception accommodation on the displayed a branches.
It does not by itself fire an integer-capacity contradiction.

### 2.1 Immediate a >= 7 transfer, independently checked

PUMA HTP1 bounds logarithmic high mass by summing the geometric tail of each
one-run. The same argument directly gives harmonic high mass. There are r
maximal cyclic one-runs, with r<=z/a. In any run, after the first source at or
above U, successive states grow by a factor greater than 3/2. Thus
~~~math
H(E_+)<\frac{3r}{U}\le\frac{15z}{a(6R+1)}.
~~~
Since closure gives H>u/R,
~~~math
H(E_+)<\frac{15sR}{a(6R+1)}H
<\frac{3}{2a}H.
\tag{GP1}
~~~
SC already proves H(E)>H/4 for a>=7. Therefore
~~~math
H(E_-)>
\left(\frac14-\frac{3}{2a}\right)H
\ge H/28\qquad(a\ge7).
\tag{GP2}
~~~
The standard conversion at m>=257 gives
~~~math
W(E_-)>W/29.
\tag{GP3}
~~~
identity_check independently accepted this exact same-packet transfer,
including the weak extreme boundaries and strict inequalities.

### 2.2 Stronger selected-tail lemma: a >= 6

Root supplied the sharper tail comparison below; both helpers independently
checked it. It supersedes GP2--GP3 quantitatively.

Put rho=2/3. The third-shell tiling is 1110/11110, so every five successive
shell bits contain a zero. For any finite tail inside a one-run, assign its
first source weight A. Its actual shifted weights are rho^j A.

To bound selected mass, continue the shell bits beyond the finite tail and
assign formal geometric weights. The actual cyclic shell word is one possible
continuation. Added selected weights are nonnegative; they are only a sum
bound, not a purported continuation of the one-run recurrence. If zero
positions are n_0<n_1<..., then n_i<=4+5i. Hence their formal mass is at least
rho^4/(1-rho^5). The full formal selected mass is consequently at most
~~~math
\Gamma A,\qquad
\Gamma:=\frac1{1-\rho}-\frac{\rho^4}{1-\rho^5}
=3-\frac{48}{211}
=\frac{585}{211}.
\tag{GP4}
~~~
This also covers a short terminal tail that contains no zero.

Inside each one-run, the sources above L form a terminal interval. Its first
shifted weight is strictly below 1/(L+1). Exact-(1,1) selected states are a
subset of that interval's selected sources. Summing over at most r runs,
~~~math
J(I\cap\{X>L\})<\frac{\Gamma r}{L+1}.
\tag{GP5}
~~~
There is no high/central overlap or separate maximization here: all non-low
members of I are removed in this single tail estimate.

SC's already proved complete-run inequality is
~~~math
J(I)\ge\frac{76}{195}J-\frac{433}{195}J_N,
\tag{GP6}
~~~
where J_N is the mass of non-one source phases.

For a>=6, non-one exponents are at least seven, and
~~~math
\frac{J_{t+1}}{J_t}
\ge\frac{128(X_t+1)}{3X_t+129}>36
\quad(X_t\ge257).
~~~
The strict inequality is equivalent to X_t>1129/5, so the retained floor
suffices. Telescoping gives J_N<J/106 and therefore
~~~math
J(I)>\frac{2541}{6890}J.
\tag{GP7}
~~~
For a>=7 the existing bound J_N<J/190 instead gives
~~~math
J(I)>\frac{4669}{12350}J.
\tag{GP8}
~~~
Now J>=(257/258)H, r<=su/a, and
L+1=4(R+1)/5. By H>u/R and s<3/5,
~~~math
\frac{\Gamma r}{L+1}
<
\frac{3\Gamma}{4a}H.
~~~
Since H(E_-)>J(E_-), GP5--GP8 yield the strict bounds
~~~math
H(E_-)>
\left[
\frac{257}{258}\frac{2541}{6890}
-\frac{3\cdot585}{4\cdot6\cdot211}
\right]H
=
\frac{5201563}{250051880}H
>H/49
\quad(a\ge6),
\tag{GP9}
~~~
and
~~~math
H(E_-)>
\left[
\frac{257}{258}\frac{4669}{12350}
-\frac{3\cdot585}{4\cdot7\cdot211}
\right]H
>H/13
\quad(a\ge7).
\tag{GP10}
~~~
For GP9 the final comparison is
49*5201563=254876587>250051880.
identity_check independently checked the GP10 cross multiplication too.

For x>=257,
~~~math
\frac{771}{772}\frac1{3x}
<\ln(1+1/(3x))<\frac1{3x}.
~~~
Consequently the useful simple final constants are
~~~math
\boxed{
a\ge6:\ H(E_-)>H/49,\quad W(E_-)>W/50;
}
\tag{GP11}
~~~
~~~math
\boxed{
a\ge7:\ H(E_-)>H/13,\quad W(E_-)>W/14.
}
\tag{GP12}
~~~
The full third-shell label and exact incoming/outgoing cell are retained.
These are generic across rows and require no determinant condition. The
a=3,4,5 branches retain the earlier finite-window SC statements, without
this new finite-low orientation conclusion.

## 3. What this changes in the integer-capacity question

Accepted SL/CT1 and actual incoming-one transport give
~~~math
X_t\equiv-1\pmod{12G}\quad(t\in I),\qquad
G=\gcd_t((X_t+1)/2),\quad G\mid Q=2^a-1.
~~~
The low packet is therefore in an actual finite integer progression, with a
positive weighted demand already proved. Let A_low contain positive integers
j such that x=12Gj-1 satisfies the inherited state floor, x<=L, and the
third-shell selected bit. With outgoing exponent one, that bit is
~~~math
\left\lfloor3\log_2\frac{3x+1}{2}\right\rfloor
-\left\lfloor3\log_2x\right\rfloor=2.
~~~
Every actual low selected state belongs to this candidate set; the set can
include unrealizable candidates. The necessary harmonic capacities are
~~~math
\sum_{j\in A_{\rm low}}\frac1{12Gj-1}>
\begin{cases}
u/(49R),&a\ge6,\\
u/(13R),&a\ge7.
\end{cases}
\tag{GP13}
~~~
Equivalently, the exact logarithmic capacities must exceed W/50 or W/14.

This removes the previous additional gate G>=R ln(10)/(u-10) for obtaining
low mass on these branches. It does not prove GP13 fails. On nonabsorption
C=gcd(D,Q)=1, substitute G=Q. A prime determinant requires Q<D before that
substitution. Heavy absorption, and especially G=1, can still leave ample
finite-low capacity.

The exact shell/progression capacity is the useful next numerical or analytic
predicate, but no evaluation or experiment is authorized or performed here.
Any scalar relaxation must first be compared with PUMA HAC1 and RAVEN HC.
The new object is a typed low-side mass selector, not another independent
global harmonic or determinant budget.

## 4. Detailed disposition of the inspected prior objects

### PUMA12/09 HTP1--2

HTP1's geometric one-run summation is valid and applies to exactly E_+ above.
Its logarithmic cap
~~~math
W(E_+)/W<
\frac{5s(3R+1)}{a(6R+1)}
<\frac{12}{7a}
~~~
is valid on its stated floor and slope domain. Its requested future selector
is now supplied by SC and, more strongly, GP11--GP12.

HTP2's pigeonhole amplification into a long one-run and an elevated state is
valid as a same-cycle statement. It does not identify the numerical-minimum
run or put a forced repeated pair in our low packet. The mechanical comparison
M<R is valid in the retained nonintegral mean-exponent interval 1<n/u<2;
termwise strictness in its geometric comparison need not hold at j=0, but the
sum is strict.

### PUMA12/10 COR3 and WTX

The parity-dependent bare CRT formula is algebraically correct:
lcm(12,2G)=4G for even a and 12G for odd a. Calling it the final exact-cell
modulus is nonsharp. Actual incoming genealogy restores 12G in both cases,
as PUMA12/12 AUD1 now independently accepts.

WTX's priced-exception inequality and its a>=93 absorption-or-low dichotomy
are valid with the stated hypotheses. They are weaker than the new selector
on a>=6: low mass is now compelled without first choosing an absorber branch,
and with an explicit fraction. The existing absorber inequality is not
invalidated; it is simply no longer a necessary alternative for obtaining
this low-side label.

### FALCON12/14 WEC

The exception decomposition is sound: selected run starts occupy -1 mod4G,
and selected exact-cell central phases occupy -1 mod12G. The monotone
reciprocal/integral capacities are valid. WEC correctly keeps its Xi term:
a>=16 gives a positive gross coefficient, not a universal positive-low theorem.

Two wording/boundary repairs:
1. WEC.5's strict lattice-mass inequality is false at k=0, where both sides
   equal zero. Use equality for k=0 and strictness for k>=1. Its downstream
   applications with r>=1 remain valid.
2. The 12G modulus is strictly stronger than bare CRT only when 3 divides G;
   otherwise it is equal.

The new GP11--GP12 comparison bypasses the separately priced run-start and
central exception loss by using SC's complete-run selection and one selected
non-low tail. It is not a second use of SRM closure mass. FALCON's canonical
zero-height, seam-high or distinguished-minimum labels are not transferred
into E_- by this argument.

### PUMA12/11 CYL

CYL1's explicit translation
~~~math
X_j^{(q)}=X_j+q\,2^{E+1-E_j}3^jG
~~~
preserves positive odd integer states, exact finite exponents and the
congruence modulo 2G. CYL2 correctly preserves corresponding differences
when the same q is used on both copies of the same word.

The scope is only the shifted congruence and local segments. It need not
preserve the exact gcd of a completed cycle, closure, one canonical field,
the embedding of both copies in one cyclic state set, or any weighted
selected-window predicate. The source explicitly lists those omissions.
Thus it remains a valid local placement boundary, but it does not refute
GP11--GP12 or any same-packet factor-injection transfer that also uses those
global predicates.

### KITE12/17 HSO24

Its arithmetic row construction is valid for fixed odd a>=9:
u=mT, T=ord_Q(3/2), z=a ceil(alpha u/a), with
tau=z-alpha u in a fixed interval [tau1,tau2] contained in (0,1).
Irrational rotation supplies infinitely many such rows, Q divides D, and
R=Theta(u). The simple binary gap word realizes the row and alphabet gcd.

The subsequent resource accommodation is correctly scoped as a relaxation.
For fixed a, the quoted lower scale demands are constants in u, whereas
R and the mechanical/physical window grow linearly. Its forced compensating
count is bounded in u (the bound may depend on the fixed basin floor).
At G=1, harmonic lattice envelopes grow logarithmically, so the displayed
scalar capacities eventually accommodate O(1) total closure demand.

That accommodation also survives the new GP11--GP12 scalar low-mass demand:
a fixed fraction of W=Theta(1) does not exceed a low harmonic lattice
capacity growing like log R. The new selector supplies an actual typed
low packet on the genuine target; HSO24 does not construct its genealogy.

The source has malformed TeX and control-character damage, so its displayed
text should not be copied verbatim into a clean publication. In its mechanical
term chain, the last strict comparison at j=0 should be non-strict; the total
lower bound remains strict. Neither issue defeats the stated resource proof.

HSO24 does not preserve least period, a full integral cyclic genealogy, or
fixed-FR assumptions such as coprime row and u log2 Lambda<1/4. A fixed
tau1>0 family cannot be placed inside that fixed-FR corner as u tends to
infinity. Its claim of arbitrary nearcritical choice means tau2 may be chosen
arbitrarily small before constructing a family, not that a fixed positive
tau interval tends to zero.

## 5. Changed-source PUMA12/12: accepted algebra and the remaining guard

AUD1 independently accepts the 12G exact-cell propagation. MAC1 is valid at
the word level: for any A dividing Q and D,
~~~math
\rho_t\equiv\sum_{j=0}^{u-1}2^j3^{u-1-j}
=3^u-2^u\equiv0\pmod A.
~~~
Hence C=gcd(D,Q) divides every rooted numerator, and
D|rho_t iff (D/C)|(rho_t/C). This is a genuine normalization of the
endpoint test, not an independent second divisibility charge. The earlier
SL integer-state proof did not explicitly state this all-word cancellation;
no exhaustive prior or canonical novelty claim is made here.

BRC's quotient-mechanical construction also checks:
~~~math
e_t=1+a\left(\left\lfloor(t+1)k/u\right\rfloor
-\left\lfloor tk/u\right\rfloor\right),\qquad
L_t=\left\lfloor a\{tk/u\}\right\rfloor.
~~~
It gives exact legal heights 0<=L<a and one positive rational periodic
solution, with every state strictly between 2^{-a}R and 2^aR. Its affine
numerator calculation, full-row absorption, and eventual state floor are
valid. It explicitly allows imprimitive and noninteger controls.

DGS's common-denominator transport identities and the resulting lower
spacings 3^ell/d and 2^E/d are valid. A crucial interpretation guard remains:
D/C is only the Mersenne-cancelled modulus until further common numerator
content has been ruled out. Making a chosen common denominator exponentially
large produces weak lower bounds; by itself it does not prove that the
actual reduced denominator or the sharp physical spacing has that size.

A concrete proposed repair is the quotient-mechanical extension of OTTER MD:
when gcd(k,u)=1, adjacent sorted intercept numerators differ by
Q times one 2,3 monomial. Common phase gcd propagation then proves
gcd(D,rho_t)=gcd(D,Q) exactly. Thus D/C is the true reduced denominator
on the primitive quotient-mechanical family. Its full proof and shifted
content refinement are being separated into the next helper note, so they
do not delay publication of the independently audited low-mass theorem.

For an imprimitive word, reduction is to
(v,kappa)=(u,k)/gcd(u,k). Original full absorption Q|D can be created by
repetition and need not hold for the primitive determinant. No availability
of an infinite primitive fully absorbed subfamily is asserted here.

One literal source correction: PUMA12/12 Section 7 says small G strengthens
state spacing and weighted capacity. The direction is reversed: smaller G
weakens the spacing and enlarges the available capacity.

## 6. Review status and precise next action

identity_check independently accepted GP1--GP3 and then the stronger
GP4--GP12 derivation, including finite tails and exact constants. The present
source comparisons are this helper's independent readings; they do not
promote imported canonical facts beyond their source guards.

The useful group discriminator is now a finite-low, third-shell,
exact-(1,1) weighted packet for a>=6. A forcing-pair or canonical-height
theorem still needs a proved inclusion of those same physical phases.
Neither the local CYL translation nor the scalar HSO24 accommodation supplies
or refutes that missing transfer.

For nonabsorbed targets, GP13 can be evaluated with G=Q, preserving prime
guards. For absorbed targets, the actual G remains part of the same witness.
No row was rejected. No scientific result is inferred from repository state.
The separate quotient-mechanical denominator lemma is the next bounded
mathematical note, credited as an extension of the existing MD mechanism.

