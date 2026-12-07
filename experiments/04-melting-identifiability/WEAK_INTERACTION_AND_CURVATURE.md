# Shell-invisible weak interactions and coexistence curvature

2026-12-07. Exploratory derivations, conditional; no priority or publication claim. Retain assumptions and previous claim ledger in CURRENT_STATE.md. No identity information. No new spending.

## A. Collective sensitivity in the uniform C2 topology

For a monatomic FCC reference crystal with conventional cubic parameter a, nearest-neighbor distance d=a/sqrt(2), lattice vectors are (a/2)(i,j,k) with i+j+k even. Thus squared reference shell distances divided by d^2 are positive integers. The following also works for other commensurate squared-distance lattices after appropriate rescaling. Assume the reference is a classical zero-temperature enthalpy minimizer at fixed P, and isolated first-order solid/liquid coexistence with positive entropy jump ds at T0; for each fixed perturbation assume differentiable equilibrium coexistence persists in a possibly R-dependent neighborhood. FCC is a hypothesis, NOT a claim that the Lennard-Jones FCC phase is its global ground state.

Define x=r/d, R>=2 dimensionless, phi nonnegative smooth compactly supported in (1,2) (or smooth with flat zeros at endpoints), and q nonzero, nonnegative, C-infinity, period 1, identically zero near integers. For each R set

    w_R(r)=A_R R^(-3) phi(x/R) q(x^2)
    A_R^(-1)=4 pi R^(-3) integral x^2 phi(x/R) q(x^2) dx.

Then integral_3D w_R d^3r=d^3. A_R tends to [4 pi mean(q) integral_1^2 t^2 phi(t) dt]^(-1)>0. Proof: substitute t=x/R, then u=t^2; the normalizing integral becomes 4 pi integral_1^4 (sqrt(u)/2) phi(sqrt(u)) q(R^2 u) du. Periodic averaging against a smooth compactly supported weight follows by splitting into complete periods and bounding remainder by uniform continuity (or Fourier integration by parts). For the numerical implementation phi has flat endpoint zeros and q vanishes outside a subinterval of each period. The proof works for real R, not just integers.

Each w_R is smooth, nonnegative and compactly supported in [Rd,2Rd]. At every crystalline shell it vanishes in an open neighborhood, so all static reference displacement and strain derivatives agree. Nonnegative additions preserve the reference global enthalpy minimizer, stability and tempering for lambda>=0 in v=v0+lambda w_R. No quantum or finite-temperature static-equivalence claim.

