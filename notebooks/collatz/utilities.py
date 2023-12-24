#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Jul 20 07:25:49 2023

@author: phapman
"""

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Aug 15 17:34:03 2021
Python 3 definitions for 3x+1 problem and sequencing
@author: phapman
"""
#Python 3 definitions for 3x-1 problem and sequencing

import time
import numpy as np
import math as math
import random as rand
import json
import bisect

#%% this is like the range object, but for floats. it's a linear scale. dim is
# number of items in scale.
class Scale:
    def __init__(self, lo, hi, dim):
        self.hi = hi
        self.lo = lo
        self.dim = dim
    def lin(self):
        return np.linspace(self.lo, self.hi, self.dim)
        
#%%
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
#%% divisible and odd/even, other arithmetic helper functions
def divisible_count(n, p):
    i = 0
    while n % p == 0:
        n /= p
        i += 1
    return i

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
    return x % 2 == 0

def odd(x):
    return x % 2 != 0

def parity(x):
    return x % 2

def parity2(a, b):
    return (a % 2, b % 2)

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


#%% operations on numerical sequences given as lists:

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


def indices(lst, v):
    """
    Returns the indices of all occurrences of a value in a list.

    Parameters
    ----------
    lst : list
        The list to search.
    v : any
        The value to find.

    Returns
    -------
    list
        A list of indices where the value occurs in the list.
    """
    return [idx for idx, element in enumerate(lst) if element == v]


def insert_unique(sorted_list, element):
    """
    Inserts an element into a sorted list while maintaining the list's sorted order,
    only if the element is not already in the list.

    Args:
    sorted_list (list): A list that is already sorted.
    element (int/float/str): The element to be inserted into the sorted list.

    Returns:
    bool: True if the element was inserted, False if it was already present.
    """
    insert_position = bisect.bisect_left(sorted_list, element)
    if insert_position == len(sorted_list) or sorted_list[insert_position] != element:
        sorted_list.insert(insert_position, element)
        return True
    return False


def parity_seq(seq):
    """
    The parity sequence derived from sequence of integers in list form. Gives the parity of each element of seq.
    """
    return [0 if even(x) else 1 for x in seq]

def parity_seq_frac(seq):
    """
    The parity sequence derived from sequence of Fractions in list form. Gives the fractional parity of each element of seq.
    """
    return [0 if even_frac(x) else 1 for x in seq]
    
def filtered_range(base_range, exclusion):
    """
    Parameters
    ----------
    base_range : range
        The range of numbers to be iterated over.

    exclusion : function
        A boolean-valued function that takes a single value from base_range and 
        returns True if the value should be excluded, and False otherwise.

    Returns
    -------
    generator
        A generator that iterates over base_range, excluding the values for which 
        exclusion returns True.
    """
    return (x for x in base_range if not exclusion(x))

#%% log base 10 and base 2 for ease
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
    
#%% helper function for accessing binaries
def binp(x):
    return bin(x)[2:]

def int_to_bin_seq(x):
    """
    return the binary representation of integer x as a list
    """
    return [int(bit) for bit in binp(x)]
    
def bin_seq_to_int(seq):
    """
    convert a binary list to an integer using standard power of two expansion. 
    The right most bit is the least significant.
    """
    return int("".join(map(str, seq)), 2)

def bin_seq_to_str(seq):
    return "".join(map(str, seq))
    
#%% helper functions for mapping onto lists and arrays
def lmap(f, l):
    return list(map(f, l))
    
def amap(f, a):
    return np.array(list(map(f, a)))

def first(l):
    return l[0]
    
#%% identity function id, other helper functions
id = lambda x: x
    
def wait(x):
    time.sleep(x)
    
#%% base3(x) return a number in base threee format (0,1,2) are digits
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
        
          
#%% prime factorization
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
      

# file operations:
def list_to_file(my_list, filename):
    """
    Writes each element of a list to a file, one element per line.
    
    Parameters:
        my_list (list): The list of elements to write to the file.
        filename (str): The name of the file to which the list will be written.
        
    Returns:
        None
    """
    # Open the file in write mode
    with open(filename, 'w') as f:
        # Iterate through each element in the list
        for element in my_list:
            # Convert the element to a string and write it to the file followed by a newline
            f.write(str(element) + '\n')

def data_to_json_file(data, filename):    
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)


