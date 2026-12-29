"""Run L2: split translation hits into pairs, top returned, low part (M0 over F2[x]; 3x+1)."""
import numpy as np
from translate import ff_iter, int_iter  # noqa: E402  (same directory)

def deg(a):
    out = np.full(a.shape, -1, dtype=np.int64)
    b = a.copy()
    while (b > 0).any():
        out += (b > 0); b >>= 1
    return out

print("FF M0: m q deg(q) pairs coalesced top hits hits/top 2^-deg(q)")
for m in (8, 12, 15, 16, 17, 18):
    x = np.arange(1 << m, dtype=np.int64); tx, wx = ff_iter(x, m)
    for q in range(1, 16):
        ty, wy = ff_iter(x ^ q, m); eq = wx == wy; d = tx ^ ty
        dq = int(q).bit_length() - 1
        top = eq & (d != 0) & (deg(d) == dq); hit = eq & (d == q)
        print(f"FF {m:2d} {q:2d} {dq} {int(eq.sum()):6d} {int((eq & (d == 0)).sum()):6d} {int(top.sum()):6d} {int(hit.sum()):6d} "
              f"{hit.sum() / max(1, top.sum()):.3f} {2.0 ** -dq:.3f}")
print("\nINT 3x+1: m event q pairs target_hits mean_other_in_window local_ratio")
for m in (12, 15, 18):
    x = np.arange(1 << m, dtype=np.int64); tx, wx = int_iter(x, m)
    for ev in ("dif", "sum"):
        for q in range(1, 16):
            if ev == "dif":
                ty, wy = int_iter(x + q, m); d = ty - tx; t = -q
            else:
                ty, wy = int_iter(q - x, m); d = ty + tx; t = q
            eq = wx == wy
            others = [int((eq & (d == t + 8 * j)).sum()) for j in range(-4, 5) if j]
            h = int((eq & (d == t)).sum()); mo = sum(others) / 8
            print(f"INT {m:2d} {ev} {q:2d} {int(eq.sum()):7d} {h:6d} {mo:9.2f} {h / mo if mo else float('nan'):.2f}")
