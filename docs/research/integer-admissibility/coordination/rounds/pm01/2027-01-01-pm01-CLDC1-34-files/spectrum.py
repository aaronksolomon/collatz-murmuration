"""Spectrum of the averaged tree operator on functions of b modulo 3^m, b a unit:
   (A g)(b) = g(b/2) + (1/3) g((3b+1)/2).
Its k-th power applied to the indicator of a class gives the mean of N_k over the class.
Usage: spectrum.py MMAX"""
import sys
import numpy as np
mmax = int(sys.argv[1])
for m in range(1, mmax + 1):
    q = 3 ** m
    units = [b for b in range(q) if b % 3]
    idx = {b: i for i, b in enumerate(units)}
    inv2 = pow(2, -1, q)
    A = np.zeros((len(units), len(units)))
    for b in units:
        A[idx[b], idx[(b * inv2) % q]] += 1.0
        A[idx[b], idx[((3 * b + 1) * inv2) % q]] += 1.0 / 3.0
    ev = np.linalg.eigvals(A)
    ev = ev[np.argsort(-abs(ev))]
    top = " ".join(f"{abs(z):.4f}" for z in ev[:8])
    print(f"m={m} size={len(units):5d} top moduli: {top}   sqrt(4/3)={np.sqrt(4/3):.4f}")
    if m <= 3:
        print("     eigenvalues:", " ".join(f"{z.real:+.4f}{z.imag:+.4f}i" for z in ev[:10]))
