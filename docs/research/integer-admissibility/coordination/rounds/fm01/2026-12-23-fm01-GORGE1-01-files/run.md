# FM01 · GORGE1/01 · exact checks

2026-12-23 Pacific. Standing connected GPT allowance, one sandbox process per run, Python 3.12.16 on macOS, standard library. No installs, models, paid jobs or random sampling. Each invocation below has wall timeout in seconds, memory budget 1 GiB by bounded domains and streaming, no distributed work. Work directory is a private scratch copy of this directory with the named source files. Platform session with unbuffered redirected progress, inspect with `tail -n 10 A.log` or corresponding letter. Scratch logs are local only. A partial log certifies only completed cases. The published source or the precise transform below plus the recorded commands are the reproduction route. Candidate evidence pending independent review.

## A · reproduce ONEGA1/02

Baseline 20eb913103607722eac541864b88c56ecedac393. Copy [the OO01 originals](../../oo01/2026-12-16-oo01-ONEGA1-02-files/) `poly.py`, `build_tables.py`, `find_cert.py`, `check_cert.py`. Only change in scratch is to remove NumPy and floating output from the finder. Delete the import of numpy, the four lines starting at `A = np.zeros((n, n))` through the assignment to `lam`, and the substring `spectral radius {lam:.6f} per block; ` in the print. All certificate logic unchanged.

All seven published tables, potentials, countdowns, RM search through four blocks, symbolic cells and mark checks through parameter degree 14 for the six nonlinear systems, original 20000-step guard. Fail on a symbolic rejection or differing counts, retain first mismatch before extrapolating. For m11 the checker excludes the root loop by convention, which does not prove neutrality of the rest. Checkpoints by system and degree in A.log, intermediate systems.json and certs.json.

```sh
timeout 120 python3.12 -u -c 'import runpy,sys
for args in ["build_tables.py systems.json","find_cert.py systems.json certs.json","check_cert.py systems.json certs.json"]:
    sys.argv=args.split()
    runpy.run_path(sys.argv[0],run_name="__main__")' > A.log 2>&1
```

**A completed.** Zero failures, state counts 1, 2, 6, 4, 5, 5, 8 in builder order. Printed comparisons identical. Among 8191 marks per nonlinear system no undecided cases. No capture except m11, where captures by degree 2 through 14 were 1, 0, 0, 0, 1, 0, 6, 3, 4, 12, 22, 40, 107. Retain the distinction between loop avoidance and neutral motion.

## B · native rows

[Source](native.py) at b70c98e, unchanged. Pointwise word and input check, specific to each multiplier. In characteristic $p=2,3$, divide by $x$ on digit zero, otherwise multiply by $M$, remove the constant and divide by $x$. All $M(0)\ne0$ of positive degree through 3 over the binary field, 2 over the ternary. For $1\le u\le 8,6$ respectively take $n=u\deg M$, all primitive necklaces with $u$ nonzeros, test exact divisibility, replay the entire orbit including minimality for every hit. Keep determinant, degree, population, count and first witness at every row. Letters are the actual low coefficients, masks are ordinary base $p$. Zero and constant multipliers are handled analytically. Compare the §1 frozen prediction at binary mask 11 and the CF01 reference counts at 7. Preserve any adverse row and distinguish a failed prediction from an implementation mismatch.

`timeout 180 python3.12 -u native.py > B.csv 2>B.log` (checkpoints in B.csv, errors in B.log).

**B completed.** All 152 rows, no replay failure. [B.csv](B.csv) is the full row report. Binary 7 matches 1, 1, 5 at 2, 4, 8. Binary 11 has 0, 1, 0, 7, 0, 0, 0, 257 at 1 through 8. The held-out clauses passed. Ternary 13 and 26 give different primitive counts at identical determinant on row 6.

## C · charts

[Source](charts.py) at 88cb3fc, imports B. Same sandbox. Multiplier-specific, pointwise for simulated pairs, graph statistics separate. $h=(M-x)f-M_0$, $H(h)=h(0)+M^{[h(0)\ne-M_0]}\lfloor h/x\rfloor$. Root $K M^j A^q$, $0\le j<q$. Exhaust the positive-degree unit-at-$x$ multipliers of B with $q=p,K=1$, limit 128 states. For each closed graph compute both potentials, adjacency of the union of zero-gain walks, marked capture before next zero-digit root loop for $A=MC\ne0$ of degree at most 5 by 128 blocks (including endpoint), root cycles intersecting a nonzero parameter of degree at most 4 with least period at most 32 blocks, first-return merger witnesses from nonzero digits in this same input box up to 128 blocks. Split native counts. Witness format source/source/image or first captured mark. Preserve misses.

Independently reproduce BAIKAL1/06 Q on binary 7 with $q=1,2,4,8$, all odd masks $K<256$ not divisible by 7 as polynomials and all $j$, extending the cutoff to 512 states. Compare 48 and 512, and the ONEGA1/03 degree-six slice. Preserve per-system size, potential or first overflow, depth, maximum excess offset degree. Overflow is inconclusive. Keep missed calibrators separate from genuine growth. Checkpoints by chart in C.csv and extended.csv and by block size in C.log.

`timeout 300 python3.12 -u charts.py > C.csv 2>C.log`

**C completed.** [C.csv](C.csv) has 62 charts, 35 complete and 27 cut. One undecided mark at mask 15. [extended.csv](extended.csv) has 1440 charts, with 96, 27, 90, 224 complete at cap 512 in increasing block size, versus 36, 27, 90, 224 at cap 48. The degree-six block-four subpanel has 67 completions. The 15 and 51 lower potentials at 4 and 8 agree with the reference.

## D · unbounded charts

