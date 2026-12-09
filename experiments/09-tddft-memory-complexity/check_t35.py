import numpy as np
from itertools import combinations
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh, cg, LinearOperator
# Same physical mapping as T34; global operator norm instead of channelwise margin.
for L in (6,10,14):
    basis=[sum(1<<i for i in c) for c in combinations(range(L),L//2)]
    ix={x:i for i,x in enumerate(basis)}; n=len(basis)
    occ=np.array([[(x>>i)&1 for i in range(L)] for x in basis]); U=np.sum(occ*np.roll(occ,-1,axis=1),axis=1)
    row=[];col=[]
    for j,x in enumerate(basis):
        for i in range(L):
            k=(i+1)%L
            if occ[j,i]!=occ[j,k]:row.append(ix[x^(1<<i)^(1<<k)]);col.append(j)
    K=coo_matrix((np.ones(len(row)),(row,col)),shape=(n,n)).tocsr()
    kg=2*np.pi*np.arange(L)/L; energies=-2*np.cos(kg); occupied=np.argsort(energies)[:L//2]; occfree=set(occupied); cs=2*np.sum(np.cos(kg[occupied]))/L
    for V in (8.,16.,32.,64.):
        H=V*diags(U)-K; eig,g=eigsh(H,k=1,which='SA',v0=np.ones(n),tol=1e-13);g=g[:,0];E=eig[0];c=g@(K@g)/L;tp=c/cs
        def Y(x):return H@x-E*x
        diffs=[]; norms=[]; masserr=0.; residual=0.; ratios=[]
        for m in range(1,L):
            q=2*np.pi*m/L; G=4*np.sin(q/2)**2; w=(occ@np.exp(1j*q*np.arange(L)))*g/np.sqrt(L*G); yw=Y(w)
            mass=2*np.vdot(w,yw).real;masserr=max(masserr,abs(mass/c-1))
            gaps=np.array([tp*(energies[(k+m)%L]-energies[k]) for k in occupied if (k+m)%L not in occfree]); weights=2*gaps/(L*G)
            assert abs(weights.sum()/c-1)<1e-10
            vals=[]; ds=[]
            for a in (1.,2.):
                op=LinearOperator((n,n),matvec=lambda x:Y(Y(x))+a*V**2*x,dtype=np.complex128)
                v,info=cg(op,w,rtol=1e-12,atol=0,maxiter=1000);assert info==0
                residual=max(residual,np.linalg.norm(op@v-w)/np.linalg.norm(w))
                dt=-1/(2*np.vdot(yw,v).real);dr=-1/np.sum(weights/(gaps*gaps+a*V**2));vals.append(dr-dt);ds.append(abs(dt))
            diffs.append(abs(vals[0]-vals[1]));norms.append(ds)
            if abs(np.cos(q))>.45 and abs(q-np.pi)>1e-6: ratios.append(abs(vals[0]-vals[1])/V/(np.cos(q)**2))
        eps=2217*V**-6; budget=eps/(1-eps)*np.max(norms,axis=0).sum(); min_diff=min(diffs); margin=min_diff-budget
        print(f'L={L} V={V:g} min_diff={min_diff:.8g} global_budget={budget:.8g} margin={margin:.8g} certified_rank_diagnostic={sum(x>budget for x in diffs)}/{L-1} masserr={masserr:.3g} residual={residual:.3g} ratio_range={min(ratios):.7g},{max(ratios):.7g}',flush=True)
