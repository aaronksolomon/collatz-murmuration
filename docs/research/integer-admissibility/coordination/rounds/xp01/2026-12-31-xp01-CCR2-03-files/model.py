import math
def H(a): return -a*math.log2(a)-(1-a)*math.log2(1-a)
def expected_A(B):
    k=(B-1)//8
    return sum(math.comb(2*B,j) for j in range(1,k+1))*(0.75**B)/3
def pred_min(n, draws):
    cdf=0.0
    for x in range(n+1):
        cdf+=math.comb(n,x)/2**n
        if draws*cdf>=0.5: return x
    return n
for B in (72,100,150,200,300,500,1000):
    A=expected_A(B); k=(B-1)//8
    w=pred_min(2*B,2*A)+k
    print(B, f"A~{A:.3g}", "pred window min", w, f"ratio {w/B:.3f}", f"2B/3={2*B/3:.1f}")
# asymptote: log2 A / B -> 2H(1/16)+log2(3/4); partner min share alpha with 2(1-H(alpha)) = that
c=2*H(1/16)+math.log2(0.75)
lo,hi=0.01,0.5
for _ in range(60):
    mid=(lo+hi)/2
    if 2*(1-H(mid))>c: lo=mid
    else: hi=mid
print("log2A/B ->",round(c,4),"alpha",round(lo,4),"asymptotic ratio 2alpha+1/8 =",round(2*lo+0.125,4))
