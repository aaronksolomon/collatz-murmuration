# OTTER12/02 private lemma: exact denominator and shifted content of primitive quotient-mechanical cycles

Status: author derivation, independently derived in parallel by identity_check;
saved-text review requested. This is private support for the existing OTTER12
lineage. No round identity, remote edit, numerical experiment or family scan.

## 1. Source pins, comparison and scope

The relevant changed-source cutoff is
`bfd2870f27a017844802dbd9c25568d9446faf4b`.
The final directly dependent source gate additionally read PUMA12/15 at
`9edf69bbb172fb8432a36aa0d84058d63397f3ac`.

- PUMA12/12 MAC/BRC/DGS:
  `2026-10-06-cr12-PUMA12-12-work.md`,
  blob `a533faa3f1cc666f3d91e241fa67c9d57f4bd799`.
- PUMA12/13 QFI:
  `2026-10-06-cr12-PUMA12-13-work.md`,
  blob `e46d1bc0019a62c19a0acad396d83533833b99b3`.
- PUMA12/14 QNF:
  `2026-10-06-cr12-PUMA12-14-work.md`,
  blob `f0f71060ae7b67f4900ea07a2ee6b9f0daad4a0c`.
- PUMA12/15 QRG:
  `2026-10-06-cr12-PUMA12-15-work.md`,
  blob `eb4f15ffd2bfbbece3ff500d4ef216df96cd61c5`.
- OTTER12/01 MD's sorted-intercept proof and its subsequent Knight/rotation
  prior correction in M5. The ordinary mechanical full-gcd consequence is
  credited to CRF-R37's Knight identity, source blob
  `a8370aa361380557c3aa66ec1e34658171b4946f`, together with EIS-R1 rotation
  invariance, blob `e1a5c59574be58ec8a1d261ba1de956274583805`. This note reuses
  that already checked reconciliation rather than claiming the a=1 theorem
  independently.

PUMA MAC proves all-root Mersenne cancellation. BRC supplies the legal
quotient-mechanical rational family. QFI already excludes the large
quotient-mechanical *integer* branch using factor complexity/injection.
QNF already states the exact residual quotient-cell congruence.
Accordingly, neither the branch exclusion nor the residual endpoint normal
form is claimed new here.

The narrow diagnostic is exact: on a primitive quotient-mechanical word,
Mersenne cancellation removes **all** common numerator/determinant content,
and the normalized shifted numerator content is exactly Q/C. This generalizes
the explicit ordinary-MD intercept argument and identifies the true rational
lattice span. No infinite primitive fully absorbed subfamily is asserted.

## 2. One exact positive rational cycle

Let
~~~math
u\ge2,\quad a\ge1,\quad 0<k<u,\quad \gcd(k,u)=1,
\qquad n=u+ak,\qquad D=2^n-3^u>0.
\tag{QM1}
~~~
Define the cyclic quotient-mechanical word
~~~math
b_t=\left\lfloor\frac{(t+1)k}{u}\right\rfloor
-\left\lfloor\frac{tk}{u}\right\rfloor,\qquad
e_t=1+ab_t,
\tag{QM2}
~~~
with the usual periodic floor extension. Thus b has both symbols 0 and 1,
and the actual exponent-gap gcd is a. Put
~~~math
Q=2^a-1,\qquad C=\gcd(D,Q),\qquad
d=D/C,\qquad R_{\rm sh}=Q/C.
\tag{QM3}
~~~

For the rotation rooted at temporal phase t, let
~~~math
E_t(j)=\sum_{h=0}^{j-1}e_{t+h},\qquad
\rho_t=\sum_{j=0}^{u-1}2^{E_t(j)}3^{u-1-j}.
\tag{QM4}
~~~
The unique positive rational periodic solution is X_t=rho_t/D. The numerator
recurrence is
~~~math
2^{e_t}\rho_{t+1}=3\rho_t+D.
\tag{QM5}
~~~
All numerators are odd: the j=0 summand is odd and every j>=1 summand is
even. D is odd and prime to three.

No integer-state assumption, state floor, determinant primality, canonical
minimum theorem or fixed-FR premise is used in this lemma.

## 3. Sorted intercepts give one Q-monomial per adjacent gap

