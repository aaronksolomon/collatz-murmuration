import math

p = math.sqrt(2.0)
M = 1 + p
g = math.log(p) / math.log(M)
h = -(g * math.log2(g) + (1 - g) * math.log2(1 - g))
r = 1 - 1 / p
A = 1 / math.log(2)
B = 1 / (math.log(p) + r * math.log(M))
lam = A * (0.5 * math.log(M) - math.log(p))
nu = B * (math.log(p) - r * math.log(M))
C = A + B + (nu - lam) / math.log(M / p)
print(f"gamma={g:.6f} h={h:.6f} r={r:.6f} A={A:.5f} B={B:.5f} lambda={lam:.5f} nu={nu:.5f} C={C:.5f}")
print(f"C in units of log2 X: {C * math.log(2):.4f}; (1/h) log2 X vs C: {1 / h:.4f}; 1+nu={1 + nu:.4f}")
up, dn = math.log(M) - math.log(p), -math.log(p)
mu = 0.5 * (up + dn)
var = 0.5 * (up - mu) ** 2 + 0.5 * (dn - mu) ** 2
print(f"forward increment: mean {mu:.5f}, variance {var:.5f}, Gaussian return rate mu^2/(2 var) = {mu * mu / (2 * var):.5f} per step")
kl = g * math.log(2 * g) + (1 - g) * math.log(2 * (1 - g))
print(f"D(gamma||1/2) = {kl:.5f} nats per step = (1-h) ln 2 = {(1 - h) * math.log(2):.5f}")