[Source](growth.py) at 0076f3e imports B and C, same sandbox. Specific pointwise tests in characteristic two. Check mask 7, q=4, K=173, j=1, root A=1, native f=234, through 1024 blocks. Check entrance to 560 after two steps, record distinct charts, offset and physical degree, maximum degree gap after time zero. For mask 9, q=2, K=1, j=1, check the two- or one-child construction of §4 from zero through 16 generations (at most 65536 leaves, 48 blocks). Compare the proposed derivative coordinate against both actual short steps of every block and check no duplicate outputs, unary streak at most three, population at least two to the floor of generation divided by four. Print checkpoints by generation, first mismatching transition or full layer counts. A failure suspends the corresponding construction. Neither finite check establishes the infinite claim.

`timeout 120 python3.12 -u growth.py > D.log 2>&1`

**D completed.** Quadratic samples at blocks 0, 1, 4, 16, 64, 256, 512, 1024 gave 1, 2, 5, 17, 65, 257, 513, 1025 distinct states and offset degrees (zero polynomial), 0, 4, 16, 54, 256, 474, 880. Maximum degree gap after block zero was 11. Cubic generations 1–16 gave 2, 3, 4, 6, 9, 14, 22, 37, 61, 103, 173, 289, 476, 788, 1310, 2190 distinct outputs. No failure. At generation 16 maximum depth 31 and maximum trailing unary count 3.

## E · low digits and the remaining mark

[Source](steer.py) at d3736e6, imports B and C. Pointwise chart test. For each positive constant-term binary cubic and ternary quadratic, $q=p$, $K=1$, every $0\le j<p$, exhaust every offset modulo $x^{2p}$ including redundant representatives. Check that choosing the next one or two parameter digits permits total physical degree gain $r u-pL>0$ in $L=1$ or 2 blocks. Save counts requiring the second block by chart and the first counterexample. A counterexample suspends the affected inference to nonclosure. Also follow the seven C marks at binary 15, $j=1$, through 4096 blocks or release or repetition. Preserve the graph, mark and transient/period or low 16 bits and degree on the unresolved trace. No extrapolation.

`timeout 120 python3.12 -u steer.py > E.log 2>&1`

**E completed.** For all eight binary (multiplier, exponent) pairs every one of 16 offsets admits positive gain in one block. For all 36 ternary pairs all 729 offsets do so except at masks 17 and 25, exponent 1. In each of these two charts 648 do so and the other 81 admit positive gain in two blocks. No failures. Binary 15 at exponent 1 released marks 30, 60, 34 immediately. Marks 15, 17, 51 entered fixed pairs at blocks 36, 16, 20. Mark 45 remained unresolved. At blocks 128, 512, 1024, 2048, 4096 its nonroot parameter had degree and low 16 bits (84,698), (264,37883), (463,25018), (1011,40640), (1945,32159).

## F · signed integer reader, prediction before observation

[Source](paired.py) at b43ba86. Integer pointwise comparison with multiplier controls, no Collatz cycle search. For $q=3,5,7,9$, $s=\pm1$, $R(n)=(qn+s(n\bmod2))/2$, test even parity after every second step starting from $2k$ and $2(4^d-k)$ at opposite signs. For $1\le d\le16$ exhaust $1\le k<4^d$ by lifting the two passing children, checking direct equality at $d\le6$. After $d$ passes record one more pass counts, maximum extra passes (cap 128) and least witnessing start per sign and jointly. Flag censoring separately. Test the upper bound from the sum, starting $S=q^{2d}$, stopping at $S=2\bmod4$, otherwise updating to the nearest integer to $q^2 S/4$.

Freeze the integer conjecture that for each such $q$ the sum makes at most $4\lceil\log_2(d+1)\rceil+6$ passes for every positive $d$. A prefix of one more successful step refutes it. Check $1\le d\le65536$ using sufficient low bits, preserving running records at powers of two. Also check the proposed pass fraction at lengths $L\le10$ where the full period $2^{\max(0,2L-h)}$ fits, $h=v_2(q^2-1)$. Predict 1 up to $2L\le h$, then $(3/4)^{L-\lceil h/2\rceil}$ times a factor of one half for odd $h$. Save any contrary triple rather than fitting a new constant. Checkpoints by pair row in pairs.csv, by length in density.csv and by powers in F.log.

`timeout 180 python3.12 -u paired.py > F.log 2>&1`

**F stopped on a counterexample.** The sum bound fails at $q=7,d=3$. It passes 15 times, exceeding 14. The actual joint maximum is 7. Signed tables complete for 3, 5 and 7, scans complete only for 3 and 5. Scratch F.log and F-pairs.csv, F-density.csv preserved. This is an adverse result, not a reason to change the constant.

## G · finish the panel, keep the failure

[Source](complete.py) at 7b27633 imports paired.py unchanged. Same domain, commands and ceilings as F except the sum is followed for up to 128 passes throughout, reporting **every** violation with its residue trace from the exact power. Keep F's bound unchanged. Stop only for censoring, code or density failure. Also flag any physical single-sign start passing more than $3d+6$ pairs total. This separate question about one orbit was chosen after seeing F for 3, 5 and 7. The q=9 panel is prospective. Preserve all individual and joint records per depth. Checkpoints G.csv, G-density.csv, G.log.

`timeout 180 python3.12 -u complete.py > G.log 2>&1`

**G completed.** [Pairs](G.csv), [full-period counts](G-density.csv). All 64 signed panel rows finished, direct small controls equal. No censoring or single-sign exception. Over all 262144 sum cases only (7,3) failed the preregistered inequality, residues 1003311101000112 with 2 the first tie. Maxima (passes, first d) in multiplier order were (36,11585), (45,10591), (37,11642), (42,62734). All 38 complete-period fractions matched. Seven total runs including the interrupted F. No external computation or background work.
