# RWZ K2 Prefix Congruence 01 Preregistration

Date: 2026-08-19

Status: stopped after completing residual depths through $Q=20$; the broad
$Q=24$ pass was terminated at a durable inner checkpoint and replaced by the
descending-boundary round; no finite exclusion claim without a separate
analytic audit

## Question And Fixed Input

On the displayed row

```math
(n,u,z)
=(217{,}976{,}794{,}617,
137{,}528{,}045{,}312,
80{,}448{,}749{,}305),
```

test every one of the $18{,}206$ exact top-contact tuples retained in the
first finite ledger against the early $2$-adic content of the exact collision
`RWZ-R7.7`. The primary question is whether this zero-specific prefix
congruence eliminates the high-$e_3$ boundary slices or the full
two-generator branch before any conditioned-language computation is built.

This round is deliberately independent of the verified-basin bound
$x_{min}<2^{75}$ and of every scalar consequence derived from it. The
multiscale floors from `RWZ K2 Envelope 01` remain side information only.
The $18{,}206$-tuple ledger is reconstructed directly from `RWZ-R6`--`RWZ-R7`
multiplier divisibility, edge budget, top contact, and gap positivity.

Pinned inputs:

- top tuples:
  `working_data/root-word-zero-exclusion/RWZ-k2-env-01-top-tuples.csv`,
  SHA-256
  `d04dad6a949271a4ce8b2b9459fdb8f0d8602d9cc32e2191f1bc149a6a78dcf9`;
- edge modes:
  `working_data/root-word-zero-exclusion/RWZ-k2-env-01-edges.csv`,
  SHA-256
  `9075e6014b707846e8b4391eeba3549c4e9192ed850ad899710e35f6fc162672`;
- strict multiplier ceiling:
  $m\le556{,}387{,}125{,}038$.

The implementation must reconstruct and verify all tuple predicates rather
than treating the CSV rows as trusted mathematical input.

## Exact Prefix Congruence

Write

```math
e:=\operatorname{edge}_2(F),
\qquad
r:=\operatorname{edge}_3(F),
\qquad
m=2^{e-2}3^r q,
```

where $q$ is a positive odd integer, and put
$p_t:=\mathfrak p_t(L)$. For each exact top tuple,

```math
p_{t_1}=e-t_1,
\qquad
p_{t_1}<a_1,
\qquad
a_1u<t_1z.
```

For a proposed second contact put

```math
c_t:=
\begin{cases}
a_1,&t<t_2,\\
a_2,&t\ge t_2.
\end{cases}
```

Divide `RWZ-R7.7` by $2^e$ and reduce modulo $2^Q$. Here $Q$ is the
**residual depth**: it audits the original collision modulo $2^{e+Q}$.
Without any state-size or verification input, the necessary congruence is

```math
\boxed{
\sum_{\substack{t\ge t_1\\p_t<c_t}}
2^{t+p_t-e}
\left(2^{c_t-p_t}-1\right)3^{u-1-t}
\equiv
3^r qD
\pmod{2^Q}.}
\tag{RWZ-K2P01.1}
```

Multiplication by the inverse of $3^{u-1-t_1}$ gives the equivalent local
normalization

```math
\boxed{
G_Q
:=
\sum_{\substack{t\ge t_1\\p_t<c_t}}
2^{t+p_t-e}
\left(2^{c_t-p_t}-1\right)3^{t_1-t}
\equiv
-q3^{r+t_1+1}
\pmod{2^Q}.}
\tag{RWZ-K2P01.2}
```

Negative powers of $3$ mean modular inverses. This form depends only on the
small prefix parameters and never materializes $D$, $2^n$, or $3^u$.

Because $p_t$ is nondecreasing and $p_{t_1}=e-t_1$,

```math
t+p_t-e
=(t-t_1)+(p_t-p_{t_1})
\ge t-t_1.
```

Thus every term with $t\ge t_1+Q$ vanishes. It is sufficient, and sharper
than the coarse $e+Q$ horizon, to process only
$t_1\le t<t_1+Q$. For each tuple the probe must exhaust both:

1. the late-switch branch $t_2\ge t_1+Q$, in which $c_t=a_1$ throughout the
   contributing prefix;
