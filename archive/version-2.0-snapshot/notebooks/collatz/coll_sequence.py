#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Jul 22 09:45:44 2023

MIT License. See license file.

@author: Aaron Solomon

Binary odd/even Sequence functions 
"""

import random
import numpy as np
from collatz.math_utils import binp, even, even_frac
from itertools import combinations
from collections import Counter

import platform
import sys
if platform.system() == 'Darwin':  # macOS
    try:
        from gmpy2 import mpz
        # gmpy2 available, can use gmpy2 specific funcrtions
    
    except ImportError:
        print("gmpy2 not installed, falling back to alternative implementations.")
        # Implement or import alternative functions
else:
    # Non-macOS platform, assuming iPad or others
    # Implement or import alternative functions
    print("gmpy2 not available.")
    
def f_image(f, s):
    """
    The image of f on s.
    returns list f applied element-wise to s.
    """
    return [f(x) for x in s]

def f_image_mpz(f, s):
    """
    The image of f on s.
    
    expects f to operate on mpz, s to be list of mpz
    returns list of mpz.
    """
    return [f(x) for x in s]
    
def f_image_array(f, a):
    """
    Apply the function f element-wise to array a.
    """
    v_f = np.vectorize(f)
    return v_f(a)

def parity_seq(seq):
    """
    The parity sequence derived from sequence of integers in list form. Gives the parity of each element of seq.
    """
    return [0 if even(x) else 1 for x in seq]

def parity_seq_mpz(seq):
    """
    The parity sequence derived from sequence of integers in list form. Gives the parity of each element of seq.
    expects integers are mpz
    """
    return [1 if x.bit_test(0) else 0 for x in seq]

def parity_seq_frac(seq):
    """
    The parity sequence derived from sequence of Fractions in list form. Gives the fractional parity of each element of seq.
    """
    return [0 if even_frac(x) else 1 for x in seq]

def one_ratio(b):
    """
    for a parity sequence b, the fraction of 1's in the sequence:
    sum(b)/len(b)
    """
    return sum(b)/len(b)

def int_seq_parity_ratio(s):
    """
    for an integer sequence s, calculate the parity sequence, then fraction of 1's in the parity sequence:
    sum(b)/len(b) where b = parity_seq(s)
    """
    b = parity_seq(s)
    return sum(b)/len(b)

def seq_one_ratio_mpz(seq):
    return one_ratio(parity_seq_mpz(seq))

def repeat_map(init, f, n):
    """
    Apply f repeatedly n times, starting with init. 
    Return the accumulated result as a numpy array.
    """
    init = np.asarray(init)  # Ensure init is a NumPy array
    v = np.zeros((n, len(init)))
    v[0] = init
    
    for i in range(1, n):
        for j in range(len(init)):
            v[i, j] = f(v[i - 1, j])
    
    return v

def seq_count_sort(seq):
    """
    Sorts and counts elements in a sequence (typically parity ratios or 1-ratios) by increasing order of ratio

    Parameters:
    List: ratios: unsorted ratio sequence

    Returns:
    List[Tuple[float, int]]: Sorted list of (ratio, count) pairs.
    """
    seq_count = Counter(seq)
    return sorted(seq_count.items(), key=lambda x: (x[0], -x[1]))

def generate_parity_seqs(start, transform, iterations, use_mpz=True):
    """
    Apply a collatz-like parity function to a starting iterable sequence for a given number of iterations
    and collate the parity results, always returning the parity sequences and the final evaluated sequence.
    This function expects to work with mpz integers, and the transform function should also take type mpz.

    Args:
    start (Iterable): The starting sequence, can be a range, list, or any iterable of integers.
    transform (Callable): The transformation function to apply to the sequence.
    iterations (int): The number of times to apply the transformation.
    use_mpz (bool, optional): Flag to set whether mpz type ints will be used. This is the default.

    Returns:
    Tuple[List[List[int]], List[mpz]]: A tuple of the parity sequences and the final sequence.
    """

    if use_mpz:
        current_values = [mpz(x) for x in start]
    else:
        current_values = [x for x in start]
    parity_sequences = []

    if use_mpz:
        for _ in range(iterations):
            parity_sequence = parity_seq_mpz(current_values)        
            parity_sequences.append(parity_sequence)        
            current_values = f_image_mpz(transform, current_values)
    else:
        for _ in range(iterations):
            parity_sequence = parity_seq(current_values)        
            parity_sequences.append(parity_sequence)        
            current_values = f_image(transform, current_values)

    return parity_sequences, current_values
    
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

def str_to_array(bin_str):
    """
    Convert a binary string to its equivalent NumPy array representation.
    
    Args:
    - bin_str (str): The binary string to convert, e.g., '1010101111'.
    
    Returns:
    - np.array: The NumPy array containing the bits from the string.
    """
    # Use list comprehension to convert each character to an integer
    # and then convert the list to a NumPy array
    return np.array([int(bit) for bit in bin_str], dtype=int)

def array_to_str(arr):
    """
    Convert a NumPy array (or arrays in a 2D array) to its equivalent binary string representation.

    Args:
    - arr (np.array): The NumPy array to convert. Can be 1D or 2D.

    Returns:
    - str or List[str]: The binary string representation of the array. If the input is 2D, returns a list of strings.
    """
    if arr.ndim == 1:
        # Convert 1D array to string
        return ''.join(str(bit) for bit in arr)
    elif arr.ndim == 2:
        # Convert each row in 2D array to string and return list of strings
        return [''.join(str(bit) for bit in row) for row in arr]
    else:
        raise ValueError("Input array must be 1D or 2D")

def int_to_nparray(int_val, n):
    """
    Convert an integer to its binary representation as a NumPy array.
    
    Parameters:
    - int_val (int): Integer to convert.
    - n (int): Length of the binary sequence.
    
    Returns:
    - np.array: Binary sequence as a NumPy array.
    """
    bin_array = np.zeros(n, dtype=int)
    for i in range(n-1, -1, -1):
        bin_array[i] = int_val & 1
        int_val >>= 1
    return bin_array

def random_binary(n, u):
    """
    Generate a random binary list with n places and u 1's.
    
    Parameters:
    - n (int): The total number of places in the binary string.
    - u (int): The number of 1's in the binary string.
    
    Returns:
    - list: A random binary list of length n with u 1's.
    """
    # Create a list with u 1's and (n-u) 0's
    template = [1] * u + [0] * (n - u)
    
    # Shuffle the list randomly
    random.shuffle(template)
    
    return template

def generate_sequences(n, k):
    """
    Generates all binary sequences of length n with k ones.
    
    :param n: Length of the sequence.
    :param k: Number of ones in the sequence.
    :return: List of all binary sequences of length n with k ones.
    """
    result = []
    
    def backtrack(start, sequence, ones_left):
        # Base case: if no more ones to place, add the sequence to the result
        if ones_left == 0:
            binary_string = ''.join(sequence)
            result.append(int(binary_string, 2))
            return
        
        # Place a 1 in each position and recurse
        for i in range(start, n):
            sequence[i] = '1'
            backtrack(i + 1, sequence, ones_left - 1)
            sequence[i] = '0'  # backtrack

    # Initialize sequence with all zeros
    sequence = ['0'] * n
    backtrack(0, sequence, k)

    return result

def generate_unique_sequences(n, u):
    """
    Generate all unique binary sequences of length n with u number of 1's, up to cyclic permutation.
    
    Args:
    - n (int): Length of the sequence.
    - u (int): Number of 1's in the sequence.
    
    Returns:
    - dict: A dictionary with integer representation as keys and the canonical bit sequence as values.
            The dictionary is sorted based on the integer representation.
    """
    unique_sequences = {}

    if u == 0:  # handle the trivial case
        return {0: np.zeros(n)}
    
    for m in range(1, u + 1):
        # Initialize sequence with contiguous 1's
        initial_seq = [1] * m + [0] * (n - m)
        remaining_ones = u - m
        
        # Generate combination indices for remaining 1's, avoiding adjacent and last position
        available_positions = list(range(m + 1, n - 1))
        for comb in combinations(available_positions, remaining_ones):
            seq = initial_seq.copy()
            for idx in comb:
                seq[idx] = 1
                
            # Convert to canonical form
            canonical_int, canonical_seq = to_canonical(np.array(seq))
            
            # Check for uniqueness and store
            unique_sequences[canonical_int] = canonical_seq
    
    # Sort dictionary by integer representation
    sorted_unique_sequences = {k: unique_sequences[k] for k in sorted(unique_sequences)}
    
    return sorted_unique_sequences

def cyclic_shift(seq, shift):
    """Perform a rightward cyclic shift on a sequence."""
    n = len(seq)
    return seq[-shift % n:] + seq[:-shift % n]

def find_shift(seq1, seq2):
    """
    Find the minimum rightward cyclic shift of seq2 to match seq1.

    Parameters:
    seq1 (list): The first binary sequence.
    seq2 (list): The second binary sequence to be shifted.

    Returns:
    int or None: The number of shifts required to match seq1, or None if no match is found.
    """
    if len(seq1) != len(seq2):
        return None

    for shifts in range(len(seq1)):
        if cyclic_shift(seq2, shifts) == seq1:
            return shifts

    return None
    
def find_repeat_seq(sequence):
    """
    Finds the repeating prefix in a sequence, allowing for incomplete termination.
    (Exact match not required)

    Args:
    sequence (list): A list representing the sequence.

    Returns:
    list: The repeating prefix if found, otherwise an empty list.
    """

    n = len(sequence)
    for i in range(1, n // 2 + 1):  # Check prefixes up to half the length of the sequence
        prefix = sequence[:i]
        j = i
        while j < n:
            if sequence[j:j + i] != prefix and sequence[j:n] != prefix[:n - j]:
                break
            j += i
        if j >= n or sequence[j:n] == prefix[:n - j]:
            return prefix  # A repeating prefix was found or the sequence ends with the start of the prefix

    return []  # No repeating prefix found

def find_repeat_array(seq):
    """
    Find a repeated subsequence in a binary sequence in np array form
    must be an exact match
    
    Parameters:
    - S (array like): The sequence as an np array
    
    Returns:
    - a tuple: array, {True, False}: The repeated subsequence (may be empty) and True or False depending on whether there is a non-empty subsequence.
    """
    n = len(seq)
    
    # Step 1: Find divisors of n < n//2
    divisors = [d for d in range(1, n // 2 + 1) if n % d == 0]
    
    # Step 2 and 3: Pattern extraction and string matching
    for d in divisors:
        prefix = seq[:d]
        k = n // d
        if np.array_equal(seq, np.tile(prefix, k)):
            return prefix, True
    
    return np.array([]), False

def to_canonical(bin_array):
    """
    Convert a binary sequence to its canonical form while preserving leading zeros.
    
    Args:
    - bit_array (array): A numpy containing the bits of the sequence.
    
    Returns:
    - tuple: The canonical form of the sequence as a tuple (integer_representation, canonical_bit_sequence).
    """
    n = len(bin_array)

    seq_int = 0
    for bit in bin_array:
        seq_int = (seq_int << 1) | int(bit)

    canonical_int = 0
    mask = (1 << n) - 1  # Mask to preserve length and leading zeros
    
    for i in range(n):
        # Rotate the sequence one bit to the left
        rotated_int = ((seq_int << i) | (seq_int >> (n - i))) & mask
        
        # Update the canonical form if this rotated sequence is lexicographically larger
        if rotated_int > canonical_int:
            canonical_int = rotated_int
    

    canonical_array = int_to_nparray(canonical_int, n)

    return (canonical_int, canonical_array)


