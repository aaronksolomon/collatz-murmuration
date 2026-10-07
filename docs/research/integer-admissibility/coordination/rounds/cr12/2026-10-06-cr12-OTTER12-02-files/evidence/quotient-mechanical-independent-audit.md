# OTTER12 / 02 — independent quotient-mechanical denominator and content audit

## Verdict and source record

**Accepted:** the complete saved mathematical proof QM1–QM21 in
`otter12-02-quotient-mechanical-denominator.md`, SHA-256
`0256fc21e0a80b9a1db7050b5d47a3a5120741246b87db59701eb24ee2f307c9`.
I independently derived the adjacent-intercept argument before reading the
formal text, then read the saved note in full. The phase indexing, signs,
primitive reduction, and both divisibility directions of the shifted-content
claim check.

The subsequent PUMA15 source pin and prior-disposition addition was also read.
It leaves QM1–QM21 unchanged. The updated formal note has SHA-256
`f5765a21c599972e9a4c8f76e09320825d65ff813fa39bccc85fa78f09f48ee0`;
the acceptance applies to that updated version as well.

This is a private independent helper receipt for the existing OTTER12 owner.
No remote mutation, identity claim, research experiment, or family scan was
performed. Source-byte hashes were checked only for provenance.

The relevant PUMA sources are pinned by exact blob:

| Source | Blob | Sections read for this audit |
|---|---|---|
| PUMA12/12 | `a533faa3f1cc666f3d91e241fa67c9d57f4bd799` | MAC1–2, BRC1, DGS1 |
| PUMA12/13 | `e46d1bc0019a62c19a0acad396d83533833b99b3` | QFI setup, factor/change bound, integer-injection synthesis, quotient-mechanical exclusion |
| PUMA12/14 | `f0f71060ae7b67f4900ea07a2ee6b9f0daad4a0c` | QNF setup, factorization, endpoint congruence, nonempty-ideal consequence |
| PUMA12/15 | `eb4f15ffd2bfbbece3ff500d4ef216df96cd61c5` | Full QRG statement and prior/next-discriminator disposition |

The /13 and /14 copies were fetched at
`bfd2870f27a017844802dbd9c25568d9446faf4b`; the exact /12 blob was also fetched
directly for this audit. Local read copies are `otter02-peer-puma1212.md`,
`otter02-peer-puma1213.md`, and `otter02-peer-puma1214.md`. They differ from
their exact blob texts only in terminal newline count; the directly fetched
texts were checked against the Git blob hashes and preserved in the private
source-content JSON.

The mathematical target-unit corollary is accepted below. PUMA12/15 was read
at the supplied source cut `9edf69bbb172fb8432a36aa0d84058d63397f3ac`, from
`otter02-peer-puma1215.md`. Its QRG statement adds a cell-mass and primitive-rung
lower bound, not an exact baseline gcd, shifted content, or target-unit theorem.
This closes that source-local changed-prior gate without assigning novelty
beyond the sources actually read here.

## 1. Exact domain and phase dictionary

Assume

~~~math
u\ge2,\quad a\ge1,\quad 0<k<u,\quad\gcd(k,u)=1,
\quad n=u+ak,\quad D=2^n-3^u>0.
~~~

Set $Q=2^a-1$, $C=\gcd(D,Q)$, and define

~~~math
e_t=1+a\left(\left\lfloor\frac{(t+1)k}{u}\right\rfloor
-\left\lfloor\frac{tk}{u}\right\rfloor\right).
~~~

The temporal phase $t$ corresponds to intercept $q=[tk]_u$. Because
$\gcd(k,u)=1$, these intercepts enumerate every $q\in\{0,\ldots,u-1\}$
once. Its prefix exponent is exactly

~~~math
E_q(j)=j+a\left\lfloor\frac{q+jk}{u}\right\rfloor,
\qquad 0\le j\le u.
~~~

No omitted subtraction is needed here: $0\le q<u$, so
$\lfloor q/u\rfloor=0$. This agrees with the floor difference at the
original temporal phase, including cyclic wrap.

The numerator and rational state are

~~~math
\rho(q)=\sum_{j=0}^{u-1}3^{u-1-j}2^{E_q(j)},\qquad
X(q)=\rho(q)/D.
~~~

All numerators and $D$ are odd, and $\gcd(D,6)=1$. The recurrence

~~~math
2^{e_t}\rho_{t+1}=3\rho_t+D
~~~

has the displayed plus sign. It is the actual affine orbit recurrence after
multiplication by $D$.

## 2. Adjacent intercept differences

Let

