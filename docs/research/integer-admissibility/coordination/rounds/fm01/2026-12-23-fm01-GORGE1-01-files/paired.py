"""FM01/GORGE1. Signed rational multiplication, even at every second step."""
import csv
from collections import Counter


def allowed(k: int, q2: int, sign: int) -> int | None:
    n = q2*k + sign*(k & 1)
    return None if n % 4 else n // 4


def guard(q2: int, d: int, bound: int) -> int:
    # Returns number of passes before the first tie, censored at bound.
    s = pow(q2,d,4**bound)
    for i in range(bound):
        r = s % 4
        if r == 2:
            return i
        s = (q2*s + (1 if r==3 else -r)) // 4
    return bound


def extra(k: int, q2: int, sign: int, horizon: int) -> int:
    for i in range(horizon):
        nxt = allowed(k,q2,sign)
        if nxt is None:
            return i
        k = nxt
    return horizon


def direct(q: int, k: int, sign: int, d: int) -> bool:
    n = 2*k
    for _ in range(d):
        for _ in range(2):
            n = (q*n + sign*(n & 1)) // 2
        if n & 1:
            return False
    return True


def paired(q: int, write) -> None:
    a = q*q
    # Positive-sign passing starts and current endpoints. Include zero in tree only.
    alive = [(0,0)]
    for d in range(1,17):
        scale = 4**(d-1)
        lift = a**(d-1)
        alive = [(k+scale*b,n) for k,v in alive for b in range(4)
                 if (n := allowed(v+lift*b,a,1)) is not None]
        if len(alive) != 2**d:
            raise ValueError(("prefix count",q,d))
        if d <= 6:
            for s in (1,-1):
                direct_set = {k for k in range(1,4**d) if direct(q,k,s,d)}
                if direct_set != {s*k % 4**d for k,v in alive if k}:
                    raise ValueError(("sign",q,d,s))
        maxima = [(-1,0)]*3
        survived = Counter()
        g = guard(a,d,128)
        for k,v in alive:
            if not k:
                continue
            w = a**d - v
            p = extra(v,a,1,128)
            m = extra(w,a,-1,128)
            b = min(p,m)
            if b > g or max(p,m)==128:
                raise ValueError(("guard or censored",q,d,k,p,m,g))
            for i,(value,root) in enumerate([(p,k),(m,4**d-k),(b,k)]):
                maxima[i] = max(maxima[i],(value,-root))
                survived[i] += int(value>0)
        row = [q,d,len(alive)-1,g]
        for i,(v,k) in enumerate(maxima):
            row.extend([survived[i],v,-k])
        write(row)
        print("pair",*row)


def scan(q: int, write) -> None:
    a = q*q
    h = ((a-1)&(1-a)).bit_length()-1
    records = []
    for d in range(1,65537):
        cap = 4*d.bit_length()+6
        y = guard(a,d,cap+1)
        if y > cap:
            raise ValueError(("conjecture",q,d,cap))
        records.append(y)
        if d & (d-1) == 0:
            print("maximum",q,d,max(records),records.index(max(records))+1)
    for length in range(1,11):
        period = 2**max(0,2*length-h)
        k = max(0,length-(h+1)//2)
        denom = 2 if h%2 and 2*length>h else 1
        if period > len(records):
            continue
        count = sum(v >= length for v in records[:period])
        if count*denom*4**k != period*3**k:
            raise ValueError(("density",q,length,count))
        write([q,length,period,count])
    print("density ok",q)


if __name__ == "__main__":
    with open("pairs.csv","w",newline="") as fp, open("density.csv","w",newline="") as fd:
        def writer(f, row):
            csv.writer(f,lineterminator="\n").writerow(row)
            f.flush()
        writer(fp,["q","d","population","guard","plus1","plusMax","plusRoot",
                   "minus1","minusMax","minusRoot","joint1","jointMax","jointPlusRoot"])
        writer(fd,["q","length","period","pass"])
        for q in (3,5,7,9):
            paired(q,lambda row: writer(fp,row))
            scan(q,lambda row: writer(fd,row))
