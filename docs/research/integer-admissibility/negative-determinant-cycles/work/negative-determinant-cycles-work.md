# Negative-Determinant Cycles Work Ledger

Status: active trial exploration; append-only contrast and falsification
ledger

Opened: 2026-07-30

## Seed Context

This workspace studies rows

```math
D=2^n-3^u<0
```

as a controlled counterpoint to the positive-$D$ integer-admissibility
program. It is seeded from a user-supplied GPT theory comment, condensed here
rather than preserved as a full response snapshot.

The current positive-row evidence boundary is
[`IA State Packet 07`](../state-packets/ia-state-packet-07.md). In particular,
the cap-tower and positive first-return statements in
[`cap-tower-first-return-results.md`](../cap-tower-first-return/cap-tower-first-return-results.md)
retain their stated positive-$D$ hypotheses. Nothing in this ledger extends,
reverses, or falsifies one of those statements until the relevant
definitions and proof steps have been audited in the negative-$D$ domain.
This trial does not update IA directions, debts, TODOs, state packets, or
canonical results.

### 1. Exact negative-cycle model

Use the same branch maps and rooted-word convention:

```math
T_0(x)=\frac{x}{2},
\qquad
T_1(x)=\frac{3x+1}{2},
\qquad
T_w(x)=\frac{3^ux+\rho(w)}{2^n}.
```

The rational fixed point of a length-$n$, weight-$u$ word is still

```math
x_{\mathrm{cyc}}=\frac{\rho(w)}D.
```

Because $\rho(w)>0$, a word with $D<0$ has a negative rational fixed point.
It gives a negative integer cycle exactly when

```math
D\mid\rho(w).
```

The initial exact specimen is

```math
w=11110111000,
\qquad
(n,u)=(11,7),
\qquad
D=2^{11}-3^7=-139,
\qquad
\rho(w)=2363=17\cdot139.
```

Hence $x_{\mathrm{cyc}}=-17$, and direct iteration gives the least-period
cycle

```math
-17\to-25\to-37\to-55\to-82\to-41
\to-61\to-91\to-136\to-68\to-34\to-17.
```

Writing $y=-x>0$ turns this into the positive-magnitude system

```math
y\longmapsto
\begin{cases}
y/2,&y\text{ even},\\[1mm]
(3y-1)/2,&y\text{ odd}.
\end{cases}
```

Thus the determinant and source orientation change together. In the
Packet-07 bridge gauge, the corresponding relation is expected to take the
sign-reversed form

```math
\mathsf A_a^{\mathrm{br}}\eta
=
-v^{\mathrm{temp}}(L),
\qquad
2^{a_t+1}\eta_{t+1}-3\eta_t
=
-v_t^{\mathrm{temp}}(L),
```

in place of the positive-row equation
$\mathsf A_a^{\mathrm{br}}\eta=v^{\mathrm{temp}}(L)$. Establishing the exact
root, gauge, and bridge conventions for this specimen is the first notation
audit, not an imported theorem.

### 2. Contrast hypothesis

The working contrast is that much of the exact algebra may survive the sign
change:

- Smith normal form and cyclic obstruction characters;
- binary and ternary congruence constraints;
- canonical bridge reconstruction and low-digit coding; and
- exact interval composition.

The order geometry is expected to be sign-sensitive:

- the rational Green response changes orientation;
- positive repayment becomes negative forcing in magnitude coordinates;
- minimum and maximum arguments may reverse;
- the positive CTF first-return sign pattern need not survive; and
- top debt may close inside an oriented cone unavailable for positive rows.

These are audit questions, not established classifications. The main
candidate separator is therefore not the obstruction character alone, but
the pair

```math
\boxed{
\text{obstruction character}
+
\text{oriented source/response cone}.
}
```

Negative cycles should be treated as countermodels to any proposed
positive-cycle proof that uses only divisibility and bridge legality. They
are not evidence that the positive cap circuit closes or contracts by an
analogous mechanism.

### 3. Initial diagnostic

For the displayed $-17$ cycle, reconstruct and verify, in one fixed
root convention,

```math
L,\qquad
v^{\mathrm{temp}}(L),\qquad
\eta,\qquad
\text{proper cap classes},\qquad
\text{top peel},\qquad
\text{first-return arcs},\qquad
\text{bounded carries}.
```

Then classify each imported definition, identity, and proof step used by the
CTF chain—especially CTF-R1 through CTF-R3 and CTF-R5—as exactly one of:

