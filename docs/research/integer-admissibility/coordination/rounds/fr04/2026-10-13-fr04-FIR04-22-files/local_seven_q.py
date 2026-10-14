"""FIR04/22: seven same-numeric-scalar local terminal-Q values with true 54-edge odd ancestry.
Prerecorded: FR04/2026-10-13-fr04-FIR04-22-files/run.md. Python3 stdlib only.
"""
from fractions import Fraction as F

u,z=137528045312,80448749305
s,h=900,6
x=(1<<74)-5
T,WIDTH=1_000_000_000,100_000
U=lambda t:t*z//u
Bs=s+U(s)-h
An,Ad=3**s,2**Bs
assert U(s)==526 and U(s+6)-U(s)==3
assert An>64*Ad
assert 100_000*An>3*(2**17)*Ad
assert x>2**71 and x<2**75
B_Star=F(21218888209,10)
assert F(T+WIDTH+1)<B_Star

def valuation2(k):
    return (k & -k).bit_length()-1

def P_for(j,Y,B):
    return F(Y*2**B,3**j)-x

def one(Q):
    word=[1,1,1,2,2,2+Q]
    ell,r=3,3
    assert 2*ell+5*Q <= 3*r+29
    E=sum(word); n=len(word)
    ps=[0]
    for e in word: ps.append(ps[-1]+e)
    C=sum(3**(n-1-j)*2**ps[j] for j in range(n))
    M=2**(E+2)
    source_res=(3*2**E-C)*pow(3**n,-1,M)%M
    assert source_res%2==1
    low=(An*(x+T))//Ad+1
    high=(An*(x+T+WIDTH)-1)//Ad
    assert high-low>3*M
    src=low+(source_res-low)%M
    while src%3 !=2: src+=M
    assert src <= high and src>2**71
    states={s:src}; Bs_map={s:Bs}; heights={s:h}
    for j,e in enumerate(word):
        t=s+j; Y=states[t]; N=3*Y+1
        assert valuation2(N)==e,(Q,t,e,valuation2(N))
        nextY=N//(2**e)
        assert nextY%2==1 and nextY>2**71
        states[t+1]=nextY
        Bs_map[t+1]=Bs_map[t]+e
        L=t+1+U(t+1)-Bs_map[t+1]
        assert 0<=L<=U(t+1),(Q,t+1,L)
        heights[t+1]=L
    terminal=states[s+6]
    assert terminal%4==3
    reset_e=valuation2(3*terminal+1)
    assert reset_e==1
    next_reset=(3*terminal+1)//2
    assert next_reset%2==1 and next_reset>2**71
    next_height=s+7+U(s+7)-(Bs_map[s+6]+1)
    assert next_height>=0
    clock=P_for(s+6,terminal,Bs_map[s+6])-P_for(s,src,Bs)
    assert clock*F(An,Ad)==F(809,729)
    assert heights[s+6]==6-Q
    assert F(2**E,3**6)==F(2**(9+Q),3**6)
    assert min(states.values())>2**71
    for t,Y in states.items():
        pp=P_for(t,Y,Bs_map[t])
        assert T-1<pp<T+WIDTH+1

    # One deterministic FR03-R9 actual local genealogy at this same integer source.
    incoming=[]
    current=src
    backward_B=Bs
    minH=h; maxH=h; minState=min(states.values())
    for t in range(s-1,s-55,-1):
        candidates=(2,4,6) if current%3==1 else (3,5,7)
        admissible=[]
        for e in candidates:
            numerator=2**e*current-1
            if numerator%3==0:
                Y=numerator//3
                if Y%3!=0: admissible.append((e,Y))
        assert len(admissible)==2,(Q,t,current%3,admissible)
        e,pre=admissible[0]
        assert pre%2==1 and pre%3!=0 and pre>current and pre>2**71
        assert valuation2(3*pre+1)==e
        backward_B-=e
        L=t+U(t)-backward_B
        assert 0<=L<=U(t),(Q,t,L,U(t))
        P=P_for(t,pre,backward_B)
        assert T-1<P<T+WIDTH+1,(Q,t,P)
        minH=min(minH,L);maxH=max(maxH,L);minState=min(minState,pre)
        current=pre
        incoming.append(e)
    assert len(incoming)==54
    assert incoming[0]>=2 and incoming[-1]>=2
    assert current>2**71
    print(f'Q={Q} E={E} c={source_res} M={M} source={src} exit={terminal} L_exit={heights[s+6]} next_reset_e={reset_e} incoming_oldest={current}')
    print(f'   source_h={h} local_out_heights={[heights[t] for t in range(s,s+7)]} incoming_h_minmax=({minH},{maxH})')
    print(f'   min_integer={minState}; earliest_incoming_e={incoming[-1]}, entry_e={incoming[0]}, incoming_surplus={sum(e-1 for e in incoming)}')
    print(f'   back_incoming54_oldest_to_source={list(reversed(incoming))}')
    print(f'   normalized_packet_clock={clock*F(An,Ad)}; exit_to_source_weight_ratio={F(2**E,3**6)}; source_P_clock_band=(1e9,1e9+1e5)')
    return src,terminal

results=[one(Q) for Q in range(7)]
assert len(set(t[0] for t in results))==7
print('PASS: seven exact cone-bound local source/packet/full incoming54 constructions; common numerical root/phase/height and packet clock, distinct integer source/terminal images')
print('SCOPE: NOT a genuine S129 head, original ARR-selected population, same single global path, canonical full cycle or cyclic closure.')
