import numpy as np
from scipy.integrate import quad
from math import comb, factorial
# Units hbar=M_i=q_i=sigma=1, unequal frequencies.
w1,w2=1.,1.3

def quantities(k):
    K=np.diag([w1*w1,w2*w2])+k*np.array([[1.,-1.],[-1.,1.]])
    ev,U=np.linalg.eigh(K); w=np.sqrt(ev); u=np.linalg.solve(K,np.ones(2));return w,U,u

def coefficient(m,j,k):
    w,U,u=quantities(k)
    v=(U* (1/(2*w)))@U.T
    def f(t):
        c=((U*(np.exp(-w*t)/(2*w)))@U.T)[0,1]
        S=np.array([[v[0,0],c],[c,v[1,1]]]);A=np.eye(2)+S;det=np.linalg.det(A);h=np.linalg.solve(A,u);d=c/det;b=u@h/2
        # covariance: product of individual means has no degree <2m.
        s=sum(.5*comb(m,r)**2*factorial(r)*(2*d)**r*(h[0]*h[1])**(m-r)*(-b)**(j-m+r)/factorial(j-m+r) for r in range(max(1,m-j),m+1))
        return s/det
    return -2*(np.e/m)**m*quad(f,0,np.inf,epsabs=1e-100,epsrel=1e-9)[0]

def limit(m,j):
    a,b=1+1/(2*w1),1+1/(2*w2);D=a*b;h1=1/(w1*w1*a);h2=1/(w2*w2*b);r=m-j
    def f(t):
        c1=(np.exp(-w1*t)/(2*w1)-np.exp(-w2*t)/(2*w2))/(w2*w2-w1*w1)
        return (2*c1/D)**r
    return -(np.e/m)**m*comb(m,r)**2*factorial(r)*(h1*h2)**j/D*quad(f,0,np.inf,epsabs=1e-100,epsrel=1e-11)[0]
count=0; worst=0
for m in range(3,11):
    for j in range((m-1)//2+1):
        z=limit(m,j); assert z<0
        ratios=[coefficient(m,j,k)/(z*k**(m-j)) for k in [.01,.001,.0001]]
        assert abs(ratios[-1]-1)<.01
        worst=max(worst,abs(ratios[-1]-1));count+=1
        print('m',m,'field degree',2*j,'coupling power',m-j,'leading mixed derivative',f'{z:.12g}','ratios',*[f'{r:.10g}' for r in ratios])
print('hierarchy cases',count,'max final relative deviation',worst)