For q in {0,...,u-1}, use the intercept representative
~~~math
E_q(j)=j+a\left\lfloor\frac{jk+q}{u}\right\rfloor.
~~~
Temporal phase t has q=[tk]_u, because
~~~math
E_t(j)=j+a\left(
\left\lfloor\frac{(t+j)k}{u}\right\rfloor
-\left\lfloor\frac{tk}{u}\right\rfloor
\right)=E_q(j).
~~~
Coprimality makes these q values enumerate all temporal phases.

Write
~~~math
q_j=[jk]_u,\qquad
w_j=3^{u-1-j}2^{j+a\lfloor jk/u\rfloor}.
~~~
The floor carry gives the exact formula
~~~math
\boxed{
\rho(q)=\rho(0)+Q\!\!\sum_{\substack{1\le j<u\\q_j\ge u-q}}w_j.
}
\tag{QM6}
~~~
The j=0 term never carries. The residues q_j for 1<=j<u permute
{1,...,u-1}. Consequently, for each 0<=q<u-1, exactly one j has
q_j=u-q-1, and
~~~math
\boxed{\rho(q+1)-\rho(q)=Qw_j>0.}
\tag{QM7}
~~~
Every w_j is a pure 2,3 monomial. These u numerators are strictly ordered,
so the resulting rational states are distinct and their actual least period
is u. This proves least-period status on the displayed primitive word; it
does not assert primitivity of every PUMA BRC row.

For reference, the endpoints also satisfy
~~~math
\rho(u-1)=2^a\rho(0)-Q3^{u-1}.
~~~
This is a consequence of the same gap formula, not a separately charged
restriction.

## 4. Exact reduced denominator

PUMA MAC's cancellation can be written in the stronger congruence form
~~~math
\rho_t+D\equiv0\pmod Q.
\tag{QM8}
~~~
Indeed E_t(j)=j mod a and ak=n-u give
~~~math
\rho_t\equiv\sum_{j=0}^{u-1}2^j3^{u-1-j}
=3^u-2^u\equiv-D\pmod Q.
~~~
Thus C divides every rho_t.

Independently, QM5 and gcd(D,6)=1 imply that
~~~math
h:=\gcd(D,\rho_t)
~~~
is constant across all temporal phases. It therefore divides every adjacent
intercept difference Qw_j. Since gcd(D,w_j)=1, h divides Q. Hence h divides C.
Together with the preceding MAC divisibility,
~~~math
\boxed{\gcd(D,\rho_t)=C\quad\text{for every phase}.}
\tag{QM9}
~~~
Writing
~~~math
M_t:=\rho_t/C
~~~
therefore gives
~~~math
\boxed{X_t=M_t/d,\qquad \gcd(M_t,d)=1.}
\tag{QM10}
~~~
Thus d=D/C is the exact common reduced denominator, not merely a convenient
unreduced common denominator. It is odd and prime to three.

In particular, on a primitive fully absorbed row C=Q,
the exact reduced denominator is D/Q. On a primitive nonabsorbed row C=1,
it is D. A prime determinant can be called nonabsorbed only after Q<D has
been established. No such prime condition is needed for QM9 itself.

## 5. Exact shifted numerator content and rational difference span

Because M_t and d are odd, the positive shifted reduced numerators
~~~math
Y_t:=\frac{M_t+d}{2}
\tag{QM11}
~~~
are integers. Dividing QM8 by C and using the oddness of R_sh gives
~~~math
R_{\rm sh}\mid Y_t\quad\text{for every }t.
\tag{QM12}
~~~

Adjacent intercept differences are
~~~math
Y(q+1)-Y(q)=R_{\rm sh}\frac{w_j}{2}.
\tag{QM13}
~~~
Every w_j/2 is an integer, since j>=1. Two endpoint indices prove that their
common gcd is exactly one:

- For j=1, floor(k/u)=0, so w_1/2=3^{u-2}.
- For j=u-1, floor((u-1)k/u)=k-1, so
  w_(u-1)/2=2^{u-2+a(k-1)}.

These are coprime. They remain valid at u=2,k=1, when both are one.
Hence the gcd of all adjacent Y differences is R_sh. Combined with QM12,
~~~math
\boxed{\gcd_tY_t=R_{\rm sh}=Q/C.}
\tag{QM14}
~~~
This proof keeps the 3-primary part of Q; it assumes neither 3-coprimality
of Q nor any false divisibility R_sh|D.

