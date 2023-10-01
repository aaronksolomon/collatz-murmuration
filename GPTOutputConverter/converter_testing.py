# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""
import re

def test_multiple_lines():
    test_str = '''$a+b$
    $$
    c+d
    $$
 $ n + m $  this is a test.'''
    
    # Convert $$...$$ to \\[...\\]
    test_str = re.sub(r"\$\$\n?([\s\S]+?)\n?\$\$", r"\\[\1\\]", test_str)
    
    # Convert $...$ to \\(...\\)
    test_str = re.sub(r"\$\s*([^\$]+?)\s*\$", r"\\(\1\\)", test_str)
    
    print(f"Converted:\n{test_str}")

# Run the test
test_multiple_lines()

#%%

def replace_block(match):
    """
    Replace the block $$ ... $$ with \[ ... \].
    
    Args:
        match (re.Match): A regular expression match object containing the groups.
        
    Returns:
        str: The LaTeX equivalent of the $$-enclosed math formula.
    """
    # Print what the 'match' contains
    print(f"Matched: {match.group()}")
    
    # Extract the matched groups
    indentation = match.group(1)
    formula = match.group(2)
    
    # Print the extracted groups for clarity
    print(f"Indentation: '{indentation}'")
    print(f"Formula: '{formula}'")
    
    return f"{indentation}\\[\n{formula}\n{indentation}\\]"

def test_multiple_lines():
    test_str = '''
- **Well-defined Parity**: A partition $  Z(a, b)  $ has a well-defined parity if $  a  $ is even. In such cases, the function $  \pi_z(Z(a, b))  $ is defined as:

  $$
  \pi_z(Z(a, b)) = 
  \begin{cases}
  0, & \text{if all elements of } Z(a, b) \text{ are even}, \\
  1, & \text{if all elements of } Z(a, b) \text{ are odd}, \\
  \text{undefined}, & \text{otherwise}.
  \end{cases}
  $$

  Alternatively, when $  a  $ is even, the function simplifies to:

  $$
  \pi_z(Z(a, b)) = \pi(b)
  $$
'''
    
    # Show original string
    print(f"Original:\n{test_str}\n---")
    
    # Convert $$...$$ using replace_block
    test_str = re.sub(r"([ \t]*)\$\$\s*\n(.*?)\n\s*\$\$", replace_block, test_str, flags=re.S)
    
    # Show intermediate result
    print(f"Step 1:\n{test_str}\n---")
    
    # Convert $...$ to \\(...\\)
    test_str = re.sub(r"\$\s*([^\$]+?)\s*\$", r"\\(\1\\)", test_str)
    
    # Show final result
    print(f"Final:\n{test_str}")

# Run the test
test_multiple_lines()
