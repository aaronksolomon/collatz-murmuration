"""Run L3: reversal against persistence for translations under 3x+1 (sign control)."""
import numpy as np
from translate import int_iter

print("m q | dif: reversal(-q) persistence(+q) ratio | sum: (+q) (-q) ratio")
for m in (12, 15, 18):
    x = np.arange(1 << m, dtype=np.int64); tx, wx = int_iter(x, m)
    tot = [0, 0, 0, 0]
    for q in range(1, 16):
        ty, wy = int_iter(x + q, m); eq = wx == wy; d = ty - tx
        rv, ps = int((eq & (d == -q)).sum()), int((eq & (d == q)).sum())
        ty2, wy2 = int_iter(q - x, m); eq2 = wx == wy2; s = ty2 + tx
        sp, sn = int((eq2 & (s == q)).sum()), int((eq2 & (s == -q)).sum())
        tot = [tot[0] + rv, tot[1] + ps, tot[2] + sp, tot[3] + sn]
        print(f"{m:2d} {q:2d} | {rv:6d} {ps:6d} {rv / ps if ps else float('nan'):6.2f} | {sp:6d} {sn:6d} {sp / sn if sn else float('nan'):6.2f}")
    print(f"{m:2d} all | {tot[0]:6d} {tot[1]:6d} {tot[0] / tot[1]:6.2f} | {tot[2]:6d} {tot[3]:6d} {tot[2] / max(1, tot[3]):6.2f}")
