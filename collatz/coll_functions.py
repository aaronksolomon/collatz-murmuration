#!/usr/bin/env python3
# -*- coding: utf-8 -*
"""
Created on Sun Aug 15 17:34:03 2021
Python 3 definitions for 3x-1 problem and sequencing
@author: phapman
"""
#Python 3 definitions for 3x-1 problem and sequencing

from collatz.math_utils import even, odd, tri, binp, div2, mpz_odd, mpz_even, are_relatively_prime
from collatz.coll_utils import wait, lmap, amap
from collatz.colorint import ColInt
import random as rand
import colorsys as cs
import numpy as np
import math as mt


def _gmpy2_mpq():
    try:
        from gmpy2 import mpq
    except ImportError as exc:
        raise ImportError("collatz_q_function requires optional dependency 'gmpy2'.") from exc
    return mpq


def _rich_table():
    try:
        from rich.table import Table
    except ImportError as exc:
        raise ImportError("collatz_bin_print requires optional dependency 'rich'.") from exc
    return Table


def _matplotlib_pyplot():
    try:
        import matplotlib.pyplot as plt
    except ImportError as exc:
        raise ImportError("seq_plot requires optional dependency 'matplotlib'.") from exc
    return plt


def collatz_function(m, k):
    """
    return a collatz like function of the form:
    f(x) = m * x + k if x odd
         = x // 2 if x even
    also returns the coefficient function which governs the action of f
    on the coefficient a of a partition aZ + b and ignores the action of k.
    """
    def f(x):
        if even(x):
            return x >> 1
        else:
            return (m * x + k) >> 1
    
    return f

def inv_collatz_map(m: int, k: int):
    """
    Returns a function which gives the two branches of the inverse Collatz map for a given x.
    The first branch is always 2x (even case),
    and the second branch is (2x - k) / m if (2x - k) is divisible by m.

    Parameters:
    - m (int): An odd integer (coefficient of x in the odd branch).
    - k (int): An odd integer (constant added in the odd branch).

    Returns:
    - function that takes an integer and returns a tuple:
        Tuple containing the two possible values from the inverse map:
        * branch1: 2x (even case)
        * branch2: (2x - k) / m if divisible by m, otherwise None.

    Example:
    >>> canonical_inv = inv_collatz_map(3, 1)
    >>> canonical_inv(5)
    (10, 3)
    """

    def inv_map(x):
        # First branch (even case)
        branch1 = 2 * x
        
        # Second branch (odd case)
        numerator = 2 * x - k
        if numerator % m == 0:
            branch2 = numerator // m
        else:
            branch2 = None  # No valid inverse for the odd branch

        return branch1, branch2
    
    return inv_map


def collatz_function_mpz(m, k):
    """
    return a collatz like function of the form:
    f(x) = m * x + k if x odd
         = x // 2 if x even
    uses mpz faster operations
    """
    def f(x):
        if mpz_odd(x):
            return (m * x + k) >> 1        
        else:
            return x >> 1
    
    return f

def collatz_q_function(m, k):
    """
    Extended build an extended collatz function for rationals with odd denominator.

    Parameters:
    - x: mpq object representing the rational number p/q.
    - factor: mpq object for a change in the multipliciative value to another value other than three.

    Returns:
    - New rational number after applying the Collatz operation.
    """
    mpq = _gmpy2_mpq()

    def f_q(x):     
        half = mpq(1, 2)
        
        # Apply the Collatz-like rule
        if mpz_even(x.numerator):
            return x * half
        else:
            return (m * x + k) * half
    return f_q
    
def collatz_coeff_function(m, k):
    def f_coeff(a_coeff, b_value):
        if even(b_value):
            return a_coeff >> 1
        else:
            return (m * a_coeff) >> 1

    return f_coeff

def general_coll_map(d, m_vals, r_vals):
    """
    Generates a function T(x) for a generalized 3x+1 mapping.
    
    Parameters:
    d (int): Modulus value.
    m_vals (list of int): List of multipliers m_i for each i mod d.
    r_vals (list of int): List of corresponding values r_i for each i mod d.
    
    Returns:
    function: A function T(x) which maps x based on the provided m_vals and r_vals.
    """
    
    # Check if m_vals and r_vals are of length d
    if len(m_vals) != d or len(r_vals) != d:
        raise ValueError("The lengths of m_vals and r_vals must both be equal to d.")
    
    # Check if all multipliers are relatively prime to d
    if not are_relatively_prime(m_vals, d):
        raise ValueError("Multipliers m_vals are not relatively prime to d.")
    
    # Check that r_i = i * m_i (mod d)
    for i in range(d):
        if r_vals[i] % d != (i * m_vals[i]) % d:
            raise ValueError(f"r_vals[{i}] does not satisfy r_i = i * m_i (mod d)")
    
    # Define the function T(x)
    def T(x):
        i = x % d
        return (m_vals[i] * x - r_vals[i]) // d
    
    return T

