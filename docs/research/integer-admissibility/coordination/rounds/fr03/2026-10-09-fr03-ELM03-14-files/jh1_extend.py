"""ELM03/14: deterministically continue BIRCH03/JH1's identical reset endpoints.

No root, source state, phase, word or exponent is chosen after the supplied
witness: the accelerated map and canonical mechanical carrying fix the path.
"""
U=137_528_045_312
Z=80_448_749_305
N=217_976_794_617
V=1055
FLOOR=1<<71
witnesses={
 'A':(16098196493149089077939,282922955215528245469111),
 'B':(28792157307465274138629,506017070665345645588567),
 'C':(8604359057155670349563,151220088114962065134535),
}

def ceildiv(a,b):return (a+b-1)//b

def successor(x):
    y=3*x+1
    e=(y&-y).bit_length()-1
    return y>>e,e

def test(label,root,source):
    print('=== witness',label,'scalar_root=',root,'reset_source_X=',source,'===')
    j=V
    h=4
    x=source
    if not (x>0 and x%2==1):raise ValueError('invalid start')
    B=(j*N)//U-h
    clock_num=x*(1<<B)-root*pow(3,j)
    print('initial: j=',j,'height=',h,'outgoing_e=',successor(x)[1],
          'clock_P>0=',clock_num>0,'clock_P<42=',clock_num<42*pow(3,j),
          'state_floor=',x>=FLOOR)
    assert clock_num>0 and clock_num<42*pow(3,j)
    assert successor(x)[1]==1
    assert x>=FLOOR
    bad=[]
    r=ell=Q=0
    mode='zero'
    word=[]
    states=[(j,x,h)]
    for step in range(200):
        xnext,e=successor(x)
        if mode=='zero':
            if e==1:r+=1
            else:mode='positive';ell+=1;Q+=e-2
        else:
            if e==1:
                # Already at the terminal reset valley j, outgoing edge unconsumed.
                assert x%4==3
                assert ell>=1 and r>=1
                R=r+ell
                G=ell+Q
                output_Z=2*ceildiv(pow(3,R)*(source+1),1<<(R+G+1))
                eq=(output_Z==x+1)
                print('next reset at j=',j,'R=',R,'r=',r,'ell=',ell,'Q=',Q,
                      'terminal_height=',h,'terminal_X=',x,
                      'outgoing_e=',e,'R5_match=',eq,
                      'height_and_floor_all_valid=',not bad)
                print('two-block realized_edges=',R,'actual_word=',word)
                print('earliest_failure=',bad[0] if bad else 'none')
                print('path_states: phase,odd_state,canonical_height')
                for y in states:print(*y,sep=',')
                assert eq
                return {'label':label,'r':r,'ell':ell,'Q':Q,'R':R,'bad':bad,'last':(j,x,h)}
            ell+=1;Q+=e-2
        # apply the just-classified edge
        carry=(j+1)*Z//U-j*Z//U
        hnext=h+carry-(e-1)
        jnext=j+1
        if hnext<0 and not any(x[0]=='canonical_height' for x in bad):
            bad.append(('canonical_height',jnext,hnext,e,carry))
        if xnext<FLOOR and not any(x[0]=='state_floor' for x in bad):
            bad.append(('state_floor',jnext,xnext,e,carry))
        word.append(e)
        j,x,h=jnext,xnext,hnext
        states.append((j,x,h))
    print('no complete reset in 200 steps; earliest failures:',bad[:2])
    return None

if __name__=='__main__':
    outcomes=[]
    for label,(root,source) in witnesses.items():outcomes.append(test(label,root,source))
    print('COMPLETE=',sum(a is not None for a in outcomes),'CLEAN=',sum(a is not None and not a['bad'] for a in outcomes))
