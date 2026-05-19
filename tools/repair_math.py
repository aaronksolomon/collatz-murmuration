"""
Repair inline math expressions in the collatz research markdown files.
Run after convert_math.py has already converted backticks -> $...$
"""
import re

BASE = 'USER_HOME/Desktop/Projects/collatz/docs/research'

# ---------------------------------------------------------------------------
# Patterns to convert BACK to backticks (code references, not math)
# ---------------------------------------------------------------------------
TO_BACKTICK = [
    # File references
    (r'\$cycles\.md\$', '`cycles.md`'),
    (r'\$notebooks/nb rho functions/r_func2\.ipynb\$',
     '`notebooks/nb rho functions/r_func2.ipynb`'),
    (r'\$collatz\.cycles\.cyclic_numerator\$', '`collatz.cycles.cyclic_numerator`'),
    # Function calls (code)
    (r'\$cycle_coordinate_vector\(([^$]*?)\)\$',
     lambda m: f'`cycle_coordinate_vector({m.group(1)})`'),
    (r'\$cyclic_numerator_terms\(([^$]*?)\)\$',
     lambda m: f'`cyclic_numerator_terms({m.group(1)})`'),
    (r'\$cyclic_numerator\$', '`cyclic_numerator`'),
    (r'\$rho_vector\(([^$]*?)\)\$',
     lambda m: f'`rho_vector({m.group(1)})`'),
    (r'\$r_sum\(([^$]*?)\)\$',
     lambda m: f'`r_sum({m.group(1)})`'),
    (r'\$calc_ab_count\(([^$]*?)\)\$',
     lambda m: f'`calc_ab_count({m.group(1)})`'),
    (r'\$uniform_cyclic_distribution\(([^$]*?)\)\$',
     lambda m: f'`uniform_cyclic_distribution({m.group(1)})`'),
    (r'\$generate_min_sequence\(([^$]*?)\)\$',
     lambda m: f'`generate_min_sequence({m.group(1)})`'),
    # Code variable names
    (r'\$delta_min_rho\$', '`delta_min_rho`'),
    (r'\$argmin_rho\$', '`argmin_rho`'),
    (r'\$argmin_x\$', '`argmin_x`'),
    (r'\$rho_vector\$', '`rho_vector`'),
]

# ---------------------------------------------------------------------------
# Fixes applied to the content *inside* $...$ spans
# ---------------------------------------------------------------------------
def fix_math(s):
    # 1. Python-style exponentiation -> LaTeX
    s = re.sub(r'\*\*', '^', s)

    # 2. Q_odd -> Q_{\text{odd}}
    s = re.sub(r'\bQ_odd\b', r'Q_{\\text{odd}}', s)

    # 3. Compound min_rho_AB / min_x_AB (before the simpler patterns)
    s = re.sub(r'(?<!\\)\bmin_rho_AB\b', r'\\rho_{\\min,\\text{AB}}', s)
    s = re.sub(r'(?<!\\)\bmin_x_AB\b',   r'x_{\\min,\\text{AB}}', s)

    # 4. min/max as operators (single-letter or known-index subscript)
    s = re.sub(r'(?<!\\)\bmin_k\b', r'\\min_k', s)
    s = re.sub(r'(?<!\\)\bmin_i\b', r'\\min_i', s)
    s = re.sub(r'(?<!\\)\bmax_b\b', r'\\max_b', s)
    s = re.sub(r'(?<!\\)\bmax_k\b', r'\\max_k', s)
    s = re.sub(r'(?<!\\)\bsum_i\b', r'\\sum_i', s)
    s = re.sub(r'(?<!\\)\bsum_j\b', r'\\sum_j', s)

    # 5. min_rho / min_x as quantity shorthands
    s = re.sub(r'(?<!\\)\bmin_rho\b', r'\\rho_{\\min}', s)
    s = re.sub(r'(?<!\\)\bmin_x\b',   r'x_{\\min}', s)

    # 6. _AB (unbraced) -> _{\text{AB}}
    s = re.sub(r'(?<![{])_AB\b', r'_{\\text{AB}}', s)

    # 7. rho -> \rho  (not preceded by \ or a letter, so rho_k also converts)
    s = re.sub(r'(?<![\\a-zA-Z])rho', r'\\rho', s)

    # 8. sum(b) -> \sum_i b_i
    s = re.sub(r'\bsum\(b\)', r'\\sum_i b_i', s)

    return s


def process_file(path, start_line=0):
    with open(path) as f:
        text = f.read()

    lines = text.split('\n')
    in_fence = False
    result = []

    for i, line in enumerate(lines):
        if i < start_line:
            result.append(line)
            continue
        if line.strip().startswith('```'):
            in_fence = not in_fence
            result.append(line)
            continue
        if in_fence:
            result.append(line)
            continue

        # Step A: convert specific math spans back to backticks
        for pattern, repl in TO_BACKTICK:
            line = re.sub(pattern, repl, line)

        # Step B: fix remaining inline math expressions
        line = re.sub(r'\$([^$\n]+)\$',
                      lambda m: '$' + fix_math(m.group(1)) + '$',
                      line)

        result.append(line)

    with open(path, 'w') as f:
        f.write('\n'.join(result))
    print(f'Done: {path}')


process_file(f'{BASE}/cycles.md', start_line=40)
process_file(f'{BASE}/ab-minimax-development-notes.md', start_line=0)