def generate_iterates(f, x, n):
    """
    Generate iterates of a function f, starting from an initial value x, for n iterations.
    If a cycle is detected (a repeated value is found), the iteration stops early, returning
    the list of iterates up to the first repeat inclusive, and a flag indicating a cycle was found.
    
    Args:
    f (function): A function that takes a single argument and returns a value.
    x (int/float): The initial value to start iterating from.
    n (int): The maximum number of iterations to perform.
    
    Returns:
    tuple: A pair where the first element is the list of iterates, and the second element is a
           boolean indicating whether a cycle was detected.
    """
    iterates = []
    seen = set()
    
    for i in range(n + 1):
        if x in seen:
            return iterates, True  # Cycle detected, return current result and True
        seen.add(x)
        iterates.append(x)
        x = f(x)
        
    return iterates, False  # No cycle detected, return full list of iterates and False

def generate_iterates_np(f, x, n):
    """
    Generate iterates of a function f using numpy arrays, starting from an initial value x,
    for n iterations. Detects and returns any cycles found within the iterations.
    
    Args:
        f (function): A function that takes a single argument and returns a value.
        x (int/float): The initial value to start iterating from.
        n (int): The maximum number of iterations to perform.
    
    Returns:
        tuple: A pair of numpy arrays. The first array contains all iterates, and the second
               array contains the cyclic part of the iterates, if any.
    """
    iterates = np.empty(n + 1, dtype=object)  # Preallocate space for efficiency
    iterates[0] = x
    seen = {x: 0}  # Use a dict to map seen values to their indices
    
    for i in range(1, n + 1):
        x = f(x)
        if x in seen:
            cycle_start = seen[x]
            return iterates[:i], iterates[cycle_start:i]  # Return up to i, and the cycle
        seen[x] = i
        if i < n + 1:
            iterates[i] = x
            
    return iterates, np.array([])  # No cycle detected, return all iterates and an empty array for cycle


def c3_1_mpz(x):
    """ the normal collatz function with speed ups """
    if mpz_odd(x):
        return (x + (x << 1) + 1) >> 1
    else:
        return x >> 1

# the backbone function of the collatz problem. defined only on odds.
def coll1(x):
    return 3 * x + 1

# alternate definition using / 2:
def coll2(x):
    if odd(x):
        return (x + (x << 1) + 1) >> 1
    else:
        return x >> 1

def collinv2(x):
    assert ColInt.isgreen(x)
    return (2 * x - 1) // 3

# associated function, apply coll1 n times.
def colln(a, n):
    v = a
    while n > 0:
        v = 3 * v + 1
        n -= 1
    return v

# The collatz function. Defined only on odd values of x. Reduces even values by repeated division by 2. If count is True, then the number of divisions by 2 is also returned-- call this the 2-divisor of collf(x)
def collf(x, count=False):
    if x == 1:
        if count:
            return x, 0
        else:
            return x
    if even(x):
        raise ValueError("Collf only defined for odd values of x")
    else:
        x, c = div2(coll1(x), count=True)
        if count:
            return x, c
        else: 
            return x

# collfe(x) collatz function including even valued results:
    
def collf_e(x):
    if odd(x):
        return coll1(x)
    else:
        return x // 2

    
# The nth collatz function. Applying the collatz function n times.
def collfn(x, n, div=False):
    dv = []
    while n > 0:
        x, c = collf(x, count=True)
        dv += [c]
        n -= 1
    if div:
        return x, dv
    else:
        return x


# collfn_e(x): same as collfn, operate on evens also:

def collfn_e(x, n):
    sequence = [x]
    for _ in range(n):
        x = collf_e(x)
        sequence.append(x)
    return sequence


