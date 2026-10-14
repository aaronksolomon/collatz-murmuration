"""Exact FIR04/21 two-terminal-Q local physical packets and CPR1 P0112 replay.
Preregistered in sibling run.md. Python 3 standard-library only.
One numeric root scalar != licensed S129 head or selected global cycle.
"""
from fractions import Fraction as F

u,z=137528045312,80448749305
x=(1<<74)-5
s,h=900,3
LOW,HIGH=1_000_000_000,1_000_100_000
U=lambda t:(t*z)//u
B_s=s+U(s)-h
A_num,A_den=3**s,2**B_s
assert U(s)==526 and U(s+6)==529
assert A_num>8*A_den and HIGH< F(21218888209,10)
print("LOCAL SCALAR: x=",x,"s=",s,"h=",h,"B_s=",B_s,"C6=",U(s+6)-U(s))
def pkt(tag,word):
    r,ell=3,3
    Q=sum(e-2 for e in word[r:])
    E=sum(word);R=len(word)
    assert word[:r]==[1]*r and all(e>=2 for e in word[r:]) and R==6
    assert 2*ell+5*Q <= 3*r+29
    ps=[0]
    for e in word:ps.append(ps[-1]+e)
    C=sum(3**(R-1-i)*2**ps[i] for i in range(R))
    M=2**(E+2)
    c=((3*(2**E)-C)*pow(3**R,-1,M))%M
    low=(A_num*(x+LOW))//A_den +1
    high=(A_num*(x+HIGH)-1)//A_den
    assert high-low>3*M, (tag,high-low,M)
    X=low+(c-low)%M
    while X%3==0: X+=M
    assert X<=high and X%2 and X%3
    print("PACKET",tag,"word",word,"Q",Q,"E",E,"source",X,"residue",c,"modulus",M)
    states=[X]
    for i,e in enumerate(word):
        n=3*states[-1]+1
        pow2=(n&-n).bit_length()-1
        assert pow2==e, (tag,i,e,pow2)
        nxt=n//(2**e);assert nxt%2==1 and nxt>2**71
        states.append(nxt)
    assert states[-1]%4==3
    ph=[]
    for j,Y in enumerate(states):
        L=s+j+U(s+j)-(B_s+ps[j])
        assert 0<=L<=U(s+j),(tag,j,L)
        P=F((2**(B_s+ps[j]))*Y,3**(s+j))-x
        assert LOW<P<HIGH+1
        ph.append((L,P))
    clock=ph[-1][1]-ph[0][1]
    expected=F(809,729)*F(A_den,A_num)
    assert clock==expected,(clock,expected)
    print("   heights",[a for a,_ in ph],"end",states[-1],"min_state",min(states))
    print("   exact packet clock / (1/A_s)",clock*F(A_num,A_den))
    return clock,ph[-1][0],states
c0,L0,y0=pkt("Q0",[1,1,1,2,2,2])
c3,L3,y3=pkt("Q3",[1,1,1,2,2,5])
assert c0==c3 and L0-L3==3
print("EQUALITY: same phase/root scalar/height, exact clock Q0==Q3, exit height difference",L0-L3)

# Saved *biased finite* CPR1/14 actual odd prefix. No original ARR membership.
seed_root=28086369906650861427707
exps=[1,2,1,2,1,2,2,1,2,1,2,2,1,2,1,2,1,1,1,1,2,1,1,1,1,3,1,4,2,2,1,2,1,1,2,1,1,2,2,1,1,3,1,1,1,1,3,1,1,1,1,1,1,1,3,2,1,2,1,2,3,2,1,1,1,1,2,1,1,1,2,1,1,1,2,1,2,2,2,2,2,1,2,1,1,2,1,2,3,1,2,1,2,1,2,1,1,1,3,3,1,1,1,1,1,7,1,1,3,1,1,1,1,3,1,2,1,1,1,3,3,3,1,4]
states=[seed_root]; ptotal=[0]
for e in exps:
    n=3*states[-1]+1
    val=(n&-n).bit_length()-1
    assert val==e
    states.append(n//(2**e)); ptotal.append(ptotal[-1]+e)
Hs=[j+U(j)-ptotal[j] for j in range(len(states))]
assert Hs[124]==-1 and min(Hs[:124])>=0
a,v,b=58,62,116
gap=exps[v:b]
J=sum(e-1 for e in gap)
C=U(b)-U(v)
print("P0112 PREFIX: root",seed_root,"edges",len(exps),"first_h_failure",124, "H124",Hs[124])
print("P0112 length3 actual source",a,"first_reset",v,"next_local_same_length_source",b)
print("P0112 gap: actual edges",len(gap),"J",J,"C",C,"L_v",Hs[v],"L_b",Hs[b],
      "refund C-J",C-J,"max_L",max(Hs[v:b+1]),"min_L",min(Hs[v:b+1]))
print("P0112 endpoints: Xv",states[v],"Xb",states[b],"gapWord",gap)
pvalue=lambda t:F(states[t]*2**ptotal[t],3**t)-seed_root
clock=pvalue(b)-pvalue(v)
assert clock>0
print("P0112 exact gap normalized clock:",clock)
markers=[]
for j in range(v,b):
    if exps[j]==1 and exps[j-1]>=2:
        rr=0
        while j+rr<len(exps) and exps[j+rr]==1: rr+=1
        kk=j+rr;ell=0
        while kk+ell<len(exps) and exps[kk+ell]>=2:ell+=1
        if ell:
            QQ=sum(exps[t]-2 for t in range(kk,kk+ell))
            cone=2*ell+5*QQ<=3*rr+29
            markers.append((j,rr,ell,QQ,j+rr+ell,cone,Hs[j]))
print("P0112 intervening actual reset blocks (start,r,ell,Q,reset,cone,height)",markers)
assert markers and any(m[2]!=3 or not m[5] for m in markers)
print("PASS: two physical equal-price different-Q local packets and independent 124-step P0112 gap replay")
