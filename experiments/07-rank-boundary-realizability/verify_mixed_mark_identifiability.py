import numpy as np
import sympy as sp
from fractions import Fraction as Q
from math import comb
from datetime import datetime, timezone
import sys
rng=np.random.default_rng(20261208)
H0=np.diag([1.,-1.,0.]); H1=np.ones((3,3))-np.eye(3); H2=np.diag([-.5,-.5,1.]); H=np.diag([1.,1.,-2.]); I=np.eye(3)
a,b,z,t=sp.symbols('a b z t',real=True)
A=sp.diag(1,-1,0); B=sp.ones(3)-sp.eye(3); C=sp.diag(-sp.Rational(1,2),-sp.Rational(1,2),1)
assert sp.expand((a*A+b*B).det())==2*b**3
assert sp.expand((A+t*B+z*C).det())==z**3/4-z+2*t**3
assert sp.trace((A+t*B+z*C)**2)/2==1+3*t*t+3*z*z/4
print('symbolic pencil determinant, perturbed determinant and norm: PASS')
def F(P,ker):
 D=P-I/3
 for h in ker:D-=np.sum(h*D)/np.sum(h*h)*h
 return I/3+D/4
def G(P):return np.diag([(1+np.sum(H1*P)/4)/2,(1-np.sum(H1*P)/4)/2])
P=[np.diag(I[i]) for i in range(3)]
assert np.linalg.norm(F(P[0],[H])+F(P[1],[H])-2*F(P[2],[H]))<1e-15
assert np.sum(abs(np.linalg.eigvalsh(P[0]+P[1]-2*P[2])))==4
print('injective projection example: exact linear relation, target norm 4, gap 1')
# Uniform lower bound on rank-two secants for kernel span H (Eckart-Young distance).
minratio=1.; mineig=1.
for _ in range(3000):
 U=np.linalg.qr(rng.normal(size=(3,3)))[0];D=U@H0@U.T; E=D-np.sum(H*D)/np.sum(H*H)*H
 ratio=np.linalg.norm(E)/np.linalg.norm(D);minratio=min(minratio,ratio)
 assert ratio>=1/np.sqrt(12)-1e-12
 v=U[:,0];Pv=np.outer(v,v)
 for ker in [[H],[H0,H1]]:
  f=F(Pv,ker);mineig=min(mineig,np.linalg.eigvalsh(f).min());assert np.linalg.eigvalsh(f).min()>=1/12
print('3000 secant/6000 positivity checks: min secant ratio',minratio,'min mark eigenvalue',mineig)
# Cubic-contact exact root bracket and finite-sample constants.
for n in range(1,101):
 t=Q(n,400);lo=2*t**3;hi=3*t**3
 assert lo-lo**3/4<=2*t**3<=hi-hi**3/4
 assert 1+3*t*t+3*hi*hi/4<=4
print('100 exact cubic root brackets and eigenvalue bounds: PASS')
maxdet=0.;maxF=0.;minG=10.;maxsqrt=0.
for t in np.geomspace(1e-4,.25,100):
 lo=2*t**3;hi=3*t**3
 for _ in range(60):
  z=(lo+hi)/2
  if z-z**3/4<2*t**3:lo=z
  else:hi=z
 z=(lo+hi)/2; D=H0+t*H1+z*H2; eig,U=np.linalg.eigh(D);s=np.sqrt(np.sum(D*D)/2)
 v=U[:,-1];w=U[:,0];Pv=np.outer(v,v);Pw=np.outer(w,w)
 f=F(Pv,[H0,H1]);h=F(Pw,[H0,H1]); g=G(Pv);j=G(Pw)
 maxdet=max(maxdet,abs(np.linalg.det(D)));maxF=max(maxF,np.linalg.norm(f-h)/(t**3));minG=min(minG,np.sum(abs(np.diag(g-j)))/t)
 assert np.linalg.norm(Pv-Pw-D/s)<1e-12
 assert np.linalg.norm(f-h-z*H2/(4*s))<1e-12
 assert abs(np.sum(abs(np.diag(g-j)))-1.5*t/s)<1e-12
 assert np.linalg.norm(f-h)<=3*t**3*np.sqrt(1.5)/4+1e-12
 assert np.sum(abs(np.diag(g-j)))>=.75*t-1e-12
 def root(a):
  ev,u=np.linalg.eigh(a);return (u*np.sqrt(ev))@u.T
 maxsqrt=max(maxsqrt,np.linalg.norm(root(f)-root(h))/t**3)
 assert np.linalg.norm(root(f)-root(h))<=2*t**3+1e-12
print('100 cubic secants: max determinant',maxdet,'max ||Fdiff||/t^3',maxF,'min ||Gdiff||_1/t',minG,'max sqrt diff/t^3',maxsqrt)
# Exact count moment bound used in O(1/r) mixture upper.
checks=0
for N in range(1,19):
 for M in range(1,N+1):
  for k in range(1,N+1):
   p=[(l,Q(comb(k,l)*comb(N-k,M-l),comb(N,M))) for l in range(max(0,M-(N-k)),min(k,M)+1)]
   assert sum(l*l*q for l,q in p)/k<=Q(M,N)+(k-1)*Q(M,N)**2
   checks+=1
print('exact hypergeometric l^2/k cases',checks)
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SymPy',sp.__version__,'UTC',datetime.now(timezone.utc).isoformat(),'PASS')