~~~math
w_j=3^{u-1-j}2^{j+a\lfloor jk/u\rfloor},\qquad1\le j<u.
~~~

As $q$ increases to $q+1$, exactly one residue $[jk]_u$ crosses the
floor threshold, namely the unique $j$ with
$[jk]_u=u-q-1$. The corresponding summand is multiplied by $2^a$, so

~~~math
\rho(q+1)-\rho(q)=Qw_j>0.
\tag{QA1}
~~~

This verifies the sign and the absence of an extra factor of two or three.
All $u-1$ indices $j$ occur as $q$ ranges from zero to $u-2$.
Strict ordering proves distinct rational states and least period $u$ for
this primitive word. It does not prove primitivity of an arbitrary original
row or of PUMA's possibly repeated controls.

## 3. Exact numerator/determinant gcd

Reducing prefix exponents modulo $a$ gives

~~~math
\rho(q)\equiv\sum_{j=0}^{u-1}3^{u-1-j}2^j
=3^u-2^u\pmod Q.
~~~

Because $n=u+ak$, also $D\equiv2^u-3^u\pmod Q$. Therefore

~~~math
Q\mid\rho(q)+D.
\tag{QA2}
~~~

In particular $C\mid\rho(q)$. This is the MAC lower divisibility, written
in a form that also retains the unabsorbed part of $Q$.

The recurrence and the fact that two and three are units modulo $D$ make
$\gcd(D,\rho_t)$ constant along temporal rotations. It consequently
divides every adjacent difference in (QA1). Since each $w_j$ is a unit
modulo $D$, this constant gcd divides $Q$, hence divides $C$.
Together with the lower divisibility,

~~~math
\boxed{\gcd(D,\rho_t)=C\quad\text{for every phase}.}
\tag{QA3}
~~~

Thus $M_t=\rho_t/C$, $d=D/C$ gives the exact common reduced form
$X_t=M_t/d$, with $\gcd(M_t,d)=1$. No scale floor, primality assumption,
or integer-state premise enters this proof.

## 4. Both directions of the exact shifted-content claim

Put $Y_t=(M_t+d)/2$. This is a positive integer because both summands are
odd. Equation (QA2), divided by $C$, gives
$(Q/C)\mid M_t+d$. Since $Q/C$ is odd,

~~~math
Q/C\mid Y_t\quad\text{for every phase}.
\tag{QA4}
~~~

The adjacent differences are

~~~math
Y(q+1)-Y(q)=(Q/C)\,w_j/2.
~~~

For the converse divisibility, two actual adjacent indices suffice:

- $j=1$, occurring at $q=u-1-k$, gives
  $w_1/2=3^{u-2}$;
- $j=u-1$, occurring at $q=k-1$, gives
  $w_{u-1}/2=2^{u-2+a(k-1)}$.

Both intercepts are in the permitted range $0\le q\le u-2$. These two
monomials are coprime; at $u=2,k=1$, both equal one. Hence the gcd of all
adjacent shifted differences is exactly $Q/C$. Any common divisor of the
$Y_t$'s divides those differences. Combined with (QA4), this proves

~~~math
\boxed{\gcd_t\frac{M_t+d}{2}=Q/C.}
\tag{QA5}
~~~

The endpoint $j=u-1$ is essential to remove an unaccounted factor of
three. The endpoint $j=1$ removes an unaccounted factor of two. The proof
allows the genuine 3-primary part of $Q$; it assumes neither
$\gcd(Q,3)=1$ nor the false claim $(Q/C)\mid D$.

The same adjacent differences give

~~~math
\gcd_{s,t}|M_s-M_t|=2Q/C.
~~~

Consequently the additive group generated by the physical pair differences
is exactly $(2Q/D)\mathbb Z$, and the rational shifted content is $Q/D$.
Every state belongs to $-1+(2Q/D)\mathbb Z$. This is an exact lattice-gcd
statement. It does not assert that the smallest actual pair difference
equals $2Q/D$, or that an adjacent pair attains that value.

## 5. Repetition and the meaning of primitive

If $h=\gcd(u,k)>1$, first set $v=u/h$, $\kappa=k/h$,
$N=v+a\kappa$, and $D_0=2^N-3^v$. The mechanical word repeats its
primitive $v$-word $h$ times. With

~~~math
F=\frac{2^{hN}-3^{hv}}{2^N-3^v},\qquad C_0=\gcd(D_0,Q),
~~~

the full-row numerator and determinant are multiplied by the same factor:
$\rho_t=F\rho_{0,t}$, $D=FD_0$. Therefore

~~~math
\gcd(D,\rho_t)=FC_0,
~~~

