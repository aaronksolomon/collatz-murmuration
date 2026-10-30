# QZNUM2 — Independent fixed-control verification

Date: 2026-10-30. Reviewer: **QZNUM2**, independent computational reviewer,
not QUARTZ2 or analytic collaborator QZALT2. No reserved SR02 ID was claimed;
no repository publication or parent-file edit was performed by this reviewer.

**Disposition: ACCEPT all checked claims at their stated fixed-control scope.**
The exact fixed-tail hull can reject the specified gap-four control and still
admit the specified gap-516 control. The latter is explicitly a nonclosing
local/interval control: its common root's actual coefficient first hit and
numerical descent occur at boundary sixteen.

## 1. Scope, implementation and preservation

I read the actual `run.md`, including its independent-verification delta,
the author's `check_fixed_tails.py`, and the saved `receipt.json`. I then
authored `verify_independent.py` without importing or executing the author's
checker. The independent evaluator uses:

- the explicit odd-position numerator sum, instead of the author's chronological
  affine-numerator recurrence;
- a backward greedy placement of the last free odd position and its predecessors,
  instead of the author's closed componentwise upper-position formula;
- independent native replay of exactly the three ten-bit heads and three
  thirty-five-bit terminal tails;
- an independent inverse search over only exponents two through five at each
  of the seven specified backward odd steps, preserving the prescribed
  smallest admissible-exponent rule;
- direct integer-power coefficient comparisons and native-parity checks;
- exactly the one separately supplied sixteen-bit failure word, with no
  longer native trajectory or added root/depth panel.

The run stayed inside the preregistered domain: three roots, two pairs, four
block instances, $h=10$, $k=7$, $t=35$, split
$(6809,4296)/(3647,2301)$. Standard-library Python **3.12.14** completed in
**0.281 seconds** with 256 MiB address-space, twenty CPU-second and thirty
wall-second limits. Each completed unit was flushed to stdout and atomically
checkpointed in the independent JSON. The final status is `completed`.

Artifacts are the independent script, `independent-receipt.json`, and
`independent-run.log`. After those artifacts are placed beside the original
receipt, the reproducible command is:

```bash
python -u verify_independent.py --out independent-receipt.json
```

The actual initial independent invocation supplied the source-receipt path
explicitly, because the reviewer script was kept outside the author's artifact
directory. No parent code or evidence bytes were changed.

## 2. Exact extrema: semantic review

Fix a head of length $h$, weight $a$, and a terminal word of length $t$,
weight $k$, in a first-hit block of length $N$, weight $A$. The free middle
odd indices are $a\le j<A-k$. Their positions must satisfy:

```math
h+j-a\le p_j,\qquad
p_j\le f_j:=\lfloor j\log_2 3\rfloor,\qquad
p_j\le N-t-(A-k)+j.
```

The lower inequality follows from strict ordering and the fixed head. The
last upper inequality reserves the necessary distinct later middle positions
before the start of the fixed terminal word, including any leading terminal
zeros. The first-hit constraint gives the middle inequality by looking at
the boundary just before the $(j+1)$st odd input. Exact evaluation uses
$f_j=\operatorname{bitlength}(3^j)-1$.

The componentwise earliest middle is $p_j=h+j-a$. The componentwise latest
middle is

```math
p_j=\min\{f_j,\ N-t-(A-k)+j\}.
```

The latest middle is also obtained by placing its last odd position as late
as permitted and proceeding backwards. Since $f_{j+1}\ge f_j+1$, this
backward construction gives the stated closed formula. Both position lists
are ordered. In every checked block they preserve the fixed head/tail,
lie in the allowed middle interval, and have first coefficient contraction
exactly at $N$; the evaluator verifies all proper coefficient prefixes.

For fixed $A$, every summand $3^{A-1-j}2^{p_j}$ increases strictly with
$p_j$. Thus these two feasible words attain the minimum and maximum numerator
over the **entire declared fixed-head/fixed-tail first-hit language**. The
extrema are exact, not separate incompatible coordinate maxima. An interior
number in their real interval still need not be a numerator of any word.

This is a proof of sharp interval bounds, not a proof of discrete attainment.
The fixed proper-count arithmetic, head expansion, fixed-tail consistency
and nonempty middle budget are essential hypotheses; they were checked in
all four instances.

## 3. Independently reproduced numerical outcomes

The following entries are floors after division by $3^A$ for the indicated
block. The verdicts use full exact integers, not these rounded displays.

