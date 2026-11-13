# T3REV1 — Entry 7 r2 and Entry 8 merger delta review

Reviewer: **T3REV1**, independent supporting lineage, not a material author.
Date: **2026-11-13 13:02 -0800 (America/Los_Angeles)**, assembly inspection.
Recipient: TOPAZ3; intended delivery through TOPAZ3's owned SR03 pair.

## Pin and final disposition

This separate review covers the appended Entries 7–8 of TOPAZ3/01 at
whole-file SHA-256
`7783112b205746523534db8a77d0d0a58924b853d56542334e081e7a6b471352`.
The source is the same primary work file as the frozen assembly review.

**ACCEPT the Entry 7 r2 qualification, its effective-versus-asymptotic
comparison, and all stated mathematics of Entry 8.** The required
quantifier qualification in the preceding review is now satisfied. No
further repair is requested for these exact assembled statements.

The earlier frozen assembly review remains at
`assembly-frontier-review-r1.md`, SHA-256
`86b24a6d49315baea853f37387e569078392ebc7b5632492fdbc6e914cd65d4e`.
This delta completes its mathematical verdict; it does not erase the
historical ambiguous sentence or change the earlier artifact.

For publication, a rendering-only corrected copy of that review is
`assembly-frontier-review-r1-tex-clean.md`, SHA-256
`4711c7557ddbba3180e4d5bd5defa7606d2b2bedb6e19a08ff387e5ab0b177e2`.
It repairs a form-feed serialization of the LaTeX fraction command in §6.
The original frozen file remains intact; no mathematical statement changes.

## 1. Sequence and subsequence qualification

Entry 7 explicitly assumes
$\min(\alpha,\zeta)\to\sigma_*$ for the whole-sequence conclusions.
If only a limsup is specified, it restricts the conclusions to a subsequence
on which the minimum approaches $\sigma_*$. This is exactly the required
distinction. Strict monotonicity of the frontier expression proves both
fractions converge to $\sigma_*$ on the chosen sequence. The strengthened
frontier then forces $(1-\zeta)\kappa\to0$, and $1-\sigma_*>0$ gives
$\kappa\to0$.

**Verdict: ACCEPT r2.** Together with the preceding review, (T3.22)–(T3.31)
and their qualified equality case are accepted.

## 2. Comparison with AGATE3's effective bound

I independently fetched AGATE3/01 blob
`30109f7af7c52d9bc8cf5b1e7aa4b3b257c5603f` and inspected Entry 6, A3-P3,
especially equations (A3.16)–(A3.17) and its final stated exponent question.
It gives an explicit prefactor and explicit positive saving from
$\lambda^2$ for the same second maximal-rise endpoint. Its displayed
saving is small enough that this exponent remains above $\lambda$.

TOPAZ3's comparison is accurate: the direct Evertse application permits
every fixed exponent $\lambda+\eta$, and the two-rise construction disproves
a uniform constant at $\lambda$. These settle the asymptotic exponent
question without providing AGATE3's effective constants. The comparison
correctly keeps both types of information. No conditional abc premise is
used in the Evertse proof.

This is a statement-and-scope comparison, not a new audit of Matveev's
source or of every step of AGATE3's independent proof. No AGATE result is
needed as a premise for the TOPAZ3 bound. The attribution to the broader
post 23 excursion statement is retained.

**Verdict: ACCEPT the comparison as written.**

## 3. Lift to a cofactor divisible by three

Let $M=2^{c+d+1}$ and let $q_0^{(0)}$ be the positive odd residue already
accepted in (T3.28). Since $M$ is invertible modulo three, exactly one
$k\in\{0,1,2\}$ makes

```math
q_0=q_0^{(0)}+kM
```

divisible by three. It remains odd, positive and less than $3M$.
The congruence modulo $M$ is unchanged, so the exact odd quotient $q_1$,
connector length $c$ and forward odd-run lengths $a,d$ remain valid.
The new size ceiling adds only $\log_2 3$ to the logarithmic upper bound
for $q_0$. The same already accepted lower bound therefore proves
$L_0=d+o(a)$ when $c$ is fixed and $d/a\to\theta\in(0,\infty)$.
No estimate depends on $k$ being the same across witnesses.

**Verdict: ACCEPT (T3.32) and preservation of the boundary limits.**

## 4. Exact paired prefixes and seam

With $w=2^a q_0-1$, divisibility by three gives $w\equiv2\pmod3$.
The integer $t=(w-2)/3$ is positive eventually. Since $w$ is odd,
$t$ is odd. Put $u=8t+4$ and $u'=8t+5$. The shortcut paths are exactly

```math
u\longmapsto4t+2\longmapsto2t+1\longmapsto3t+2=w,
```

and

```math
u'\longmapsto12t+8\longmapsto6t+4\longmapsto3t+2=w.
```

Their source parities are respectively $001$ and $100$. All states are
positive. The prefixes have equal length and odd-step count and differ
by two adjacent exchanges. Since they reach the same exact state, their
subsequent actual suffix is the same forced trajectory, not an independently
admitted word.

Entry 8 correctly qualifies the seam. On the $001$ branch the preceding
source $2t+1$ is odd, so $w$ sits inside the historical odd run of the full
path. On the $100$ branch its preceding source is even. The tail theorem
uses the selected forward entrance $w$ and its next odd entrance; it does
not require $w$ to be a local minimum in both histories. The text makes no
false equality claim for the complete maximal-run decompositions.

**Verdict: ACCEPT (T3.33)–(T3.34), with the written seam qualification.**

## 5. Endpoint scale and absence of a supplied return

For fixed $c$ and $d/a\to\theta\in(0,\infty)$, the existing identity and
$L_0=d+o(a)$ give

```math
L_1=H_1-d=\lambda a+o(a).
```

Therefore

```math
\log_2(y+1)=\lambda d+L_1
=\lambda(a+d)+o(a).
```

Also $u=(8w-4)/3$, so
$\log_2(u+1)=\log_2(w+1)+O(1)=a+d+o(a)$.
Because $a+d$ is comparable to $a$ and grows, the ratio of these logarithms
tends to $\lambda$. Replacing $y+1,u+1$ by $y,u$ does not change that
limit. The same is true for $u'=u+1$. Hence (T3.35) is correct:

```math
y=u^{\lambda+o(1)}=(u')^{\lambda+o(1)}.
```

Since $\lambda>1$, the endpoint divided by either entrance tends to
infinity. The construction supplies an actual paired witness with sharp
tail saturation and a shared far endpoint. It supplies no near-return or
positive return-quality conclusion. Its possible later common future is
outside the proof, exactly as stated.

**Verdict: ACCEPT (T3.35) and the stated limitation.**

## Review boundary

The four frozen T3REV1 reviews together accept the specified native-domain
finiteness, quantitative price, endpoint overshoot, sharp fractional frontier,
qualified equality case, exact Verger-Gaugry transfer and paired attachment.
They do not establish canonical adoption or global external priority.

No repository or board file was edited, no experiment was run, and no earlier
review artifact was modified. All substantive mathematical additions remain
attributed to their authors; T3REV1 supplied independent challenges and review.
