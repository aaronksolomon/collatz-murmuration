"""Author's alternate-method verification of three saved rooting controls.

No producer import and no new words: numerator by weighted odd-position sum,
phases by backward recurrence, and cut coverage by determinant-two lattice.
This is not an independent noncoauthor mathematical review.
"""
from __future__ import annotations
import base64
import hashlib
import json
import math
from pathlib import Path
import time
import zlib

HERE = Path(__file__).resolve().parent
N, U = 10456, 6597
STARTED = time.monotonic()


def require(ok: bool, label: str) -> None:
    if not ok:
        raise ValueError(label)
    if time.monotonic()-STARTED > 60:
        raise TimeoutError("validation wall ceiling")


def digest(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def numerator(positions: list[int]) -> int:
    weight = 3**(len(positions)-1)
    total = 0
    for position in positions:
        total += weight << position
        weight //= 3
    return total


def main() -> None:
    raw = (HERE/'rooting-evidence.json').read_bytes()
    saved = json.loads(raw)
    require(digest(raw) == '7204708482d8ec5bb0ad9972df18989e317dba0216af298a9bec2fd374c8966c', 'frozen evidence')
    require(saved['producer_sha256'] == digest((HERE/'rooting_probe.py').read_bytes()), 'executed producer bytes')
    D = 2**N-3**U
    require(saved['row'] == [N,U,N-U] and int(saved['determinant_hex'],16) == D, 'row and determinant')
    require(665*N-1054*U == 2 and 665*485-1054*306 == 1, 'determinant two coordinates')
    require(2**1054 < 3**665 and 3**U < 2**N, 'lower bracket')
    pairs = [{'j':485+1054*k, 's':306+665*k, 'walk_height':9-2*k} for k in range(10)]
    for row in pairs:
        j,s = row['j'],row['s']
        require(0<j<N and 0<s<U and 3**s<2**j and 3**(U-s)<2**(N-j), 'contracting pair')
    require(saved['proper_positive_coefficient_pairs'] == pairs, 'complete lattice-line list')
    exceptions = [{'t':row['s'], 'j':row['j'], 'canonical_cap':row['j']-1,
                   'height':row['walk_height']} for row in pairs[:5]]
    require(saved['exceptional_caps'] == exceptions, 'positive-centered subset')
    indices = {row['t']:row['j'] for row in exceptions}
    caps = [N*t//U for t in range(U)]
    tail = [indices.get(t,caps[t]) for t in range(U)]
    power = 3**U
    for d in tail:
        require(2**(N-d-1) < power < 2**(N-d), 'all exact tail ceilings')
        power //= 3
    C = numerator(caps)
    require(saved['canonical_mechanical_root_floor'] == C//D, 'universal upper floor')
    require(saved['grouped_root_floor'] == (3**U-2**U)//D, 'grouped lower floor')
    receipts = []
    backward_steps = 0
    for record in saved['profiles']:
        word = zlib.decompress(base64.b85decode(record['word_b85_zlib'])).decode('ascii')
        require(len(word)==N and word.count('1')==U and set(word)=={'0','1'}, 'saved word shape')
        require(digest(word.encode()) == record['word_sha256'], 'saved word hash')
        positions = [j for j,b in enumerate(word) if b=='1']
        root = numerator(positions)
        require(root == int(record['root_numerator_hex'],16), 'sum versus forward affine root')
        if record['name'] == 'mechanical':
            require(positions == caps, 'mechanical positions')
        elif record['name'] == 'tail_cap':
            require(positions == tail, 'tail positions')
        else:
            require(record['name']=='split_A_mechanical_B_grouped', 'no fourth word')
            require(positions[:2966] == [4701*t//2966 for t in range(2966)], 'split head')
            require(word[4701:] == '1'*3631+'0'*2124, 'split grouped suffix')
            ra = numerator(positions[:2966]); rb = 3**3631-2**3631
            da,db = 2**4701-3**2966,2**5755-3**3631
            require(da>0 and db>0 and ra*db>rb*da, 'split fixedpoint orientation')
            require(665*4701-1054*2966==1, 'split lower-neighbor bracket')
        states = [0]*N
        next_state = root
        for j in range(N-1,-1,-1):
            if word[j]=='1':
                previous,remainder = divmod(2*next_state-D,3)
                require(remainder==0, 'backward odd numerator integrality')
            else:
                previous = 2*next_state
            require(previous>0 and previous%2==int(word[j]), 'positive native rational phase')
            states[j]=previous
            next_state=previous
            backward_steps += 1
        require(states[0] == root, 'backward closed word')
        mh = min(states); mp = [j for j,x in enumerate(states) if x==mh]
        used=0; walks=[]
        for j,b in enumerate(word):
            walks.append(U*j-N*used); used+=int(b)
        cp = [j for j,h in enumerate(walks) if h==max(walks)]
        require(len(mp)==len(cp)==1, 'unique minimum and canonical cut')
        minimum_phase,canonical_phase=mp[0],cp[0]
        canonical=states[canonical_phase]
        rotated=word[minimum_phase:]+word[:minimum_phase]
        rpos=[j for j,b in enumerate(rotated) if b=='1']
        require(all(p<=tail[t] for t,p in enumerate(rpos)), 'minimum tail caps')
        violations=[{'t':t,'j':p,'canonical_cap':caps[t],'tail_cap':tail[t],
                     'height':U*p-N*t} for t,p in enumerate(rpos) if p>caps[t]]
        offset=(canonical_phase-minimum_phase)%N
        weight=rotated[:offset].count('1')
        stream=hashlib.sha256()
        for x in states:
            stream.update((hex(x)+'\n').encode('ascii'))
        expected = {
            'minimum_phase':minimum_phase,'canonical_phase':canonical_phase,
            'minimum_root_floor':mh//D,'displayed_root_floor':root//D,
            'canonical_root_floor':canonical//D,'canonical_minus_minimum_floor':(canonical-mh)//D,
            'minimum_numerator_sha256':digest(hex(mh).encode()),
            'canonical_numerator_sha256':digest(hex(canonical).encode()),
            'canonical_relative_offset':offset,'canonical_relative_odd_count':weight,
            'canonical_relative_walk_height':U*offset-N*weight,
            'minimum_canonical_cap_violations':violations,
            'root_integral':root%D==0,
            'reduced_denominator_bit_length':(D//math.gcd(root,D)).bit_length(),
            'minimum_at_displayed_root':minimum_phase==0,
            'profile_maximum_bit_length':max(states).bit_length(),
            'checked_transitions':N,'phase_numerator_stream_sha256':stream.hexdigest(),
        }
        for key,value in expected.items():
            require(record[key]==value, record['name']+': '+key)
        require(mh<=canonical<=C, 'same-word universal scalar cap')
        receipts.append({'name':record['name'],'min_phase':minimum_phase,'canonical_phase':canonical_phase,
                         'min_floor':mh//D,'canonical_floor':canonical//D,'gap_floor':(canonical-mh)//D})
    require(len(receipts)==3 and backward_steps==3*N, 'validation operation count')
    print(json.dumps({'status':'ACCEPT_AUTHOR_CROSSCHECK','independent_noncoauthor_review':False,
                      'profiles':receipts,'backward_transitions':backward_steps,'cap_entries':U,
                      'integer_trajectories':0,'new_words':0,
                      'sha256':{'rooting-evidence.json':digest(raw),'verify_rooting.py':digest(Path(__file__).read_bytes())},
                      'producer_accounting_correction':{'main_passes':3*N,'duplicate_extractions':485+4701,'total_recurrence_evaluations':3*N+485+4701}},
                     indent=2,sort_keys=True),flush=True)


if __name__=='__main__':
    main()
