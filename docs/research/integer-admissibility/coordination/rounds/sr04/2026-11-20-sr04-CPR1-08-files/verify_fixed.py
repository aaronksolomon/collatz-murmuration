"""Fixed SR04 integration fixtures; no search or domain expansion."""

import hashlib
import json
import sys
from fractions import Fraction as F
from pathlib import Path

N, U = 485, 306
D = 2**N - 3**U
theta = F(3**U, 2**N)
g = 1 - theta
checks = []
transitions = 0


def check(name: str, condition: bool) -> None:
    checks.append({"name": name, "pass": bool(condition)})
    if not condition:
        raise ValueError(name)


def trajectory(x: int, length: int) -> tuple[list[int], list[int]]:
    global transitions
    states, bits = [x], []
    for _ in range(length):
        bit = x % 2
        bits.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
        states.append(x)
        transitions += 1
    return states, bits


fixtures = [
    (11750041759, 11738036600),
    (15666722345, 15650715466),
    (24757289630, 24731994809),
    (18567967223, 18548996107),
]
paths, records = {}, []
for x, y in fixtures:
    states, bits = trajectory(x, N)
    check(f"{x}: endpoint/signature/survival", states[-1] == y and sum(bits) == U and min(states) > 2)
    rho = sum(3 ** (U - 1 - i) * 2**p for i, p in enumerate(j for j, b in enumerate(bits) if b))
    check(f"{x}: affine numerator", 2**N * y == 3**U * x + rho)
    delta = F(x - y, 1) / (g * x)
    check(f"{x}: root identity", abs(1 - F(rho, D * x)) == delta)
    ranks, a = [], 0
    for j, b in enumerate(bits):
        ranks.append(U * j - N * a)
        a += b
    check(f"{x}: source order", sorted(range(N), key=lambda j: states[j]) == sorted(range(N), key=lambda j: -ranks[j]))
    paths[x] = (states, bits, delta)
    records.append(
        {"x": x, "y": y, "minimum": min(states), "minimum_step": states.index(min(states)), "delta": str(delta)}
    )
check("witness minimum", records[0]["minimum"] == 445753855 and records[0]["minimum_step"] == 439)
check("witness first descent", next(j for j, v in enumerate(paths[fixtures[0][0]][0]) if v < fixtures[0][0]) == 121)
for x, xp, count, improves in [(15666722345, 11750041759, 305, True), (24757289630, 18567967223, 307, False)]:
    s, b, d = paths[x]
    sp, bp, dp = paths[xp]
    check(f"{x}: joined windows", s[2:] == sp[:-2])
    check(f"{x}: intermediate count", U - b[0] + s[-1] % 2 == count)
    check(f"{x}: alignment direction", dp < d if improves else dp > d)
tail, bits = trajectory(2237467, 80)
check("specified tail", tail[-1] == 78457189112 and sum(bits) == 60 and min(tail) > 2)
MA, MB, FA, FB = 191069, 2256663, 8601188876, 78457189112
AA, AB = 1 + F(1, 3 * MA), 1 + F(1, 3 * MB)
HB = (1 + F(5, 9 * MB)) / AB**2
Ctail = F(2**80 * FB, 3**60 * 2237467)
k87 = theta / g * (Ctail * AB**87 * AA**159 - 1)
kpair = theta / g * (Ctail * AB**87 * AA**159 * HB**43 - 1)
check("selected tail strict constants", 0 < kpair < k87 < F(1, 3))
c = F(3**53, 2**84)
Cmech = sum(3 ** (U - 1 - t) * 2 ** (N * t // U) for t in range(U))
check("row determinant and bracket", 53 * N - 84 * U == 1 and 3**53 > 2**84 and 3**U < 2**N)
check("order guard", c > 1 + g and theta > F(1, 2))
check("mechanical bounds", F(3**U - 2**U, D) > 977 and F(Cmech, D) < 72059)
check("completed count comparisons", 3**221 > 2**349 and 2**241 < 3**153)
check(
    "carrier scalar bounds",
    theta * MB > 2250000
    and F(FA, 1) / theta < 2**34
    and F(FB, 1) / theta < 2**37
    and F(3, 2) ** 7 * 96080 - 1 < 1650000,
)
check("transition ceiling", transitions == 2020)
report = {
    "status": "PASS",
    "class": "fixed fixtures, not search",
    "python": sys.version,
    "transitions": transitions,
    "checks": checks,
    "witnesses": records,
    "kappa87": str(k87),
    "kappa_pair": str(kpair),
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
Path(__file__).with_name("summary.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({"status": "PASS", "checks": len(checks), "transitions": transitions}))
