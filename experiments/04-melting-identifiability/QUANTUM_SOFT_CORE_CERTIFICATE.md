# Quantum and soft-core melting information certificates

2026-12-07 UTC. Exploratory conditional derivations; no priority or publication claim. Extends ANALYTIC_INFORMATION_CERTIFICATE.md and WEAK_INTERACTION_AND_CURVATURE.md. No new spending. No actual material coexistence calculation.

## 1. Replace hard-core packing by superstability

Let U0=sum_{i<j}v0(rij) be a stable tempered classical pair energy in R^3. Partition space into disjoint cubes of side ell; n_j denotes occupation of cube j, S=sum_j n_j^2. Assume the independently established superstability bound U0>=A S-B N with A>0, B>=0. This assumption is stronger than stability alone. Let w=v1-v0 and |w(r)|<=epsilon(r) for a nonnegative envelope. Define symmetric lattice majorant k_jk=sup_{x in cube j,y in cube k} epsilon(|x-y|) (sup over distinct points for diagonal). Assume row sums <=K finite. Then for every finite allowed configuration,

    |W|=|sum_{i<j} w(rij)| <= (1/2) sum_jk k_jk n_j n_k <= (K/2) S = D S.

The first inequality overcounts diagonal self pairs; second follows by 2 n_j n_k <= n_j^2+n_k^2, symmetry and row bound. Thus |W| <= eta(U0+B N), eta=D/A. No uniform minimum particle separation required. If eta<1 the new model is superstable with lower bound (1-eta)A S-[(1-eta)B+eta B]N=(1-eta)A S-BN; this also follows directly from U1>=U0-D S. If w>=0 only the upper relative bound is needed. This is an energy-relative certificate, not an absolute bounded-energy perturbation per particle. Pair envelope and summable row bound must actually be certified; arbitrary Coulomb tails do not satisfy this assumption.

## 2. Quantum extension and exact reference-temperature scaling

Take common nonnegative kinetic operator K and H0=K+U0, H1=H0+W on the same N-particle Hilbert space, with same masses/statistics/boundaries and real multiplication potentials. For finite boxes assume the usual self-adjoint lower-bounded form realizations and trace-class Gibbs operators. In particular the relative form bound eta<1 ensures a well-defined form sum on the common form domain; at fixed N bounded pair envelope also implies bounded W. The configuration inequality is a multiplication quadratic-form inequality, so

    (1-eta) H0 - eta B N <= H1 <= (1+eta) H0 + eta B N.

There is no commutativity assumption. Use free-energy monotonicity by Gibbs variational principle or eigenvalue min-max, NOT operator monotonicity of the exponential (which is false in general). For F_i(T)=-k_B T log Tr exp[-H_i/(k_B T)], scaling gives F[c H0](T)=c F0(T/c), hence

    (1-eta)F0(T/(1-eta))-eta BN <= F1(T)
       <= (1+eta)F0(T/(1+eta))+eta BN.

The same works for classical phase-space integrals with common temperature-independent measure and finite partition functions; ordinary hard-core absolute energy bound from the earlier note also survives in quantum form by the same monotonicity argument. Quantum nuclear motion, exchange statistics and arbitrary noncommutativity between K and U are allowed in this restricted effective pair-potential class. No claim that actual many-electron Coulomb compounds can be reduced to it or that effective interactions are temperature-independent.

At fixed P>=0, apply same sandwich to H_i(V)+PV before integrating over volume with a common T-independent measure; equivalently use quantum/classical hybrid variational state space. Define G by that isobaric partition sum (constant normalization of volume measure independent of T). Any usual additional ensemble prefactor must be handled consistently, or shown subextensive. P>0 normally needed for finite unconstrained NPT integral. Restricted phase Hamiltonians or boundary conditions must be identical between models, independent of T, with finite traces and actual limiting phase free energies justified separately. Arbitrary projected trace Tr(P_phase exp(-beta H)) for a noncommuting projector is NOT the same as the Gibbs trace on a common restricted Hilbert space; do not apply the variational argument to it. Thermodynamic limits of appropriate phase restrictions are assumptions, not proved phase existence.

