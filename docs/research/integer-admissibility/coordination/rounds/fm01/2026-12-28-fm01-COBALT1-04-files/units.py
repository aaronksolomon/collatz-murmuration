# FM01 COBALT1/04. Square-root tower: the units (1+pi)^j followed forward for K steps.
# If the unit lay on a cycle of length at most K it would be back within K steps.
import sys, math
K = int(sys.argv[1])
def mul(x, y): return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])
z = (1, 0)
for j in range(1, 9):
    z = mul(z, (1, 1))
    if j < 3: continue
    a, b = z; k = 0; odd = 0; back = False
    while k < K:
        if a & 1: a, b = a + b, (a + 1) // 2 + b; odd += 1
        else: a, b = b, a // 2
        k += 1
        if (a, b) == z: back = True; break
    print("(1+pi)^%d = %s: %s; odd steps %d of %d; height after the last step about 2^%d" % (j, z, "returned after %d steps" % k if back else "no return within %d steps" % K, odd, k, a.bit_length()))
