# Integer Admissibility Exact Lemmas

Date: 2026-06-18

Purpose: collect the stable algebraic lemmas used by
`integer-admissibility-proof-outline.md`.  These are not the hard asymptotic
parts of the proof.  They are the exact identities and immediate implications
that let the proof ledger focus on the remaining theorem debts.

## Shared Notation

Fix a positive-denominator row $(n,u)$ and a rooted parity word
$w=w_0\cdots w_{n-1}$ with $\sum_t w_t=u$.  Put

```math
M=2^n,\qquad
D=M-3^u>0,\qquad
\lambda=\frac{3^u}{M},\qquad
\delta=1-\lambda=\frac{D}{M}.
```

For $b\in\{0,1\}$ define the accelerated branch and its homogeneous factor by

```math
C_b(x)=\frac{(1+2b)x+b}{2},
\qquad
a_b=\frac{1+2b}{2}.
```

The rooted return map has the affine form

```math
T_w(x)=C_{w_{n-1}}\circ\cdots\circ C_{w_0}(x)
=\lambda x+\tau_w.
```

Its fixed coordinate is

```math
X_0=\frac{\tau_w}{1-\lambda},
```

and the cyclic fixed-coordinate profile is

```math
X_{t+1}=C_{w_t}(X_t).
```

Let $R$ be the least nonnegative parity-cylinder residue for the rooted word
modulo $2^n$, written in triangular address bits

```math
R=\sum_{t=0}^{n-1}\ell_t2^t,\qquad \ell_t\in\{0,1\}.
```

For a low-entry shadow, define the ordinary integer orbit

```math
q_0=R,\qquad q_{t+1}=C_{w_t}(q_t)\quad(0\le t<n).
```

When a selected suffix begins at $B$ and ends before $N\le n$, write
$s=w_B\cdots w_{N-1}$ and $L=N-B$.

## E1. Triangular Address Lemma

**Statement.**  For $0\le B\le n$,

```math
R<2^B
\quad\Longleftrightarrow\quad
\ell_t=0\quad(B\le t<n).
```

**Proof.**  This is the uniqueness of binary expansion in the range
$0\le R<2^n$.  The inequality $R<2^B$ holds exactly when no binary digit of
$R$ at position $B$ or higher is set.

**Use.**  Low entry is the same as a zero high-address tail.

## E2. Zero-Tail Integer Itinerary Lemma

**Statement.**  If $R<2^B$, then the suffix of the low-entry shadow is an
ordinary accelerated integer itinerary:

```math
q_{t+1}=C_{w_t}(q_t)\qquad(B\le t<N).
```

Equivalently, the high triangular-address corrections vanish on that suffix.

**Proof.**  By E1, $\ell_t=0$ for all $t\ge B$.  The parity-cylinder lifting
construction says that the residue $R$ realizes the rooted parity word modulo
$2^n$; since $0\le R<2^n$, its first $n$ accelerated iterates follow the
ordinary branches $C_{w_t}$.  On indices where the high address correction is
zero, the quotient update has no extra triangular correction, so the quotient
recurrence is exactly the ordinary branch recurrence shown above.

**Use.**  The low-entry branch supplies an honest integer shadow on the high
suffix, not a continuum parameter.

## E3. Suffix Residue Lemma

**Statement.**  For every length-$L$ suffix word $s=s_0\cdots s_{L-1}$ there
is a unique residue

```math
r_2(s)\pmod {2^L}
```

whose first $L$ accelerated parities are $s$.  Hence any integer $q_B$ whose
next $L$ parities are $s$ satisfies

```math
q_B\equiv r_2(s)\pmod {2^L}.
```

If additionally $0\le q_B<2^L$, then

```math
q_B=r_2(s).
```

**Proof.**  The residue is constructed by one-bit lifting.  Suppose the first
$t$ low bits have been chosen so that the first $t$ parities match
$s_0,\ldots,s_{t-1}$.  Changing the next binary digit changes the parity of
the $t$-th iterate, and exactly one of the two choices gives parity $s_t$.
Induction gives a unique residue modulo $2^L$.  The final equality follows
because a residue class modulo $2^L$ has only one representative in
$[0,2^L)$.

**Use.**  A long forced suffix fixes the quotient entrance; fake continuum
suffix amplitudes must be checked against this discrete residue.

## E4. Affine Suffix Lemma

**Statement.**  On a suffix $s=w_B\cdots w_{N-1}$ define

```math
P_t=\prod_{m=0}^{t-1}a_{w_{B+m}}=\frac{3^{S_t}}{2^t},
\qquad
S_t=\sum_{m=0}^{t-1}w_{B+m},
```

and define $H_t$ by the affine composition

```math
C_{w_{B+t-1}}\circ\cdots\circ C_{w_B}(x)=P_t x+H_t.
```

Then for $0\le t\le N-B$,

```math
X_{B+t}=P_tX_B+H_t,
\qquad
q_{B+t}=P_tq_B+H_t,
```

and therefore

```math
X_{B+t}-q_{B+t}=P_t(X_B-q_B).
```

**Proof.**  Both $X$ and $q$ follow the same affine branch maps on the
zero-address suffix.  Composing affine maps gives the displayed common
homogeneous factor $P_t$ and common inhomogeneous term $H_t$.  Subtracting the
two identities gives the homogeneous error propagation.

**Use.**  Step 4 is a one-dimensional shifted-hull problem in the entrance
coordinate $X_B$ whenever a suffix upper gate is supplied.

## E5. Global Shadow Lemma

**Statement.**  Let

