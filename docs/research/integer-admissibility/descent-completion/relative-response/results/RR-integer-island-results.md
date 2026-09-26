# Partial integer islands and record-admission rejection

Date: 2026-09-25. Status: Proved on the displayed CR03-R1 hypotheses.
This file follows the [results standard](../../../../results-file-standard.md).
Source and verification receipt: [FLDR1/02][audit].

## Common Result Context

Use [CR03-R1][r1] on $n=u+z$, $0<z<u$, $\gcd(n,u)=1$,
$D=2^n-3^u>1$, with the original all-rise record $\theta$, anchors $A$,
heights $h_t$, common source $y$, response $v=\operatorname{Green}(y)$ and
integer root $x=v_0$. Put

```math
m_t=\lfloor tn/u\rfloor,\quad a_t=m_{t+1}-m_t-1,
\quad \Lambda=2^n/3^u,\quad
m_{\rm mech}=\operatorname{Green}(\mathbf1)_0,
\quad M_\theta(x)=\min\{m_{\rm mech},\Lambda x\}.
```

Choose a record-determined set of good temporal edges consisting of complete
original-anchor corridors proved fixed profile-by-profile within every
witness under comparison. Observed rising edges, constant-height corridors,
short unit-drop corridors and whole bridge-fixed corridors from
[RR-R48][rigidity] are eligible. The fixed values may depend on the witness;
the eligible edges and the tests below must concern the SAME record and tuple.

## RR-R49 — rejection before complete source determinization

### RR-R49.1 — two-ended integrality and the same-source state bound

On a fixed legal-height corridor $p\le i\le q$ between original integer
endpoints, all states $X_i=2^{L_i}v_i$ are positive odd integers prime to three.
Indeed

```math
2^{1+a_i+L_i-L_{i+1}}X_{i+1}=3X_i+1,
\qquad 1+a_i+L_i-L_{i+1}\ge1.
```

Forward propagation from $p$ gives a power-of-two denominator; backward
propagation from $q$ gives a power-of-three denominator. Their intersection
is integral. Outgoing equations give oddness, incoming equations give the
unit property, with endpoint properties inherited from the original tuple.
This does NOT establish pairwise distinctness of all interior states.

For every canonical phase $0\le t<u$ the SAME mean source satisfies

```math
v_t<2M_\theta(x).
\tag{RR-R49.1}
```

**Proof.** Unrolling from the root gives

```math
v_t=\frac{3^t}{2^{m_t}}\left(x+\sum_{i<t}\frac{2^{m_i}y_i}{3^{i+1}}\right),
\qquad \sum_{i<u}\frac{2^{m_i}y_i}{3^{i+1}}=(\Lambda-1)x.
```

Positivity and $3^t/2^{m_t}<2$ imply $v_t<2\Lambda x$. Also $y\le\mathbf1$
and the positive cyclic Green formula give
$v_t\le\operatorname{Green}(\mathbf1)_t<2m_{\rm mech}$: each translated
mechanical exponent is $m_k$ or $m_k+1$, and the $k=0$ term is strictly
less than twice its root counterpart. This bounds the mean response, not the
separate roots of the supporting atoms. QED.

### RR-R49.2 — original-start factor-capacity inequality

Let $1\le q<u$ and $h\ge0$. Let $S_\theta(q,h)$ be the ORIGINAL anchors
$t$ with $h_t\le h$ whose outgoing $q$ edges all belong to the good region;
put $N_\theta(q,h)=|S_\theta(q,h)|$. A context is the pair of the mechanical
increment word and the complete rise indicator on that window. Let
$P_\theta(q,h,k)$ count distinct such contexts with $k$ rises among the
selected starts, and put $k_{\max}=\max\{k:P_\theta(q,h,k)>0\}$ (zero if
the start set is empty). Define

```math
B_\theta(q,h)=\sum_{k=0}^q P_\theta(q,h,k)\binom{q+h}{h+k},
\qquad \ell_\theta(q,h)=\lfloor qn/u\rfloor-k_{\max}.
```

**Bound Result.** Every R1 witness satisfies

```math
\ell_\theta\ge1,\qquad
2^{\ell_\theta}\ge2^{h+1}M_\theta(x)
\quad\Longrightarrow\quad
N_\theta(q,h)\le B_\theta(q,h).
\tag{RR-R49.2}
```

Thus $N_\theta>B_\theta$ and $m_{\rm mech}\le2^{\ell_\theta-h-1}$ reject
ALL candidate roots of that record. Unresolved mixing outside the islands is
allowed. A tuple-dependent enlargement needs the same tuple-dependent count
and a uniform argument before it yields whole-record rejection.

**Proof.** Fix one positive-weight legal atom. Every tested window is common
to all atoms and has the actual integer trajectory given by RR-R49.1. For a
context with $k$ rises, downward variation is at most $h+k$. Distributing it
among the $q-k$ non-rising edges gives at most
$\binom{q+h}{h+k}$ possibilities (the $q=k$ case has the single empty
assignment). Each determines its gap word; summing over contexts gives $B$.