Let g0_alpha=G0_alpha/N, h0_alpha=g0_alpha-T dg0_alpha/dT. The derivative of c g0_alpha(T/c) with respect to c is h0_alpha(T/c), so if h0_alpha<=hmax_alpha over the full rescaled interval c in [1-eta,1+eta], then h0_alpha+B>=0 by the lower energy bound and

    |g1_alpha(T)-g0_alpha(T)| <= eta (hmax_alpha+B).

At any equilibrium target crossing T1 in baseline interval I with baseline T0 in I, -d Delta g0/dT>=s_min>0 across I,

    |T1-T0| <= eta (hmax_s+hmax_l+2B)/s_min.

Here hmax bounds the reference enthalpies per particle over the union of rescaled temperatures for all T in I, not just the baseline coexistence point. If w>=0, individual shifts lie in [0,eta(hmax_alpha+B)] and use max rather than sum in the numerator. Strict bracketing at interval endpoints ensures a restricted crossing by continuity, not necessarily equilibrium if phases preempt it. If bound exceeds known phase window it supplies no useful melting certificate. This is finite amplitude and no perturbed sampling, but not an absolute prediction without reference coexistence information.

## 3. Explicit Lennard-Jones superstability constants and analytic shell envelope

In units sigma=epsilon_LJ=1, v0(r)=4(r^-12-r^-6). For cube side ell<1/sqrt(3), same-cell positive lower bound v_c=4[(sqrt(3)ell)^-12-(sqrt(3)ell)^-6]. For different cubes with index separation j=||k||_infinity>=1, minimum Euclidean separation >=ell(j-1), and negative part bounded by 1 (well depth) and by 4/[ell(j-1)]^6 for j>=2. Number of offsets at j is (2j+1)^3-(2j-1)^3=24j^2+2. Hence a conservative negative intercell row bound is

    J_ell <= 26 + sum_{j>=2}(24j^2+2) min(1,4/[ell(j-1)]^6).

Writing Jbar for this upper bound, same-cell contribution >=v_c(S-N)/2, cross-cell negative contribution >=-Jbar S/2 by the quadratic inequality. Set A=(v_c-Jbar)/2, B=v_c/2 when v_c>Jbar. Since v_c grows as ell^-12 whereas Jbar grows as O(ell^-3), sufficiently small ell works. The explicit numerical tail after summing j<=Jcut uses 24(k+1)^2+2<=98k^2 for k=j-1>=1 and sum_{k>=Jcut}k^-4 <=1/[3(Jcut-1)^3]. This provides a conservative analytic remainder, with floating-point values below not interval-rounded.

Earlier strip-analytic shell envelope works on all r>=0 if w itself extends regularly through r=0 even though v0 is singular. At d=1 length unit, a/d=.5, c=pi/(4a), finite shell values at d,2d,...,Ld (integer L>=2; below L denotes outer distance in units d) and multiplicity m give |w(r)|<=M e^(-kappa r) Q^m for 0<=r<=L, Q=max{tanh(cd/2)^2,tanh(cd)tanh(2cd)}. Beyond L use M e^(-kappa r). This requires exact raw pair jets and a certified complex norm, not known for real materials. For cube side ell and any kappa>0, row bound for exp(-kappa r) is

    C_ell(kappa)=1+24(1+q)/(1-q)^3+2/(1-q), q=exp(-kappa ell).

Proof: diagonal <=1; for index separation j>=1 use exp[-kappa ell(j-1)] and sum series. Tail inequality 1_{r>L} exp(-kappa r)<=exp(-kappa L/2) exp(-kappa r/2) gives

    D <= (M/2)[Q^m C_ell(kappa)+exp(-kappa L/2)C_ell(kappa/2)].

This overcounts tail and near-zero uncertainty; no optimization claimed. Constants are illustrative and deliberately conservative. Unlike LJ itself, analytic *difference* can be bounded through origin and exponentially decaying; arbitrary modifications of the LJ power-law tail or singular core are not covered by this particular envelope. General row-summable envelopes can be used instead.

