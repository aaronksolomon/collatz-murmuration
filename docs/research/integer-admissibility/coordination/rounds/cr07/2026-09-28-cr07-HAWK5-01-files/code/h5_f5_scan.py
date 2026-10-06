#!/usr/bin/env python3
import argparse, math, csv

LOG2=math.log(2.0)
LOG3=math.log(3.0)
CG=7200.0*(3.409+1.705)*LOG3
C=1.0+2.0/LOG3

def closest_n(u):
    n=int(u*math.log2(3.0))
    p3=3**u
    while 2**n <= p3:
        n+=1
    while n>0 and 2**(n-1) > p3:
        n-=1
    return n

def mech_root(u,n):
    D=2**n-3**u
    sw=0
    for t in range(u):
        mt=(n*t)//u
        sw += (3**(u-1-t))*(2**mt)
    return sw/D

def support_ceiling(u,n,s):
    z=n-u
    lam=math.exp(n*LOG2-u*LOG3)
    mm=mech_root(u,n)
    ms=(z+s-1)//s - 1
    Bs=((ms-1)+(2.0**(-ms)))/6.0 if ms>=1 else 0.0
    q=2.0**(-z/u)
    Rs=(u - 2.0*s/(1.0-q))/6.0
    Gu=CG*max(math.log(C*u)+3.1,1000.0)
    psi=math.ceil((u-s)/s)*LOG3 - Gu - math.log(4.0*s/3.0) - 2.0*LOG2
    As=max(0.0, psi/(6.0*LOG2))
    Ds=max(0.0,As,Bs,Rs)
    X=mm-Ds/(lam-1.0)
    return lam,mm,X,As,Bs,Rs

def first_fires(u,n,s,hmax,floorv):
    z=n-u
    lam,mm,X,As,Bs,Rs=support_ceiling(u,n,s)
    if X <= floorv:
        return {"pre":True,"X":X,"As":As,"Bs":Bs,"Rs":Rs}
    qhit=None; hhit=None; unresolved=False
    for h in range(hmax+1):
        y=(2.0**h)*lam*X/3.0
        b=max(1,math.ceil(y-1e-14))
        phi=1.0-2.0**(-(h+1))
        qmass=u-(z-s)-2*b
        if qhit is None and qmass>0:
            Uq=mm-phi*qmass/(12.0*(lam-1.0))
            margin=floorv-Uq
            if abs(margin)<1e-8:
                unresolved=True
            elif margin>0:
                qhit=(h,b,Uq,margin)
        P=min(s,b)+min(u-2*s+z,b)
        if hhit is None and P<u:
            Uh=mm-phi*(u-P)/(6.0*(lam-1.0))
            margin=floorv-Uh
            if abs(margin)<1e-8:
                unresolved=True
            elif margin>0:
                hhit=(h,b,Uh,margin,P)
    return {"pre":False,"X":X,"As":As,"Bs":Bs,"Rs":Rs,
            "qhit":qhit,"hhit":hhit,"unresolved":unresolved}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--u-max",type=int,default=512)
    ap.add_argument("--h-max",type=int,default=12)
    ap.add_argument("--floor",type=float,default=7.0)
    ap.add_argument("--csv",default="h5_f5_scan_hits.csv")
    a=ap.parse_args()
    counts=dict(rows=0,strata=0,pre=0,q7=0,h5=0,h5_only=0,q7_only=0,both=0,neither=0,unresolved=0)
    hits=[]
    for u in range(3,a.u_max+1):
        n=closest_n(u); z=n-u
        if math.gcd(n,u)!=1 or not (0<z<u) or 2**n-3**u<=1:
            continue
        counts["rows"]+=1
        for s in range(1,z+1):
            counts["strata"]+=1
            r=first_fires(u,n,s,a.h_max,a.floor)
            if r["pre"]:
                counts["pre"]+=1
                continue
            q=bool(r["qhit"]); h=bool(r["hhit"])
            if r["unresolved"]: counts["unresolved"]+=1
            if q: counts["q7"]+=1
            if h: counts["h5"]+=1
            if q and h: counts["both"]+=1
            elif h:
                counts["h5_only"]+=1
                hh=r["hhit"]
                hits.append((u,n,z,s,hh[0],hh[1],r["X"],hh[2],hh[3],hh[4],r["Bs"],r["Rs"]))
            elif q: counts["q7_only"]+=1
            else: counts["neither"]+=1
    with open(a.csv,"w",newline="") as fh:
        w=csv.writer(fh)
        w.writerow(["u","n","z","s","h","b","X_s","U_H5","margin","P_sb","B_s","R_s"])
        w.writerows(hits)
    print("COUNTS", " ".join(f"{k}={v}" for k,v in counts.items()))
    print("H5_ONLY_SAMPLE")
    for row in hits[:25]:
        print(",".join(str(x) for x in row))

if __name__=="__main__":
    main()
