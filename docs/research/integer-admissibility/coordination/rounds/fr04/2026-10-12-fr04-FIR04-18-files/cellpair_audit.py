"""Independent FIR04 CELLPAIR/LCLOCK exact arithmetic, read run.md first."""
from fractions import Fraction as F
u=137528045312; z=80448749305; S=F(1023,512); K=56
dmax=12*z-7*u
assert dmax==2688674476 and 50*dmax<u
print('dmax',dmax,'u-50*dmax',u-50*dmax)
cases=[('all',F(145893750,17),20,4000000,2824,917503),
('hard',F(39975191,1088),10,1000000000,18,895),
('ell25 m19',F(21073604627,8704),19,20000000,773,458751),
('ell25 m20',F(21073604627,8704),20,20000000,71,917503),
('ell26..44',F(32056005465,4352),20,4000000,1738,917503)]
for name,M,m,T,count,g in cases:
 t=2**(m-1)+30
 q=(u-1)//T
 loss=90+3*t+K*S*(1+q)
 L=M-loss
 w=L/(20*K)
 n=w.numerator//w.denominator+1
 assert L>0 and n==count and 7*2**(m-3)-1==g
 print(name,'theta',t,'T',T,'Q',q,'loss',loss,'later>',L,'one matching>',w,'pairs',n,'Gamma>=Lk+',g)
for H in range(101):
 s=sum(F(1,2**max(0,7*i//12-H)) for i in range(12*(H+35)//7+5))
 assert s/3 < F(4*(H+1),7)+1
print('PASS five exact rows, cell width, and LC geometric envelope sample H=0..100')
