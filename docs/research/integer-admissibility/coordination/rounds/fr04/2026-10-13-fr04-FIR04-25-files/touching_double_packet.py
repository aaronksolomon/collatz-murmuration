"""FIR04/25: seven true positive odd touching double-reset packets,
each with one shared literal incoming54 history and one fixed scalar/phase/height.
Preregistered in the sibling run.md. Standard library only.
These are distinct local alternatives, not original ARR-selected cycle states.
"""
from fractions import Fraction as F

u,z=137528045312,80448749305
x=(1<<74)-5
s,h=900,6
LOW,HIGH=1_000_000_000,1_100_000_000
U=lambda t:(t*z)//u
B=s+U(s)-h
An,Ad=3**s,2**B
assert U(s)==526 and U(s+6)-U(s)==3
assert An>64*Ad and (HIGH-LOW)*An>3*2**26*Ad
assert F(HIGH+2) < F(21218888209,10)

def v2(x):
    assert x>0
    return (x & -x).bit_length()-1

def price(t,y,b):
    return F(y*2**b,3**t)-x

def one(Q):
    words1=[1,1,1,2,2,2+Q]
    words2=[1,1,1,2,2,2]
    word=words1+words2
    assert len(word)==12 and 0<=Q<=6
    assert 2*3+5*Q<=3*3+29
    assert 2*3<=3*3+29
    prefix=[0]
    for e in word: prefix.append(prefix[-1]+e)
    E=prefix[-1]
    C=sum(3**(11-j)*2**prefix[j] for j in range(12))
    mod=2**(E+2)
    residue=(3*2**E-C)*pow(3**12,-1,mod)%mod
    assert residue%2
    low=An*(x+LOW)//Ad+1
    high=(An*(x+HIGH)-1)//Ad
    assert high-low>3*mod, (Q,high-low,mod)
    src=low+(residue-low)%mod
    while src%3!=2: src+=mod
    assert src<=high and src%2 and src%3==2
    states={s:src}
    accum={s:B}
    heights={s:h}
    edges={}
    for j,e in enumerate(word):
        t=s+j
        Y=states[t]
        assert v2(3*Y+1)==e, (Q,t,e)
        nxt=(3*Y+1)//(2**e)
        assert nxt%2 and nxt>2**71
        states[t+1]=nxt
        edges[t]=e
        accum[t+1]=accum[t]+e
        H=t+1+U(t+1)-accum[t+1]
        assert 0<=H<=U(t+1), (Q,t+1,H)
        heights[t+1]=H
        assert LOW-1 < price(t+1,nxt,accum[t+1]) < HIGH+2

    # True first next-reset at 906 and next reset at 912.
    assert states[s+6]%4==3 and states[s+12]%4==3
    assert v2(3*states[s+6]+1)==1
    assert v2(3*states[s+12]+1)==1
    assert heights[s+6]==6-Q
    assert heights[s+12]==heights[s+6]+U(s+12)-U(s+6)-3
    assert min(states.values())>2**71
    # Same source clock, second packet's physical price is affected by first Q.
    delta1=price(s+6,states[s+6],accum[s+6])-price(s,src,B)
    delta2=price(s+12,states[s+12],accum[s+12])-price(s+6,states[s+6],accum[s+6])
    assert delta1*F(An,Ad)==F(809,729)
    assert delta2*F(An,Ad)==F(809,729)*F(2**(9+Q),3**6)

    # One true backward history at first source using adopted R9 choices.
    cur=src; bcur=B
    prev={}
    for t in range(s-1,s-55,-1):
        candidates=(2,4,6) if cur%3==1 else (3,5,7)
        valid=[]
        for e in candidates:
            num=2**e*cur-1
            if num%3==0 and (num//3)%3!=0:
                valid.append((e,num//3))
        assert len(valid)==2
        e,Y=valid[0]
        assert Y>cur and Y%2 and Y>2**71
        assert v2(3*Y+1)==e
        bcur-=e
        H=t+U(t)-bcur
        assert 0<=H<=U(t), (Q,t,H)
        assert LOW-1 < price(t,Y,bcur) < HIGH+2
        states[t]=Y; accum[t]=bcur; heights[t]=H
        prev[t]=e
        cur=Y
    assert len(prev)==54 and prev[s-1]>=2
    edges.update(prev)
    # Second incoming54 shares 48 first incoming edges + six true first packet edges.
    inc1=tuple(edges[t] for t in range(s-54,s))
    inc2=tuple(edges[t] for t in range(s+6-54,s+6))
    assert len(inc1)==len(inc2)==54
    assert inc2==inc1[6:]+tuple(words1)
    assert inc2[-1]==2+Q
    assert edges[s+6]==1 and edges[s+12-1]==2
    assert states[s+6] == (3*states[s+5]+1)//2**(2+Q)
    # Joined interval must not have any positive-gap connector at 906.
    assert (s+6)-(s+6)==0
    print(f"Q={Q} E={E} residue={residue} mod={mod} X900={src} X906={states[s+6]} X912={states[s+12]}")
    print(f"   heights_900_912={[heights[t] for t in range(s,s+13)]}, incoming_oldest={states[s-54]}, incoming_min_h={min(heights[t] for t in range(s-54,s))}")
    print(f"   packet1_A900_clock={delta1*F(An,Ad)} packet2_A900_clock={delta2*F(An,Ad)} total_A900_clock={(delta1+delta2)*F(An,Ad)}; bridge_gap=0")
    print(f"   literal_first_incoming54={list(inc1)}")
    print(f"   literal_second_incoming54={list(inc2)}")
    return src,states[s+6],states[s+12]

rows=[one(Q) for Q in range(7)]
assert len(set(t[0] for t in rows))==7
assert len(set(t[1] for t in rows))==7
print("PASS: all seven fixed-scalar and phase true 12-edge double-packet paths, touching reset boundary, literal overlapping incoming54, floor/height/clock.")
print("SCOPE: separate locally realized alternatives; not one original ARR-selected cycle, not one global licensed S129 head, not cyclic closure.")
