#!/usr/bin/env python3
# -*- coding: utf-8 -*
"""
Created on Sun Aug 15 17:34:03 2021
Python 3 definitions for 3x-1 problem and sequencing
@author: phapman
"""
#Python 3 definitions for 3x-1 problem and sequencing

from collatz.math_utils import even, odd, tri, binp, div2, mpz_odd, mpz_even
from collatz.coll_utils import wait, lmap, amap
from collatz.colorint import ColInt
import random as rand
import collatz.ctree
import colorsys as cs
import numpy as np
import math as mt
import platform
import sys
if platform.system() == 'Darwin':  # macOS
    try:
        from gmpy2 import mpq
        # gmpy2 available, can use gmpy2 specific funcrtions
    
    except ImportError:
        print("gmpy2 not installed, falling back to alternative implementations.")
        # Implement or import alternative functions
else:
    # Non-macOS platform, assuming iPad or others
    # Implement or import alternative functions
    print("gmpy2 not available.")
import matplotlib.pyplot as plt
from rich.table import Table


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

#%% The collatz function. Defined only on odd values of x. Reduces even values by repeated division by 2. If count is True, then the number of divisions by 2 is also returned-- call this the 2-divisor of collf(x)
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

#%% collfe(x) collatz function including even valued results:
    
def collf_e(x):
    if odd(x):
        return coll1(x)
    else:
        return x // 2

    
#%% The nth collatz function. Applying the collatz function n times.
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


#%% collfn_e(x): same as collfn, operate on evens also:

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


#%%rev_coll(x) calculate a sequence that leads to x, choosing 3x + 1 branch when possible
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
    
        
#%% by3(x) multiply x by three and print binary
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
    
#%% print collatz sequence as binary numbers. 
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
    
    table = Table(title="Collatz Sequence as Binary")
    table.add_column("Step", justify="right", style="cyan")
    table.add_column("Binary Number", justify="left", style="green")
    
    for i, num in enumerate(seq):
        binary = binp(num)
        step = f"{i}:"
        padding = " " * (max_x_length - len(binary) - len(step))
        table.add_row(f"{step}{padding}", binary)
    
    print(table)

    
#%% collatz_bin_long (as above but print longer calcs)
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

#%% collatz_next_bin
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
        
#%% sampled collatz sequence for very long sequences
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

#%% for long collatz sequences, just calculate the length, max vaule, and index of max value.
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

#%% test a number x for collatz termination runtime is number of iterations,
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


#%% collatz_map(seq) map collatz function onto a sequence, also applying f to each result.
def collatz_f_map(f, seq):
    return list(map(lambda x: amap(f, collatz(x)), seq))

def collatz_f_map_sample(f, seq, freq):
    return list(map(lambda x: amap(f, collatz_sample(x, freq)), seq))

#%% find the longest collatz sequences between x and y.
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
    
#%% collatz_long_explore(lo, hi) explore longest sequences in binary form, at each binary interval 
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
    
#%% find_longest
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

#%% do the same thing as the last function but calculate the average length of the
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

#%% generate a set of the maximal lengths of collatz sequences by rand selection over a sequence of 
# values of the lengths of the input binary strings. rand sample is size n.
def maximal_collatz_set(seq, n):
    mx = []
    for x in seq:
        r = rand_seq_set(2**x, 2**(x+1), n)
        s = find_collatz_longest(r)
        mx += [s]
    return mx
        
#%% convert a sequence to binary
def bin_seq(x):
    return lmap(lambda y: bin(y)[2:], x)
    
#%% generate a rand set of n collatz sequences 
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

#%% iterated_seq_set(low, high) generate a set of collatz sequences between
# low and high 
def iterated_seq_set(low, high):
    all_seq = []
    for x in range(low,high):
        seq = collatz(x)
        all_seq += [seq]
    return all_seq


 	
#%% rand_max_seq_set
#generate a rand set of m maximal length collatz sequences in range low, high
#using rand_find_longest n
# def rand_max_seq_set(low, high, n, m):
#     if m <= 0:
#         return []
#     else:
#         return [find_longest(low, high, n)] + rand_max_seq_set(low, high, n, m-1)
        
        
#%% rand sequence generators
# generate a sequence of rand numbers where numbers increase by a base raised sequential powers
# in a given range r
def rand_power_seq(base, r):
    s = []
    for i in r:
       x = rand.randint(base**i, base**(i+1))
       s += [x]
    return s
            
