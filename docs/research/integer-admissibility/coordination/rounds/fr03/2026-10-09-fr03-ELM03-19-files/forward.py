#!/usr/bin/env python3
"""ELM03/19: deterministic bounded future of six already fixed local packets.

Only previously certified A/C full-word packet integers and exponents;
not a root, phase, or cycle search.
"""
import hashlib
import json
from pathlib import Path
from fr03_elm03_17_same_root import ROOTS, U, Z, R, ELL, FLOOR, bit, v2

DATA = json.loads(Path('/mnt/data/fr03_elm03_17_results.json').read_text())
CASES = {'A':[1000,38531079682,59222476010],
         'C':[1000,33100047697,90798102340]}
N_FORWARD = 1024


def source_packet(label,s):
    original=next(a for a in ROOTS if a[0]==label)
    root=original[1]
    if s==1000:
        X=original[2]
        dd=original[3]
        positions=tuple(sorted(j for j,n in dd.items() for k in range(n)))
        return root,X,positions
    records=next(r for r in DATA['roots'] if r['witness_root']==label)
    hit=next(h for h in records['new_nonoverlap'] if h['phase']==s)
    assert len(hit['positions'])==5
    return root,int(hit['X']),tuple(hit['positions'])


def forward_one(label,s):
    root,X,positions=source_packet(label,s)
    excess=[0]*33
    for i in positions:excess[i]+=1
    assert len(excess)==33 and sum(excess)==5
    y=X
    h=9
    for j in range(55):
        t=s+j
        e=1 if j<22 else 2+excess[j-22]
        assert v2(3*y+1)==e,(label,s,'original_word',j)
        yn=(3*y+1)>>e
        hn=h+bit(t)-(e-1)
        assert yn>FLOOR and yn%2==1 and yn%3!=0 and hn>=0
        h,y=hn,yn
    assert v2(3*y+1)==1
    t=s+55
    yn=(3*y+1)//2
    hn=h+bit(t)
    assert yn>FLOOR and yn%2==1 and yn%3!=0 and hn>=0
    h,y=hn,yn
    original_56_state=[s+56,str(y),h]
    steps=[]
    first_failure=None
    for i in range(N_FORWARD):
        t=s+56+i
        assert 0<t<U
        e=v2(3*y+1)
        yn=(3*y+1)>>e
        hn=h+bit(t)-(e-1)
        step={'at_t':t,'e':e,'mechanical_bit':bit(t),'L_before':h,
              'L_after':hn,'X_before':str(y),'X_after':str(yn)}
        reason=None
        if yn<=0 or yn%2==0:reason='nonpositive_or_even_integer'
        elif hn<0:reason='canonical_negative_height'
        elif yn<FLOOR:reason='below_2^71_floor'
        elif yn%3==0:reason='divisible_by_3'
        if reason:
            first_failure={'reason':reason,'offset_after_local_56':i+1,
                           'first_failing_edge':step,'preceding_4_edges':steps[-4:]}
            break
        steps.append(step)
        y,h=yn,hn
    return {
        'label':label,'scalar_root':str(root),'s':s,'source_X':str(X),
        'five_positive_excess_positions':list(positions),
        'first_56_verified':True,'source_L':9,'source_outgoing_56_state':original_56_state,
        'new_actual_edges_accepted':len(steps),
        'first_failure':first_failure,
        'last_verified':[s+56+len(steps),str(y),h],
    }


def main():
    results=[forward_one(a,s) for a, ss in CASES.items() for s in ss]
    output={'scope':'6 frozen FG3 packets, 1024 deterministic successors maximum each',
            'cases':results}
    payload=json.dumps(output,sort_keys=True,separators=(',',':'))
    path=Path('/mnt/data/fr03_elm03_19_forward.json')
    path.write_text(json.dumps(output,sort_keys=True,indent=2)+'\n')
    print(json.dumps({'cases':[{'root':r['label'],'s':r['s'],
          'verified_new':r['new_actual_edges_accepted'],
          'first_failed':None if r['first_failure'] is None else {
               'reason':r['first_failure']['reason'],
               'offset':r['first_failure']['offset_after_local_56'],
               'phase':r['first_failure']['first_failing_edge']['at_t'],
               'e':r['first_failure']['first_failing_edge']['e'],
               'L_before':r['first_failure']['first_failing_edge']['L_before'],
               'L_after':r['first_failure']['first_failing_edge']['L_after']}}
          for r in results],
          'canonical_sha256':hashlib.sha256(payload.encode()).hexdigest(),
          'full_result':str(path)},indent=2))


if __name__=='__main__':
    main()
