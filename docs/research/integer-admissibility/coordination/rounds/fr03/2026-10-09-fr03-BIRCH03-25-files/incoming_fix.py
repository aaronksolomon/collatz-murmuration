#!/usr/bin/env python3
"""BIRCH03/25: preregistered exact 54-edge multi-reset incoming check.

This is a bounded audit of JH3/23's three unchanged scalar-root witnesses,
not a full ARR-selected mass or cyclic-orbit construction. Standard library only.
"""
from fractions import Fraction
from hashlib import sha256
import json
import sys

s, h = 1000, 9
u, z = 137528045312, 80448749305
floor_state = 1 << 71
WITNESSES = (
    ("A", 16061598777924485457641471, 16098196493149089077939, 3),
    ("B", 28726701082335394589048831, 28792157307465274138629, 5),
    ("C", 8584797867018748235350015, 8604359057155670349563, 2),
)

def U(t):
    return t*z//u

def v2(v):
    assert v > 0
    return (v & -v).bit_length()-1

def regular(y):
    opts = (2,4) if y%3==1 else (3,5)
    for e in opts:
        V = ((1<<e)*y - 1)//3
        if ((1<<e)*y-1)%3 == 0 and V%3 != 0:
            return e
    raise AssertionError("no prime-to-three regular inverse")

def special(y, target):
    opts = [e for e in range(2,20) if ((1<<e)*y)%27==target]
    assert len(opts)==1, (y,target,opts)
    return opts[0]

def one_path(label, X, x, eprev, bit1, bit2):
    t=s
    cur=X
    ht=h
    scale=Fraction(3**s,1<<(s+U(s)-h))
    clock=Fraction(cur,1)/scale-x
    assert 2<=clock<4, (label,clock)
    origclock=clock
    byphase={}
    maxheight=ht
    minclock=clock
    gcdcount=0
    gadgets=[]
    def backward(e,mark):
        nonlocal t,cur,ht,scale,clock,maxheight,minclock,gcdcount
        assert t>=947
        num=(1<<e)*cur-1
        assert num%3==0
        old=num//3
        assert old>0 and (e==1 or old>cur), (mark,t,e,old,cur)
        assert old%2==1 and old%3!=0 and old>=floor_state
        assert v2(3*old+1)==e
        assert 3*old+1==(1<<e)*cur
        htold=ht+e-1-(U(t)-U(t-1))
        assert 0<=htold<=U(t-1),(label,mark,t,e,htold)
        scaleold=scale*Fraction(1<<e,3)
        clockold=clock-Fraction(1,3)/scaleold
        assert clockold==Fraction(old,1)/scaleold-x,(label,mark,t)
        assert 0<clockold<4,(label,mark,t,e,str(clockold))
        byphase[t-1]=e
        maxheight=max(maxheight,htold)
        minclock=min(minclock,clockold)
        t-=1
        cur,ht,scale,clock=old,htold,scaleold,clockold
        gcdcount+=1

    # 10 regular inverse positive edges, preserving the JH1 first predecessor.
    for i in range(10):
        e=eprev if i==0 else regular(cur)
        backward(e,"regular_1")
    assert t==s-10
    e=special(cur,7 if bit1==0 else 25)
    gadgets.append((7 if bit1==0 else 25,e))
    backward(e,"gadget_positive_1")
    backward(1,"gadget_zero_1")
    assert t==s-12

    for i in range(10):
        backward(regular(cur),"regular_2")
    assert t==s-22
    e=special(cur,7 if bit2==0 else 25)
    gadgets.append((7 if bit2==0 else 25,e))
    backward(e,"gadget_positive_2")
    backward(1,"gadget_zero_2")
    assert t==s-24

    for i in range(30):
        backward(regular(cur),"regular_3")
    assert t==s-54 and gcdcount==54
    assert maxheight<=245
    assert set(p for p,e in byphase.items() if e==1)=={s-24,s-12}
    oldest=cur
    earliest_height=ht
    eword=[byphase[p] for p in range(s-54,s)]
    assert len(eword)==54
    assert eword[30]==1 and eword[42]==1
    assert eword[31:42] and all(e>=2 for e in eword[31:42])
    assert all(e>=2 for e in eword[43:])

    # Full true forward replay from precisely this oldest integer.
    y=oldest
    L=earliest_height
    for t0,e in enumerate(eword,start=s-54):
        assert v2(3*y+1)==e,(label,t0,e)
        y=(3*y+1)//(1<<e)
        L=L+1+(U(t0+1)-U(t0))-e
        assert L>=0
        assert y>floor_state and y%2==1 and y%3!=0
    assert y==X and L==h
    b=bytes(eword)
    return {
      "label":label, "gadget_choices":[bit1,bit2],
      "gadget_targets_and_exponents":gadgets,
      "oldest_phase":s-54,"oldest_integer":str(oldest),
      "oldest_height":earliest_height,
      "max_incoming_height":maxheight,
      "min_incoming_clock":str(minclock),
      "source_phase":s,"source_integer":str(X),"scalar_root":str(x),
      "incoming_word_sha256":sha256(b).hexdigest(),
      "incoming_exponents":eword,
      "zero_edge_phases":[s-24,s-12],
      "two_earlier_complete_reset_blocks":True,
      "exact_forward_replay":True,
      "all_exact_same_root_phases":True,
      "original_ARR_selection_attached":False,
      "S129_head_attached":False,
      "cyclic_seam_closed":False,
    }

def main():
    results=[]
    for label,X,x,eprev in WITNESSES:
        for a in (0,1):
            for b in (0,1):
                results.append(one_path(label,X,x,eprev,a,b))
    assert len(results)==12
    assert len({v["oldest_integer"] for v in results})==12
    print(json.dumps({
      "run":"BIRCH03-25","python":sys.version.split()[0],
      "num_paths":len(results),"fixed_distinct_scalar_roots":3,
      "all_local_checks_passed":True,
      "results":results},indent=2,sort_keys=True))
if __name__=="__main__":
    main()
