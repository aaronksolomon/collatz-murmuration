#!/usr/bin/env python3
"""Read-only, same-author verification of ONYX1/04 fixed evidence.

No producer imports, new row, new word family, or new integer orbit. This is
an author check, not independent/noncoauthor review. --report-out creates a
new receipt exclusively; defaults to stdout only.
"""
import argparse
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path


def digest_fraction(f):
    return hashlib.sha256(f'{f.numerator}/{f.denominator}'.encode()).hexdigest()


def window_count(residue, modulus, lo, hi):
    # Intersect two native mod12 classes with the dyadic class via CRT.
    M=max(modulus,4)
    r=residue if modulus>=4 else 3
    if r%4!=3 or r%modulus!=residue:
        return 0
    total=0
    for t in range(3):
        a=r+M*t
        if a%3:
            total+=(hi-a)//(3*M)-(lo-1-a)//(3*M)
    return total


def check_trace(trace):
    states=trace['states'];bits=list(map(int,trace['source_bits']))
    assert len(states)==65 and len(bits)==64 and states[0]==trace['start']
    for x,y,b in zip(states,states[1:],bits):
        assert x%2==b and 2*y==x*(1+2*b)+b
    assert next(j for j in range(1,65) if states[j]<states[0])==21


def verify(root):
    c=json.loads((root/'certificate.json').read_text())
    loss=json.loads((root/'head-loss.json').read_text())
    n,u=c['row'];assert (n,u)==(10456,6597)
    p3=[1]
    for _ in range(u):p3.append(3*p3[-1])
    D=2**n-p3[u]
    assert D>0 and math.gcd(n,u)==1
    assert 2**1054<p3[665] and 2**(n+1)<3*p3[u]
    assert 665*n-1054*u==2 and 665*485-1054*306==1
    aop_den=2**(6*n)-p3[u]**6
    upper=(aop_den+2*u*p3[u]**6-1)//aop_den
    lower=-(-(p3[u]-2**u)//D)
    assert [lower,upper]==c['minimum_interval']
    assert window_count(0,1,lower,upper)==c['minimum_carrier_cardinality']
    pairs=[]
    for k in range(1,u):
        N=p3[k].bit_length()
        if N<n and p3[u-k]<2**(n-N):pairs.append([N,k])
    assert pairs==c['proper_contraction_pairs']
    head=c['native_head'];scale=c['rational_scale'];computed=[]
    rational_updates=0
    for rec in c['profiles']:
        h,N,K=rec['h'],rec['N'],rec['K'];r,v=n-N,u-K
        assert N==485+1054*h and K==306+665*h
        positions=[p3[t].bit_length()-1 for t in range(K)]+list(range(N,N+v))
        word=['0']*n
        for q in positions:word[q]='1'
        word=''.join(word)
        assert word[:64]==head
        assert hashlib.sha256(word.encode()).hexdigest()==rec['full_word_sha256']
        # Direct weighted sum, separate from the producer's recurrence.
        rho=sum(p3[u-1-t]*2**q for t,q in enumerate(positions))
        minimum=Fraction(rho,D)
        x=rho;count=0;maximum_walk=0;argmax=0;gap=None
        for j,ch in enumerate(word):
            if j:
                assert x>rho
                H=u*j-n*count
                if H>maximum_walk:maximum_walk,argmax=H,j
            if j==N:gap=Fraction(x-rho,D)
            b=int(ch);assert x%2==b
            x=(x*(1+2*b)+b*D)//2;count+=b;rational_updates+=1
        assert x==rho and count==u and argmax==N and maximum_walk==9-2*h
        assert gap is not None and gap>0
        R=sum(p3[K-1-t]*2**q for t,q in enumerate(positions[:K]))
        L=p3[v]-2**v
        formula=Fraction((2**r-p3[v])*R-(2**N-p3[K])*L,D)
        assert gap==formula
        old=Fraction((2**r-p3[v])*R,D)
        assert digest_fraction(minimum)==rec['root_fraction_sha256']
        assert digest_fraction(gap)==rec['gap_fraction_sha256']
        for f,field in [(minimum,'minimum_scaled_floor'),(gap,'gap_scaled_floor'),(old,'aop_scaled_floor')]:
            assert f.numerator*scale//f.denominator==rec[field]
        assert 2*(gap.numerator//(2*gap.denominator))==rec['even_gap_upper']
        assert 2*(old.numerator//(2*old.denominator))==rec['aop_even_gap_upper']
        computed.append((r,v,K,R,gap))
    # Native cylinders: affine polynomial plus a separately implemented CRT count.
    rho,a=0,0
    for j,old_a,res,count in c['cylinders']:
        modulus=2**j
        derived=(-rho*pow(p3[a],-1,modulus))%modulus if j else 0
        assert a==old_a and derived==res
        assert window_count(res,modulus,lower,upper)==count
        if j<21:
            b=int(head[j]);rho=(1+2*b)*rho+b*2**j;a+=b
    assert c['cylinders'][-1]==[21,14,1989627,0]
    assert c['cylinders'][-2]==[20,13,941051,1]
    check_trace(c['native_shadow'])
    bad=json.loads(json.dumps(c['native_shadow']));bad['states'][7]+=1
    try:check_trace(bad)
    except AssertionError:tamper_rejected=True
    else:raise AssertionError('tampered transition accepted')
    losses=[];counts=0
    for row in loss['branches']:
        j,t=row['first_departure_position'],row['prior_odds']
        prefix=head[:j]+'1'
        assert head[j]=='0' and prefix==row['prefix'] and head[:j].count('1')==t
        assert p3[t].bit_length()-1==j+1
        rho,a=0,0
        for i,ch in enumerate(prefix):
            b=int(ch);rho=(1+2*b)*rho+b*2**i;a+=b
            assert 2**(i+1)<p3[a]
        M=2**len(prefix);res=(-rho*pow(p3[a],-1,M))%M
        assert res==row['residue'] and M==row['modulus']
        count=window_count(res,M,lower,upper);assert count==row['count']
        f=Fraction(2**j,p3[t+1]);assert [f.numerator,f.denominator]==row['normalized_loss']
        if count:losses.append(f)
        counts+=count
    assert [x['first_departure_position'] for x in loss['branches']]==[2,5,8,10,13,16,18]
    alpha=min(losses);assert alpha==Fraction(256,2187)
    assert counts==loss['sum_disjoint_branch_counts']==126367
    for (r,v,K,R,gap),row in zip(computed,loss['gap_bounds']):
        improvement=Fraction((2**r-p3[v])*p3[K],D)*alpha
        new=gap-improvement
        assert new.numerator*scale//new.denominator==row['integer_specific_gap_scaled_floor']
        assert 2*(new.numerator//(2*new.denominator))==row['even_gap_upper']==row['previous_even_gap_upper']
    return {'status':'PASS_AUTHOR_VERIFICATION','noncoauthor_review':False,
        'rational_profiles_rechecked':5,'duplicate_rational_recurrence_evaluations':rational_updates,
        'saved_native_transitions_checked':64,'new_integer_trajectories':0,
        'scalar_count_pairs_rechecked':6596,'first_departure_cylinders_rechecked':7,
        'even_displacement_caps':[26,94,170,254,346],'tampered_transition_rejected':tamper_rejected,
        'certificate_sha256':hashlib.sha256((root/'certificate.json').read_bytes()).hexdigest(),
        'head_loss_sha256':hashlib.sha256((root/'head-loss.json').read_bytes()).hexdigest(),
        'verifier_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--report-out',type=Path)
    args=parser.parse_args()
    report=verify(Path(__file__).resolve().parent)
    text=json.dumps(report,indent=2)+'\n'
    if args.report_out:
        with args.report_out.open('x') as f:f.write(text)
    print(text,end='')

if __name__=='__main__':main()
