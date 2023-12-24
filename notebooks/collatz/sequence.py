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
from collatz.utilities import binp
#from collatz.fractions import 

def bin_sequence_to_str(seq):
    return "".join(map(str, seq))

def int_to_bin_sequence(x):
    bin_string = binp(x)
    return [int(bit) for bit in bin_string]


def str_to_nparray(bin_str):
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

def find_repeat_seq(sequence):
    """
    Finds the repeating prefix in a binary sequence, allowing for incomplete termination.
    (Exact match not required)

    Args:
    sequence (list): A list of integers (0 or 1) representing the binary sequence.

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
    - S (array like): The binary sequence as an np array
    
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


