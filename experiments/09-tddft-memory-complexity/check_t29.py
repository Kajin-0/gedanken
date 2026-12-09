import numpy as np
from scipy.linalg import eigh, null_space
from scipy.sparse import coo_matrix, diags
from itertools import combinations
from math import pi
import platform, scipy
print('versions',platform.python_version(),np.__version__,scipy.__version__)
rng=np.random.default_rng(20261208)
def compress(lam,w,b,delta):
    labels=np.where(lam>=b,-1,np.floor(lam/delta)).astype(np.int64)
    unique,ind=np.unique(labels,return_inverse=True)
    mass=np.bincount(ind,weights=w); mom=np.bincount(ind,weights=w*lam)
    ok=mass>0
    return mom[ok]/mass[ok],mass[ok]
def hidden(l,w):
    c=w.sum();v=np.sqrt(w/c);Q=null_space(v.reshape(1,-1)); B=Q.T@(l*v);C=Q.T@(l[:,None]*Q);mu,U=eigh(C);return mu,abs(U.T@B)**2/c
n=0;max_m=0.;max_err=0.;max_hf=0.
for _ in range(100):
    l=np.exp(rng.uniform(-5,12,120));w=rng.uniform(.001,1,120);w/=w.sum();K=w@l;b=128.;delta=1.;lc,wc=compress(l,w,b,delta)
    err=max(abs(w.sum()-wc.sum()),abs(K-wc@lc)/K);max_m=max(max_m,err);assert err<1e-13
    assert lc.min()>=l.min()-1e-10
    for gamma in (.5,1.,2.):
      for z in (1j*gamma,2+1j*gamma,20+1j*gamma,1e3+1j*gamma):
        x=z*z;X=np.sum(w/(x-l));Xc=np.sum(wc/(x-lc));ub=2*K/(b*gamma**2)+delta/gamma**4;actual=abs(X-Xc);assert actual<=ub+1e-12;max_err=max(max_err,actual/ub)
        ubhf=K/(gamma*abs(z));errhf=abs(x*Xc-1);assert errhf<=ubhf+1e-10;max_hf=max(max_hf,errhf/ubhf);n+=1