Differentiating in x: w_x=A_R R^-3[(phi'/R)q+2x phi q']; w_xx=A_R R^-3[(phi''/R^2)q+(4x/R)phi' q'+phi(2q'+4x^2 q'')]. Since x<=2R and A_R bounded, the uniform bounds are O(R^-3), O(R^-2), O(R^-1) for energy, dimensionless first and dimensionless second derivative respectively. For r derivatives multiply by d^-1 or d^-2. The uniform radial C2 norm tends to zero, though weighted L1 norm is constant. Third derivative is not proved to vanish. Full all-order local equality is at the reference, NOT all-order uniform convergence.

Assume at unperturbed finite-T coexistence both radial pair distributions satisfy annular decorrelation:

    e_a(R)=R^-3 integral_R^(2R) x^2 |g_a(dx)-1| dx -> 0.

This is stronger than the cumulative neighbor-count hypothesis in CURRENT_STATE.md; it is a sufficient assumption, not proved for the chosen continuum crystal. A perfect static lattice does not satisfy it. It could be replaced by a weaker weighted correlation condition specifically for q. Then

    |<W_R>_a/N - d^3 rho_a/2|
       <= 2 pi d^3 rho_a A_R ||phi||_inf ||q||_inf e_a(R).

This follows from the RDF expression and exact normalization. Thus the exact Hamiltonian coexistence derivative for each fixed R obeys

    lim_R T_m,R'(0+) = d^3 (rho_l-rho_s)/(2 ds)
                     = -(d^3 rho_l rho_s/2) dT_m/dP.

The second equality is Clapeyron, dT_m/dP=(1/rho_l-1/rho_s)/ds. A nonzero density jump implies a nonzero limiting response. At equal density this mechanism yields zero. This is noncontinuity of the linear response functional in the uniform C2 perturbation norm within a varying-range class; it does NOT establish discontinuity of T_m itself, a uniform finite-amplitude shift, a universal fixed-range result, or physical realizability by actual Coulomb compounds. The order is thermodynamic limit, derivative at lambda=0 for fixed R, then R->infinity. A uniform remainder estimate would be necessary to exchange these limits. Standard Kac limits do not automatically apply to the rapidly oscillating notched perturbation, whose Fourier spectrum need not be positive. Long-range density effects, elastic relaxation, competing phases and decorrelation must be checked. Ground-state preservation also does not imply the finite-temperature solid symmetry is preserved for finite lambda.

## B. Exact coexistence curvature and finite-amplitude certificate

For classical NPT phase-restricted partition functions with a temperature/parameter-independent phase restriction (or differentiable thermodynamic pure phases with justified fluctuation limits), set H=K+U0+lambda W+PV, W=sum w(rij), and g=G/N. At fixed P,

    g_lambda = <W>/N
    g_T = -s
    g_lambdalambda = -Var(W)/(N k_B T)
    g_Tlambda = Cov(W,H)/(N k_B T^2)
    g_TT = -Var(H)/(N k_B T^3).

Assume twice differentiable free-energy branches, finite limiting covariances per particle, and ds=s_l-s_s>0. Writing t=T_m'(lambda), differentiate Delta g(T_m(lambda),lambda)=0 twice to obtain

    T_m'' = [Delta g_lambdalambda+2t Delta g_Tlambda+t^2 Delta g_TT]/ds
          = -Delta Var(W-(t/T_m) H)/(N k_B T_m ds).

Here Delta=liquid minus solid. Variance difference has either sign; no universal convexity. H is instantaneous enthalpy (including kinetic energy). Temperature dependence of an effective potential, nonlinear lambda coupling or parameter-dependent restrictions require extra terms. At thermodynamic limit each Var/N means the pure-phase limit, not mixed-phase coexistence fluctuations. This is a standard Hessian/fluctuation calculation combined with the implicit-function theorem; novelty not established.

If throughout 0<=lambda<=L on a persistent coexistence branch one certifies T>=T_min>0, ds>=s_min>0 and sum of the two phase residual variances per particle <= B, then

    |T_m(lambda)-T0-lambda T_m'(0)| <= B lambda^2/(2 k_B T_min s_min).

For a family of perturbations, a bound on B uniform in R, plus common existence interval and positive T_min,s_min, would convert part A to a finite-amplitude statement. For one fixed model, this bounds an analytical melting prediction based on a reference point and response, without having to fit target melting temperatures. It is conditional: baseline variance alone does not certify B over an interval. Near a competing phase or near a vanishing latent entropy the bound may fail. This is the next major proof target, not an achieved uniform bound.

## C. Reproducible numerical sanity checks

Executed using NumPy and SciPy in a local ephemeral Python environment. Quadrature and derivative checks concern the constructed functions only, not physical solid-liquid coexistence. For the illustrative q below, b(u)=exp(1-1/(1-u^2)) on |u|<1 and zero outside, phi(t)=b(2t-3), q(y)=b(4(frac(y)-1/2)). The quadrature integrates over q support using y=x^2 and 48-point Gauss-Legendre in each integer cell. Sampled maxima are NOT rigorous upper bounds; analytical scaling above is the proof. Normalization to 1 uses same quadrature, so it is not independent validation. As an independent curvature arithmetic check a finite two-sector partition sum is used; it is NOT a melting material. All units in the numerical check are dimensionless (d=k_B=N=1).

| R | A_R | R^3 sampled max w | R^2 sampled max abs w_x | R sampled max abs w_xx |
|---:|---:|---:|---:|---:|
| 2 | 0.19107207 | 0.18961852 | 5.09722336 | 614.50601393 |
| 4 | 0.19089366 | 0.19061382 | 5.09772616 | 613.52692377 |
| 8 | 0.19089356 | 0.19068831 | 5.09639100 | 613.41685095 |
| 16 | 0.19089356 | 0.19069300 | 5.09609357 | 613.38919922 |
| 32 | 0.19089356 | 0.19069329 | 5.09601061 | 613.38322440 |
| 64 | 0.19089356 | 0.19069331 | 5.09598990 | 613.38141692 |

Finite partition sums: T0=1.080768081521184, t=0.3951987711005876, T''=-0.11382751739465197. Central differences at h=0.001: t=0.39519879876170894, T''=-0.11382754849798005. Errors 2.77e-8 and 3.11e-8. This tests the fluctuation identity algebra only.

Replay (Python 3; numpy, scipy):

```python
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from scipy.special import logsumexp

def bump(u):
    v=1-u*u
    p=np.exp(1-1/v)
    a=-2*u/v**2
    b=-2/v**2-8*u*u/v**3
    return p,p*a,p*(a*a+b)
# Only called strictly inside the bump support.
z,wt=leggauss(48)
for R in [2,4,8,16,32,64]:
    y=np.arange(R*R,4*R*R)[:,None]+.5+.25*z[None,:]
    x=np.sqrt(y)
    p,p1,p2=bump(2*x/R-3)
    q,q1,q2=bump((y%1-.5)*4)
    I=4*np.pi/R**3*np.sum(.125*wt[None,:]*x*p*q)
    A=1/I
    v=A/R**3*p*q
    vx=A/R**3*(2/R*p1*q+p*q1*8*x)
    vxx=A/R**3*(4/R**2*p2*q+2*(2/R)*p1*q1*8*x+p*(q2*(8*x)**2+q1*8))
    print(R,A,A*I,R**3*np.max(v),R**2*np.max(abs(vx)),R*np.max(abs(vxx)))
E=[np.array([0.,.2]),np.array([.9,1.0,1.2,1.4,1.7,1.8])]
W=[np.array([0.,.1]),np.array([.2,1.,.1,.4,.8,.3])]
def stats(a,T,l):
    H=E[a]+l*W[a]
    L=logsumexp(-H/T)
    p=np.exp(-H/T-L)
    return -T*L,L+p@H/T,p@W[a],H,p
def root(l):
    return brentq(lambda T:stats(1,T,l)[0]-stats(0,T,l)[0],.1,5,xtol=1e-14)
T=root(0)
s=[stats(a,T,0) for a in (0,1)]
ds=s[1][1]-s[0][1]
tp=(s[1][2]-s[0][2])/ds
var=[]
for a in (0,1):
    h,p=s[a][3:]
    z=W[a]-tp/T*h
    var.append(p@(z-p@z)**2)
tpp=-(var[1]-var[0])/(T*ds)
print(T,tp,tpp)
for h in [.01,.001,.0001]:
    print(h,(root(h)-root(-h))/(2*h),(root(h)-2*T+root(-h))/h**2)
```

## D. Adversarial prior-art and next gate

Primary sources: Sturgeon & Laird (2000), https://doi.org/10.1103/PhysRevB.62.14720 (coexistence response); breadth versus depth (2016), https://doi.org/10.1063/1.4942117 (ground-state design versus thermal stability); inverse thermodynamics (2025), https://doi.org/10.1021/acs.jpcb.5c04056 (targeted thermodynamics); Lebowitz-Penrose limit for continuum particle systems, https://math-mprf.org/journal/articles/id874/ (Kac thermodynamic limits); phase diagrams review, https://doi.org/10.1063/5.0131028 (coexistence integration). Closely related thermodynamic refinement of ML potentials (2026), https://doi.org/10.1038/s41524-026-02195-7. High precision LJ reference: Schultz & Kofke (2018), https://pubmed.ncbi.nlm.nih.gov/30501268/ reports T* triple point 0.69455 +/- 0.00002; do not use triple point as isolated two-phase witness or assume FCC ground state. No matched solid/liquid RDF dataset retrieved in initial search; no actual phase witness run. Literature sweep not exhaustive.

GO for theoretical development, NO-GO for manuscript. Highest priority: establish uniform finite-amplitude control or prove obstruction (including phase preemption), or pivot to finite-range force/curvature constrained optimum with actual independent coexistence correlations and enthalpy fluctuations. Compare to conventional Kac tails and existing coexistence sensitivity/uncertainty research; do not assert broad novelty. Seek physically realizable short-range perturbation and nonzero statistically significant effect. Reserve Coulomb compound and quantum generalizations for a distinct validated stage. No CI certification claimed.
