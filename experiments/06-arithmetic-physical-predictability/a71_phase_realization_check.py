import json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm


def run():
    rng=np.random.default_rng(20261209)
    rows=[]
    for k in range(6):
        n=4; L=2.7; gamma=.2+.3*k; rho=.8; d=1-rho*rho; eps=d*(1-rho)/16
        E=np.sort(rng.uniform(-1,1,n)); a=rng.uniform(.2,1,n); a/=np.linalg.norm(a)
        P=np.outer(a,a); B=-1j*np.diag(E)-gamma/2*P
        def K(s):
            b=.15*np.exp(1j*(.9*s+.2*k)); return np.array([[.13*np.sin(s),b],[b.conjugate(),.08*np.cos(s)]])
        def orig_rhs(s,y):
            p=np.vdot(a,y[:n]); v=-1j*K(s)@np.array([p,y[-1]])
            return np.r_[-B.conj().T@y[:n]+a*v[0],v[1]]
        terminal=np.r_[np.zeros(n,complex),1j*0+1]
        orig=solve_ivp(orig_rhs,[L,0],terminal,rtol=2e-11,atol=2e-13,dense_output=True).sol
        cuts=np.array([L-.012,L-.006,L-.002]); snapshots=[orig(t)[:n] for t in cuts]
        assert max(np.linalg.norm(x) for x in snapshots)<eps
        edges=np.r_[0.,cuts]; N=len(cuts); pieces=[]; loss0=0.; theta0=0.
        max_tangent=0.; max_ratio=0.; max_norm_id=0.; max_radial=0.; max_phase=0.
        def herm_skew(y,w):
            norm=np.linalg.norm(y); u=y/norm; v=w/norm; av=np.vdot(u,v)
            assert abs(av.real)<1e-11
            G=np.outer(v,u.conj())-np.outer(u,v.conj())-1j*av.imag*np.eye(2)
            return G,np.linalg.norm(v)
        for idx in range(N-1,-1,-1):
            lo,hi=edges[idx:idx+2]; active=np.arange(idx,N); lam=rho*len(active)/N
            def state(s,active=active,lam=lam):
                Z=sum((expm(B.conj().T*(cuts[i]-s))@snapshots[i] for i in active),np.zeros(n,complex))/N
                R=orig(s); return lam*R[:n]-rho*Z,R
            def lossrhs(s,z,state=state):
                D,R=state(s);return [-gamma*abs(np.vdot(a,D))**2]
            ls=solve_ivp(lossrhs,[hi,lo],[loss0],rtol=2e-11,atol=2e-13,dense_output=True).sol
            loss0=float(ls(lo)[0])
            def local(s,state=state,ls=ls,lam=lam):
                D,R=state(s); p=np.vdot(a,R[:n]); pD=np.vdot(a,D)
                alpha=(-1j*K(s)@np.array([p,R[-1]]))[0]; a0=lam*alpha
                r=np.sqrt(1-np.linalg.norm(D)**2-ls(s)[0]); rl=np.sqrt(1-lam**2*(1-abs(R[-1])**2)); rb=max(r,rl)
                y0=np.array([lam*p,rb],complex); w0=np.array([a0,-np.real(np.conj(lam*p)*a0)/rb],complex)
                G0,n0=herm_skew(y0,w0); y=np.array([pD,r],complex)
                b=(a0-(G0@y)[0])/r; G=G0+np.array([[0,b],[-b.conjugate(),0]])
                v=G@y; return D,r,G,v,n0,a0,pD,G0,y0,w0
            def phrhs(s,theta,local=local):
                _,r,_,v,*_=local(s);return [v[1].imag/r]
            ps=solve_ivp(phrhs,[hi,lo],[theta0],rtol=2e-11,atol=2e-13,dense_output=True).sol
            theta0=float(ps(lo)[0]); max_phase=max(max_phase,abs(theta0))
            for s in np.linspace(lo,hi,17):
                D,r,G,v,n0,a0,pD,G0,y0,w0=local(s)
                norm_id=np.linalg.norm(G0.conj().T@G0-n0*n0*np.eye(2),2)
                max_norm_id=max(max_norm_id,norm_id);max_tangent=max(max_tangent,abs(v[0]-a0),np.linalg.norm(G0@y0-w0))
                max_radial=max(max_radial,abs(v[1].real+np.real(np.conj(pD)*a0)/r))
                ratio=np.linalg.norm(G,2)/np.linalg.norm(K(s),2);max_ratio=max(max_ratio,ratio)
                assert ratio <= rho*(1+8*rho*eps/d)+1e-10
            pieces.append((lo,hi,local,ps))
        D0=pieces[-1][2](0)[0];g=rng.normal(size=n)+1j*rng.normal(size=n);g/=np.linalg.norm(g)
        y=np.r_[g,0j]
        for lo,hi,local,ps in pieces[::-1]:
            def rhs(s,y,local=local,ps=ps):
                G=local(s)[2]; V=np.diag([1.,np.exp(1j*ps(s)[0])]); G=V@G@V.conj().T
                v=G@np.array([np.vdot(a,y[:n]),y[-1]])
                return np.r_[B@y[:n]+a*v[0],v[1]]
            y=solve_ivp(rhs,[lo,hi],y,rtol=2e-10,atol=2e-12).y[:,-1]
        err=abs(y[-1]-np.vdot(D0,g)); assert err<1e-8
        assert max_tangent<1e-10 and max_radial<1e-10 and max_norm_id<1e-10
        rows.append(dict(gamma=gamma,forward_capture_error=float(err),local_tangent_error=float(max_tangent),radial_error=float(max_radial),tracefree_norm_identity_error=float(max_norm_id),maximum_control_ratio=float(max_ratio),memory_phase=float(max_phase),snapshot_norm_max=float(max(np.linalg.norm(x) for x in snapshots)),epsilon=float(eps)))
    return dict(status='PASS',finite_forward_cases=len(rows),local_checks=6*3*17,maximum_forward_capture_error=max(x['forward_capture_error'] for x in rows),maximum_local_tangent_error=max(x['local_tangent_error'] for x in rows),maximum_radial_error=max(x['radial_error'] for x in rows),maximum_norm_identity_error=max(x['tracefree_norm_identity_error'] for x in rows),maximum_control_ratio=max(x['maximum_control_ratio'] for x in rows),maximum_phase=max(x['memory_phase'] for x in rows),rows=rows,scope='Six finite reverse paths, three cuts near terminal with small snapshots (NOT infinite weak-null selection), explicit phase-gauged control and forward propagation; noncertified floating-point ODE diagnostics, not independent proof or full optimizer.')
if __name__=='__main__':print(json.dumps(run(),indent=2))