1. sign-free and still valid;
2. valid after a stated sign or inequality reversal;
3. specific to the positive-$D$ oriented cone; or
4. not yet meaningful without a new negative-$D$ definition.

The useful output is a hypothesis-exact separation audit and a small library
of exact counterexamples to overstrong sign-free claims. Any later
computation must first state its structural question, exact finite domain,
and streaming artifact plan under the repository probe rules. No probe or
broader census is authorized by this seed.

## Entry 1: Oriented Cyclic-Character Theory Return

**Status: received and audited 2026-07-30; core statements promoted as
NDC-R1--NDC-R3.**

An independent proof-only theory pass derived the rerooted identity

```math
D(A^{-1}q)_t=\operatorname{Char}_{a,t}(q)
```

for $A=\mathsf A_a^{\mathrm{br}}$. Since every rerooted character of a
nonzero nonnegative source is positive, $A^{-1}$ has the coordinatewise sign
of $D$. This resolves the seed's proposed cone separator exactly:

```math
D<0,\ q\ge0,\ q\ne0
\Longrightarrow
A^{-1}q<0.
```

For a negative cycle magnitude, the canonical positive response is therefore

```math
\mu=-A^{-1}v>0,
\qquad
A\mu=-v.
```

The return also proved that legal cap descent survives after orienting the
cap response as $-A^{-1}s>0$. The character, parity, legality, and valuation
steps are sign-free; the positive Green inequalities reverse. The audited
statements are NDC-R1--NDC-R3 in
[`negative-determinant-cycles-results.md`](./negative-determinant-cycles-results.md).

The full theory response was not snapshotted. Its reusable mathematical
content and exact proof boundary are recorded in the results file.

## Entry 2: CTF Sign-Audit Theory Return

**Status: received and audited 2026-07-30; CTF-R1--CTF-R3 and CTF-R5
classified.**

An independent line-oriented audit found that the seed's preliminary
classification was directionally correct but missed an essential convention
split.

The literal CTF top peel acts on the signed response
$\eta^{\mathrm{sgn}}=A^{-1}v<0$:

```math
\eta^{\mathrm{ctf}}
=
\frac{\eta^{\mathrm{sgn}}-e}{2},
\qquad
A\eta^{\mathrm{ctf}}
=
\frac{v-Ae}{2}.
```

Its source localization is algebraically unchanged, but its states are
negative. Euclidean division of the positive magnitude instead gives

```math
\mu'
=
\frac{\mu-e}{2},
\qquad
A\mu'
=
\frac{-v-Ae}{2},
```

whose source is $-3$ at top entrances, $+1$ at top exits, nonpositive on
internal top sites, and strictly negative off top. These operations must not
be conflated.

At top entrances their positive endpoint magnitudes agree, so both yield the
same exact negative first-return circuit

```math
A_ir_{i+1}-B_ir_i=-q_i^{\mathrm{FR}},
\qquad
q_i^{\mathrm{FR}}>0.
```

The multiplier products, CRT pins, and coarea bounds survive; the product
identity is below one and the extremal inequalities reverse. The completed
classification is
[`negative-determinant-ctf-sign-audit.md`](./negative-determinant-ctf-sign-audit.md).

The full audit response was not snapshotted. Its durable claim dispositions
are recorded in the audit and result files.

## Entry 3: Independent Synthesis And Stopping Boundary

**Status: received and audited 2026-07-30; contained stopping point
accepted.**

A third proof-only synthesis independently recovered the signed Green-cone
theorem and identified two further exact interfaces:

1. the coprime eigenfunctional gives the negative amplitude bound with
   $1-\vartheta$ in place of $\vartheta-1$; and
2. if a digit box contains the magnitude response, the unsigned source $v$
   has the universal modular debt

   ```math
   \operatorname{Debt}_B(v)
   =
   -A\mathbf1,
   ```

   while the oriented source $-v$ has zero debt.

The synthesis recommended stopping after the sign audit and exact specimen
certificates. Classifying every negative orbit of the magnitude map

```math
y\longmapsto
\begin{cases}
y/2,&y\text{ even},\\
(3y-1)/2,&y\text{ odd}
\end{cases}
```

is the separate $3x-1$ generalized Collatz problem. It is not needed to
determine which positive-$D$ CTF mechanisms are orientation-sensitive.

This stopping boundary was adopted. A broader finite census would neither
strengthen the universal sign identities nor improve the exact
counterexamples, so no probe was implemented or launched.

