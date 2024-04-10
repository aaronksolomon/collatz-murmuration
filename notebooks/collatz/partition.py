#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Collatz Partition Module (partition.py)

Definition of the Coset clas. A Coset is an affine coset of the modular group Z/mZ, e.g. mZ + a

Available functions:
- Class Coset: takes two arguments,integers a, b to initialize.
    Methods:
        - __str__
        - __contains__ determines if an integer x is in this coset
        - __lt__ comparison operator
        - __eq__ equality operator
        - __sub__ subratcion
        - __add__ addition
        - pair: (a, b) as a tuple
        - parity: the parity of (a, b) as a tuple, with 0, 1 as parity values
        -
        
@author: Aaron Solomon / phapman
Created: Sunday 28 January 2024 17:20
License: MIT (see LICENSE.txt for details)
"""

from collatz.math_utils import odd, even, parity, parity2, log2
from collatz.functions import collatz_function
import re
import json
from pathlib import Path
from math import ceil
from sympy import symbols, Piecewise, Integer, Q, ask, Symbol, Eq


class Coset:
    def __init__(self, m, a):
        """
        Initialize a Coset instance representing the set mZ + a.

        :param m: The modulus of the coset.
        :param a: The element defining the specific coset of mZ.
        """
        self.m = m
        self.a = a

    def __str__(self):
        coeff = f"{self.m}" if self.m != 1 else ""
        coset = f"+{self.a}" if self.a != 0 else ""
        
        return f"{coeff}Z{coset}"
    
    def __contains__(self, x):
        """
        if x = an+b for some n then x is in this coset coset aZ + b
        """
        return x % self.m == self.a

    def __lt__(self, other):
        if self.m < other.m:
            return True
        elif self.m == other.m and self.a < other.a:
            return True
        else:
            return False

    def __eq__(self, other):
        return self.m == other.m and self.a == other.a

    def __add__(self, other):
        return Coset(self.m + other.m, self.a + other.a)

    def __sub__(self, other):
        return Coset(self.m - other.m, self.a - other.a)
                        
    @property
    def pair(self):
        return (self.m, self.a)
        
    @property
    def parity(self):
        """
        The parity of a coset S = mZ + a is defined by the parity of a.
        Even though the parity of the elements of this coset is not well-defined when m is odd,
        we use the case when m is even to define the parity. In that case, the elements of S
        will have parity corresponding to the parity of a.
        """
        return parity(self.a)
        
    @property
    def tau_list(self):
        assert(self.is_L1()) # tau sets only defined for a = parity 1.
        tau = []
        a = self.m
        b = self.a
        
        while(b not in tau):
            tau.append(b)
            if even(b):
                b = b // 2
            else:
                b = (a + b) // 2
        
        return tau
        
    @staticmethod
    def all_cosets(a):  # including the identity coset
        return [Coset(a, 0)] + [Coset(a, b) for b in range(1, a) if b % a != 0]

    def is_L0(self):
        """
        Checks if the coset parity is in P_{2, L0}, meaning m is even.
        This subgroup corresponds to {(0, 0), (0, 1)} in Z/2Z x Z/2Z.

        :return: bool
        """
        return even(self.m)

    def is_L1(self):
        """
        Checks if the coset parity is in P_{2, L1}, meaning m is odd.
        
        :return: bool
        """
        return odd(self.m)
        
    def q_index(self, x):
        """
        finds the quotient of x in (m, a), that is the q such x = a * q + b
        """
        if x not in self:
          raise ValueError(f"quotient not defined. {x} not in {self}")
        return x // self.m
        
    def eval(self, n): 
        """ 
        evaluate the coset at a given n value: returns an + b
        """
        return self.m * n + self.a 

    def split_Sn(self):
        """
        Transforms the coset according to the Sn function.
        Sn(a, b) = (2a, b)

        :return: Coset
        """
        return Coset(2 * self.m, self.a)

    def split_Sr(self):
        """
        Transforms the coset according to the Sr function.
        Sr(a, b) = (2a, a + b)

        :return: Coset
        """
        return Coset(2 * self.m, self.m + self.a)
    
    def split_transform(self):
        """
        Splits the coset (a, b) into two new cosets following the transformation rules:
        - Sn(a, b) = (2a, b), corresponding to Zn
        - Sr(a, b) = (2a, a + b), corresponding to Zr
        
        This splitting is done when 'a' is odd, as there is no well-defined parity for Z(a, b). The coset
        is split into two new cosets, each with well-defined parity, using the Sn and Sr transformations.
        
        :return: A tuple of two new Coset instances representing the Sn and Sr transformations
        """
        # Check if a is odd or even
        if not self.is_L1():
            raise ValueError("Split transformation can only be applied to cosets with odd 'a' value.")

        # Applying Sn and Sr transformations
        sn_coset = self.split_Sn()
        sr_coset = self.split_Sr()
        
        return sn_coset, sr_coset

    def general_transform(self, f, f_coeff):
        """
        Applies the generic parity-based transformations f, f_coeff to the coset (m, a). 
        Requires that the coset is L0, that is a is even, so that parity is well defined.
        f_coeff is the action of f on the coefficient or 'a' part of a coset (m, a).
        A general parity based transform will be of the form (wx + k) / 2. (This only handles 
        transformation functions mod 2). For the a part, only the the transform wx/2 or x/2 
        is applied to the coefficient a, depending on the parity of the b.
    

        :return: A new Coset instance representing the transformed coset
        """
        return Coset(f_coeff(self.m, self.a), f(self.a))
        

    def collatz_transform(self):
        """
        Applies the canonical transformation to the coset (m, a) following the rules:
        If a is even:
            - If a is even: (m // 2, a // 2)
            - If a is odd: (3m, 3a + 1)
        This is the canonical case because Z(m, a) has well-defined parity, and we can apply a Collatz-like
        operation on it. This transformation gives a Collatz equivalent transformation on coset (m, a).

        :return: A new Coset instance representing the transformed coset
        """
        # Check if a is odd or even
        if not self.is_L0():
            raise ValueError("Canonical transformation can only be applied to cosets with even 'm' value.")

        # Transformation rules based on parity of b
        if even(self.a):
            return Coset(self.m // 2, self.a // 2)
        else:
            return Coset(3 * self.m // 2, (3 * self.a + 1) // 2)  # updated this transform to use the coll2 format
            
    def lambda_transition_transform(self, alpha=3, beta=1):
        # this is the transform that transitions to the next higher lambda layer
        # alpha and beta allow exploration of functions other than traditional collatz,
        # but functions of the form f(x) = alpha * x + beta for x odd. (x/2 for x even remains)
        assert odd(self.m)
        if even(self.a):
            return Coset(alpha * self.m, (alpha * (self.m + self.a) + beta) // 2) # based on Sr split
        else:
            return Coset(alpha * self.m, (alpha * self.a + beta) // 2) # based on Sn split
            
    def lambda_cyclic_transform(self):
        """ 
        this is the transform that stays within the same lambda layer given by a and forms 
        the cycle at this layer. 
        """
        assert odd(self.m)
        if even(self.a):
            return Coset(self.m, self.a // 2) # based on Sn split
        else:
            return Coset(self.m, (self.m + self.a) // 2) # based on Sr split
    
    @staticmethod
    def sequence(x, a=3, alpha=3, beta=1, fixed_point=None, reset=True, cycle_count= 3, cyclics=True):
        """
        generate the coset sequence starting with x an element of a partion of the form:(a, _)
        
        if reset is true, then the coset sequence restarts with a partion of the form (a, _) 
        when the iterated quotient q reaches a fixed point, that is, when x = a*3^n * q + b for repeated
        q values. The default reset_layer is the (3,_) layer (with k = 1) however this can be set to other
        layers such as k = 2, k = 3
        
        if cyclics is true then the transformation within the cyclic layer are also recorded
        
        elements are add until C(x) reaches a cycle and then cycle_count additionional tuples
        
        returns a list of tuples of the form (a, b, q, x) where x = a * q + b and 
        and x is the collatz value. this is the coset sequence of x given a.
        
        """
        C = collatz_function(alpha, beta)
        
        q_last = None
        q = x // a
        b = x % a
        p = Coset(a, b)
      
        seq_list = []
        collatz_seq = []

        while(cycle_count > 0):
            seq_list.append((*p.pair, q, x))
            collatz_seq.append(x)
            p_transition = p.lambda_transition_transform(alpha=alpha, beta=beta)
            p_cyclic = p.lambda_cyclic_transform()
            x = C(x)
            if x in collatz_seq:
                cycle_count -= 1
            if x in p_transition:
                q_last = q
                q = p_transition.q_index(x)
                p = p_transition
            else: 
                assert(x in p_cyclic)
                q_last = q
                q = p_cyclic.q_index(x)
                p = p_cyclic
            if (reset and (q == fixed_point or q == q_last) and p.a > a):
                seq_list.append((*p.pair, q, x))
                q = x // a
                b = x % a
                p = Coset(a, b)
                
        return seq_list

class PowerCoset(Coset):
    """
    Represents a coset where 'm' is a power of a specified base integer which should be odd.
    extending the Coset class to apply specifically to cosets of the form m^pZ + a.
    """
    
    def __init__(self, m, p, a):
        """
        Initializes a PowerCoset instance with a power of the base m being
        the coset m**pZ + a.
        
        :param _m: The base integer 'm'.
        :param _exponent: The exponent to which the base is raised for 'm'.
        :param _a: The integer to define the affine coset along with 'm'.
        """
        # if not (isinstance(p, Symbol) or p.is_Symbol):
        #     if p < 0:
        #         raise ValueError("Exponent must be non-negative")
        # if not (isinstance(m, Symbol) or m.is_Symbol):
        #     if even(m):
        #         raise ValueError("Base must be odd")
        self._modulus = m ** p
        super().__init__(self._modulus, a)
        self._base = m
        self._exponent = p
        self._affine_constant = a

    @property
    def modulus(self):
        """The modulus of the coset, which is m raised to the exponent."""
        return self._modulus
        
    @property
    def exponent(self):
        """The exponent to which the base m is raised."""
        return self._exponent

    @property
    def base(self):
        return self._base

    @property
    def affine_constant(self):
        """The affine constant 'a' defining the shift of the coset."""
        return self._affine_constant
    
    def __str__(self):
        if self.exponent == 0:
            modulus = ""
        elif self.exponent == 1:
            modulus = f"{self.base}"
        else:
            modulus = f"{self.base}^{self.exponent}"
        coset = f"+{self.affine_constant}" if self.affine_constant != 0 else ""
        return f"{modulus}Z{coset}"

    def __format__(self, format_spec):
        # handle alignment, width and special forms, normal, 'n' power 'p', 't' tuple, 'b' abbreviated or brief.
        match = re.match(r"([<>^]?)(\d*)([ntbeap])?", format_spec)
        if match:
            align, width, fmt_type = match.groups()
            width = int(width) if width else None

            if fmt_type == 'n':
                result = Coset.__str__(self)  # normal formatting
            elif fmt_type == 't':
                result = f"({self.base}, {self.exponent}, {self.affine_constant})"  # Tuple format
            elif fmt_type == 'b':
                result = f"{self.exponent}+{self.affine_constant}"
            elif fmt_type == 'e':
                result = f"{self.exponent}" # only show exponent
            elif fmt_type == 'a':
                result = f"{self.affine_constant}" # only show affine constant 'a'
            elif fmt_type == 'p':
                result = str(self)  # power is the default format
            else:
                result = str(self)  # Default formatting

            if width is not None:
                if align == '<':
                    result = result.ljust(width)
                elif align == '>':
                    result = result.rjust(width)
                elif align == '^':
                    result = result.center(width)
            return result
        else:
            return str(self)

            
    def affine_transform(self, k):
        """ 
        apply the affine piecewise linear parity transform: mx + k / 2 or x / 2 depending on base m and the parity 
        of the power coset. The actual transform will be on the coset 2mx + a. Since PowerCosets can only represent m^p 
        as their modulus, factor of 2 is implied. The split transform is defined analogously to represent the multiplication by 2 implictly.
        k must be odd.
        """
        if self.parity == 0:
            return PowerCoset(self.base, self.exponent, self.affine_constant >> 1) # exponent remains constant since this is a cyclic transform
        else:
            return PowerCoset(self.base, self.exponent + 1, (self.base * self.affine_constant + k) >> 1) # exponent increases and we transistion into a new layer
        
    def split_transform(self):
        """
        The alternate version of split_transform for PowerCosets that hides the factor of 2 so that the factor can remain in the form
        m^p. Note that the first element of the transform is simply a copy of the original PowerCoset.
        """
        return PowerCoset(self.base, self.exponent, self.affine_constant), PowerCoset(self.base, self.exponent, self.modulus + self.affine_constant)

# the following to be added to a version 2.0 of collatz in a new container: coset.py which will just have powercoset and this class.
# class PowerCosetSymbolic(PowerCoset):
#     """
#     Extension of PowerCoset to use symbolic algebra via sympy.
#     Handles symbolic expressions for base, exponent, and affine constant.
#     """
#     def __init__(self, m, p, a):
#         # Convert numeric inputs to sympy integers
#         m, p, a = map(lambda x: Integer(x) if isinstance(x, int) else x, [m, p, a])
#         super().__init__(m, p, a)  # Initialize the base class with symbolic arguments
        
#     @property
#     def parity(self):
#         """
#         Overload the parity property to use symbolic sympy logic
#         """
#         return 1 if Q.odd(self.a) else 0

#     def affine_transform(self, k):
#         """
#         Symbolically apply the affine piecewise linear parity transform.
#         """
#         # Ensure k is a sympy symbol/expression
#         k = Integer(k) if isinstance(k, int) else k
        
#         # Determine transformations based on parity, which is now symbolic and might be undetermined
#         odd_transform = PowerCosetSymbolic(self._base, self._exponent + 1, (self._base * self._affine_constant + k) //  2)  # cannot use >> symbolically
#         even_transform = PowerCosetSymbolic(self._base, self._exponent, self._affine_constant // 2)
        
#         # Since the parity is not always determinate, we consider the piecewise expression.
#         # We would need more context on how to apply these conditions symbolically, as direct parity checking is complex with symbols.
#         # For a more detailed approach, conditions based on the problem's context would be needed.
        
#         # Piecewise selection of odd or even transform based on parity of coset.
#         return Piecewise((even_transform, Eq(self.parity(), 0)), (odd_transform, True))

def coset_region_map(a, b, n):
    """
    a function to find where the interval [a, b] is mapped as the collatz-like map is 
    applied from layer (or exponent) n to n + 1
    """
    assert b <= 2**n and a >= 0  # the endpoint b must be within this layer (up to 2**n). 
    # the startpoint a is also constrained to be positive. this may need to be modified to allow negative coset regions.
    
    n_new = 2**(n + 1)
    r1 = (a, b)
    r2 = (n_new + a, n_new + b)
    return r1, r2

def allowed_affine_constants(m, p): 
    if p == 0:
        return [0] # special base case
    else:
        return [a for a in range(1, m**p) if a % m != 0]

def affine_transform_coset_list(l, k):
    """
    Apply the affine transform with the base of the PowerCoset and scalar k to each PowerCoset in the list.

    Args:
    l (list): A list of PowerCoset objects with the same base.

    Returns:
    list: A list containing the result of applying the power transform
    """
    return [pc.affine_transform(k) for pc in l]

def coset_parity_list(l):
    """
    Extract the parity of each coset in the list.

    Args:
    l (list): A list of coset objects.

    Returns:
    list: A list containing the parity (1 for odd, 0 for even) of each coset in l.
    """
    return [coset.parity for coset in l]

def coset_split_list(l):
    """
    Split a list of cosets using the split transform.
    Each coset is split into two, resulting in two separate lists: g_left and g_right.

    Args:
    l (list): A list of coset objects.

    Returns:
    tuple of lists: (g_left, g_right) where g_left contains the first split of each coset and
                    g_right contains the second split of each coset.
    """
    g_left = []  # List to hold the first split of each coset
    g_right = [] # List to hold the second split of each coset

    for p in l:
        s1, s2 = p.split_transform() # Split each coset into two
        g_left.append(s1)  # Add first split to g_left list
        g_right.append(s2) # Add second split to g_right list

    return g_left, g_right

def coset_list_expand(l, k, n):
    """
    Iteratively expand a list of PowerCosets under the associated affine transform with base given by the power cosets and affine shift k.

    Args:
    l (list): A list of PowerCoset objects.
    n (int): The number of times to apply the expansion.

    Returns:
    list: A list of lists of cosets containing all n expansions under the piecewise affine transform.
    """
    result = [l]
    current = l
    for _ in range(n):
        g_left, g_right = coset_split_list(current)
        current = affine_transform_coset_list(g_left, k) + affine_transform_coset_list(g_right, k)
        result.append(current)
    return result

def coset_list_iter_eval(l, r):
    """Iteratively evaluate a coset list over range r"""
    res  = []
    for i in r:
        for p in l:
            res.append(p.eval(i))
    return res

def coset_iterates(coset, k, n):
    result = []
    for i in range(n + 1):
        result.append(coset)
        coset = coset.affine_transform(k)
    return result

def point_coset_iterates(b, x, k, n):
    # Base coset:
    ZP = PowerCoset(b, 0, 0)
    
    # Find the power of two closest to but greater than x:
    d = ceil(log2(x))
    if 2**d == x:
        d = d + 1 # special case when x is a power of 2

    # Generate iterate table:
    iterate_table = coset_list_expand([ZP], k, d)

    pre_iterates = []
    pre_iterate_z_vals = []
    for i in range(d):
        z_val = x // 2**i
        location = x % 2**i
        itr = iterate_table[i][location] # get coset iterate at corresponding location
        pre_iterates.append(itr)
        pre_iterate_z_vals.append((z_val, itr.eval(z_val)))

    if n >= d:
        unique_start_iterate = iterate_table[d][x]
        post_iterates = coset_iterates(unique_start_iterate, k, n - d)

    return pre_iterates, pre_iterate_z_vals, post_iterates

def fill_coset_table(coset_table):
    # fill out all the rows of a coset table (each row of lenght 2**n) by applying suitable repetions
    filled_table = []
    max_len = len(coset_table[-1])
    for coset_list in coset_table:
        current_len = len(coset_list)
        factor = max_len // current_len
        filled_row = coset_list * factor
        filled_table.append(filled_row)
    return filled_table
        
def save_coset_seqlist(coset_seq_list, filename):
    current_dir = Path.cwd()
    file_path = current_dir / filename
    
    coset_seq_dict = {'base': coset_seq_list[0][0].base, 'coset_pair_lists': []}
    for coset_seq in coset_seq_list:
        seq_pair_list = [(coset.exponent, coset.affine_constant) for coset in coset_seq]
        coset_seq_dict['coset_pair_lists'].append(seq_pair_list)
    with open(file_path, 'w') as f:   
        json.dump(coset_seq_dict, f, indent=4)

def load_coset_seqlist(filename):
    """
    Load and deserialize a JSON version of coset list from a file into a Python dictionary.

    :param filename: The name of the file to read from.
    :return: A Python dictionary representing the deserialized JSON data.
    """
    current_dir = Path.cwd()
    file_path = current_dir / filename
    
    try:
        with open(file_path, 'r') as f:
            coset_seq_dict = json.load(f)
    except FileNotFoundError:
        print(f"File {filename} not found. If you're using iCloud or another cloud service, "
              f"make sure the file is downloaded and available locally.")
        raise

    base = coset_seq_dict['base']
    coset_pair_lists = coset_seq_dict['coset_pair_lists']

    all_seqs = []
    for coset_pair_seq in coset_pair_lists:
        seq_list = [PowerCoset(base, coset_pair[0], coset_pair[1]) for coset_pair in coset_pair_seq]
        all_seqs.append(seq_list)

    return all_seqs
