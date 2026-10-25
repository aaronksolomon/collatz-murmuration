#!/usr/bin/env python3
"""Small, read-only certificate checker for the SR01 earliest root branch.

This author-written checker imports no producer and generates no trajectory.
It validates a prefix-free cover by inverse parity addresses and exact counts.
The mathematical implications connecting that cover to a cycle are in the
ONYX1/06 work file; a successful run is not noncoauthor proof review.
"""
from __future__ import annotations
import base64
from fractions import Fraction
import gzip
import hashlib
import json
from pathlib import Path

LOW,HIGH,HORIZON=605,68052,64
LEAF_SHA='5c0a9b9097c5db2f8e7541593c9f7c8a99c90a2ed5197b0900913360881bcae8'


def cylinder(word:str)->tuple[int,int,int]:
    positions=[i for i,bit in enumerate(word) if bit=='1']
    a=len(positions);k=len(word)
    rho=sum(2**i*3**(a-1-t) for t,i in enumerate(positions))
    address=(-rho*pow(3**a,-1,2**k))%(2**k)
    return address,a,rho


def count(address:int,k:int)->tuple[int,int|None]:
    step=2**k
    first=address+step*((LOW-address+step-1)//step)
    total=0;least=None
    for t in range(3):
        x=first+t*step
        if x<=HIGH and x%3:
            total+=1+(HIGH-x)//(3*step)
            least=x if least is None else min(least,x)
    return total,least


def check(leaves:list[dict])->dict:
    ordered=sorted(leaves,key=lambda q:q['word'])
    covered=rejected=0;survivors=[];previous=''
    for q in ordered:
        w=q['word'];k=len(w)
        assert 2<=k<=HORIZON and w.startswith('11') and set(w)<=set('01')
        assert not previous or not w.startswith(previous),'prefix-free cylinders'
        previous=w
        address,a,_=cylinder(w)
        multiplicity,x=count(address,k)
        assert multiplicity>0 and multiplicity==q['count'],'exact cylinder population'
        # Verify the first-crossing/retention label at every source boundary.
        odd=0
        for depth,bit in enumerate(w,1):
            odd+=int(bit)
            if depth<k or q['action']=='survive':
                assert 2**depth<3**odd,'premature coefficient crossing'
        if q['action']=='contract':
            assert 2**k>3**a
            rejected+=multiplicity
        else:
            assert q['action']=='survive' and k==HORIZON and multiplicity==1
            assert q['x']==x
            survivors.append(x)
        covered+=multiplicity
    domain=count(3,2)[0]
    assert covered==domain,'complete finite-domain coverage'
    survivors.sort()
    assert len(survivors)==len(set(survivors))==70
    gap=min(y-x for x,y in zip(survivors,survivors[1:]))
    assert gap==48
    return dict(status='PASS_PREFIX_FREE_GAP_CERTIFICATE',domain=domain,
                leaves=len(leaves),rejected=rejected,survivors=survivors,
                minimum_spacing=gap,independent_noncoauthor_review=False)


def scalar_premises()->dict:
    n,u,N,A=10456,6597,485,306;L,V=n-N,u-A
    D=2**n-3**u;DP=2**N-3**A;DS=2**L-3**V
    assert min(D,DP,DS)>0 and 665*n-1054*u==2 and 665*N-1054*A==1
    assert 2**1054<3**665 and (3**A).bit_length()==N
    assert (3**u-2**u+D-1)//D==LOW
    # Basin-free AOP-R2's strict upper bound on a true integer minimum.
    denominator=2**(6*n)-3**(6*u)
    aop=(denominator+2*u*3**(6*u)-1)//denominator
    assert aop==1324858
    f=[(3**t).bit_length()-1 for t in range(A)]
    head=''.join('1' if k in set(f[:14]) else '0' for k in range(21))
    assert head=='110110110101101101011'
    address,_,_=cylinder(head)
    assert address==1989627>aop
    zero_positions=[k for k,bit in enumerate(head) if bit=='0']
    losses=[Fraction(2**k,3**(head[:k].count('1')+1)) for k in zero_positions]
    alpha=min(losses);assert alpha==Fraction(256,2187)
    F=sum(3**(A-1-t)*2**p for t,p in enumerate(f))
    gap_numerator=DS*F-DP*(3**V-2**V)
    assert 24*D<=gap_numerator<28*D
    height=(F-256*3**(A-7)-4*2**N)//DP
    assert height==68028 and height+24==HIGH
    # Every canonical prefix through64 is coefficient-expanding on this row.
    assert all(n*t//u==(3**t).bit_length()-1 for t in range(65))
    return dict(aop_ceiling=aop,forbidden_head_address=address,
                first_hit_sum_terms=A,nonzero_gap_ceiling_multiple_four=24,
                minimum_ceiling=height,canonical_ceiling_for_this_branch=HIGH,
                canonical_first_hit_floor_agreements=65)



def reconstruct()->tuple[list[dict],int]:
    """Independently rebuild the SAME bounded prefix cover, with no input file."""
    stack=['11'];leaves=[];nodes=0
    while stack:
        word=stack.pop();nodes+=1
        assert nodes<=60000, 'fixed reconstruction budget'
        r,a,_=cylinder(word);k=len(word)
        amount,x=count(r,k)
        if not amount:continue
        if 2**k>3**a:
            leaves.append(dict(word=word,count=amount,action='contract'))
        elif k==HORIZON:
            assert amount==1
            leaves.append(dict(word=word,count=amount,action='survive',x=x))
        else:
            stack.append(word+'1');stack.append(word+'0')
    leaves.sort(key=lambda q:q['word'])
    return leaves,nodes

def main()->None:
    root=Path(__file__).resolve().parent
    data=root/'expansion-leaves.jsonl.gz.b64'
    import sys
    if data.exists() and '--reconstruct' not in sys.argv:
        raw=gzip.decompress(base64.b64decode(data.read_bytes()))
        leaves=[json.loads(line) for line in raw.splitlines()]
        reconstructed_nodes=0
    else:
        leaves,reconstructed_nodes=reconstruct()
        raw=''.join(json.dumps(q,sort_keys=True,separators=(',',':'))+'\n' for q in leaves).encode()
    assert hashlib.sha256(raw).hexdigest()==LEAF_SHA
    result=check(leaves)
    result['reconstructed_prefix_nodes']=reconstructed_nodes
    result['scalar_premises']=scalar_premises()
    bad=[dict(q) for q in leaves];bad[0]['count']+=1
    try:check(bad)
    except AssertionError:result['wrong_count_rejected']=True
    else:raise AssertionError('negative control failed')
    bad=[dict(q) for q in leaves];bad[0]['word']='0'+bad[0]['word'][1:]
    try:check(bad)
    except AssertionError:result['wrong_parity_word_rejected']=True
    else:raise AssertionError('negative control failed')
    result['certificate_sha256']=LEAF_SHA
    result['checker_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