Numerical examples actually executed in Python/NumPy/SciPy: ell=.25, Jcut=128, v_c=91449.24005486975, Jbar=3196.774012443226, A=44126.23302121326, B=45724.620027434874; C_ell(2)=639.0303127839828; Q=.9137332616659457, kappa=2, M=.1. Reference hmax_s=hmax_l=5 epsilon and s_min=k_B are STIPULATED, NOT computed LJ thermodynamic bounds. The last column is the illustrative signed certificate in reduced temperature k_B Delta T/epsilon, only if those enthalpy and entropy bounds and phase assumptions hold.

| m | outer distance L | eta | reduced temperature bound |
|---:|---:|---:|---:|
|16|16|1.7096485436990486e-4|15.636315656762976|
|32|16|4.03665780257851e-5|3.6918965498539094|
|64|16|2.2507938384403957e-6|.20585589398394186|
|128|16|7.497559538258795e-9|.0006857210976352895|
|128|32|6.993300849368048e-9|.0006396019811582769|
|160|32|3.898559538580593e-10|.00003565592927072447|

Negative: the certificate is extremely loose at low m; 128 or more *exact* derivatives per shell and extensive shell coverage are not realistic experimental inputs. A proof that such an analytic norm is physically certifiable is absent. Strong repulsion makes eta small but the large B counteracts that gain. No real LJ melting-temperature error is established. Actual material witness remains blocked.

## 4. Quantum coexistence curvature: the required correction

Consider finite quantum Gibbs traces of H(lambda)=H0+lambda W (including PV in the above hybrid ensemble where justified), or differentiable thermodynamic pure-phase limits with well-defined extensive covariances. Set beta=1/(k_B T), rho=exp(-beta H)/Z, delta A=A-Tr(rho A), and

    C_KM(A,B)=integral_0^1 Tr(rho^u delta A rho^(1-u) delta B) du.

For Hermitian observables this is real symmetric (use trace cyclicity and u->1-u). Duhamel differentiation gives g_lambda=<W>/N and g_lambdalambda=-C_KM(W,W)/(N k_B T). Because H commutes with rho, g_Tlambda=C_KM(W,H)/(N k_B T^2)=ordinary covariance/(N k_B T^2), and g_TT=-Var(H)/(N k_B T^3). Assuming smooth crossing with ds>0, write t=T_m'(lambda); exact implicit differentiation yields

    T_m''=-Delta C_KM(W-(t/T_m)H, W-(t/T_m)H)/(N k_B T_m ds).

Delta is liquid minus solid. This is the quantum replacement of the previous classical variance identity; not valid with ordinary variance as an equality unless commuting (or accidental cancellation). In rho eigenbasis C_KM(A,A)=sum_ij L(p_i,p_j)|delta A_ij|^2 where L=(p_i-p_j)/(log p_i-log p_j), diagonal limit p_i. Logarithmic mean <= arithmetic mean, so C_KM(A,A)<=Var(A), with equality for commuting A and rho. Thus an ordinary-variance upper bound on the sum of phase residual fluctuations still suffices for the conservative quadratic remainder certificate. Neither covariance difference has fixed sign. Standard Duhamel/Kubo-Mori math, novelty only potentially in the specific phase-crossing application and integration with information bounds.

Exact counterexample to ordinary-variance substitution: H=x sigma_z+lambda sigma_x in units k_B T=1; W=sigma_x. At lambda=0 Var(W)=1, C_KM(W,W)=tanh(x)/x. At x=20 (gap/k_B T=40), KM=.05 vs ordinary variance=1, factor 20. Four finite-difference tests reproduced curvature within 1.66e-7 at step .001. This is a two-level response check, not a melting system.

Noncommuting two-sector toy crossing: reference diagonal energies and perturbation matrices given in replay below. T0=1.080768081521184, ds=1.0577585786440182, t=.3951987711005874. KM curvature=-.12284672190668988, ordinary-variance substitution=-.1228339567624223 (different). Central differences at h=.001 yield t=.3951988011184904 and curvature=-.12284675565688019, absolute errors 3.00179e-8 and 3.37502e-8. Toy finite partition sums, no thermodynamic nonanalyticity or material melting.

