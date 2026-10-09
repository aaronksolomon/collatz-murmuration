#!/usr/bin/env python3
"""SPRUCE03/34: exact 3-sample local G3/JH1/JH2 word-path checks.
Read preregistered run.md. NO claim of actual ARR selection/head/cycle."""
from fractions import Fraction
import sys

u,z=137528045312,80448749305
floor=1<<71
D=[
  dict(id="A",x=16098196493149089077939,
       X=16061598777924485457641471,
       d={0:3,11:1,15:1},incoming=3,
       first_end=282922955215528245469111,
       next_word=[1,1,3],second_end=238716243463101957114563),
  dict(id="B",x=28792157307465274138629,
       X=28726701082335394589048831,
       d={0:2,3:1,19:1,24:1},incoming=5,
       first_end=506017070665345645588567,
       next_word=[1,1,4,4],second_end=40026740941301755168627),
  dict(id="C",x=8604359057155670349563,
       X=8584797867018748235350015,
       d={0:2,6:1,22:2},incoming=2,
       first_end=151220088114962065134535,
       next_word=[1,1,2,2,2],second_end=143540943015374147764423)
]

def U(t): return t*z//u
def m(t): return t+U(t)
def valuation(p): assert p>0;return (p&-p).bit_length()-1
def fblock(R,G,Z):
    den=1<<(R+G+1)
    return 2*((pow(3,R)*Z+den-1)//den)

def verify(sample):
    x=sample["x"];X=sample["X"];s=1000;Bs=m(s)-9
    assert Bs==1575 and 2**71+3<=x<2**75 and x%2==1
    states={s:(X,Bs)}
    edges={}
    gadget_exp=[];regular_n=0
    phase=s
    def check(t,Y,B):
        assert 946<=t<=1061
        L=m(t)-B
        assert 0<=L<=U(t),(sample["id"],"badheight",t,L,U(t))
        assert Y>floor and Y%2==1 and Y%3!=0
        assert 0<=B and B>=t
        P=Fraction(Y*(1<<B),pow(3,t))-x
        assert 0<P<200,(sample["id"],"badclock",t,str(P))
        return L
    check(s,X,Bs)
    assert 2<=Fraction(X*(1<<Bs),pow(3,s))-x<4
    def back(e):
        nonlocal phase
        t=phase
        Y,B=states[t]
        numer=(1<<e)*Y-1
        assert numer%3==0,(sample["id"],"nonintegral",t,e)
        prev=numer//3
        assert valuation(3*prev+1)==e
        older=t-1
        Bolder=B-e
        check(older,prev,Bolder)
        assert older not in states
        states[older]=(prev,Bolder)
        edges[older]=e
        phase=older
    def regular(first=False):
        nonlocal regular_n
        Y=states[phase][0]
        if first: e=sample["incoming"]
        else:
            opt=(2,4) if Y%3==1 else (3,5)
            viable=[a for a in opt if ((1<<a)*Y-1)%9 in (3,6)]
            assert viable,(sample["id"],"regular-no-choice",phase)
            e=viable[0]
        back(e);regular_n+=1
    def gadget():
        Y=states[phase][0]
        choices=[e for e in range(5,167) if (((1<<e)*Y+2)%(3**5))==0]
        assert len(choices)==1,(sample["id"],"gadget-choice",phase,choices)
        e=choices[0];gadget_exp.append(e)
        back(e)
        for j in range(3):back(1)
    for j in range(10): regular(first=j==0)
    gadget()
    for j in range(10):regular()
    gadget()
    for j in range(26):regular()
    assert regular_n==46 and len(gadget_exp)==2
    assert phase==946 and len(edges)==54 and len(states)==55
    assert sum(edges.values())<=568
    assert states[946][1]>=1007 and U(946)>=553
    assert max(m(t)-b for t,(Y,b) in states.items())<=523
    assert [edges[j] for j in range(s-28,s-25)]==[1,1,1]
    assert [edges[j] for j in range(s-14,s-11)]==[1,1,1]
    assert all(edges[j]>=2 for j in range(s-25,s-14))
    assert all(edges[j]>=2 for j in range(s-11,s))
    assert all(edges[j]>=2 for j in range(s-54,s-28))
    for t in range(946,s):
        older,Bolder=states[t];e=edges[t]
        assert (3*older+1)>>e==states[t+1][0]
        assert valuation(3*older+1)==e
    incoming_total=sum(edges.values())
    phase=s
    X,B=states[s]
    first_word=[1]*22+[2+sample["d"].get(j,0) for j in range(33)]
    assert len(first_word)==55 and sum(first_word)==93 and sum(sample["d"].values())==5
    for e in first_word+sample["next_word"]+[1]:
        assert valuation(3*X+1)==e,(sample["id"],"badforward",phase,e,valuation(3*X+1))
        X=(3*X+1)>>e
        B+=e;phase+=1
        check(phase,X,B)
        states[phase]=(X,B)
    first_y=states[s+55][0]
    second_y=states[s+55+len(sample["next_word"])][0]
    assert first_y==sample["first_end"] and second_y==sample["second_end"]
    assert fblock(55,38,states[s][0]+1)==first_y+1
    q=sum(sample["next_word"])-len(sample["next_word"])
    assert fblock(len(sample["next_word"]),q,first_y+1)==second_y+1
    assert len(states)>=54+55+len(sample["next_word"])+2
    assert U(946)>max(m(t)-b for t,(Y,b) in states.items() if t<=1000)
    return dict(id=sample["id"],source=sample["X"],root=x,
      gadget_exponents=gadget_exp,earliest=states[946][0],
      earliest_height=m(946)-states[946][1],U946=U(946),
      incoming_exponent_sum=incoming_total,
      reset_sources=[states[s-28][0],states[s-14][0],states[s][0]],
      first_endpoint=first_y,second_endpoint=second_y,
      final_phase=phase,final_integer=X,
      actual_local_edges=54+55+len(sample["next_word"])+1,
      full_legal_height_completion=True)

if __name__=="__main__":
    print("CPython",sys.version.split()[0],"exact integers and Fractions")
    for sample in D: print("PASS",verify(sample),flush=True)
    print("ALL THREE G3/JH1/JH2 exact local-path assertions PASS; NOT a genuine cycle",flush=True)
