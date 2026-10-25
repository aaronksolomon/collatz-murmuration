"""Read-only author cross-check: inverse words, direct progressions, saved paths."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import time

HERE = Path(__file__).resolve().parent
CAPS = (960407,68028,234461,416436,616237,836618)

def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)

def inverse_address(bits: str) -> int:
    residue, modulus = 0, 1
    for b in bits[::-1]:
        modulus *= 2
        residue = ((2*residue-1)*pow(3,-1,modulus) if b == '1' else 2*residue) % modulus
    return residue

def count_native(residue: int, length: int, cap: int) -> int:
    # Enforce 3 mod4 first, then remove the unique divisible-by-three subprogression.
    if length == 1:
        if residue != 1:
            return 0
        residue, modulus = 3, 4
    else:
        if residue % 4 != 3:
            return 0
        modulus = 1 << length
    lower = -((residue-605)//modulus)
    upper = (cap-residue)//modulus
    if upper < lower:
        return 0
    bad = (-residue*pow(modulus,-1,3)) % 3
    bad_count = (upper-bad)//3 - ((lower-1-bad)//3)
    return upper-lower+1-bad_count

def main() -> None:
    started = time.monotonic()
    raw = (HERE/'repair-checks.jsonl').read_bytes()
    rows = [json.loads(line) for line in raw.decode().splitlines()]
    summary = json.loads((HERE/'repair-summary.json').read_text())
    require(summary['sha256']['repair-checks.jsonl'] == hashlib.sha256(raw).hexdigest(), 'record digest')
    producer = (HERE/'repair_budget.py').read_bytes()
    require(summary['sha256']['repair_budget.py'] == hashlib.sha256(producer).hexdigest(), 'producer digest')
    require(len(rows) == 130, '128 head and2 history records')
    head_count = path_edges = inverse_steps = count_checks = 0
    for name in ('original_control','single_swap'):
        bits = summary['heads'][name]['bits']
        saved = [r for r in rows if r.get('word') == name]
        require(len(bits) == len(saved) == 64, 'fixed head coverage')
        first_height = None
        first_native = {cap: None for cap in CAPS}
        for length, record in enumerate(saved,1):
            head_count += 1
            word = bits[:length]
            address = inverse_address(word)
            inverse_steps += length
            require(record['length'] == length and record['address'] == address, 'inverse address')
            positions = [i for i,b in enumerate(word) if b=='1']
            constant = sum((1<<p)*3**(len(positions)-1-t) for t,p in enumerate(positions))
            require(constant == record['translation'] and len(positions)==record['odd_count'], 'weighted affine constant')
            least = address or (1<<length)
            require(least == record['least_positive'], 'positive representative')
            if first_height is None and least > CAPS[0]:
                first_height = length
            for cap in CAPS:
                count = count_native(address,length,cap)
                count_checks += 1
                require(count == record['native_counts_by_cap'][str(cap)], 'independent progression count')
                if first_native[cap] is None and count == 0:
                    first_native[cap] = length
        require(first_height == summary['heads'][name]['first_height_failure']['length'], 'first height rejection')
        for cap in CAPS:
            require(first_native[cap] == summary['heads'][name]['first_native_failure_by_cap'][str(cap)]['length'], 'first native rejection')
    for row in summary['local_histories']:
        require(row in rows, 'history duplication integrity')
        states = row['states']
        require(len(states)==22 and states[0]==row['start'], 'history range')
        for j in range(21):
            x,y = states[j:j+2]
            b = int(row['bits'][j])
            require(b == x%2 and 2*y == (1+2*b)*x+b, 'saved native transition')
            path_edges += 1
        expected = '1'*18+'011'
        fail = next((i+1 for i,(a,b) in enumerate(zip(row['bits'],expected)) if a!=b),None)
        require(fail == row['first_mismatch'], 'first odd-tail failure')
    for row in summary['tail_budgets']:
        v,s = row['total_odd_count'],row['least_prior_odd_count']
        a,b = 3**(s-1)*(960407+1),3**s*(960407+1)
        require(a < (1<<v) <= b and row['maximum_residual_odd_run']==v-s,'budget floor')
        require(hashlib.sha256(hex(a).encode()).hexdigest()==row['left_sha256'],'left budget hash')
        require(hashlib.sha256(hex(b).encode()).hexdigest()==row['right_sha256'],'right budget hash')
    for cap in (960407,960484):
        require(summary['uniform_budget'][str(cap)]['lhs']==3**21*(cap+1)<1<<54,'uniform run bound')
    require(time.monotonic()-started<20,'wall bound')
    print(json.dumps({'status':'PASS_AUTHOR_INVERSE_CHECK','independent_noncoauthor_review':False,
        'addresses_checked':head_count,'inverse_word_steps':inverse_steps,
        'progression_counts_checked':count_checks,'saved_integer_transitions_checked':path_edges,
        'new_starts':0,'new_full_words':0,'budget_floor_pairs_checked':6,
        'sha256':{name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in
                  ('repair_budget.py','repair-checks.jsonl','repair-summary.json','verify_repair.py')}},sort_keys=True,indent=2))

if __name__=='__main__':
    main()
