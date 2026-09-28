#!/usr/bin/env python3
import argparse, math, csv
from h5_f5_scan import closest_n, support_ceiling

def compare(u,n,s,hmax,floorv):
    z=n-u
    lam,mm,X,As,Bs,Rs=support_ceiling(u,n,s)
    if X<=floorv:
        return {"pre":True}
    h5=None; qfull=None
    for h in range(hmax+1):
        phi=1.0-2.0**(-(h+1))
        b=max(1,math.ceil((2.0**h)*lam*X/3.0-1e-14))
        P=min(s,b)+min(u-2*s+z,b)
        if h5 is None and P<u:
            Uh=mm-phi*(u-P)/(6.0*(lam-1.0))
            if floorv-Uh>1e-8:
                h5=(h,b,Uh,floorv-Uh,P)
        for k in range(1,u):
            if k*(z-s)+(2**k)>=u:
                break
            r=max(1,math.ceil((2.0**h)*lam*X/(3.0**k)-1e-14))
            mass=u-k*(z-s)-(2**k)*r
            if mass<=0:
                continue
            Uq=mm-phi*mass/(12.0*(lam-1.0))
            if floorv-Uq>1e-8:
                cand=(h,k,r,Uq,floorv-Uq,mass)
                if qfull is None:
                    qfull=cand
                break
    return {"pre":False,"h5":h5,"qfull":qfull,"X":X}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--u-max",type=int,default=512)
    ap.add_argument("--h-max",type=int,default=12)
    ap.add_argument("--floor",type=float,default=7.0)
    ap.add_argument("--csv",default="h5_f5_vs_full_q7_hits.csv")
    a=ap.parse_args()
    counts=dict(rows=0,strata=0,pre=0,qfull=0,h5=0,both=0,h5_only=0,q_only=0,neither=0)
    cert=[]
    for u in range(3,a.u_max+1):
        n=closest_n(u); z=n-u
        if math.gcd(n,u)!=1 or not(0<z<u) or 2**n-3**u<=1:
            continue
        counts["rows"]+=1
        for s in range(1,z+1):
            counts["strata"]+=1
            r=compare(u,n,s,a.h_max,a.floor)
            if r["pre"]:
                counts["pre"]+=1; continue
            h=bool(r["h5"]); q=bool(r["qfull"])
            if h: counts["h5"]+=1
            if q: counts["qfull"]+=1
            if h and q: counts["both"]+=1
            elif h:
                counts["h5_only"]+=1
                cert.append((u,n,z,s,r["X"])+tuple(r["h5"]))
            elif q: counts["q_only"]+=1
            else: counts["neither"]+=1
    with open(a.csv,"w",newline="") as fh:
        w=csv.writer(fh)
        w.writerow(["u","n","z","s","X_s","h","b","U_H5","margin","P_sb"])
        w.writerows(cert)
    print("COUNTS"," ".join(f"{k}={v}" for k,v in counts.items()))
    print("H5_ONLY_AFTER_FULL_Q7")
    for row in cert[:50]: print(",".join(str(x) for x in row))

if __name__=="__main__":
    main()
