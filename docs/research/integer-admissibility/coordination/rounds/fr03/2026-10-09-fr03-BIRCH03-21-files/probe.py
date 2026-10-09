#!/usr/bin/env python3
"""BIRCH03/21 exact future continuation of one preregistered ell=36 Q=0 source.

Checks the accepted genuine-cycle state floor at each deterministic odd step.
No root/phase/head selection and no cycle enumeration.
"""
from collections import deque

X0 = 19723030120411378923798527
Y51 = 274503575655622782423271
FLOOR = 1 << 71
MAX_STEPS = 512

def step(x):
    assert x > 0 and (x & 1)
    n = 3*x + 1
    e = (n & -n).bit_length() - 1
    y = n >> e
    assert n == (1 << e)*y and (y & 1)
    return y, e

def main():
    x = X0
    trail = deque(maxlen=15)
    for j in range(MAX_STEPS+1):
        if j == 51:
            assert x == Y51, ("published reset endpoint mismatch", j, x)
        trail.append((j, x))
        if x < FLOOR:
            print("FIRST_FLOOR_FAILURE", "position", j, "value", x, "floor", FLOOR)
            print("TRAIL_BEGIN")
            for k, val in trail:
                print("state", k, val)
                if k < j:
                    nx, ee = step(val)
                    print("edge", k, "valuation", ee, "next", nx)
            print("TRAIL_END")
            return
        if j == MAX_STEPS:
            print("NONFIRING", MAX_STEPS, "last", x, "floor", FLOOR)
            return
        nx, e = step(x)
        if j < 15: assert e == 1, ("r-prefix", j, e)
        elif j < 51: assert e == 2, ("complete-positive-word", j, e)
        elif j == 51: assert e == 1, ("next-reset-outgoing", j, e)
        x = nx

if __name__ == "__main__":
    main()
