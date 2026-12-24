"""GROVE1 / 02. Run 5, integer checks and a finite homogeneous bound."""
import json


def emit(kind: str, **kw: object) -> None:
    print(json.dumps(dict(kind=kind, **kw), separators=(",", ":")), flush=True)


def model() -> None:
    # q=5. Normalized overshoot is uniform on (1,5/2].
    k, n, bits = 256, 512, 16
    power = [5**u for u in range(n+1)]
    shift = [max(0, min(bits, (m.bit_length()-1-n)//3)) for m in power]
    lower = upper = 0
    for i in range(1,k+1):
        # At node 0 use lower bound zero. Count words at the other nodes.
        top = 2*k+3*i
        row = [1]
        lo = 0
        for j in range(1,n+1):
            if top*power[lo] <= (2*k << j):
                lo += 1
            padded = [0] + row + [0]
            row = [padded[u]+padded[u+1] for u in range(j+1)]
            row[:lo] = [0]*lo
        live = sum(row)
        upper += live << bits
        if i<k:
            lower += sum(c*((1<<bits)-(1<<(bits-shift[u])))
                         for u,c in enumerate(row))
        if i%64==0:
            emit("grid", node=i, live=live)
    den = k << (n+bits)
    emit("bounds", lower=lower, upper=upper, denominator=den,
         low_ppm=10**6*lower//den, high_ppm=-((-10**6*upper)//den),
         above_quarter=4*lower>den)


def exact(q: int, r: int, d: int) -> None:
    # Inverse inequality for odd x. Start directly at the first odd exit.
    h = 2**d
    start = ((2*h-r)//q+1)|1
    up = through = survived = 0
    for x in range(start, h+1, 2):
        up += 1
        y = (q*x+r)>>1
        if y<=h:
            raise ArithmeticError((x,q,r,d))
        for j in range(1,d*d+1):
            if y & 1:
                y = q*y+r
            y >>= 1
            if y<=h:
                break
            if j==d:
                through += 1
        else:
            survived += 1
    emit("integer", q=q, r=r, d=d, exits=up, through_d=through,
         through_square=survived, quarter=(4*survived>=up))


if __name__ == "__main__":
    emit("start")
    model()
    for d in range(8,21):
        for q,r in ((3,1),(3,-1),(5,1),(7,1)):
            exact(q,r,d)
    emit("complete")