The physical length of the $q$ odd steps is
$m_{t+q}-m_t+L_t-L_{t+q}\ge\lfloor qn/u\rfloor-k$.
Two selected starts with the same gap word therefore have the same binary
parity prefix of length at least $\ell_\theta$. Deterministic parity-cylinder
arithmetic makes their integer entrance states congruent modulo
$2^{\ell_\theta}$. They are distinct because they are ORIGINAL anchors,
and both are positive and strictly below $2^{h+1}M_\theta(x)$ by RR-R49.1.
The displayed modulus bound makes this impossible. Hence all selected starts
need distinct words and $N\le B$. This does not use injectivity of arbitrary
hidden island states or integrality outside the tested windows. QED.

When additional bridge-fixed corridors are added, recompute BOTH $N$ and $B$;
more starts alone do not guarantee a stronger inequality.

### RR-R49.3 — a scalable low-island consequence

Suppose an original record contains a consecutive chain of rises
$t_0<\cdots<t_K$ at common base height $b\ge0$, each rising to $b+1$,
with no other rises between them and with the greedy rule

```math
t_{j+1}=\min\{s\ge t_j+4:a_s=1\}\in\{t_j+4,t_j+5\}.
```

Let $d=t_K-t_0<u$. This rule is not the different rule that prefers a
five-step rise when available. All these corridors are good: between a rise
successor and the next rise start there are three or four edges and a unit
drop. Test only rise starts whose complete $q$-window remains in the island.
For $q\ge2$, $q+5<u$, set

```math
C(q)=\max_{A_4,A_5\in\mathbb Z_{\ge0}:\,4A_4+5A_5\le q+4}
3^{A_4}4^{A_5},\qquad F(q)=(q+6)C(q).
```

**Bound Result.** If

```math
2^{\lfloor qn/u\rfloor-1}\ge2^{b+1}M_\theta(x),
```

then the number $N(q)$ of tested original rise starts is at most $F(q)$.
Moreover,

```math
C(q)\le2^{2(q+4)/5},\qquad
N(q)\ge1+\left\lfloor\frac{d-q}{5}\right\rfloor\quad(1\le q\le d).
\tag{RR-R49.3}
```

**Proof.** A mechanical word of length $q+5$ has at most $q+6$ possible
phase contexts: its floors change only at the corresponding phase thresholds.
Starting at a rise, that padded word determines the greedy rise schedule
needed for the tested window. Completed covering corridors have total length
at most $q+4$; a four-edge rise interval permits three fall placements and a
five-edge interval permits four. Their gap-word count is bounded by $C(q)$.
Endpoint heights are $b$ or $b+1$, so the physical length is at least
$\lfloor qn/u\rfloor-1$. Apply the same original-anchor cylinder argument.
The exponential estimate follows from $3^5<2^8$; the start count follows
from gaps of at most five. QED.

Consequently, along any sequence of admitted records with $u\to\infty$,
$d\ge c u$ for fixed $c>0$, $b=o(\log u)$ and $n/u\ge\lambda_*>0$,

```math
\liminf_{u\to\infty}\frac{\log_2 M_\theta(x)}{\log_2u}
\ge\frac52\lambda_*.
\tag{RR-R49.4}
```

If this failed, choose $B<\tfrac52\lambda_*$ and a subsequence with
$M_\theta(x)\le u^B$. Taking
$q=\lceil(B\log_2u+b+3)/\lambda_*\rceil$ gives the modulus bound, whereas
$F(q)=u^{2B/(5\lambda_*)+o(1)}=o(u)$ and $N(q)=\Omega(u)$, a contradiction.
In particular, a uniform mechanical-root growth bound below that exponent
rejects every candidate root for sufficiently large records in this class.
There is no global-height cap or requirement that the remaining source be
atomic. Occurrence of such an island in every zero is NOT proved.

## Attribution and prior relationship

BEAR2 PI1/PI2 supplies the partial-island interface; HAWK2 independently
accepted its original scope, and BEAR2/WOLF2/RABT2 checked the H8 enlargement.
BEAR2 PI3/PI4 supplies the greedy-island and asymptotic consequence; FLDR1
independently checked these analytic arguments. The positive Green envelope,
stars-and-bars count and parity-cylinder separation are imported ingredients,
not separate new discoveries. The fixed onset PI5 and illustrative high-height
construction PI6 are not part of this file's declared coverage. No additional
zero-only corridor bound or isolated calibration is promoted here.

[r1]: RR-screened-carrier-model.md
[rigidity]: RR-rigidity-results.md
[audit]: ../../../coordination/rounds/cr04/2026-09-25-cr04-FLDR1-02-rev.md