def collseq(x, n=-1, count=False, evens=False):
    """
    collseq(x, n) calculate n steps of the collatz sequence of x 
    (odds only, unless evens are specified). n specifies the number of odds. 
    if n is not specified then full sequence is calculated. 
    if count is True then even divisions are tracked and returned in a separte array.
    """

    seq = [x]
    div = []
    while (n > 0 or n < 0) and (x > 1):
        if evens:
            x = collf_e(x)
            seq.append(x)
        else:
            x, c = collf(x, count=True)
            seq.append(x)
            div += [c]
            n -= 1
    if count:
        return seq, div
    else:
        return seq

def collseq2(x, n=-1):
    """
    collseq2(x, n) calculate n steps of the collatz sequence of x 
    using the map coll2: (3x+1)//2. 
    n specifies the number of iterations 
    if n is not specified then full sequence is calculated until a repeated value is found.
    """
    seq = [x]
    while (n > 0 or n < 0):
        if odd(x):
            x = coll2(x)
        else:
            x = x // 2

        if x in seq:
            return seq
            
        seq.append(x)
        n -= 1
    
    return seq


# rev_coll(x) calculate a sequence that leads to x, choosing 3x + 1 branch when possible
def rev_coll(x, n):
    s = [x]
    #oddOK = isEven(x) # after an odd there must be an even.
    oddOK = True #allow two odds for start
    for i in range(n):
        if tri(x): break
        if  (x % 3 == 1) & oddOK:
            x = (x - 1) // 3
            oddOK = False
        else:
            x = 2 * x
            oddOK = True
        s += [x]
    return s
        
# return the longest traversal of rev_coll tree as a list
def rev_coll_longest(x, n):
    return rev_coll_l_h(x, n, 0)
    