Since any pair difference is a sum of adjacent differences and the adjacent
pairs are themselves among all pairs,
~~~math
\gcd_{s,t}|M_s-M_t|=2R_{\rm sh}.
\tag{QM15}
~~~
For rational quantities, use the common-denominator convention for gcd.
The exact statements in physical coordinates are
~~~math
\boxed{
\gcd_t\frac{X_t+1}{2}=\frac{Q}{D},\qquad
\gcd_{s,t}|X_s-X_t|=\frac{2Q}{D}.
}
\tag{QM16}
~~~
In particular every state lies in
~~~math
-1+\frac{2Q}{D}\mathbb Z,
~~~
and this is the exact shifted lattice content and difference-span gcd.
An exact gcd is not necessarily an attained smallest pair gap; no pair is
asserted to have difference exactly 2Q/D.

At denominator one, d=1, this reduces to an integer shifted gcd
G=Q/C. For the rational BRC controls it identifies the scale on which the
integer-lattice interpretation fails; it does not assign them a fictitious
ordinary integer G.

## 6. Primitive reduction is indispensable

For a quotient-mechanical word with h=gcd(u,k)>1, set
~~~math
v=u/h,\qquad \kappa=k/h,\qquad N=v+a\kappa,
\qquad D_0=2^N-3^v,\quad C_0=\gcd(D_0,Q).
\tag{QM17}
~~~
The word is h repetitions of the primitive quotient-mechanical word of
length v. Its positive rational solution is the primitive v-cycle repeated.
All conclusions above apply using v,kappa,N,D_0,C_0:

~~~math
\boxed{
\text{least period }v,\quad
\text{reduced denominator }D_0/C_0,\quad
\text{shifted rational content }Q/D_0,\quad
\text{difference span }2Q/D_0.
}
\tag{QM18}
~~~

More explicitly, with
~~~math
F=\frac{2^{hN}-3^{hv}}{2^N-3^v}\in\mathbb Z_{>0},
~~~
one has D=F D_0 and rho_t=F rho_{0,t}. Therefore
~~~math
\gcd(D,\rho_t)=F C_0,
~~~
which can be strictly larger than gcd(D,Q). Using the unreduced u-row as if
it were primitive would give the wrong denominator.

Full absorption on the repeated row need not survive this reduction.
A symbolic example is a=3, v=2, kappa=1:
~~~math
Q=7,\quad N=5,\quad D_0=23,\quad C_0=1.
~~~
Repeating three times gives
~~~math
u=6,\quad k=3,\quad D=2^{15}-3^6=32039=23\cdot1393,
~~~
with 7 dividing 1393. Thus Q divides D although Q does not divide D_0.
The actual reduced denominator remains 23. This example only illustrates
repetition-created absorption; it is not claimed to satisfy PUMA's a>=9
bounded-drift control conditions.

PUMA BRC explicitly permits imprimitive words. Its infinite original row
family therefore cannot be promoted to an infinite primitive fully absorbed
family without a separate argument. No such existence theorem or scan is
supplied here.

## 7. Consequence for PUMA QNF's endpoint target

Retain an actual legal alphabet-a profile on a row with gcd(k,u)=1. Its
quotient-mechanical baseline has the primitive numerator rho_0 above.
PUMA QNF gives
~~~math
\frac{\rho(L)}C=\frac{\rho_0}C-R_{\rm sh}S(H),
\qquad
S(H)\equiv T:=R_{\rm sh}^{-1}\frac{\rho_0}C\pmod d.
\tag{QM19}
~~~
Its inverse exists because gcd(R_sh,d)=1.

QM9 now shows gcd(rho_0/C,d)=1. Therefore the target is a unit:
~~~math
\boxed{\gcd(T,d)=1.}
\tag{QM20}
~~~
Any actually attained endpoint congruence must consequently satisfy
~~~math
\boxed{\gcd(S(H),d)=1.}
\tag{QM21}
~~~
For d=1 the statement is vacuous; the admitted large-row estimates normally
give d>1. This is a necessary unit condition, not a proof that no legal
quotient-height ideal can attain T. It is a consequence of the exact baseline
content theorem, not another independent closure charge.