#%% save a sequence to a file 1 number per line, indexed in CSV form
def save_seq(seq, filename):
    l = len(seq)
    i = 0
    with open(filename,'w') as f:
    	while i<l:
            line = str(i) + ',' + str(seq[i])
            f.write(str(line))
            print(line)
            i += 1

#%% save a set of sequences to cvs form. 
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
                        
                        
#%%   plotting a set of numerical sequences                     
def seq_plot(seq_set, colorlist):
    fig, ax = plt.subplots()
    color_count = len(colorlist)
    for i in range(len(seq_set)):
        s = np.array(seq_set[i])
        x = np.array(range(len(s)))
        ax.plot(x, s, label=str(i), marker='.', color=colorlist[i % color_count])
    

#%% plotting a set of numerical sequence using standard color palette ranging through
#   spectrum                 
def seq_plot_std(seq_set):
    fig, ax = plt.subplots()
    l = len(seq_set)
    cl = hue_color_gradient(l, 0.3, 0.8)
    for i in range(l):
        s = np.array(seq_set[i])
        
        x = np.array(range(len(s)))
        ax.plot(x, s, label=str(i), color=cl[i])  
        
#%% tailn(lst,n): nth tail of a list
def tailn(lst, n):
    l = len(lst)
    if l < n:
        return lst
    else:
        return lst[l-n:l]

        

#%% depricated stuff

#%% max_seq: Take a random starting point to generate collatz sequences, between 1 and 
#K, then take the max of that sequence, add one, and do it again with that as 
#the new starting number. Keep doing that n times. Return the starting values 
#of the sequences.    
# def max_seq(n,k):
#     seed = random.randint(1,k)
#     x = seed
#     x_seq = []
#     while n > 0:
#         seq = collatz(x)
#         x_seq += [x]
#         x = max(seq)+1
#         n -= 1
#     return x_seq
#%% 
# def iter1(n):
#     c_seq = []
#     while n > 0:
#         seed = rand.randint(1,100000)
#         print('seed=',seed)
#         x = seed
#         c = 0
#         l_seq = []
#         m_seq = []
#         x_seq = []
#         while True:
#             seq = collatz(x)
#             l = len(seq)
#             m = max(seq)
#             l_seq+=[l]
#             m_seq+=[m]
#             x_seq+=[x]
#             if l == 1:
#                 break
#             i = rand.randint(1,l-1)
#             x = seq[i]
#             c += 1
#         n -= 1
#         print('x', x_seq)
#         print('l:',l_seq)
#         print('m:', m_seq)      
#         c_seq += [c]
#     print('counts:', c_seq)
#%% recursive collatz
# def collatz(x):
#     if (x == 1):
#         return [x]
#     elif x%2 == 0:
#         return [x] + collatz(x // 2) 
#     else:
#         return [x] + collatz(3*x+1)
#%% graded_color_range(lo, hi, count)
#similar to greyscale_color_range, but generates all colors in sequence.
# #%% collatz_fast(x) same as above, but don't save results, just return length of series.
# # not really faster..
# def collatz_fast(x):
#     c = 0
#     x = collapse_bin(x)
#     while x > 1:   
#         x = 3 * x + 1 
#         while x % 2 == 0:                
#             x //= 2 
#         c += 1
#     return c

#%% coll_length_sort(lo, hi)
# sort collatz sequences by length data structure is a SortedDict
# each key is a length, and associated with it is i list by all the values which have 
# a collatz sequence of that length. 
# def coll_length_sort(lo, hi):
#     sd = SortedDict()
#     for x in range(lo, hi):
#         l = len(collseq(x))  #use odd collatz length as evens are simply recognized.
#         if l in sd:
#             sd[l]=sd[l]+[x]
#         else:
#             sd[l]=[x]
#     return sd
    
#%% coll_sd_print(sd)
# helper function to display result generated by coll_length_sort
# def coll_sd_print(sd):
#     for l in sd:
#         print(l)
#         for x in sd[l]:
#             if odd(x):
#                 print(x, ' ', binp(x))
#                 wait(0.15)

# #%% bin_graph(x)
# # display a number in binary as a sequence of black rectangles for 1s, white space for 0s
# # y is the y height of the plot
# def bin_graph(ax, x, y):
#     #fig, ax = plt.subplots()
#     b = binp(x)
#     for i, bit in enumerate(b):    
#         p1 = Point(i, y)
#         p2 = Point(i+1, y+1)
#         if bit == '0':
#             color = 'white'
#         else:
#             color = 'black'
#         plot_rectangle(ax, p1, p2, color)