# helper function    
def rev_coll_l_h(x, n, d):
    p = [(d, x)]
    
    if n == 1:
        return p, d
    
    if tri(x):
        return p, d  # redundant to add more to tree, as only multiples of 2 are added.
    
    if odd(x):  # odd can only be followed by even.     
        t, c = rev_coll_l_h(2 * x, n-1, d+1)
        return p + t, c 
        
    else:  # even
        t1, c1 = rev_coll_l_h(2 * x, n-1, d+1) # even branch
        c2 = 0 # no exploration of odd branch which is counted by c2
        
        if tri(x-1):
            t2, c2 = rev_coll_l_h((x-1) // 3, n-1, d+1)  # odd branch
    
        if c1 > c2:  # keep only the longer branch, or odd branch if same length
            return p + t1, c1
        else: 
            return p + t2, c2


def coll_tree_ext(x):
    """
    Find the next three extensions of x in the collatz tree as a triple.
    If x is red then there is no extension, so None is returned.
    """

    if odd(x):
        if ColInt.isred(x):
            return None
        elif ColInt.iswhite(x): 
            start = x 
        else:  # x is therefore black:
            start = 2 * x  # shift 2 so there is an inverse
    else:  # x even
        if ColInt.isblue(x):
            start = 2 * x # shift 2 so there is an inverse
            
    return (collinv2(x), collinv2(x*4), collinv2(x*16))
    
        
# by3(x) multiply x by three and print binary
# p1(x) add one to x print binary
def by3(x):
    b3x = binp(3 * x)
    bx = binp(x)
    pad = len(b3x) - len(bx)
    print('0' * pad + bx)
    print(b3x)
    
def by3n(x, n):
    res = [binp(x)]
    for i in range(1,n):
        p = 3 * x
        bp = binp(p)
        bx = binp(x)
        pad = len(bp) - len(bx)
        for i, r in enumerate(res):
            res[i] = ('0' * pad) + res[i]
        res += [bp]
        x = p   # set x to be 3x
    for r in res:
        print(r)
    
    
def p1(x):
    b = bin(x + 1)
    print (b)
    
# print collatz sequence as binary numbers. 
def collatz_bin_print(x):
    """
    Print the Collatz sequence as binary numbers with proper formatting.

    Parameters:
        x (int): The starting number for the Collatz sequence.

    Returns:
        numpy.array: The Collatz sequence as a numpy array of integers.
    """
    seq = collseq(x)
    max_x = max(seq)
    max_x_length = len(bin(max_x)) + len(str(len(seq)))
    Table = _rich_table()
    
    table = Table(title="Collatz Sequence as Binary")
    table.add_column("Step", justify="right", style="cyan")
    table.add_column("Binary Number", justify="left", style="green")
    
    for i, num in enumerate(seq):
        binary = binp(num)
        step = f"{i}:"
        padding = " " * (max_x_length - len(binary) - len(step))
        table.add_row(f"{step}{padding}", binary)
    
    print(table)

    
## collatz_bin_long (as above but print longer calcs)
def collatz_bin_long(x, p):
    mx = x
    zl = [0]
    zc = 0
    seq = [x]
    while x > 1:
        if x % 2 == 0:
            x, c = div2(x)
            seq += [x]
            zc += c
            zl += [zc]
        else:
            x1 = 3 * x
            x = x1 + 1
            seq += [x1]
            zl += [zc]
            if x > mx:
                mx = x 
            #    zm = zc

    sl = len(seq)  # need to offset by the spacing for the iteration numbers
    if p == 0:
        mx_l = len(bin(mx)) + len(str(sl)) + zc
    else:
        mx_l = len(bin(mx)) + len(str(sl))

    # inp = ''
    for i, x in enumerate(seq):
         #if (i + 1) % 59 == 0:
            # we have printed 60 lines
         #   inp = input() # so pause for user input
         #if inp == 'q':
         #   break
        wait(0.15)
        b = bin(x)
  #      t = base3(x) for base 3 
        l = len(b)
        n = str(i) + ':'
   #     z = zl[i] * ' '
        if p == 0:
            offset = ' ' * (mx_l - l - len(n) - zl[i] + 2 )
        else:
            offset = ' ' * (mx_l - l - len(n) + 2 ) # without zero spacing

        print(n, offset, b[2:])  
  #  return np.array(seq) not needed to return

## collatz_next_bin
def collatz_next_bin(x):
    x = int(x, 2)
    s = [x, 2*x, 0, 0, 0]
    o = 10
    #while x % 2 == 0:
    #    x //= 2
    s[2] = 3*x
    s[3] = s[2] + 1
    s[4] = s[3]
    c = 0
    while s[4] % 2 == 0:
        s[4] = s[4] // 2
        c += 1
    b = lmap(bin, s)
    l = lmap(len, b)  
    d1 = l[2]-l[1]+1  
    d2 = l[3]-l[1]+1 
    offset = [o, o-1, o-d1, o-d2, o-d2]
    for i, x in enumerate(s):
        b = bin(x)[2:]
        print(' ' * offset[i], b)
        
## sampled collatz sequence for very long sequences
def collatz_sample(x, freq):
    seq=[x]
    count = 1
    while x > 1:
        if x%2 == 0:
            x //= 2
        else:
            x = 3*x+1
        if count % freq == 0:
            seq += [x]
        count += 1
    return np.array(seq)

# for long collatz sequences, just calculate the length, max vaule, and index of max value.
# return as atuple (length, xmax, max_index)
def collatz_len_max(x):
    length = 1
    xmax = x
    max_index = 0
    while x>1:
        if x%2 == 0:
            x //= 2
        else:
            x = 3*x+1
        if x>xmax:
            xmax = x
            max_index = length - 1
        length += 1
    return (length, xmax, max_index)

## test a number x for collatz termination runtime is number of iterations,
def collatz_term_test(x, print_interval, runtime):
     count = 0
     xmax = x
     while x>1:
         count += 1
         if x%2 == 0:
             x //= 2
         else:
             x = 3*x+1
         if x > xmax:
             xmax = x
         if count % print_interval == 0:
             print(count,': x order =', mt.log(x), 'xmax order = ', mt.log(xmax))
         if count > runtime:
             print('runtime terminated.')
             break
     print('stoptime =', count,'x =', int(x), 'xmax = ', int(xmax))


# collatz_map(seq) map collatz function onto a sequence, also applying f to each result.
def collatz_f_map(f, seq):
    return list(map(lambda x: amap(f, collatz(x)), seq))

def collatz_f_map_sample(f, seq, freq):
    return list(map(lambda x: amap(f, collatz_sample(x, freq)), seq))

# find the longest collatz sequences between x and y.
def find_longest(x,y):
    x_max = []
    l_max = 0
    while x <= y:
        seq = collatz(x)
        l = len(seq)
        if l == l_max:
            x_max += [x]
        if l > l_max:
            l_max = l
            x_max = [x]
        x += 1
    return x_max            
    
# collatz_long_explore(lo, hi) explore longest sequences in binary form, at each binary interval 
# between 2**lo and 2**hi
def collatz_long_explore(lo, hi):
    x = lo
    y = hi
    r = []
    while x <= y:
        x_l = 2**x          # smallest binary number with x ddigits
        x_h = 2**(x+1) - 1  # largest binary number with x digits
        x_r = find_longest(x_l, x_h)
        r += [x_r]
        x += 1
    return r
    
# find_longest
#find longest collatz sequence from a sequence set of integers
def find_collatz_longest(seq):
    max_len = 0
    s_longest = []
    for x in seq:
        s = collatz(x)
        l = len(s)
        if l > max_len:
            s_longest = s
            max_len = l
    #print ('max=', max_len)
    return s_longest

# do the same thing as the last function but calculate the average length of the
#sequences. Prints out the maximum length, the mean, the x value that generated 
#the longest and the ratio of the starting number with the highest value of that 
#sequence. returns the x value with longest sequence.
def rand_avg_length(low, high, n):
    x_seq = []
    l_seq = []
    while n>0:
        x = rand.randint(low,high)
        seq = collatz(x)
        l = len(seq)
        x_seq += [x]
        l_seq += [l]
        n -= 1
    m = max(l_seq)
    x_longest = x_seq[l_seq.index(m)]
    print ('max legnth =', m)
    print ('mean=', np.mean(l_seq))
    print ('x_longest =', x_longest )
    print ('x_max/x ratio =', max(collatz(x_longest))/x_longest)
    return x_longest

# generate a set of the maximal lengths of collatz sequences by rand selection over a sequence of 
# values of the lengths of the input binary strings. rand sample is size n.
def maximal_collatz_set(seq, n):
    mx = []
    for x in seq:
        r = rand_seq_set(2**x, 2**(x+1), n)
        s = find_collatz_longest(r)
        mx += [s]
    return mx
        
# convert a sequence to binary
def bin_seq(x):
    return lmap(lambda y: bin(y)[2:], x)
    
# generate a rand set of n collatz sequences 
#generated by rand choice between high and low values   
def rand_seq_set(low, high, n):
    seq = []
    while n > 0:
        x = rand.randint(low, high)
        seq += [x]
        n -= 1
    return seq

def rand_collatz_set(low, high ,n):
    s = rand_seq_set(low, high, n)
    seq = amap(collatz, s)
    return seq

# iterated_seq_set(low, high) generate a set of collatz sequences between
# low and high 
def iterated_seq_set(low, high):
    all_seq = []
    for x in range(low,high):
        seq = collatz(x)
        all_seq += [seq]
    return all_seq

# rand_max_seq_set
#generate a rand set of m maximal length collatz sequences in range low, high
#using rand_find_longest n
# def rand_max_seq_set(low, high, n, m):
#     if m <= 0:
#         return []
#     else:
#         return [find_longest(low, high, n)] + rand_max_seq_set(low, high, n, m-1)
        
        
# rand sequence generators
# generate a sequence of rand numbers where numbers increase by a base raised sequential powers
# in a given range r
def rand_power_seq(base, r):
    s = []
    for i in r:
       x = rand.randint(base**i, base**(i+1))
       s += [x]
    return s
            
# save a sequence to a file 1 number per line, indexed in CSV form
def save_seq(seq, filename):
    l = len(seq)
    i = 0
    with open(filename,'w') as f:
    	while i<l:
            line = str(i) + ',' + str(seq[i])
            f.write(str(line))
            print(line)
            i += 1

# save a set of sequences to cvs form. 
#Each row is a sequence        
def save_seq_set(seq_set, filename):
    n = len(seq_set)
    i = 0
    with open(filename,'w') as f:
        while i<n:
            s = seq_set[i]
            line = str(s)
            line = line[1:len(line)-1] + '\n'
            f.write(line)
            print(line)
            i += 1        
                        
                        
# plotting a set of numerical sequences                     
def seq_plot(seq_set, colorlist):
    plt = _matplotlib_pyplot()
    fig, ax = plt.subplots()
    color_count = len(colorlist)
    for i in range(len(seq_set)):
        s = np.array(seq_set[i])
        x = np.array(range(len(s)))
        ax.plot(x, s, label=str(i), marker='.', color=colorlist[i % color_count])
        
# tailn(lst,n): nth tail of a list
def tailn(lst, n):
    l = len(lst)
    if l < n:
        return lst
    else:
        return lst[l-n:l]