## Entry 4: Exact $-5$ And $-17$ Certificates And Result Promotion

**Status: completed 2026-07-30; NDC-R1--NDC-R6b promoted and indexed.**

The user requested inclusion of the negative cycle beginning at $-5$. Its
five-step description uses the unaccelerated odd rule:

```math
-5\to-14\to-7\to-20\to-10\to-5.
```

Under the Packet-07 accelerated convention, the same cycle is

```math
-5\to-7\to-10\to-5,
\qquad
w=110,
\qquad
(n,u)=(3,2),
\qquad
D=-1.
```

Its bridge is the exact height-zero baseline

```math
a=\mathbf g=(0,1),
\qquad
L=(0,0),
\qquad
v=(1,1),
\qquad
\mu=(5,7).
```

For the $-17$ specimen, direct exact reconstruction gives

```math
a=(0,1,0,1,0,1,1),
\qquad
\mathbf g=(0,0,0,1,0,0,3),
```

```math
L=(0,0,1,1,1,1,2),
\qquad
v=(4,4,2,2,2,2,1),
```

```math
\mu=(68,100,74,110,82,122,91),
\qquad
A\mu=-v.
```

Its proper cap characters are $95$ and $5$ modulo $139$, while the full
source character is zero. Thus it is an exact primitive cap-primitive
negative bridge. Its first local magnitude arc is

```math
16\cdot34-9\cdot61=-5,
```

and its full one-entrance return source is $-8479$. At digit depth $B=7$,
the unsigned source has debt

```math
(1,-1,1,-1,1,-1,-1)=-A\mathbf1,
```

while the oriented source has zero debt.

These calculations are displayed and proved in NDC-R6a--NDC-R6b. They are
short exact certificates, not a computer-assisted finite result; the
temporary arithmetic check produced no repository data artifact.

The completed round created:

- [`README.md`](./README.md);
- [`negative-determinant-cycles-results.md`](./negative-determinant-cycles-results.md);
- [`negative-determinant-ctf-sign-audit.md`](./negative-determinant-ctf-sign-audit.md);
  and
- the NDC entries in
  [`docs/research/theory-result-index.md`](../../theory-result-index.md).

No IA direction, debt, TODO, state packet, canonical result family, or root
navigation file was reconciled.

## Entry 5: Final Proof Review And Thread Closure

**Status: completed 2026-07-30; contained thread closed at its declared
boundary.**

Final proof review added NDC-R2a, the exact negative odd-phase product

```math
\frac{2^n}{3^u}
=
\prod_t
\left(
1-\frac1{3y_t}
\right),
```

and its floor ceiling

```math
\min_t y_t
\le
\frac1{3-2^{n/u}}.
```

The repository math-repair checker reported all four workspace Markdown
files clean. A relative-link audit found no broken local links. Independent
exact arithmetic rechecked:

1. both accelerated cycle returns;
2. their bridge equations and odd-phase products;
3. the $-17$ proper cap residues;
4. both top-peel conventions and the local $-5$ arc;
5. the unsigned and oriented digit debts; and
6. the $-17$ physical lift and carry vectors.

All checks passed. No test suite was required because no code was added or
changed, and no probe was launched.

The workspace README now marks the initial research round complete. Reopening
this thread requires either a new sign-free positive-$D$ lemma needing a
negative countertest or an explicit decision to begin the separate
$3x-1$ cycle-classification program.

## Entry 6: Adversarial Scope Audit And Maximal Cap Shadows

**Status: completed 2026-07-30; theorem hypotheses repaired and NDC-R6c
promoted.**

Three independent final reviews found no algebraic or certificate error.
They did identify scope that needed to be explicit:

1. NDC-R3--NDC-R5 inherit negative integer-admissibility from NDC-R2;
2. top-entrance clauses additionally require $H>0$;
3. the forced digit departure and return laws use $B>H$; and
4. only the negated literal signed-CTF peel has reversed sources
   coordinatewise. The Euclidean magnitude peel has a mixed-sign source and
   agrees with it after top-to-top contraction, not on arbitrary partial
   arcs.

The result statements, CTF audit, and theory-result index now record those
hypotheses and distinctions.

The review also extracted one final exact consequence from the $-17$
certificate. Its proper cap residues $95$ and $5$ are nonzero modulo the
prime $139$, so both classes generate the cokernel. Since

```math
\operatorname{ord}_{139}(2)=138,
```