```math
\Delta=T_w(R)-R=q_n-q_0,
\qquad
E=\frac{\Delta}{\delta}.
```

Then

```math
X_0=q_0+E,
```

and for every $0\le t<n$,

```math
X_t=q_t+A_tE,
\qquad
A_t=\prod_{m=0}^{t-1}a_{w_m}.
```

The value $E$ is the homogeneous correction from the least residue shadow to
the fixed profile.

**Proof.**  Since $T_w(x)=\lambda x+\tau_w$ and
$X_0=\tau_w/(1-\lambda)$,

```math
\Delta
=T_w(R)-R
=\lambda R+\tau_w-R
=(1-\lambda)(X_0-R)
=\delta(X_0-q_0).
```

Thus $X_0=q_0+\Delta/\delta=q_0+E$.  Both $X_t$ and $q_t$ follow the same
branch maps, so their difference evolves homogeneously:

```math
X_t-q_t=A_t(X_0-q_0)=A_tE.
```

**Use.**  The suffix identity in E4 is one window of a whole-cycle shadow
identity.  The current hard branch asks whether this shadow can clear the AB
lower fence with the allowed $E$.

**Cycle-lift corollary.**  The statement above is based at the least residue
$R$.  If the fixed coordinate is an actual integer cycle value in the same
parity cylinder, then

```math
X_0=R+Mk
\qquad(k\in\mathbb Z_{\ge0}),
```

and therefore

```math
\Delta=T_w(R)-R=Dk,
\qquad
E=Mk.
```

Thus an exact integer cycle has $E=0$ only in the lift-zero case $k=0$.  If an
independent upper-scale estimate gives $0<X_0<2^B\le M$, then $k=0$ and
$R=X_0<2^B$, so low entry holds at that root.

## E6. Pullback Fence Lemma

**Statement.**  Let $m(w)=\min_tX_t(w)$ and
$h_w(t)=X_t(w)-m(w)$.  Let $m_A$ and $h_A(t)$ be the corresponding AB floor
and centered AB height in the same row.  If

```math
m(w)\ge f m_A,
\qquad
G_A^-(w)\le\varepsilon,
```

where

```math
G_A^-(w)=
\frac1{m_A}\max_t\left(h_A(t)-h_w(t)\right)_+,
```

then every coordinate satisfies

```math
X_t(w)\ge f m_A+h_A(t)-\varepsilon m_A.
```

In rooted shadow coordinates, this implies

```math
E\ge
\Theta_{\text{all}}(f,\varepsilon)
:=
\max_{0\le t<n}
\frac{
  (f+h_A(t)/m_A-\varepsilon)m_A-q_t
}{A_t}.
```

**Proof.**  From $G_A^-(w)\le\varepsilon$ we have

```math
h_w(t)\ge h_A(t)-\varepsilon m_A
```

for every $t$.  Combining this with $m(w)\ge f m_A$ gives the coordinate
lower fence.  Substitute $X_t=q_t+A_tE$ from E5 and divide by $A_t>0$.
Maximizing over $t$ gives the pullback threshold.

**Contrapositive.**  If an independent branch gives $E\le\Phi$ and

```math
\Theta_{\text{all}}(f,\varepsilon)>\Phi,
```

then the word cannot satisfy both $m(w)\ge f m_A$ and
$G_A^-(w)\le\varepsilon$.

**Use.**  This is the exact algebraic form of the global pullback barrier.
For a lift-zero exact cycle branch, $\Phi=0$.  For a general exact integer
cycle based at the least residue, the cycle-lift corollary gives
$E=Mk$; an independent upper-scale or lift bound is needed before replacing
$\Phi$ by zero.

## E7. Witness-Damage Lemma

**Statement.**  If $m(w)\ge f m_A$ and for some coordinate $t$ and
$\eta\ge0$,

```math
f+\frac{h_A(t)}{m_A}-\frac{X_t(w)}{m_A}\ge\eta,
```

then

```math
G_A^-(w)\ge\eta.
```

More generally, on a suffix with $Y_t(X_B)=X_{B+t}$,

```math
\max_{t\in J}
\left[
f+\frac{h_A(t)}{m_A}
-
\frac{Y_t(X_B)}{m_A}
\right]
\le G_A^-(w)
```

whenever $m(w)\ge f m_A$.

**Proof.**  Since $m(w)\ge f m_A$,

```math
\frac{h_w(t)}{m_A}
=
\frac{X_t(w)-m(w)}{m_A}
\le
\frac{X_t(w)}{m_A}-f.
```

Therefore

```math
\frac{h_A(t)-h_w(t)}{m_A}
\ge
f+\frac{h_A(t)}{m_A}-\frac{X_t(w)}{m_A}.
```

Taking the positive part and maximizing over $t$ gives the result.  The suffix
version is the same inequality restricted to $J$.

**Use.**  This converts any global pullback witness, shifted-margin witness,
or endpoint-height witness into centered AB-envelope damage.

## What Remains Outside This File

The lemmas above do not prove the Collatz exclusion.  The hard debts remain:

- importing large cycle candidates into the AB-centered cell;
- pairing the exact low-entry branch with the AB-minimax / Baker asymptotic
  supply theorem from `step3-low-entry-barrier-hypothesis.md`;
- proving the asymptotic global pullback separation
  $\Theta_{\text{all}}(f,C/n)>0$ in the supplied exact-cycle branch;
- proving the residual Step 4 low-endpoint no-gap lemma once an upper-contact
  suffix is supplied;
- fixing constants, growth regimes, and finite-front exceptions.
