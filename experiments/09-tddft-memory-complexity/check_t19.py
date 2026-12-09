import numpy as np
import scipy, platform
from scipy.linalg import eigh, null_space
import networkx as nx
rng=np.random.default_rng(20261208)
print('versions',platform.python_version(),np.__version__,scipy.__version__,nx.__version__)

def build(n,edges,match):
    owner=np.empty(n,dtype=int)
    for a,(i,j) in enumerate(match):owner[[i,j]]=a
    deg=np.bincount(np.array([(i,j) for i,j,w in edges]).ravel(),minlength=n); D=max(deg); eps=1/(4*D)
    p=[{i:.5,j:.5} for i,j in match]; local=[[] for _ in match]
    G=np.zeros((n,n))
    for i,j,w in edges:
        e=np.zeros(n);e[i]=1;e[j]=-1;G+=w*np.outer(e,e)
        a,b=owner[i],owner[j]
        if a==b:local[a].append((i,j,w));continue
        p[a][i]-=eps;p[b][j]-=eps
        p[b][i]=p[b].get(i,0)+eps;p[a][j]=p[a].get(j,0)+eps
        local[a].append((i,j,w/2));local[b].append((i,j,w/2))
    rho=np.zeros(n); rows=[]; lam=[]; orbital_count=0; min_gap=np.inf; max_energy=0
    cmin=min(w for i,j,w in edges);cmax=max(w for i,j,w in edges)
    for pp,ee in zip(p,local):
        ii=list(pp); ix={i:k for k,i in enumerate(ii)};v=np.array([pp[i] for i in ii]);s=len(ii);orbital_count+=s
        assert np.isclose(v.sum(),1) and min(v)>=eps-1e-14 and max(v)<=.5+1e-14 and s<=2*D
        A=np.zeros((s,s))
        for i,j,w in ee:
            z=np.zeros(s);z[ix[i]]=1;z[ix[j]]=-1;A+=w*np.outer(z,z)
        h=A/(2*np.sqrt(v[:,None]*v[None,:]));E,U=eigh(h);assert abs(E[0])<1e-11 and E[1]>=cmin/(2*s*s)-1e-12 and E[-1]<=4*D*D*cmax+1e-10
        min_gap=min(min_gap,E[1]);max_energy=max(max_energy,E[-1]);rho[ii]+=U[:,0]**2
        for a in range(1,s):
            w=np.zeros(n);w[ii]=np.sqrt(2*(E[a]-E[0]))*U[:,0]*U[:,a];rows.append(w);lam.append((E[a]-E[0])**2)
    W=np.array(rows).T;lam=np.array(lam);assert orbital_count<=2*len(edges);assert len(lam)==orbital_count-n//2
    return G,rho,W,lam,orbital_count,min_gap,max_energy

cases=0;checks=0;max_mass=0;max_den=0;max_inverse=0;max_response=0;max_degree_ratio=0;max_orbit_ratio=0;min_gap=1e9;max_moment=0
for kind in ['cycle','ladder','grid','random']:
 for n0 in (6,10,20,40):
  for trial in range(3):
   if kind=='cycle':g=nx.cycle_graph(n0)
   elif kind=='ladder':g=nx.ladder_graph(n0//2)
   elif kind=='grid':g=nx.convert_node_labels_to_integers(nx.grid_2d_graph(2,n0//2))
   else:
    g=nx.Graph();g.add_nodes_from(range(n0));g.add_edges_from((i,(i+1)%n0) for i in range(n0))
    for i,j in rng.choice(n0,size=(n0,2)):
     if i!=j and g.degree(int(i))<5 and g.degree(int(j))<5:g.add_edge(int(i),int(j))
   n=len(g);mat=sorted(tuple(sorted(x)) for x in nx.max_weight_matching(g,maxcardinality=True));assert len(mat)==n//2
   edges=[(i,j,float(rng.uniform(.05,2))) for i,j in sorted(g.edges())];G,rho,W,lam,N,gap,Emax=build(n,edges,mat);Q=null_space(np.ones((1,n)));T=Q@np.linalg.inv(np.linalg.cholesky(Q.T@G@Q).T);Wn=T.T@W
   max_mass=max(max_mass,np.linalg.norm(Wn@Wn.T-np.eye(n-1),2));max_den=max(max_den,np.max(abs(rho-.5)));assert max_mass<1e-10 and max_den<1e-10
   # Independently compare Schur inverse with full transition response.
   V,R=np.linalg.qr(Wn.T,mode='complete'),None
   O,R=np.linalg.qr(Wn.T,mode='complete');R=R[:n-1,:];A=O.T@(lam[:,None]*O);d=n-1;A0=A[:d,:d];C=A[d:,d:];B=A[d:,:d];Ri=np.linalg.inv(R)
   for z in (1j,2j,1+.5j,3+1j):
    x=z*z;X=(Wn/(x-lam))@Wn.T;D0=Ri@(x*np.eye(d)-A0-B.T@np.linalg.solve(x*np.eye(len(C))-C,B))@Ri.T;err=np.linalg.norm(np.linalg.inv(X)-D0,2)/max(1,np.linalg.norm(D0,2));max_inverse=max(max_inverse,err);assert err<1e-9;checks+=1
   max_degree_ratio=max(max_degree_ratio,len(lam)/d);max_orbit_ratio=max(max_orbit_ratio,N/n);min_gap=min(min_gap,gap);cases+=1
print('graphs',cases,'inverse checks',checks,'max normalized mass discrepancy',max_mass,'max density discrepancy',max_den,'max relative inverse discrepancy',max_inverse,'max spectral dimension/d',max_degree_ratio,'max orbitals/sites',max_orbit_ratio,'min gap',min_gap)