print('synthetic frequency checks',n,'max moment relative discrepancy',max_m,'max error/bound',max_err,'max high-frequency ratio',max_hf)
count=0;freqs=0;max_m0=0.;max_m1=0.;max_dyson=0.;min_eigen=1e100;min_hidden_ratio=1e100
for L in (10,14):
    states=[sum(1<<i for i in co) for co in combinations(range(L),L//2)];N=len(states);idx={a:j for j,a in enumerate(states)}
    occ=np.array([[(a>>i)&1 for i in range(L)] for a in states],dtype=float);row=[];col=[]
    for j,a in enumerate(states):
      for i in range(L):
        k=(i+1)%L
        if ((a>>i)&1)!=((a>>k)&1):row.append(idx[a^(1<<i)^(1<<k)]);col.append(j)
    K=coo_matrix((-np.ones(len(row)),(row,col)),shape=(N,N)).tocsr();U=diags(np.sum(occ*np.roll(occ,1,axis=1),axis=1),format='csr');orbits=[];done=set()
    for a in states:
      if a in done:continue
      orb=[];b=a
      while b not in done:
        done.add(b);orb.append(idx[b]);b=((b<<1)&((1<<L)-1))|(b>>(L-1))
      orbits.append(orb)
    def basis(j):
      rr=[];cc=[];vv=[];a=0
      for orb in orbits:
        m=len(orb)
        if (j*m)%L:continue
        rr+=orb;cc += [a]*m;vv += list(np.exp(2j*pi*j*np.arange(m)/L)/np.sqrt(m));a+=1
      return coo_matrix((vv,(rr,cc)),shape=(N,a)).tocsr()
    P0=basis(0);ps={j:basis(j) for j in range(1,L//2)};es=-2*np.cos(2*pi*np.arange(L)/L);fs=(es<0).astype(float)
    for V in (16.,32.,64.,128.):
      H=K+V*U;E,Z=eigh((P0.conj().T@H@P0).toarray(),subset_by_index=[0,0]);E0=E[0];g=P0@Z[:,0];c=float((-np.vdot(g,K@g)/L).real);t=c/(2/(L*np.sin(pi/L)));mx=0.;max_compress=0.;max_A=0.;max_jratio=0.;min_jratio=1e100;num=0
      for j,P in ps.items():
        q=2*pi*j/L;G=4*np.sin(q/2)**2;v=np.exp(1j*q*np.arange(L))/np.sqrt(L*G);Dg=(occ@v)*g;Pg=P.conj().T@Dg
        if np.linalg.norm(Pg)<.1*np.linalg.norm(Dg):Pg=P.T@Dg;P=P.conj()
        assert np.linalg.norm(Dg-P@Pg)<1e-10
        E,Z=eigh((P.conj().T@H@P).toarray());O=E-E0;l=O**2;w=2*O*abs(Z.conj().T@Pg)**2;assert min(O)>V/4
        lc,wc=compress(l,w,4*V**2,max(.01,V/4));m0=abs(wc.sum()-w.sum());m1=abs(wc@lc-w@l)/max(1,w@l);max_m0=max(max_m0,m0);max_m1=max(max_m1,m1);assert m0<1e-10 and m1<1e-12
        de=np.roll(es,-j)-es;ww=de*(fs-np.roll(fs,-j))/(L*G)*t;ll=(t*de)**2;mask=ww>0;ww=ww[mask];ll=ll[mask];mu,rs=hidden(ll,ww);J=rs.sum();A=V**4*c*J;max_A=max(max_A,A)
        ct=wc.sum();vt=np.sqrt(wc/ct);bvec=np.sqrt(ct*rs);mat=np.block([[np.diag(lc),np.outer(vt,bvec)],[np.outer(bvec,vt),np.diag(mu)]])
        en,Un=eigh(mat);assert en.min()>0;min_eigen=min(min_eigen,en.min());vec=np.r_[np.sqrt(ct)*vt,np.zeros(len(mu))];outw=abs(Un.T@vec)**2
        m0err=abs(outw.sum()-w.sum());m1err=abs(outw@en-w@l)/max(1,w@l);max_m0=max(max_m0,m0err);max_m1=max(max_m1,m1err);assert m0err<1e-10 and m1err<1e-10
        z=np.r_[np.linspace(0,8,201)+1j,np.linspace(0,3*V,301)+1j,np.sqrt(lc)+1j];x=z*z;Xc=np.sum(wc/(x[:,None]-lc),axis=1);Xt=np.sum(w/(x[:,None]-l),axis=1);Ts=np.sum(rs/(x[:,None]-mu),axis=1);Xout=np.sum(outw/(x[:,None]-en),axis=1);expected=Xc/(1-Xc*Ts);e=np.max(abs(Xout-expected));max_dyson=max(max_dyson,e);assert e<1e-9
        mx=max(mx,V**6*np.max(abs(Xc*Ts/(1-Xc*Ts))));max_compress=max(max_compress,np.max(abs((Xc-Xt)/Xt)));freqs+=len(z);count+=1;num+=len(lc)
        if J>1e-20:
          Jt=(w@((l-w@l/w.sum())**2))/w.sum()**2;ratio=Jt/J;min_jratio=min(min_jratio,ratio);max_jratio=max(max_jratio,ratio);min_hidden_ratio=min(min_hidden_ratio,ratio)
      print('L',L,'V',V,'q_count',len(ps),'compressed nodes',num,'scaled retention error',mx,'max A',max_A,'coarse compression error',max_compress,'Jt/Js min/max',min_jratio,max_jratio,flush=True)
print('physical channels',count,'frequency checks',freqs,'max M0 discrepancy',max_m0,'max relative M1 discrepancy',max_m1,'max Dyson abs discrepancy',max_dyson,'min output squared pole',min_eigen,'min target/reference hidden mass ratio',min_hidden_ratio)
