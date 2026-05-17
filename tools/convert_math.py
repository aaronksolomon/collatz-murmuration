import re
import sys


def convert(path, start_line=0):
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
        converted = re.sub(r'(?<!`)`([^`]+)`(?!`)', r'$\1$', line)
        result.append(converted)
    with open(path, 'w') as f:
        f.write('\n'.join(result))
    print(f'Done: {path}')


base = 'USER_HOME/Desktop/Projects/collatz/docs/research'
# cycles.md: preserve lines 1-40 (Active Notebooks + Tested Package Routines)
convert(f'{base}/cycles.md', start_line=40)
# ab-minimax: all inline backticks are math
convert(f'{base}/ab-minimax-proof-strategy.md', start_line=0)