each proper-cap debt-renormalization shadow has exact period $138$; the
opposite nonzero top-peel half-classes do as well. This was promoted as
NDC-R6c with the explicit boundary that it is a class-shadow period, not an
exact vector-state period.

The stopping statement was correspondingly narrowed: no census is needed
for the proved identities and counterexamples, but a later census could be
appropriate if a new structural phenomenon, such as a nontrivial canonical
high-digit atom, becomes a stated target.

## Entry 7: Cap-Free Direct Obstruction Round

**Status: completed 2026-07-31; direct theorem round closed at the
high-descent source-nonattainment boundary.**

The user reopened the thread with an Occam-style question: whether the
mechanism already available in the ordinary cycle equations might exclude
both signs more directly than a cap-tower proof. The round therefore
studied four contained interfaces:

1. signed minimum and resonance restrictions;
2. direct localization of standard $(0,1)$ runs;
3. the negative disposition of CTF-R15--CTF-R17; and
4. descent-compressed full-modulus sources.

### 7.1 Signed odd-gap calculus

For $\sigma=\operatorname{sgn}(D)$ and positive odd-phase magnitudes $x_t$,
the exact sign-uniform equation is

```math
2^{\gamma_t+1}x_{t+1}-3x_t=\sigma.
```

Every block has a positive explicit source $R_I$, and a full lap gives

```math
|D|x_p=R_{\mathrm{full},p}.
```

This removes cap towers from the candidate statement but is exactly the
ordinary rooted divisibility condition, not an independent obstruction.

At the global minimum $m$, the outgoing gap is zero and
$m\equiv-\sigma\pmod4$. The odd-phase product and distinctness give the
sign-uniform resonance sieve

```math
\left|n-u\lambda_3\right|
\le
\frac16\log_2u+O_m(1).
```

On the negative side, $m=1$ and $m=5$ force $-1$ and $-5$. Every new
negative cycle has $m\ge9$, hence

```math
\frac nu>\log_2\frac{26}{9}>\frac32,
\qquad
\frac zu>\frac12.
```

The height-zero, one-zero slice was classified exactly: its magnitude is

```math
\frac{3^u-2^u}{3^u-2^{u+1}},
```

and integrality forces $3^u-2^{u+1}=1$, hence $u=2$ and the $-5$ cycle.

### 7.2 Standard-run localization and CTF follow-up

For an actual gap pair $(0,1)$,

```math
8x_{\mathrm{out}}-9x_{\mathrm{in}}=5\sigma.
```

The shift $S=x+5\sigma$ makes a run $(0,1)^k$ homogeneous:

```math
S_{\mathrm{in}}=8^kh,
\qquad
S_{\mathrm{out}}=9^kh.
```

If $C$ is the complementary block, then

```math
R_C+5(A_C-B_C)=|D|h.
```

However,

```math
8^k\bigl(R_C+5(A_C-B_C)\bigr)
=
\rho_{\mathrm{in}}+5D,
```

so this pin is equivalent to full closure unless an independent theorem
restricts the source set realizable by the same complement.

The $-17$ calibration is much more local than its one-top CTF circuit:
the pair $37\to55\to41$ has $h=4$, while the complement has

```math
(A_C,B_C,R_C)=(256,243,491),
\qquad
491+5(256-243)=4\cdot139.
```

The CTF-R15 audit also corrected an earlier intuition. Canonical
positive-height rank zero is empty on the negative side: the terminal
mechanical one-edge is not a rise and must lie in an exceptional arc.
The $-5$ all-standard circuit is a height-zero control. Rank-one and
rank-two full-modulus pins transfer with the shift $r-5$ and modulus
$|D|$, but a one-top rank-one pin is only the full-lap equation. The
oriented CTF-R16b source-size gate transfers; the positive row-uniform
rectangles and CTF-R17a shortest-source inequality do not.

### 7.3 Descent compression

Let

```math
\delta=\#\{t:\gamma_t>0\},
```

and let $\mathscr H_j$ be Brox's positive source at the $j$th positive-gap
site. Brox's Lemma 3.1 translates exactly to

```math
|D|\mid\mathscr H_j\text{ at one root}
\iff
|D|\mid\mathscr H_j\text{ at every root}
\iff
\text{signed integer closure}.
```

Thus $\min_j\mathscr H_j<|D|$ is a direct nonexistence certificate. The
neighboring sources obey the locally proved recurrence

