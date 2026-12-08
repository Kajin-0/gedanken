import mpmath as mp
from math import factorial
iv=mp.iv;iv.dps=40
print('mpmath',mp.__version__,'interval dps',iv.dps)
# For t=sqrt(x), t'=sqrt(y), d=|t-t'|.  Maximum half phase gap
# is pi*(1-(1-d)^4); if it exceeds pi/2, use sin <=1.
# Bound on each interval uses decreasing attenuation and increasing phase envelope.
U=iv.mpf(0)
for j in range(2000):
    lo=iv.mpf(j)/2000; hi=iv.mpf(j+1)/2000
    z=iv.pi*(1-(1-hi)**4)
    sine=iv.sin(z) if z.b < (iv.pi/2).a else iv.mpf(1)
    bound=iv.exp(-5*lo**2)*sine
    if bound.b>U.b: U=bound.b
x=[iv.mpf(i)/100 for i in [25,48,49,76,77,100]]
p=[iv.mpf(i)/9999 for i in [197,405,1285,1844,2822,3446]]
L=iv.mpf(0)
for k in range(41):
    q=[pi*iv.exp(-10*xi)*(10*xi)**k/iv.mpf(factorial(k)) for pi,xi in zip(p,x)]
    d2=sum(4*q[i]*q[j]*iv.sin(iv.pi*(x[i]**2-x[j]**2))**2 for i in range(6) for j in range(i))
    L+=iv.sqrt(d2)
print('continuous pair upper endpoint',U)
print('six-point prior sum k=0..40 enclosure',L)
assert U < iv.mpf('0.91') and L.a > iv.mpf('0.94')
print('PASS: interval separation >0.03, assuming mpmath interval arithmetic correctness')