## 5. Negative quantum result: classical static invisibility does not preserve quantum ground-state energy

For any fixed finite N>=2 in a bounded box with compact resolvent, assume H0 has a ground state and H1=H0+W has a ground state on the common form domain. If W>=0 and W>0 almost everywhere on the allowed configuration domain, then E1>E0: otherwise a normalized H1 ground eigenfunction would have <H0>>=E0 and <W>=0, impossible for a nonzero L2 state. A nonnegative even-multiplicity analytic shell product from the earlier note is positive away from a discrete set of radial shell distances; the union of finite pair constraints has measure zero. Thus it can preserve all matched finite-order static shell data (and the classical reference ground state when all shells are matched), yet strictly raise finite-system quantum ground energy. This strict finite-N statement requires no unique continuation; a smooth bump with positive-measure zero region would require additional arguments. No extensive lower bound or melting shift follows, and the smooth all-orders classical construction does not imply exact all-orders analytic matching. Quantum zero-point/thermal motion samples off-lattice configurations. Do not transfer the Kac noncommutation theorem to quantum matter without a separate proof.

## 6. Replay and executed checks

Python 3 with NumPy/SciPy. These checks were actually executed. Random seed 20261207. 256 random 8x8 complex Hermitian Hamiltonians with noncommuting form perturbations generated as W=eta sqrt(H+B I) V sqrt(H+B I), ||V||=1. No bound violations (maximum positive violation 0), minimum slack .0007549237432269429 in energy units. Random matrix check verifies algebra/numerics, not a proof or material validation. Numerical checks use ordinary floating point, not certified interval arithmetic.

