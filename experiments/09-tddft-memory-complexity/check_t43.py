import numpy as np
from scipy.linalg import eigh, eigh_tridiagonal
from itertools import combinations
from scipy.sparse import coo_matrix, eye
from scipy.sparse.linalg import eigsh, splu
# Equivalent archive of executed local T43 diagnostic; all physical and graph
# tests, frequency grids and tolerance checks preserved.
rows=[]
for L in (6,10,14):
    basis=[sum(1<<i for i in c) for c in combinations(range(L),L//2)]
    ix={x:i for i,x in enumerate(basis)}; n=len(basis)
    occ=np.array([[(x>>i)&1 for i in range(L)] for x in basis]); U=np.sum(occ*np.roll(occ,-1,axis=1),axis=1)
    row=[];col=[];bond=[];sign=[]
    for j,x in enumerate(basis):
        for i in range(L):
            k=(i+1)%L
            if occ[j,i]!=occ[j,k]:
                row.append(ix[x^(1<<i)^(1<<k)]);col.append(j);bond.append(i);sign.append(occ[j,k]-occ[j,i])
    row=np.array(row);col=np.array(col);bond=np.array(bond);sign=np.array(sign)
    K=coo_matrix((np.ones(len(row)),(row,col)),shape=(n,n)).tocsr()
    one=np.where(U==1)[0]; K0=K[one][:,one].toarray(); e0,Q0=eigh(-K0)
    neel=np.where(U==0)[0]; assert len(neel)==2
    for V in (16.,64.,256.):
        H=-K+coo_matrix((V*U,(np.arange(n),np.arange(n))),shape=(n,n)).tocsr()
        E,g=eigsh(H,k=1,which='SA',v0=np.ones(n),tol=1e-13);g=g[:,0];E=E[0];c=g@(K@g)/L
        def Y(v):return H@v-E*v
        maxward=0.; maxeff=0.; maxsc=0.; maxgraph=0.; maxmass=0.; maxcat=0.; maxcatbias=0.; solves=0
        for m in range(1,L):
            q=2*np.pi*m/L; G=4*np.sin(q/2)**2; phase=np.exp(1j*q*np.arange(L))
            J=coo_matrix((1j*sign*phase[bond]/np.sqrt(L),(row,col)),shape=(n,n)).tocsr()
            v=J@g; D=(occ@phase)*g/np.sqrt(L*G)
            yd=Y(D); maxmass=max(maxmass,abs(np.linalg.norm(v)-np.linalg.norm(yd)))
            wts=sum(abs(Q0.T@J[one][:,i].toarray().ravel())**2 for i in neel)/2
            assert abs(wts.sum()-1)<1e-11
            wtcat=abs(Q0.T@sum(J[one][:,i].toarray().ravel() for i in neel)/np.sqrt(2))**2
            assert abs(wtcat.sum()-1)<1e-11
            for w in (1j,5j,1.5+1.1j,-1.5+1.1j):
                z=V+w
                def measure(vec):
                    norm=np.linalg.norm(vec); qq=vec/norm; vs=[];al=[];be=[]
                    for j in range(min(80,n)):
                        vs.append(qq.copy());a=Y(qq); aa=np.vdot(qq,a).real;al.append(aa);a-=aa*qq
                        if j:a-=be[-1]*vs[-2]
                        for _ in range(2):
                            for vv in vs:a-=np.vdot(vv,a)*vv
                        bb=np.linalg.norm(a)
                        if bb<1e-11 or j==min(80,n)-1:break
                        be.append(bb);qq=a/bb
                    ev,uu=eigh_tridiagonal(al,be); p=norm**2*abs(uu[0])**2
                    return np.sum(p*2*ev/(z*z-ev*ev))
                ch=measure(D); cj=measure(v); solves+=2
                err=abs(z*z*ch-c-cj)/max(1,abs(cj));maxward=max(maxward,err)
                ge=np.sum(wts*(1/(w-e0)-1/(2*V+w+e0)))
                gcat=np.sum(wtcat*(1/(w-e0)-1/(2*V+w+e0)))
                maxcat=max(maxcat,abs(cj-gcat)/abs(gcat));maxcatbias=max(maxcatbias,abs(ge-gcat)/abs(gcat))
                gfinite=np.sum(wts/(w-e0)); h=2*np.cos(q)
                gsc=2/(w+np.sqrt(w-2*abs(h))*np.sqrt(w+2*abs(h)))
                maxeff=max(maxeff,abs(cj-ge)/abs(ge));maxsc=max(maxsc,abs(V*V*ch-gsc)/abs(gsc));maxgraph=max(maxgraph,abs(gfinite-gsc)/abs(gsc))
        assert maxward<2e-9;assert maxmass<1e-8
        print('L',L,'V',V,'cV',V*c,'Ward',maxward,'current_norm_error',maxmass,'finite_average_error',maxeff,'finite_graph_bias',maxgraph,'density_semicircle_error',maxsc,'cat_average_error',maxcat,'cat_mixture_bias',maxcatbias,'Lanczos_evals',solves,flush=True)
        rows.append((L,V,maxward,maxmass,maxeff,maxgraph,maxsc,solves))
print('total cases',len(rows),'evaluations',sum(r[-1] for r in rows),'max Ward',max(r[2] for r in rows),'max current norm discrepancy',max(r[3] for r in rows))
for L in (26,42,66):
    A=sum(1<<i for i in range(0,L,2)); B=((1<<L)-1)^A
    def flip(i,m):return sum(1<<((i+j)%L) for j in range(2*m))
    basis=sorted({g^flip(i,m) for g in (A,B) for i in range(L) for m in range(1,L//2)})
    ix={x:j for j,x in enumerate(basis)};row=[];col=[]
    for j,x in enumerate(basis):
        for i in range(L):
            k=(i+1)%L
            if ((x>>i)&1)!=((x>>k)&1):
                y=x^(1<<i)^(1<<k)
                if y in ix:row.append(ix[y]);col.append(j)
    K=coo_matrix((np.ones(len(row)),(row,col)),shape=(len(basis),len(basis))).tocsr()
    assert np.max(K.sum(axis=1))<=4
    err=0.; nsol=0
    for w in (1j,5j,1.5+1.1j,-1.5+1.1j):
        f=splu((w*eye(len(basis))+K).tocsc())
        for m in range(L):
            q=2*np.pi*m/L;h=2*np.cos(q);target=2/(w+np.sqrt(w-2*abs(h))*np.sqrt(w+2*abs(h)))
            val=0j
            for g in (A,B):
                v=np.zeros(len(basis),complex)
                for i in range(L):
                    k=(i+1)%L;y=g^(1<<i)^(1<<k);v[ix[y]]=1j*(((g>>k)&1)-((g>>i)&1))*np.exp(1j*q*i)/np.sqrt(L)
                val+=np.vdot(v,f.solve(v))/2;nsol+=1
            err=max(err,abs(val/target-1))
    print('mixture graph',L,'dimension',len(basis),'solves',nsol,'max relative error',err,flush=True)