| Native entrance / desired exit | Counts | Lower floor | Required floor | Upper floor | Exact interval verdict |
|---|---|---:|---:|---:|---|
| $614395\to614399$ | $(6809,4296)$ | 2 | 471 | 1023 | Strictly inside |
| $614399\to614395$ | $(3647,2301)$ | 1 | 543 | 541 | Above maximum; rejected |
| $614395\to614911$ | $(6809,4296)$ | 2 | 983 | 1023 | Strictly inside |
| $614911\to614395$ | $(3647,2301)$ | 1 | 31 | 542 | Strictly inside |

Every exact signed comparison margin and both extremal-word SHA-256 hashes
matched the author receipt. Consequently:

- **Gap four:** the return block fails the exact upper hull for its specified
  head and terminal tail. This does not exclude other possible tail choices
  or every target with gap four.
- **Gap 516:** both required numerators lie strictly inside their exact
  fixed-head/fixed-tail first-hit hulls. This is scalar interval survival,
  not exact numerator attainment.

All three local head/tail records matched independently. At every selected
endpoint, its incoming thirty-five-bit tail and outgoing ten-bit head join
as one genuine positive integer local history. All tail states are prime to
three and every proper tail state exceeds its endpoint; all nonempty terminal
suffix coefficients are at most $3/4$. The exact incoming ternary valuation
is seven, so the extra three-unit digit is paid, not inferred from the base
congruence alone.

The binary residue of $m=614395$ is $1019$ modulo $1024$. Its terminal residue
is $2035$ modulo $2187$; the residues of the other endpoints are $2039$ and
$364$, respectively. The gaps satisfy the corresponding ternary differences.
The common mixed modulus is

```math
1024\cdot2187=2239488>960407-68059.
```

It therefore pins at most one numerical root in the high-minimum interval,
and the specified root is exactly that root. Both specific return-ratio
guards also pass. Neither fact supplies the long middle connector.

## 4. False completed words and the stronger actual failure witness

The explicit minimum-numerator words insert a long run of ones after the
native ten-bit head. The native continuation first disagrees with that
inserted run at source index eleven from $614395$, thirteen from $614399$,
and eleven from $614911$. These indices are zero-based. The evaluator checks
the exact even value at the first incompatible source using the closed
consecutive-odd formula. Thus both prescribed middle connectors are false
for each explicitly constructed minimum word. This says nothing by itself
about other middle completions.

The separately preregistered sixteen-bit witness removes that ambiguity for
the chosen minimum root: its actual native word is exactly

```text
1101101101101010
```

and its states are

```text
614395, 921593, 1382390, 691195, 1036793, 1555190,
777595, 1166393, 1749590, 874795, 1312193, 1968290,
984145, 1476218, 738109, 1107164, 553582.
```

Every proper coefficient prefix expands, but the full coefficient is
$3^{10}/2^{16}=59049/65536<1$, and the actual endpoint
$553582<614395$. Thus **no proper-first-hit block of the stated long counts
can begin at this root**. The gap-516 tuple is an attained control for the
declared local/interval observation class, not an actual surviving proper-hit
branch and not a partial construction of a cycle.

This gives a precise information boundary: the ten-future/thirty-five-past
tests and exact fixed-tail hulls omit the root's six following forward bits,
which already expose its failure. It is not evidence that arbitrary local
methods fail, nor a certificate for the entire higher-minimum target.

## 5. Integrity receipt

SHA-256 values at review time:

| Object | SHA-256 |
|---|---|
| Author checker | `8cbeedef8c7a264002bc51fc47e1a3ea3666721c63fcecc3d6a034c6aa8a9fa6` |
| Author receipt | `a9c0037dd2977132f21a2b583918e2aee24f8b83707a2c5f9a2652e006c9a1d3` |
| Preregistration with independent delta | `1f7c7d41a24f96a130ef3eb855c9656022221813a40a7305e3466d7d59e42c91` |
| Independent checker | `3f2c2388bd540a7c513c8f0c8c26d45f346483ff0628877eb7c9a84a7c6f38b2` |
| Independent receipt | `c8edcc5d454bee685bb278516f1280458f27eb531e0fb53b102aec5da202cffa` |
| Independent stdout log | `e9ea0819df4fdda832a5cb604848b1587adb9f473e9fa33c0459b937a300ce08` |

Subsequent manifest outcome appendices do not change the preregistered input
domain; their new file hashes should not be confused with this reviewed
snapshot. No numerical or source discrepancy requiring correction was found.