```python
import math, numpy as np
from scipy.linalg import eigvalsh
from scipy.special import logsumexp
from scipy.optimize import brentq

def lj_constants(l,J=128):
    vc=4*((math.sqrt(3)*l)**-12-(math.sqrt(3)*l)**-6)
    j=np.arange(1,J+1,dtype=float)
    t=np.ones_like(j); t[1:]=np.minimum(1,4/(l*(j[1:]-1))**6)
    neg=float(np.sum((24*j*j+2)*t))+392/l**6/(3*(J-1)**3)
    return vc,neg,(vc-neg)/2,vc/2
def row(l,k):
    q=math.exp(-l*k)
    return 1+24*(1+q)/(1-q)**3+2/(1-q)
l=.25
vc,J,A,B=lj_constants(l)
Q=math.tanh(math.pi/2)*math.tanh(math.pi)
print(vc,J,A,B,row(l,2),Q)
for m,L in [(16,16),(32,16),(64,16),(128,16),(128,32),(160,32)]:
    D=.1/2*(row(l,2)*Q**m+row(l,1)*math.exp(-L))
    eta=D/A
    print(m,L,eta,2*eta*(5+B))
for x in [.1,1,5,20]:
    h=1e-3
    f=lambda la:-np.logaddexp(np.sqrt(x*x+la*la),-np.sqrt(x*x+la*la))
    curv=(f(h)-2*f(0)+f(-h))/h**2
    print(x,-math.tanh(x)/x,curv)
rng=np.random.default_rng(20261207)
worst=0.; min_slack=float('inf')
for i in range(256):
    dim=8
    X=rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim))
    H=X.conj().T@X/dim-2*np.eye(dim)
    Bm=2.
    U=rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim))
    V=(U+U.conj().T)/2
    V/=max(abs(eigvalsh(V)))
    ev,P=np.linalg.eigh(H+Bm*np.eye(dim))
    R=(P*np.sqrt(np.maximum(ev,0)))@P.conj().T
    eta=rng.uniform(.001,.8)
    W=eta*R@V@R
    T=rng.uniform(.2,3)
    def F(mat,T):return -T*logsumexp(-eigvalsh(mat)/T)
    lo=(1-eta)*F(H,T/(1-eta))-eta*Bm
    hi=(1+eta)*F(H,T/(1+eta))+eta*Bm
    actual=F(H+W,T)
    min_slack=min(min_slack,actual-lo,hi-actual)
    worst=max(worst,lo-actual,actual-hi)
print('matrix test',256,worst,min_slack)
E=[np.diag([0.,.2]),np.diag([.9,1.,1.2,1.4,1.7,1.8])]
W=[np.array([[0.,.17],[.17,.1]]),
   np.diag([.2,1.,.1,.4,.8,.3])+np.diag([.18,-.12,.16,.08,-.2],1)+np.diag([.18,-.12,.16,.08,-.2],-1)]
def stats(a,T,la):
    ev,U=np.linalg.eigh(E[a]+la*W[a])
    logp=-ev/T-logsumexp(-ev/T)
    p=np.exp(logp); V=U.conj().T@W[a]@U
    return -T*logsumexp(-ev/T),-p@logp,p@np.diag(V),ev,p,V
def root(la):
    return brentq(lambda T:stats(1,T,la)[0]-stats(0,T,la)[0],.1,5,xtol=1e-14)
T=root(0); s=[stats(a,T,0) for a in (0,1)]
ds=s[1][1]-s[0][1]; tp=(s[1][2]-s[0][2])/ds
km=[]; vari=[]
for a in (0,1):
    ev,p,V=s[a][3:]
    Z=V-tp/T*np.diag(ev)
    Z-=np.eye(len(p))*(p@np.diag(Z))
    L=np.empty((len(p),len(p)))
    for i in range(len(p)):
        for j in range(len(p)):
            L[i,j]=p[i] if abs(p[i]-p[j])<1e-14 else (p[i]-p[j])/(math.log(p[i])-math.log(p[j]))
    km.append(np.sum(L*abs(Z)**2))
    vari.append(np.sum(p[:,None]*abs(Z)**2))
tpp=-(km[1]-km[0])/(T*ds)
print(T,ds,tp,tpp,-(vari[1]-vari[0])/(T*ds))
for h in [.01,.001,.0001]:
    print(h,(root(h)-root(-h))/(2*h),(root(h)-2*T+root(-h))/h**2)
```

## 7. Prior art and decision

Superstability: Ruelle, Commun. Math. Phys. 18, 127-159 (1970), https://doi.org/10.1007/BF01646091. Quantum Gibbs variational principle and relative entropy, e.g. Lewin, Nam, Rougerie, JEP 2 (2015), https://doi.org/10.5802/jep.18. Kubo canonical correlation: Kubo, J. Phys. Soc. Jpn. 12, 570 (1957), https://doi.org/10.1143/JPSJ.12.570; review https://doi.org/10.1088/1367-2630/aceb14. Prior potential sensitivity: https://doi.org/10.1103/PhysRevB.62.14720, LJ-like phase stability vs potential range https://doi.org/10.1039/D3CP05474H. The underlying form sandwich, scaling, variational monotonicity, superstability and quantum covariance are standard ingredients; no originality established for the combined result. No exhaustive literature audit.

GO for theory; NO-GO for publication. Key positive: classical/quantum soft-core finite-amplitude transfer theorem conditional on reference phase information; exact quantum curvature correction. Key negative: arbitrary quantum Coulomb compounds not covered; classical static ground-state preservation fails for quantum analytic nonnegative perturbations; conservative illustrative LJ constants do not give useful low-order experimental certification. No actual material witness, no absolute melting prediction, no CI certification. Next: stop merely accumulating certificates with inaccessible priors. Seek a physically measurable finite-range perturbation and matched solid/liquid RDF or independently computed phase free energies; explore a tractable solvable statistical model as a separate model witness, not as continuum melting; pursue noisy-data and pair-specific-data realism only if measurable information/uncertainty can be independently specified. Revisit actual electronic-structure gap/many-body effective interactions separately, do not assume strip analyticity. Maintain Kac noncommutation as separate mathematical track.
