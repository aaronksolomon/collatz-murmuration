"""ELM5/06 preregistered exact two-packet admission discriminator.

Finite domain: all weak compositions of Q<=3 among 27 tail exponents at
r=25. Source interval [2^71+3,2^75), first reset marker 3 mod 4, and
optional (explicitly reported) canonical height and physical-floor checks.
The next actual odd orbit is probed only up to phase 103.
"""
from itertools import combinations_with_replacement
from math import comb

U = 137528045312
Z = 80448749305
ROOT_LO = 2**71 + 3
ROOT_HI = 2**75
FLOOR = 2**71
R = 52
TAIL_LEN = 27
SECOND_RUN = 24
S2 = 103
assert ((30*U+Z-1)//Z, (60*U+Z-1)//Z) == (52,103)


def valuation(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1


def source_residue(word: tuple[int,...]) -> tuple[int,int,int,int]:
    p = 0
    num = 0
    for exp in word:
        num = 3 * num + (1 << p)
        p += exp
    total = p
    modulus = 1 << (total + 2)
    c = ((3 * (1 << total) - num) * pow(pow(3,len(word)), -1, modulus)) % modulus
    assert (pow(3,len(word))*c + num-3*(1<<total)) % modulus == 0
    return c, modulus, total, num


def walk(root: int, num_steps: int) -> tuple[list[int], list[int]]:
    xs = [root]
    ee = []
    for _ in range(num_steps):
        val = 3*xs[-1]+1
        e = valuation(val)
        ee.append(e)
        xs.append(val>>e)
    return xs, ee


def admitted_height(word: tuple[int,...]) -> tuple[bool,int,list[int]]:
    prefix = 0
    heights = [0]
    for t,e in enumerate(word,1):
        prefix += e
        heights.append(t+(t*Z)//U-prefix)
    assert heights[-1] == 3 - sum(e-2 for e in word[25:])
    return min(heights)>=0, min(heights), heights


by_q = {q:{'tails':0,'root_candidates':0,'height_legal':0,'physical_floor':0,
           'next_run_24':0,'second_packet':0} for q in range(4)}
candidates=[]
for q in range(4):
    for positions in combinations_with_replacement(range(TAIL_LEN),q):
        by_q[q]['tails'] += 1
        extra=[0]*TAIL_LEN
        for pos in positions:
            extra[pos] += 1
        word = tuple([1]*25+[2+d for d in extra])
        c,mod,total,num=source_residue(word)
        assert len(word)==R and sum(extra)==q
        assert mod>ROOT_HI and c%2==1
        if not ROOT_LO<=c<ROOT_HI:
            continue
        by_q[q]['root_candidates'] += 1
        xs, exponents = walk(c,S2+1)
        assert tuple(exponents[:R]) == word
        assert xs[R] % 4 == 3
        legal, min_height, heights = admitted_height(word)
        if not legal:
            candidates.append({'q':q,'tail_positions':positions,'root':c,'status':'height_illegal','min_height':min_height})
            continue
        by_q[q]['height_legal'] += 1
        if min(xs[:R+1]) < FLOOR:
            candidates.append({'q':q,'tail_positions':positions,'root':c,'status':'floor_illegal','min_state':min(xs[:R+1])})
            continue
        by_q[q]['physical_floor'] += 1
        consecutive=0
        while consecutive<SECOND_RUN and exponents[R+consecutive]==1:
            consecutive+=1
        if consecutive != SECOND_RUN:
            candidates.append({'q':q,'tail_positions':positions,'root':c,'status':'next_one_run_fails',
                               'next_one_run':consecutive,'first_wrong_phase':R+consecutive,
                               'first_wrong_actual_exp':exponents[R+consecutive],
                               'first_image':xs[R],'height_after_packet':heights[-1]})
            continue
        by_q[q]['next_run_24'] += 1
        tail = exponents[R+SECOND_RUN:S2]
        second_valid=(len(tail)==27 and all(v>=2 for v in tail) and xs[S2]%4==3)
        if second_valid:
            cum2=sum(exponents[:S2]);h2=S2+(S2*Z)//U -cum2
            second_valid = 0<=h2<=9
        if second_valid:
            by_q[q]['second_packet'] += 1
        candidates.append({'q':q,'tail_positions':positions,'root':c,'status':'second_packet_valid' if second_valid else 'second_packet_fails',
                           'first_image':xs[R],'next_one_run':consecutive,'next_tail':tail,
                           'second_marker':xs[S2]%4,'second_height':S2+(S2*Z)//U-sum(exponents[:S2])})

for q in range(4):
    assert by_q[q]['tails']==comb(26+q,q)
print('BY_Q')
for q in range(4):
    print(q,by_q[q])
print('CANDIDATES',len(candidates))
for c in candidates:
    print(c)
