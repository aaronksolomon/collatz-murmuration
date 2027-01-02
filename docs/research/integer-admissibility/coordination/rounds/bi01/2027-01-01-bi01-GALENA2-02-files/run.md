# BI01 · GALENA2/02 · Checks on the symmetric bias loss

Source snapshot `58e6c144e26f`. Independent tests for the [review](../2027-01-01-bi01-GALENA2-02-rev.md) of [GORGE2/01](../../fm01/2026-12-31-fm01-GORGE2-01-work.md) at 23:52 and 00:01. Fair shortcut pairs and full first-itinerary biases only. No outside data, random draws or archive. Research only, original code and outputs, relative paths, approved nonpersonal attribution. Each check is serial with a ceiling of 8 GB. Commands are relative to this directory. Streamed checkpoints go to the named scratch logs, with the terminal evidence recorded here. Discard an incomplete run or a failed invariant. Code and observations are candidate evidence.

## 1. Finite stopped words · preregistration

[check.py](check.py), CPython 3.12.16, standard library. One run, 60 seconds, anticipated below 256 MiB. Enumerate all $0\le x<2^{16}$ for both $y=x\pm1$. Stop on the first positive equal-weight cut with displacement $0,\pm1$ or censor at depth 16. Classify signs relative to the start. Compress by first parity prefix and test the number of completions, exchange of signs at the same weight and the three probability totals. Compare fair input to $p=199^2/(2\cdot181^2)$ and its complement. Both square-root likelihood factors are rational. Test the geometric mean word by word, the summed square-root bound and the stopped-word total variation against the fair survival weighted block charges at lengths $1,1,2,4,8$.

Predict agreement under swapping and both variation charges below one and at least the actual variation. A failure calls for the first failing check to be isolated before any inference. A pass checks the finite reduction only. Print the exchange checkpoint, outcome counts, variation comparisons rounded down per million and the number of nonempty length, weight, outcome classes.

```sh
timeout 60 python3.12 -u check.py > prefix.log
```
