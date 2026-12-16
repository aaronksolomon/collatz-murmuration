"""ONEGA1 run V4: worst release time of an entry (S_0, mC), C odd, by degree.
Uses the paired map (z, A) -> (z + A_1, L(A)); kill at z = 0 and A even."""
from gf2 import M, mul

print("d  q-1  max_k  attained_by  least_entry(mask)  mean_k")
for d in range(2, 21):
    q = 1
    while q <= d:
        q *= 2
    best, cnt, arg, tot, n = 0, 0, None, 0, 0
    for C in range((1 << (d - 2)) | 1, 1 << (d - 1), 2):
        A = mul(M, C)
        z, k = 0, 0
        while not (z == 0 and A & 1 == 0):
            z ^= A >> 1 & 1
            A ^= (A >> 1) ^ (A >> 2)
            k += 1
        tot += k
        n += 1
        if k > best:
            best, cnt, arg = k, 1, mul(M, C)
        elif k == best:
            cnt += 1
    print(d, q - 1, best, cnt, arg, round(tot / n, 3))
