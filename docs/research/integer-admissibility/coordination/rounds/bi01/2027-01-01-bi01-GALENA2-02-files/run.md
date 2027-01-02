# BI01 · GALENA2/02 · Checks on the symmetric bias loss

Source snapshot `58e6c144e26f`. Independent tests for the [review](../2027-01-01-bi01-GALENA2-02-rev.md) of [GORGE2/01](../../fm01/2026-12-31-fm01-GORGE2-01-work.md) at 23:52 and 00:01. Fair shortcut pairs and full first-itinerary biases only. No outside data, random draws or archive. Research only, original code and outputs, relative paths, approved nonpersonal attribution. Each check is serial with a ceiling of 8 GB. Commands are relative to this directory. Streamed checkpoints go to the named scratch logs, with the terminal evidence recorded here. Discard an incomplete run or a failed invariant. Code and observations are candidate evidence.

## 1. Finite stopped words · preregistration

[check.py](check.py), CPython 3.12.16, standard library. One run, 60 seconds, anticipated below 256 MiB. Enumerate all $0\le x<2^{16}$ for both $y=x\pm1$. Stop on the first positive equal-weight cut with displacement $0,\pm1$ or censor at depth 16. Classify signs relative to the start. Compress by first parity prefix and test the number of completions, exchange of signs at the same weight and the three probability totals. Compare fair input to $p=199^2/(2\cdot181^2)$ and its complement. Both square-root likelihood factors are rational. Test the geometric mean word by word, the summed square-root bound and the stopped-word total variation against the fair survival weighted block charges at lengths $1,1,2,4,8$.

Predict agreement under swapping and both variation charges below one and at least the actual variation. A failure calls for the first failing check to be isolated before any inference. A pass checks the finite reduction only. Print the exchange checkpoint, outcome counts, variation comparisons rounded down per million and the number of nonempty length, weight, outcome classes.

```sh
timeout 60 python3.12 -u check.py > prefix.log
```

### 1. Outcome

Completed once with source `2719901bae23` in the asynchronous runner. The initial detached launcher did not start the command. The two signs agreed in all 114 nonempty classes across 131072 ordered starts. For a start at $+1$ the counts out of 65536 were 4965 opposite, 16387 fused, 21380 same and 22804 censored. All rational checks passed. Stopped-word total variation in millionths rounded down was 200676 at the higher bias and 183957 at the lower. The block charge was 490831 at either bias. This is a finite check of the coupling inequality, with censorship retained as a fourth outcome.

## 2. Fair boundary inequalities · preregistration

[barrier.cpp](barrier.cpp), Apple clang 17, C++17 with assertions. One serial run, 300 seconds execution, fixed arrays below 200 MiB. Use the asynchronous runner with progress every 32 layers and final witnesses. No imports from other calculations. Fixed integer scale $10^9$, rounding down after adding both child values. Keep both orientations. Coordinates are gap $g$ (second weight minus first) and scaled intercept $z$ of the review. Use every integer state in $|g|\le H,|z|\le Z$. A sign pays 1 and fusion 0 for the first function. A positive sign pays 0, fusion 1 and a negative sign 2 for the second. Positive time is mandatory from $(0,1)$.

| $H$ | $Z$ | layers | exterior sign value | exterior second value |
|---:|---:|---:|---:|---:|
| 10 | 8192 | 640 | 0.870 | 0.880 |
| 13 | 131072 | 1600 | 0.915 | 0.900 |

Set the two exterior constants from layer zero and begin with zero inside except at terminal states. Test the first two steps against direct parities. Check every final nonterminal interior value against a further child average. For each column, require the minimum on the entrance shell to be at least its exterior value. Include $|g|=H$ or $2|z|+3^{|g|}>Z$, excluding multiples of 3 only for $g\ne0$. Report the shell size and minimizing coordinates. No port skips.

Predict both columns pass in each box. A failed shell test with intact invariants rejects that column for that box. A passed first column with exterior value $1-\gamma$ bounds the exterior fusion charge by $\gamma$. At the mandatory first step denote the two lower values by $1-Q$ and $W$. Test whether $\gamma+2Q^2/(Q^2+W^2)<2/5$ for each passing pair, the sufficient strict inequality for the elementary clock. A failed comparison leaves that route inconclusive.

```sh
clang++ -std=c++17 -O3 barrier.cpp -o barrier && timeout 300 ./barrier > barrier.log
```

### 2. Outcome

Completed once, `58f242f0dfa5`, both terminal layers and all invariants passed. The asynchronous runner persisted progress. All payoffs in units of $10^{-9}$.

| $H$ | states | shell | start, sign column | start, second column | shell sign minimum and witness | shell second minimum and witness |
|---:|---:|---:|---:|---:|---|---|
| 10 | 344085 | 152402 | 717679414 | 731831977 | 870000000 at $(-10,-8192)$ | 847533051 at $(-6,-3784)$ |
| 13 | 7077915 | 3045394 | 726987588 | 738688921 | 915000000 at $(-13,-131072)$ | 873672073 at $(-6,65237)$ |

Both sign columns pass, certifying the two fusion charges. **Both second columns fail** at the displayed shell witnesses. This rules out these particular subsolutions. The first-step second values are unusable as lower certificates. No paired comparison from this run.

## 3. Lower the second boundary · preregistration

Repeat the two boxes and the same tests, limits, compiler, runner and progress of check 2. Only the two exterior pairs change, to $(0.870,0.500)$ and $(0.915,0.500)$. The witnesses from check 2 argue for a lower trial value. The sign results must repeat exactly. Require the final minima to pass separately as before. The following commands specify the entire variant from `58f242f0dfa5`.

```sh
sed -e 's/880000000/500000000/g' -e 's/900000000/500000000/g' barrier.cpp > lower.cpp
clang++ -std=c++17 -O3 lower.cpp -o lower && timeout 300 ./lower > lower.log
```

Prediction: both second columns pass. Compare the same $\gamma+2Q^2/(Q^2+W^2)$ to $2/5$ for each passing pair. I expect at least the larger box to suffice. As a separate check of the smaller box use $47/100$ in place of $2/5$, subject to the tangent estimate in the review giving a clock constant $\sqrt{9/2}<100/47$. These are strict rational comparisons. Failure at one threshold gives no conclusion at that threshold.

### 3. Outcome

Completed once with the variant above, registered at `92a2360f1165`. Both boxes reached their final layers. All invariants and both shell comparisons passed. The sign columns, counts of states and shell sizes repeated exactly. At scale $10^9$ the second minima were 500000000 at $(-10,-8192)$ and $(-13,-131072)$ respectively. In the following table $Q$ and $W$ use that scale. The last column is the rational comparison value $\gamma+2Q^2/(Q^2+W^2)$ rounded down per million.

| $H$ | $10^9 Q$ | $10^9 W$ | millionths |
|---:|---:|---:|---:|
| 10 | 282320586 | 658510671 | 440533 |
| 13 | 273012412 | 673432021 | 367307 |

For exact reproduction with the displayed integers $u,v$ and $r=1000\gamma$, compare $r(u^2+v^2)+2000u^2$ to $400(u^2+v^2)$ or $470(u^2+v^2)$. The smaller box misses $2/5$ and passes $47/100$. The larger passes $2/5$ on its own. The review uses the larger for its primary conclusion.

Three checks in this series. No additional searches. The tables and counts here are the retained evidence. Intermediate progress and executables are disposable.