2. every early switch satisfying

   ```math
   t_1<t_2<t_1+Q,
   \qquad
   a_1<a_2<\frac zu t_2.
   \tag{RWZ-K2P01.3}
   ```

The late branch is extendible because one may choose a sufficiently later
$t_2$ and $a_2=a_1+1$ while remaining far before
$t_{\mathrm{last}}=u-1-r$. The exact multiplier interval gives

```math
1\le q\le
q_{\max}(e,r)
:=\left\lfloor
\frac{556{,}387{,}125{,}038}
{2^{e-2}3^r}
\right\rfloor,
\qquad q\equiv1\pmod2.
\tag{RWZ-K2P01.4}
```

Direct evaluation of (RWZ-K2P01.1) using
$D\equiv-3^u\pmod{2^Q}$ remains an independent implementation control.

## Exact Adversarial State

For each fixed late or early cap schedule, use states for the normalized sum

```math
(t,p,R),
\qquad
0\le p\le U_t,
\qquad
R\in\mathbb Z/2^Q\mathbb Z,
```

From a state at $t$, every integer

```math
p\le p'\le U_{t+1}
```

is admitted. A value $p'<c_{t+1}$ receives the exact next summand in
(RWZ-K2P01.2); otherwise its residue remains unchanged. Distinct values of
$p$ must remain distinct through a possible second-cap activation: a prefix
inactive under $a_1$ can become active under $a_2$. Merging is permitted only
after the last possible switch and only when the implementation proves the
merged states have identical futures.

For every early schedule, actual occupation of the bottom row and
monotonicity import the stronger `RWZ-R9` condition

```math
p_t<a_2
\qquad
(t_1\le t\le t_{\mathrm{last}}).
\tag{RWZ-K2P01.5}
```

Because $t_1+Q-1\ll t_{\mathrm{last}}=u-1-r$, states with $p\ge a_2$ are
invalid throughout the scanned early-switch prefix. This is an exact
bottom-support constraint, not a state-size estimate. In the late branch no
$a_2$ is fixed inside the prefix; every retained prefix extends by choosing a
later $t_2$ and an $a_2$ larger than its current $p$ value.

This state contains every actual parent prefix satisfying the imported
top-contact and positivity bounds. It intentionally discards later cycle,
block, and terminal constraints, so a surviving path is only an adversarial
prefix witness. In an early schedule, a retained prefix extends within this
relaxation by holding its final $p_t<a_2$ value through
$t_{\mathrm{last}}$ and allowing the remaining rise only after the filter
bottom. In a late schedule, choose a later $t_2$ and a larger $a_2$, then use
the same constant extension. No legal-cycle conclusion is attached to either
completion.

Equivalent bitset, sparse, or compressed-trie representations are permitted
only if focused tests establish equality with direct exhaustive prefix
enumeration on small two-cap controls. A top tuple survives a depth when at
least one cap schedule and monotone prefix has a compatible $q$; it is
eliminated only when every cap schedule fails. Modes with
$q_{\max}\ge2^Q-1$ may be accepted without DP only after checking that the
initial term makes the left side odd: then the permitted $q$ range contains
every odd residue modulo $2^Q$.

## Depth Ladder And Outcomes

Process, in order,

```math
Q\in\{3,4,6,7,8,12,16,20,24\}.
```

Only tuples surviving one depth advance to the next. For each depth record:

- exact input and survivor tuple counts;
- projected $(e,r)$ edge-mode counts and maximum surviving $r$;
- eliminations by $r$ and by $(e,r)$;
- automatically open modes with $q_{\max}\ge2^Q-1$;
- constrained modes actually searched;
- early and late cap schedules tested;
- state/residue peaks and elapsed time;
- one reconstructed compatible prefix and $q$ for each surviving projected
  edge mode;
- the closest failed target residues for selected boundary modes.

Mutually exclusive primary outcomes are:

1. **empty prefix relaxation:** every exact top tuple is eliminated;
2. **strict boundary reduction:** at least one tuple is eliminated and exact
   survivors are retained for the next decoder;
3. **no reduction through $Q=24$:** every tuple survives the declared
   congruence ladder.

An empty relaxation requires a separate proof audit before theorem use. A
survivor does not establish a legal ideal, neutral filter, full-$D$ zero, or
cycle.

## Required Controls

