import mpmath as mp
mp.mp.dps=60
# b(r) smooth compact annular bump, support [1,2], unit maximum.
v=mp.mpf('.5')
def b(r):
    t=(r-1)*(2-r)
    return mp.exp(4-1/t) if t>0 else mp.mpf(0)
for m in range(3,11):
    a=mp.quad(lambda r:b(r)*r**(m+1)*mp.exp(-r*r/(2*v)),[1,mp.mpf('1.5'),2])/(v*(2*v)**m*mp.factorial(m))
    assert a>0
    ratios=[]
    for u in map(mp.mpf,['.1','.03','.01']):
        W=mp.exp(-u*u/(2*v))/v*mp.quad(lambda r:b(r)*r*mp.exp(-r*r/(2*v))*mp.besseli(m,r*u/v),[1,mp.mpf('1.5'),2])
        ratios.append(W/(a*u**m))
    assert abs(ratios[-1]-1)<mp.mpf('.001')
    print(m,mp.nstr(a,12),*[mp.nstr(x,12) for x in ratios])
