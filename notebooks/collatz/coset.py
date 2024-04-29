#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Collatz Coset Module (coset.py)

Definition of the Coset clas. A Coset is an affine coset of the modular group Z/mZ, e.g. mZ + a
In the current 2.0 version of Collatz only power cosets are supported.

Available functions:
- Class PowerCoset: takes two arguments,integers a, b to initialize.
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
import sympy as sp
from sympy import Eq, And, Mod, Piecewise, Integer, Rational, Poly, Symbol, Q, Expr
from IPython.display import display, Markdown

class _Coset:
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
        return _Coset(self.m + other.m, self.a + other.a)

    def __sub__(self, other):
        return _Coset(self.m - other.m, self.a - other.a)
                        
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
        
    @staticmethod
    def all_cosets(m):  # including the identity coset
        return [_Coset(m, 0)] + [_Coset(m, a) for a in range(1, m) if a % m != 0]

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
        finds the quotient of x in (m, a), that is the q such x = m * q + a
        """
        if x not in self:
          raise ValueError(f"quotient not defined. {x} not in {self}")
        return x // self.m
        
    def eval(self, n): 
        """ 
        evaluate the coset at a given n value: returns an + b
        """
        return self.m * n + self.a 
       

class PowerCoset(_Coset):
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
                result = _Coset.__str__(self)  # normal formatting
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

def _format_expression_poly(expr, var):
        try:
            poly = Poly(expr, var)
            return poly.expr #return the expression value of the polynomial so it can be further manipulated and used in sympy.
        except sp.PolificationFailed:
            return expr  # Return the original expression if it cannot be converted to a polynomial
        
class PowerCosetSymbolic(PowerCoset):
    """
    Extension of PowerCoset to use symbolic algebra via sympy.
    Handles symbolic expressions for base, exponent, and affine constant.
    """
    def __init__(self, expr_value, p=None, a=None):
        if isinstance(expr_value, Piecewise):
            self._piecewise_coset = expr_value
            self.is_simple = False
            super().__init__(expr_value, 1, 0)  # Initialize the base class with symbolic argument expr for m and defaults for p, a.
            return

        elif isinstance(expr_value, sp.core.containers.Tuple) or isinstance(expr_value, tuple):
            m, p, a = expr_value

        else:
            m = expr_value

        self.is_simple = True
        self.m = m
        self.p = p
        self.a = a
        self._tuple_set = (self.m, self.p, self.a)
        super().__init__(m, p, a)  # Initialize the base class with symbolic arguments

    @staticmethod
    def _ensure_symbolic(x, **assumptions):
        """Ensure inputs are converted to sympy Symbols or expressions with the appropriate assumptions."""
        try:
            x = sp.sympify(x)
        except sp.SympifyError:
            raise ValueError(f"Unsupported type or format for symbolic variable: {x}")

        # Apply assumptions to symbols within the expression
        if isinstance(x, Symbol):
            return Symbol(x.name, **assumptions)
        elif isinstance(x, (Integer, Rational)):
            return x
        elif isinstance(x, sp.core.expr.Expr):  # For handling expressions like m**2 or 2*p
            if all(isinstance(arg, Symbol) or isinstance(arg, (Integer, Rational)) for arg in x.atoms()):
                return x
            else:
                raise ValueError("Expression contains unsupported types for symbolic variables.") 
        return x
        
    @property
    def is_conditional(self):
        return not self.is_simple
    
    @property
    def parity(self):
        """
        Overload the parity property to use symbolic sympy logic
        """
        return 1 if Q.odd(self.a) else 0
    
    @property
    def symbols(self):
        if self.is_simple:
            return self._tuple_set.atoms(Symbol)
        else:
            return self._piecewise_coset.atoms(Symbol)
        
    @property
    def rep(self):
        """get the representation of this PowerCosetSymbolic object"""
        return self._tuple_set if self.is_simple else self._piecewise_coset
    
    def eval(self, subs_dict):
        if self.is_simple:
            new_tuple = []
            for element in self._tuple_set:
                if isinstance(element, Expr):
                    new_tuple.append(element.subs(subs_dict))
                else:
                    new_tuple.append(element)
            return PowerCosetSymbolic(*new_tuple)
        else: # in this case, the PowerCosetSymbolic is expected to be piecewise defined. do direct subs.
            return PowerCosetSymbolic(self.rep.subs(subs_dict))

    def split_transform(self):
        """
        The alternate version of split_transform for PowerCosets that hides the factor of 2 so that the factor can remain in the form
        m^p. Note that the first element of the transform is simply a copy of the original PowerCoset.
        This is the symbolic version
        """
        if self.is_simple:
            m, p, a = self._tuple_set
            return PowerCosetSymbolic(*self._tuple_set), PowerCosetSymbolic(m, p, m**p + a)
        else:
            new_pieces = []
            piecewise_obj = self._piecewise_coset

            for expr_tuple, condition in piecewise_obj.args:
            # Unpack the tuple (m, p, a) - assuming the structure matches
                m, p, a = expr_tuple
    
                # Create new split tuple with same condition:
                new_tuple = (m, p, m**p + a) 
                
                # Append new pieces
                new_pieces.append((new_tuple, condition))
        
        # Create and return the original, along with new split transformed PowerCosetSymbolic objects built from Piecewise object
            return PowerCosetSymbolic(self._piecewise_coset), PowerCosetSymbolic(Piecewise(*new_pieces)) 

    @staticmethod
    def _affine_transform_tuple(tuple, k):
        """Private method to perform affine transformation on a tuple."""
        m, p, a = tuple
        #k = PowerCosetSymbolic._ensure_symbolic(k, integer=True, nonnegative=True, odd=True)

        # Create symbolic expressions for both transformation outcomes
        odd_transform = (m, p + 1, (m * a + k) / 2)
        even_transform = (m, p, (a / 2))
        parity_condition = Mod(a, 2)
        # Symbolic Piecewise to select based on parity
        return even_transform, odd_transform, parity_condition

    def _affine_transform_piecewise(self, k):
        piecewise_obj = self._piecewise_coset
        new_pieces = []
        
        for expr_tuple, condition in piecewise_obj.args:
            # Unpack the tuple (m, p, a) - assuming the structure matches
            
            # Get tuple transformations:
            even_transform, odd_transform, parity_condition = PowerCosetSymbolic._affine_transform_tuple(expr_tuple, k)
                
            # Create new conditions combining existing conditions with parity
            even_condition = (And(condition, Eq(parity_condition, 0)) if condition != True else Eq(parity_condition, 0)) # put even parity tests first
            odd_condition = (And(condition, Eq(parity_condition, 1)) if condition != True else Eq(parity_condition, 1))
            
            # Append new pieces
            new_pieces.append((even_transform, even_condition))
            new_pieces.append((odd_transform, odd_condition))
    
        # Create and return the new PowerCosetSymbolic object built from Piecewise object
        return PowerCosetSymbolic(Piecewise(*new_pieces))
    
    def affine_transform(self, k):
        """Public method to update the internal state with the affine transformation."""
        if self.is_simple:
            even_transform, odd_transform, parity_condition  = PowerCosetSymbolic._affine_transform_tuple(self._tuple_set, k)
            return PowerCosetSymbolic(Piecewise((even_transform, Eq(parity_condition, 0)), (odd_transform, Eq(parity_condition, 1))))
        else:
            return self._affine_transform_piecewise(k)
    
    @staticmethod
    def piecewise_to_latex(piecewise_expr):
            """
            Converts a SymPy Piecewise expression to a LaTeX string suitable for Markdown display.
            """
            latex_str = r"\begin{cases} "
            for expr, condition in piecewise_expr.args:
                latex_str += PowerCosetSymbolic.tuple_to_latex(expr) + r", & \text{if } " + sp.latex(condition) + r"\\"
            latex_str += r"\end{cases}"
            return latex_str
    
    @staticmethod
    def tuple_to_latex(coset_tuple):
        """
        Converts a tuple representing a power coset into a LaTeX formatted string.
        
        Args:
        coset_tuple (tuple): A tuple of the form (m, p, a) representing the power coset m^pZ + a.
        
        Returns:
        str: A LaTeX string representing the power coset.
        """
        m, p, a = coset_tuple  # Unpack the tuple
        latex_str = ""
        if p == Integer(0) or p == 0:
            latex_str = f"\\mathbb{{Z}}"
        elif p == Integer(1) or p == 1:
            latex_str = f"{sp.latex(m)}\\mathbb{{Z}}"
        else:
            latex_str = f"{sp.latex(m)}^{{{sp.latex(p)}}}\\mathbb{{Z}}"
        if a != Integer(0) and a != 0:
            latex_str = latex_str + f" + {sp.latex(a)}"
        return latex_str
    
    def display(self, latex=False):
        if self.is_simple:
            latex_output = PowerCosetSymbolic.tuple_to_latex(self.rep)
        else:
            latex_output = PowerCosetSymbolic.piecewise_to_latex(self.rep)
        if latex:
            return latex_output
        else:
            display(Markdown(f"$$ {latex_output} $$"))

    @staticmethod
    def _coset_split_list(l):
        """
        analogy to coset_split list, handling symbolic case. takes a a list of tuples
        """
        g_left = []  # List to hold the first split of each coset
        g_right = [] # List to hold the second split of each coset

        for tuple in l:
            s1, s2 = PowerCosetSymbolic._split_transform(tuple) # Split each coset into two
            g_left.append(s1)  # Add first split to g_left list
            g_right.append(s2) # Add second split to g_right list

        return g_left, g_right
    
    @staticmethod
    def _coset_list_expand(self, coset_list, k, n):
        """
        analog to coset_list_expand, to work with tuples, specific to PowerCosetSymbolic class
        """
        result = [coset_list]
        current = coset_list
        for _ in range(n):
            g_left, g_right = PowerCosetSymbolic._coset_split_list(current)
            current = affine_transform_coset_list(g_left, k) + affine_transform_coset_list(g_right, k)
            result.append(current)
        return result

    def _affine_transform_coset_list(coset_list, k):
        """
        analog function for PowerCosetSymbolic class, expects that the list l is composed of Piecewise defined PowerCosets, or PowerCosets represented as Tuples.
        """
        transform_list = []
        for coset in coset_list:
            if coset.isinstance(tuple):
                transform_list.append(PowerCosetSymbolic._affine_transform(coset))
        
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

    for coset in l:
        s1, s2 = coset.split_transform() # Split each coset into two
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


# old function left here just for reference if needed to re-implement in v2.0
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
    p = _Coset(a, b)
    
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
            p = _Coset(a, b)
            
    return seq_list