The implementation must:

1. reproduce the input counts $512$ edge modes, $2{,}767$ first-phase cells,
   and $18{,}206$ exact top tuples;
2. brute-force all monotone prefixes on small synthetic rows and match the DP
   residue sets exactly;
3. reconstruct every reported witness and independently recompute its
   congruence;
4. reproduce the rigid $r=24$ data
   $(e,t_1,p_{t_1},a_1,m)=(2,2,0,1,3^{24})$ and independently determine its
   modulo-$8$ rejection after all early second-cap schedules are included;
5. reproduce the valid $r=23$ adversarial witness for `RWZ-R7.7` after
   division by $4$, modulo $256$,

   ```math
   (e,q,t_1,a_1,t_2,a_2)=(4,1,4,1,6,3),
   \qquad
   (p_4,p_5,p_6,p_7,\ldots)=(0,0,1,2,\ldots),
   ```

   where $p_t=2<a_2$ through $t_{\mathrm{last}}$. For $e=4$, the mass
   equation $S_+=mD$ modulo $2^8$ is residual depth
   $Q=8-(e-2)=6$; the rooted-numerator collision itself is then audited
   modulo $2^{10}$. The normalized collision is
   $15\pmod{64}$ in (RWZ-K2P01.2); before the local power-of-$3$
   normalization it is $53\pmod{64}$, equivalently $212\pmod{256}$ before
   removal of the extra dyadic factor. These match $mD$ for
   $m=4\cdot3^{23}$. The earlier
   first-cap-only rejection is invalid without the verified-basin input;
6. refuse any tuple whose reconstructed input predicates or multiplier count
   disagrees with the scalar-envelope artifacts.

Failure of a control aborts the run while preserving partial outputs.

## Arithmetic, Durability, And Outputs

Use exact Python integers throughout. The probe must refuse existing final or
temporary outputs, defer `SIGINT` and `SIGTERM` to a chunk boundary, and
stream synchronized rows, events, checkpoint state, and a running manifest.

Output prefix:
`working_data/root-word-zero-exclusion/RWZ-k2-prefix-01`.

Required artifacts:

- `*-depths.csv` — one terminal row per modulus depth;
- `*-tuples.csv` — every input tuple, earliest eliminating depth or terminal
  survivor status, compatible $q$, and cap schedule when retained;
- `*-edges.csv` — projected edge-mode counts and statuses by depth;
- `*-witnesses.jsonl` — reconstructed selected survivor paths and failed
  boundary certificates;
- `*-events.jsonl` — start, progress, control, checkpoint, and terminal events;
- `*-checkpoint.json` — active depth/group, counters, state peaks, exact
  command, hashes, and terminal status;
- `*-summary.md` — continuously updated operational manifest.

Progress or a heartbeat must be visible at least every two seconds. A stopped
run must retain accepted rows, counters, witnesses, command, hashes, and a
usable partial manifest.

## Detached Launch

- session: `rwz_k2_prefix_01`
- wrapper: `tools/run_rwz_k2_prefix.zsh`
- log: `working_data/root-word-zero-exclusion/RWZ-k2-prefix-01.log`
- planned launch command:
  `screen -T xterm -dmS rwz_k2_prefix_01 /bin/zsh tools/run_rwz_k2_prefix.zsh`
- implementation:
  [`tools/probe_rwz_k2_prefix.py`](../../../../../tools/probe_rwz_k2_prefix.py);
- focused controls:
  [`tests/test_probe_rwz_k2_prefix.py`](../../../../../tests/test_probe_rwz_k2_prefix.py);
- verification: targeted Ruff check passed; the RWZ certificate, scalar
  envelope, and prefix test set passed (`13 passed`); full repository suite
  not run;
- terminal status: stopped cleanly after completed depths
  $Q=3,4,6,7,8,12,16,20$; the partial $Q=24$ pass is not a completed depth;
- completed-depth outcome: $17{,}530$ tuples and $499$ projected edge modes
  survive $Q=20$, with maximum surviving $r=21$;
- adaptive successor:
  [`rwz-k2-boundary-01.md`](./rwz-k2-boundary-01.md), which reconstructs the
  exact $Q=20$ frontier and ignores all four provisional eliminations from the
  stopped $Q=24$ pass.
