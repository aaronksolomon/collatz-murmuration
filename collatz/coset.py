#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: GPL-3.0-or-later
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
License: GPL-3.0-or-later. See COPYING and COPYRIGHT.md.
"""


import types
from collatz.math_utils import odd, even, parity, parity2, log2
from collatz.maps import collatz_function
import re
import json
from pathlib import Path
from math import ceil
import sympy as sp
from sympy import Eq, And, Mod, Piecewise, Integer, Poly, Symbol, Q, Expr, Tuple, Rational
from dataclasses import dataclass, field
from typing import List


def _ipython_markdown_display():
    try:
        from IPython.display import Markdown, display
    except ImportError as exc:
        raise ImportError(
            "PowerCosetSymbolic.display requires optional dependency 'IPython'."
        ) from exc
    return display, Markdown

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
  
@dataclass(frozen=True)
class PowerCosetSymbolic:
    """
    Represents a symbolic power coset, handling both simple expressions and piecewise definitions.

    This class provides a structured way to represent mathematical cosets that involve
    expressions of powers. It can initialize directly from a piecewise symbolic expression or
    construct a piecewise expression from simpler symbolic components.

    Attributes:
        expr_init (Expr): The initial expression input which can either be a single Expr
            or a Piecewise object. This is the primary expression from which the coset is derived.
        p (Integer): The power exponent associated with the coset. Defaults to 0 if not specified.
        a (Integer): The additive constant in the coset. Defaults to 0 if not specified.
        _piecewise_coset (Piecewise): A Piecewise representation of the coset, constructed
            based on the provided expr_init, p, and a.

    The class is frozen to ensure immutability once an instance is created. All internal state
    changes must be handled within the __post_init__ method.
    
    Examples:
        >>> x = sp.Symbol('x')
        >>> coset = PowerCosetSymbolic(x**2, p=2, a=1)
        >>> print(coset._piecewise_coset)
        Piecewise((x**2, 2, 1), True)
    """
    expr_init: Expr  # Required: must be provided and of type Expr. This is the initialization expression.
    p: Integer = field(default_factory=lambda: Integer(0))  # Optional, defaults to Integer(0)
    a: Integer = field(default_factory=lambda: Integer(0))  # Optional, defaults to Integer(0)
    _conditional_cosets: list = field(default_factory=list) # list of all (coset tuple, condition) pairs.

    def __post_init__(self):
        # Determine the appropriate Piecewise representation based on the type of expr_init
        if isinstance(self.expr_init, List):
            object.__setattr__(self, '_conditional_cosets', self.expr_init)
        else:
            # initialize coset list if expr_init is not a condition list.
            object.__setattr__(self, 
                                '_conditional_cosets', 
                                PowerCosetSymbolic._build_base_coset(self.expr_init, self.p, self.a))

    @staticmethod
    def affine_component(tuple):
        return tuple[2]

    @staticmethod
    def exponent_component(tuple):
        return tuple[1]

    @staticmethod
    def base_component(tuple):
        return tuple[0]
    
    @staticmethod
    def _build_base_coset(m, p, a, cond_seq=[]):
        return [(Tuple(m, p, a), cond_seq)]
        
    @property
    def rep(self):
        """get the representation of this PowerCosetSymbolic object"""
        return self._conditional_cosets 
    
    @property
    def symbols(self):
        return set(atom for expr, _ in self._conditional_cosets for atom in expr.atoms(*types))

    @property
    def expr_list(self):
        """Return a list of all expressions from the conditions."""
        return [expr for expr, _ in self._conditional_cosets]
        
    @property
    def cond_list(self):
        """Return a list of all conditions from the conditions."""
        return [cond_seq for _, cond_seq in self._conditional_cosets]

    @staticmethod
    def _add_conditional_coset(coset_list, expr, cond_seq):
        """
        Add a new condition in the format (expr, cond_seq).

        Parameters:
            expr (Expr): The SymPy expression to be associated with the condition.
            cond (Expr): The condition under which the expression holds.
        """
        coset_list.append((expr, cond_seq))
       
    @property
    def affine_list(self):
        return [PowerCosetSymbolic.affine_component(expr) for expr in self.expr_list]

    @property
    def exponent_list(self):
        return [PowerCosetSymbolic.exponent_component(expr) for expr in self.expr_list]
    
    @property 
    def is_simple(self):
        return self.cond_list == []
    
    @property
    def is_conditional(self):
        return not self.is_simple

    def __getitem__(self, index):
        """Allows for direct indexing of expressions or conditions."""
        expr = self.expr_list[index]
        cond = self.cond_list[index]
        return (expr, cond)

    def __iter__(self):
        """Iterates over the conditional components, yielding tuples of (expression, condition)."""
        for expr, cond_seq in zip(self.expr_list, self.cond_list):
            yield (expr, cond_seq)

    def __repr__(self):
        """String representation for debugging and logging purposes."""
        return f"{self._conditional_cosets}"
    
    @staticmethod
    def cond_expr(cond):
        return cond[0]  # expression is first element of conditional
    
    @staticmethod
    def cond_parity(cond):
        return cond[1]  # parity is second element of conditional
        
    def eval(self, subs_dict):
        new_conditional_cosets = []
        for expr, cond_seq in self:
            m, p, a = expr
            new_expr = Tuple(m.subs(subs_dict), p, a.subs(subs_dict))
            new_cond_seq = []
            for cond in cond_seq:
                new_cond = (self.cond_expr(cond).subs(subs_dict), self.cond_parity(cond))
                new_cond_seq.append(new_cond)
            self._add_conditional_coset(new_conditional_cosets, new_expr, new_cond_seq)
            
        return PowerCosetSymbolic(new_conditional_cosets)

    def split_transform(self):
        """
        Splits the current coset into a pair of cosets:
        1. The original coset m^pZ + a.
        2. A new coset m^pZ + (m^p + a).
        This preserves the mathematical significance of maintaining both forms.
    
        Returns:
            A tuple containing two PowerCosetSymbolic objects, the original and the transformed coset.
        """
        new_conditional_coset = []
        
        for expr, cond in self:  # Using the class's iterator to access piecewise expressions
            m, p, a = expr
            
            # Create a new transformed tuple maintaining the same condition
            new_coset = (m, p, m**p + a)
            
            # Append both original and new tuples to new_pieces
            new_conditional_coset.append((new_coset, cond))
    
        # Return a tuple with the original coset and the newly transformed coset
        return PowerCosetSymbolic(self._conditional_cosets), PowerCosetSymbolic(new_conditional_coset)


    @staticmethod
    def _affine_transform_coset_tuple(tuple, k):
        """Private method to perform affine transformation on a tuple."""
        m, p, a = tuple
        #k = PowerCosetSymbolic._ensure_symbolic(k, integer=True, nonnegative=True, odd=True)

        # Create symbolic expressions for both transformation outcomes
        odd_coset = (m, p + 1, (m * a + k) / 2)
        even_coset = (m, p, (a / 2))
        parity_test = a # just storing the value whose parity, 1, 0 will dermine result.
        # Symbolic Piecewise to select based on parity
        return even_coset, odd_coset, parity_test
    
    def affine_transform(self, k):
        """Update the internal state with the affine transformation applied to all pieces."""
        new_coset_list = []

        for expr, cond in self:
            # Get tuple transformations:
            even_coset, odd_coset, parity_test = PowerCosetSymbolic._affine_transform_coset_tuple(expr, k)

            if isinstance(parity_test, Integer):
                even_condition = sp.ask(Q.even(parity_test))
                odd_condition = not even_condition
            else:
                even_condition = (parity_test, 0)
                odd_condition = (parity_test, 1)
            
            # Create new conditions combining existing conditions with parity
            if even_condition == True:
                even_condition_list = cond 
                self._add_conditional_coset(new_coset_list, even_coset, even_condition_list)
            elif even_condition != False:
                even_condition_list = cond + [even_condition]
                self._add_conditional_coset(new_coset_list, even_coset, even_condition_list)
            if odd_condition == True:
                odd_condition_list = cond 
                self._add_conditional_coset(new_coset_list, odd_coset, odd_condition_list)
            elif odd_condition != False:
                odd_condition_list = cond + [odd_condition]
                self._add_conditional_coset(new_coset_list, odd_coset, odd_condition_list)
            # ignoring all cosets if condition is False

            #print(even_coset)
            #print(even_condition)
            #print(odd_coset)
            #print(odd_condition)
        

        # Create and return the new PowerCosetSymbolic object built from new coset list
        return PowerCosetSymbolic(new_coset_list)

    
    def convert_to_latex(self):
            """
            Converts a PowerCosetSymbolic to a LaTeX string suitable for Markdown display.
            """
            latex_str = r"\begin{cases} "
            for expr, cond in self:
                latex_str += PowerCosetSymbolic.tuple_to_latex(expr) + r", & \text{if } " + sp.latex(cond) + r"\\"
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
        latex_output = PowerCosetSymbolic.convert_to_latex(self.rep)
        if latex:
            return latex_output
        else:
            display, Markdown = _ipython_markdown_display()
            display(Markdown(f"$$ {latex_output} $$"))

def iterate_poly_symbolic(m, k, v):
    """
    Generate the iterate of the function T_m,k(n) as a symbolic polynomial function
    given parity vector v (in list form).

    See page 35 of "The Ultimate Challende: The 3x+1 Problem" by Jeffery C. Legarias Ed.: definitions 2.2 to 2.6, give the case for k = 1, m = 3. 
    (The iteration variable k in the text is replaced by j in this code, so that k can be used for the affine transform constant.)
    """
    
    def rho():    
        # helper function to Calculate the symbolic sum rho_j given a binary vector v.
        total_sum = 0  # Initialize the total symbolic sum
        
        # Iterate over each element in the vector to construct the sum expression
        for i in range(j):
            # Calculate the sum of v[i+1:j] explicitly
            exponent_sum = sum(v[i+1:j])
            # Create the term m^(exponent_sum) * (k / 2^(j-i))
            term = v[i] * m**exponent_sum * k * Rational(1, 2**(j-i))
            # Add the term to the total sum
            total_sum += term
    
        return total_sum
    
    j = len(v) # number of iterations
    l = sum(v)
    lam_j = m**l / 2**j
    rho_j = rho()

    def T(n):
        return lam_j * n + rho_j
    
    return T

    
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
    assert isinstance(l, list), "Input must be a list"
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