#%% greyscale_color_range(lo, hi, count)
#lo is hex start value in form 'xx' and hi is end value in form 'yy'
#lo is converted to a color as '#xxxxxx' and hi as '#yyyyyy' (greyscales)
#count is number of colors to generate, evenly spaced between lo and hi
#starting with lo. (note that hi may not be included and hi is the brighter/lighter color)
#a list of hex colors as strings is returned
# def greyscale_color_range(lo, hi, count):
#     l = int(lo, 16)
#     h = int(hi, 16)
#     span = h-l
#     interval = span // count
#     colorlist = []
#     for i in range(l, h, interval):
#         if i < 16:
#             pattern = '0' + hex(i)[2:]
#         else:
#             pattern = hex(i)[2:]
#         colorlist += ['#'+ 3*pattern]
#     return colorlist

#%% plot_rectangle(ax, p1, p2, c)  
# # plot a rectangle with given color c on axes ax where p1 and p2 are opposite corner points 
# # of the rectangle
# def plot_rectangle(ax, p1, p2, c):
#     y = [p1.y, p1.y, p2.y, p2.y] # bottom,  bottom,  top,    top
#     x = [p1.x, p2.x, p2.x, p1.x] # left,    right,   right,  left 
#     ax.fill(x, y, color=c)
    
# #%% plot_color_seq(color_list)
# # plot a list of colors as horizontal color bars between [0,1] on x-axis
# def plot_color_seq(color_list):
#     fig, ax = plt.subplots()
#     for i, color in enumerate(color_list):    
#         p1 = Point(0, i)
#         p2 = Point(1, i+1)
#         plot_rectangle(ax, p1, p2, color)

# #
# def plot_bin(x):
#     b = binp(x)
#     for i, bit in enumerate(b):
#         print(i, bit)

# def graded_color_range(lo, hi, count):
#     l = int(lo, 16)
#     h = int(hi, 16)
#     span = h - l
#     interval = span // count
#     colorlist = []
#     for i in range(l, h, interval):
#         pattern = hex(i)[2:] # first two character of string are '0x'
#         p_len = len(pattern)
#         if p_len < 6:
#             pattern += '0'*(6 - p_len)
#         colorlist += ['#'+ pattern]   
#     return colorlist
# #%% hls_lin_color_seq(hue_scale, light_scale, sat_scale)
# # generate a sequence of colors using the hls model,
# # where hue, light and sat scales are linear scales.
# # Hue changes mostly slowly.
# # lightness next is gradually increased while saturation cycles most rapidly
# def hls_lin_color_seq(hue_scale, light_scale, sat_scale):
#     colorlist = []
#     hue = hue_scale.lin() 
#     light = light_scale.lin()
#     sat = sat_scale.lin()
#     for h in hue:
#         for l in light:
#             for s in sat:
#                 c = cs.hls_to_rgb(h,l,s)
#                 colorlist += [c] 
#     return colorlist
       
   
# #%% hue_color_gradient(l, s)
# def hue_color_gradient(n, l, s):
#     return hls_lin_color_seq(Scale(0, 1, n), Scale(l, l, 1), Scale(s, s, 1))

#%% collatz_ext_bin_print
# input is an integer can be of form 0b___
# def collatz_ext_bin_print(x):
#     tab = 10
#     while x % 2 == 0:
#         x //= 2  #remove any trailing zeros
#     while x > 1:
#         s = [x, 2*x, 0, 0, 0]    
#         s[2] = 3*x
#         s[3] = s[2] + 1
#         s[4] = s[3]
#         c = 0
#         while s[4] % 2 == 0:
#             s[4] = s[4] // 2
#         c += 1
#     b = lmap(bin, s)
#     l = lmap(len, b)  
#     d1 = l[2]-l[1]+1  
#     d2 = l[3]-l[1]+1 
#     offset = [tab, tab-1, tab-d1, -d2, o-d2]
#     for i, x in enumerate(s):
#         b = bin(x)[2:]
#         print(' ' * offset[i], b)

# #%% coll_bin_graph(x)
# def coll_bin_graph(x):
#     s = collseq(x)
#     fig, ax = plt.subplots()
#     for i, val in enumerate(s):
#         bin_graph(ax, val, i)