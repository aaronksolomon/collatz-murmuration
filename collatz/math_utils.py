#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: GPL-3.0-or-later
"""
Collatz Math Module (math.py)

Additional basic math functions and helper functions
for use with the Collatz project.

Available functions:
- <function name and arguments>: <Description>

@author: Aaron Solomon / phapman
Created: Sunday 25 February 16:00 2024
License: GPL-3.0-or-later. See COPYING and COPYRIGHT.md.
"""

import numpy as np
import math as math
import random as rand
from functools import reduce


# divisible and odd/even, other arithmetic helper functions
def divisible_count(n, p):
    i = 0
    while n % p == 0:
        n /= p
        i += 1
    return i

def are_relatively_prime(vals, d):
    """Check if vals (should be nonzero) are relatively prime to d."""
    product_m = reduce(lambda x, y: x * y, vals)
    return math.gcd(product_m, d) == 1

# helper function to remove iteratively divide a number by n
# if count=True returns the tuple of the reduced number and the number of times divided.
def divn(x, n, count=False):
    c = 0  
    if abs(x) > 1:
        while x % n == 0:                
            x //= n 
            c += 1        
    if count: 
        return x, c
    else:
        return x
        
def div2(x, count=False):
    return divn(x, 2, count)
    
def even_frac(f):
    assert odd(f.denominator)
    return f.numerator % 2 == 0

def odd_frac(f):
    assert odd(f.denominator)
    return f.numerator % 2 != 0
    
def even(x):
    return x & 1 == 0

def odd(x):
    return x & 1 == 1

def mpz_even(x):
    return not x.bit_test(0)

def mpz_odd(x):
    return x.bit_test(0)

def parity(x):
    return x & 1

def parity2(a, b):
    return (a & 1, b & 1)

# define a tri as a number that is divisible by 3
def tri(x):
    return x % 3 == 0

def mod3(x):
    return x % 3

def mod9(x):
    return x % 9

def mod6(x):
    return x % 6

def modx(x):
    """"
    return a function that takes a value and returns mod x of that value.
    """
    return (lambda v: v % x)

# is a number a power of 3
def isPow3(x):
    if x <= 1: return False
    while(x > 1):
        if (x % 3 == 0):
            x = x // 3
        else:
            return False
    return True

## operations on numerical sequences given as lists:
def delta(value_list):
    """
    Calculate the differences between consecutive values in a list.

    Parameters:
        value_list (list): A list of numerical values.

    Returns:
        list: A list containing the differences between consecutive values in the input list.
    """
    differences = [value_list[i+1] - value_list[i] for i in range(len(value_list)-1)]
    return differences

## log base 10 and base 2 for ease
def log10(x):
    return math.log(x, 10)
 
def log2(x):
    return math.log(x, 2)

def log3(x, offset=0):
    """Computes the base 3 logarithm of x with an optional offset.
        Returns 0 if log is not defined (input == offset)
        Returns a negative value if x < offset.
    """
    if x == offset:
        return 0
    else:
        return np.sign(x-offset) * math.log(abs(x - offset)) / math.log(3)
    
## helper function for accessing binaries
def binp(x):
    return bin(x)[2:]

## base3(x) return a number in base threee format (0,1,2) are digits
def base3(x):
    p = 0
    r = ''
    while x >= 3 ** (p + 1):
        p += 1
    while p >= 0:
        z = 3 ** p
        if (2 * z) <= x:
            r = r + '2'
            x = x - (2 * z)
        elif z <= x:
            r = r + '1'
            x = x - z
        else:
            r = r + '0'
        p -= 1
    return r

## prime factorization
def primefactors(n):
    #even number divisible 
    f = []
    c = 0
    while n % 2 == 0:
        n = n // 2
        c += 1
    if c > 0:
        f += [(2, c)]
    #n became odd
    for i in range(3, int(math.sqrt(n))+1 ,2):
        c = 0
        while (n % i == 0):
            c += 1
            n = n // i
        if c > 0:
            f += [(i, c)]
    #if n>1 then it is prime, so it must be added as a factor with freq. 1
    if n > 1:
        f += [(n, 1)]
        
    return f