The coprime quotient-row guard is not automatic from least period of an
arbitrary nonmechanical exponent word. Nor does full absorption imply it.
If a separate fixed-row premise gives gcd(u,z)=1, then k=z/a is indeed
coprime to u, but that premise may not be silently imported into the generic
all-row task.

## 8. Current-prior disposition and limits

PUMA QFI's quotient factor-complexity calculation uses the same actual
exponent word:
~~~math
p_b(s)\le s+1+sC_q.
~~~
Combined with its imported TRA all-phase injection, it already forces the
displayed quotient-change floor and excludes H=0 on its large-cycle domain.
This note supplies exact denominator/content information, not a new claim
to that existing exclusion. Imported TRA bounds retain their original
domain; they were not broadly reread for this bounded lemma.

PUMA QNF's factorization and its coprime residual coefficients are exact.
One representation claim needs narrowing: retaining the **full** quotient
height ideal H together with the row is not lossy, since
~~~math
b_t=c_t^{(q)}+H_t-H_{t+1}
~~~
reconstructs the exponent word. Forgetting H and retaining only scalar mass
S(H) may lose information. A faithful coordinate change does not by itself
supply an additional obstruction.

PUMA12/15's dependent cell-weight and primitive-rung lower bounds were also
read before this note's priority disposition. The identity
omega_(t,1)=3^(u-1)q^t 2^(-a(1+{tk/u})) gives its stated per-positive-phase
lower bound, and its subsequent division by D/C and substitution of QFI
are valid with those imported hypotheses. It establishes a magnitude
obligation, not residue nonattainment or a phase-minimality transfer.
It does not state the primitive baseline's exact numerator gcd, shifted
content, difference span, or unit-target condition proved above.

The true contribution here is the exact primitive diagnostic QM9/QM14/QM16
and the unit target consequence QM20--QM21. They refine PUMA's stated
common-denominator bridge and identify precisely what the primitive rational
control retains. They do not prove that QFI-scale defects fail to attain QNF's
target, do not force a defect into the selected low packet, and do not show
primitive fully absorbed control families exist.

For a primitive BRC family with fixed a and drift in a fixed positive compact
interval, QM9 does justify an exponentially large **actual reduced**
denominator D/Q when Q|D. Without that primitive-family premise, an
exponentially large chosen common denominator alone cannot establish the
sharp spacing of the actual reduced cycle.

The mathematical claim is ready for the separate noncoauthor saved-text
audit. Root controls any publication, source-priority qualification or
integration into the continuing OTTER12/02 work.

## 9. Changed-prior correction: exact scalar QNF mass is also faithful

After the saved-text QM audit, the directly dependent intake added:

- PUMA12/16 QLD, blob
  `95a39207b3effb4dbd1203ad999464441e34334f`;
- PUMA12/17, blob
  `a93eefb300ed922028e9ebd18a442dc2124b8c78`.

Parent and identity_check inspected this changed source; identity_check
independently accepted QLD3's fixed-row injectivity argument. This correction
supersedes the section 8 sentence suggesting that retaining the exact scalar
S(H), while forgetting H, may lose information.

On a fixed row, PUMA QLD3 uses
~~~math
\rho(H)=\rho_0-QS(H)
~~~
and iterative dyadic decoding of the fixed-length numerator to recover the
legal rooted exponent word. Hence the **exact full scalar S(H) is itself
injective on the stated legal rooted profile domain**. Forgetting the
displayed height vector while retaining that exact scalar is still a
faithful encoding. Only a specified additional reduction, inequality,
coarsening, or projection can discard information.

PUMA17 adds a dyadic signature to that reconstruction interface. The changed
source does not supply the primitive baseline's exact numerator gcd, shifted
content, or difference-span calculation. QM1--QM21 and their primitive and
repetition guards remain unchanged. No separate obstruction is claimed from
a faithful coordinate change, and this source correction does not establish
QNF target nonattainment.

The mathematical proof QM1--QM21 has now passed identity_check's full
saved-text independent audit, recorded in
`otter12-02-quotient-mechanical-independent-audit.md`. This appended source
disposition does not reopen or strengthen those already reviewed claims.