and the reduced denominator, shifted content and difference lattice are
$D_0/C_0$, $Q/D_0$, and $(2Q/D_0)\mathbb Z$, respectively. The
unreduced determinant must not be substituted into the primitive formulas.

The saved example $a=3,v=2,\kappa=1$ checks directly: $Q=7$,
$N=5$, $D_0=23$. Three repetitions have
$F=32^2+32\cdot9+9^2=1393$, divisible by seven, and
$D=23\cdot1393=32039$. Thus $Q\mid D$ can come wholly from repetition
even though $Q\nmid D_0$. Its true reduced denominator remains 23.
This example is not offered as a member of the large-floor BRC family.

Least period of a general nonmechanical target does not imply
$\gcd(u,k)=1$ for its mechanical baseline. Conversely, PUMA's explicit
permission of imprimitive BRC controls prevents promotion of its original
infinite family to a primitive fully absorbed family without another proof.

## 6. Consequence for the QNF target and prior absorption

On the guarded coprime quotient row, PUMA14 already gives

~~~math
S(H)\equiv (Q/C)^{-1}(\rho_0/C)\pmod{D/C}.
~~~

Its inverse exists because $\gcd(Q/C,D/C)=1$. Equation (QA3) now makes
$\rho_0/C$ a unit modulo $D/C$, so the target is a unit and any attained
$S(H)$ must satisfy $\gcd(S(H),D/C)=1$. This corollary is valid and
vacuous when $D/C=1$. It is not a new independent closure budget or a
proof that no legal ideal attains the target.

The source-local priority distinctions are:

- PUMA12 already proves all-root absorbed-factor cancellation, legal rational
  quotient-mechanical controls, and denominator-scaled genealogy. Its chosen
  common denominator is not claimed there to be fully reduced in every case.
- PUMA13 already excludes the large integer quotient-mechanical branch by
  factor injection. This audit does not repackage that exclusion as new.
- PUMA14 already states the exact quotient-height factorization and residual
  endpoint congruence. Retaining the full height ideal reconstructs the word
  via $b_t=c_t^{(q)}+H_t-H_{t+1}$; only a further projection, such as
  forgetting the ideal while retaining its scalar mass, is lossy.
- The $a=1$ ordinary mechanical denominator consequence has already been
  credited to the Knight/rotation prior in OTTER's previous reconciliation.
  The present proof extends the explicit intercept calculation to the
  $Q$-monomial gaps and determines exact shifted content.

Neither PUMA12–14 states (QA3) or (QA5) as the exact primitive result read here.
This is a source-local comparison, not an exhaustive mathematical novelty
claim. The subsequent PUMA15 QRG comparison does not change this disposition:
its per-positive-phase weight bound and division by D/C impose a magnitude
obligation but do not identify the exact gcd or a unit target. Its own text
also withholds an identification with existing phase-minimal rung coordinates.

## 7. Narrow OAK14 / ELM15 changed-source check

At `bfd2870f27a017844802dbd9c25568d9446faf4b` I retrieved:

- OAK02/14, blob `ff6d1bafec4f42c66be9da3d35b816e3cd272a49`, saved as
  `otter12-02-peer-oak14.md`;
- ELM02/15, blob `60754329a0951774ae0ecd6c0b602df64bdf3282`, saved as
  `otter12-02-peer-elm15.md`.

OAK14 moves to q/time order inversions and exact q-cell pruning. It does not
extend OAK13's M35–M36 dyadic ladder from its explicit two-drop family to
arbitrary actual middle words. The family-coverage caveat in the previous
review therefore remains.

ELM15 expressly scopes the ELM14 corridor/ceiling test as nonfiring: the end
corridor is conjugate to the start corridor up to bounded rounding, the
conditional future strip has density three quarters (or adds no splitting for
a one-edge positive run), and the fixed mechanical translation preserves
order. Its pairwise error formula is the direct same-aggregate consequence
$|\Delta X_{\rm end}-c\Delta X_{\rm start}|<3/2$.

This reinforces the need to retain shared occurrence information; it does not
resolve OAK's family union or construct a full integer accommodation. No broad
audit of OAK's imported inversion theorem or ELM's entire prior chain was
performed in this narrow changed-source check.

## Final disposition

QM1–QM21 are mathematically accepted with their explicit primitive-row and
scope guards. The exact reduced denominator and shifted-content claims need no
repair. The useful added information is exact arithmetic content and the true
rational lattice scale, with repetition handled explicitly. Integer target
attainment for nonzero quotient-height ideals and common-field transfer remain
separate problems.