```math
2^{h_j+d_j}\mathscr H_{j+1}
-
3^{d_{j-1}}\mathscr H_j
=
D(2^{h_j}-1),
```

which explains why the congruences propagate rather than supply
independent moduli.

On the divisible branch, the odd positive quotients
$M_j=\mathscr H_j/|D|$ satisfy

```math
2^{h_j+d_j}M_{j+1}
-
3^{d_{j-1}}M_j
=
\sigma(2^{h_j}-1).
```

They localize the global minimum exactly:

```math
m+\sigma=2^{d_*}q_*,
\qquad
d_*\ge2,
\qquad
q_*\text{ positive and odd}.
```

The equality boundary has additional arithmetic content. If
$D<0$ and $\min_j\mathscr H_j=|D|$, then at a minimizing root, with
$p=d_{j-1}$, $q=d_j$, and $h=h_j$,

```math
\nu_2\!\left(3^p-(2^h-1)\right)=h+q.
```

Therefore $h\ge3$ is impossible; $h=2$ forces $p>1$ and
$\nu_2(p-1)=q$; and $h=1$ forces $q\ge2$ and
$\nu_2(p)=q-1$. Both $-5$ and $-17$ satisfy the $h=1$ alternative.

The classical boundary is exact. Brox, Steiner, and Simons together give:

| $\delta$ | negative least-period cycle |
|---:|---|
| 0 | $-1$ |
| 1 | $-5$ |
| 2 | $-17$ |

Hence every new negative cycle has $\delta\ge3$. Consecutive positive gaps
show that $\delta$ is not generally the number of local-minimum blocks;
the low-descent conclusion uses only that at most two support sites give at
most two blocks.

### 7.4 Exact finite audit

The accepted structural question was whether the direct size gate and exact
residue gate separate cleanly on small negative words. A streaming probe was
added:

- tool: `tools/probe_negative_brox_direct.py`;
- focused tests: `tests/test_probe_negative_brox_direct.py`;
- screen session: `neg-brox-20260731`;
- launcher:
  `working_data/negative_determinant_cycles/run_brox_direct_n20_20260731.zsh`;
- raw CSV:
  `working_data/negative_determinant_cycles/brox_direct_n20_20260731.csv`;
- log:
  `working_data/negative_determinant_cycles/brox_direct_n20_20260731.log`;
- factual summary:
  [brox_direct_n20_20260731_summary.md](../../../../working_data/negative_determinant_cycles/brox_direct_n20_20260731_summary.md).

The detached launch was:

```bash
screen -dmS neg-brox-20260731 /bin/zsh \
  working_data/negative_determinant_cycles/run_brox_direct_n20_20260731.zsh
```

The session completed normally; the status check `screen -ls` then
reported no live socket. The exact domain was every primitive negative
binary necklace through length $20$, including the $-1$ control. Of
$16{,}100$ necklaces, $13{,}769$ were size-excluded and $2{,}331$ survived
the size gate. Exact divisibility retained only $-1,-5,-17$. The two
positive-descent hits $-5,-17$ lay on the equality boundary; $-1$ was the
separate $\delta=0$, $|D|=1$ control. The nine two-descent size survivors
occurred only on rows $(11,7)$ and $(19,12)$; only the $-17$ necklace was
divisible.

Focused verification passed:

```text
uv run pytest tests/test_probe_negative_brox_direct.py -v
2 passed

uv run ruff check tools/probe_negative_brox_direct.py tests/test_probe_negative_brox_direct.py
All checks passed
```

### 7.5 Result and remaining boundary

The Occam-style route is exact and materially informative:

```math
\text{new candidate}
\Longrightarrow
\delta\ge3,
\quad
|D|\le\min_j\mathscr H_j,
\quad
|D|\mid\mathscr H_j,
```

with the integral quotient dynamics and equality constraints above. It
also transfers without sign changes to the unresolved positive candidate
language.

It is not yet a uniform exclusion. Brox's analytic saving decays
exponentially in $\delta$, and neither the standard-run quotient nor the
propagated source residue supplies a second independent modulus. The
shortest precise open target is therefore a high-descent source
nonattainment theorem: force some $\mathscr H_j<|D|$, force
$|D|\nmid\mathscr H_j$, or rule out the positive odd quotient orbit when
$\delta\ge3$.

This round updated only the workspace results, sign audit, navigation,
theory-result index, central symbol registry, focused tool/test, and
persistent probe summary. It did not reconcile IA directions, debts, TODOs,
state packets, canonical result families, or root navigation.
