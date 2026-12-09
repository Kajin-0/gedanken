# A77 — Explicit absorption defect under arbitrarily fine spectral modulation
2026-12-09 EST (day precision); GPT-6.2; campaign role; one agent; zero new spend. Parent 47a5ec93e4601af10e74bc0f4cebc00032b7e221, governance main d62efb386bbf45a5a341aba0325bf5d2f8cd26b1. R5/A76 unchanged, no manuscript or reviewer launch. This is a bounded practical-predictability probe, not promotion of R5.

## Selection and overlap
Compared (i) finite/noisy passive information (selected: explicit defect test), (ii) matrix multiport generalization (requires new operator-valued closure, defer), (iii) p<2 converse (scope extension, no clear flagship impact). A50/A51 already prove exact finite-head calibration obstructions and fixed-delay recovery discontinuity/halting hardness for oscillatory densities. A68/A69/R5 give exact absorption representation and residual matched-pulse inequality. Do NOT claim first finite-calibration or recovery discontinuity theorem. New candidate delta is explicit all-positive-loss absorption defect, including exact head matching and finite passive-storage residual recovery separation; no claim of major breakthrough. Stop after proof, diagnostics and calibration; next select higher-upside frontier rather than routine variants.

## Proof
In units with spectrum [-1,1], fix 0<b<1/2, gamma>0, h=gamma/2, tau=n*pi. w0=1/2, wn=1/2+b*cos(tau E) on I, zero outside; n positive integer. Positive normalized analytic-on-I densities give positive-bond cyclic Jacobi chains with norm<=1. m0(E)=0.5 log((1-E)/(1+E))+i*pi/2 on I. On R use the full boundary Cauchy transform m=PV int w(x)/(x-E) dx+i*pi*w(E). D(E)=1-i*h*m0(E); F(m)=m/(1-i*h*m). R5 Sec2 gives A_gamma=gamma/(2*pi)*||F(m)||_L2(R)^2, alternatively 1-int_I w/|1-i*h*m|^2.
For H with Fourier multiplier -i sign(xi), m=-pi H w+i*pi*w. With chi=1_I, H(chi cos(tau E))-chi sin(tau E)->0 in L2(R): apply modulation to chi exp(+-i tau E); wrong-sign Fourier half-lines have squared norm bounded by constant times integral_{|xi|>=tau}|hat chi(xi)|^2 ->0. Thus mn - (m0+i*pi*b*chi exp(i*tau E))->0 in L2. Both true and approximate boundary values have nonnegative imaginary part (the latter exactly pi*wn). F is 1-Lipschitz there by its exact difference quotient and |1-i*h*m|>=1; F(0)=0. Both approximate and true F(m) have uniformly bounded L2 norms by Plancherel/H boundedness and fixed b, so squared norms differ by o(1).
On I the approximate F differs from F(m0) by
u_tau(E)=i*pi*b*exp(i*tau E)/[D(E)*(D(E)+h*pi*b*exp(i*tau E))].
Outside I difference zero. Since |D|>=1+h*pi/2>h*pi*b, geometric expansion in exp(i*tau E) converges uniformly and absolutely, with integrable coefficient bounds. Its cross term with F(m0) averages to zero by Riemann-Lebesgue (each term L1, uniform summable domination). Squared norm expansion averages to diagonal terms by same argument or finite truncation then uniform tail. Their sum is (pi*b)^2/[|D|^2*(|D|^2-(h*pi*b)^2)]. Consequently
Delta_gamma(b)=lim(A_gamma(wn)-A_gamma(w0))=gamma*pi*b^2/2 * int_I 1/[|D|^2*(|D|^2-(h*pi*b)^2)] dE >0.
No singular-density limit or loss->0 exchange. Lower bound integrating central interval [-1/2,1/2]: set V=(1+h*pi/2)^2+(h log(3)/2)^2, Delta>=gamma*pi*b^2/[2 V (V-(h*pi*b)^2)]. For gamma=2/pi,b=1/4 this is >0.012 (elementary bounds), actual numerical limit 0.0238116.
For exact calibration through any finite moment M, replace cos(tau E) by cos(tau E)-Pi_M cos(tau E), orthogonal projection in L2(I) onto polynomials degree<=M. Projection tends uniformly to zero for FIXED M by Riemann-Lebesgue on finite polynomial basis. Moments through M match exactly, positivity and bounds [1/8,7/8] hold eventually for b=1/4. Its Cauchy boundary transform error vs unprojected family tends to zero in L2 by bounded Hilbert transform, and F Lipschitz gives identical defect limit. Choose M to match any finite head by Gram-Schmidt, then n sufficiently large. No uniform in M convergence claimed. For a fixed finite observation horizon T and controls with cap kappa, both bounded generators norm<=L=1+h+kappa; if first L_head sites and their internal bonds agree, time-ordered Dyson terms of order <L_head starting from a (and local empty memory) agree, hence state difference at most 2 sum_{k>=L_head}(LT)^k/k!, uniformly in all prescribed local bounded Hermitian controls and finite memory dimension, including idle passive case. This tends to zero as matched head grows; finite passive loss records (integrals or norm) also converge uniformly by contraction and bounded measurement operators. Thus any prescribed finite calibration + finite-duration noisy trace with strictly positive error tolerance admits indistinguishable systems with limiting absorption gap Delta (two-point worst-case absolute error approaches Delta/2 under adversarial bounded errors); exact continuum time record with infinite precision is NOT claimed insufficient. This is uniform instability, not inability to estimate for each individual known finite model or class with a tail regularity prior.

## Consequence for active recovery with passive storage
Fix gamma,kappa>0 and peak-only or fixed positive B,p>=2. Let eps=min(kappa,gamma/4,(gamma B)^(1/p) if budgeted) as R5 Sec7. For x_t=D(t)a, C(x_t)>=eps/(2gamma)*(A_gamma-A_gamma(t)), and reference C0(D0(t)a)->0 by R5 outgoing-limit+escape (or A69). Choose fixed finite t0 with C0<eps*Delta/(8gamma), independent of calibration precision; possible and effective for this explicit reference by R5. For any finite head matching and finite observation horizon>=t0, choose n sufficiently large that A_n-A_n(t0)>=Delta/2, since A_n->A0+Delta and A_n(t0)->A0(t0)<=A0. Then Cn(Dn(t0)a)>=eps*Delta/(4gamma), gap >eps*Delta/(8gamma). Same parameters, passive loss active throughout storage and recovery, residual not normalized/postselected. Any finite prescribed bounded local probe on a including fixed storage and fixed finite recovery horizon is indistinguishable within positive tolerance by Dyson bound; optimized unlimited recovery value remains separated. This is a direct consequence of R5 and explicit new absorption gap, not the same lossless-storage encoding as A51. No p<2 converse, no efficient optimizer, no universal experimental shot model or exact finite-record impossibility.

## Numerical diagnostic, actual local Python/SciPy execution
Used analytic PV formula on I for cos modulation: with s1,c1=Si,Ci(tau(1-E)), s2,c2=Si,Ci(tau(1+E)), PV int cos(tau x)/(x-E) dx=cos(tau E)(c1-c2)-sin(tau E)(s1+s2). SciPy quad split at 2*n+1 equidistant nodes (interior nodes only). All 15 cases evaluated. Below rows gamma; A0; analytic Delta; computed differences n=16,64,256:
0.25;0.3073656164099713;0.02371284723983985;0.023519795901886464,0.023659727792832208,0.023699111229622427
2/pi;0.5700439554189171;0.023811603996059895;0.02326461834445881,0.023697749501056742,0.02378972698261128
1;0.7028373677766777;0.01829505325670663;0.017749875345693722,0.01820182572390583,0.018280152331552557
2;0.8622274850929236;0.00829667213247949;0.007997203460199054,0.00825896599589615,0.008292006791148054
4;0.9488680596658458;0.002431368332485163;0.002330862861691263,0.002421476196374783,0.0024303626769881514
Max absolute limiting defect error at n=256: 2.1877013448613758e-5. No certified quadrature, optimizer, exact-head numerical check or experiment. Reproduction code (actual executed logic):
```python
import numpy as np
from scipy.integrate import quad
from scipy.special import sici
b=.25
for gamma in [0.25,2/np.pi,1,2,4]:
    h=gamma/2
    def m0(e): return .5*np.log((1-e)/(1+e))+1j*np.pi/2
    def a0(e): return .5/abs(1-1j*h*m0(e))**2
    def d(e):
        v=abs(1-1j*h*m0(e))**2
        return gamma/(2*np.pi)*(np.pi*b)**2/(v*(v-(h*np.pi*b)**2))
    A=1-quad(a0,-1,1,epsabs=1e-11)[0]
    delta=quad(d,-1,1,epsabs=1e-11)[0]
    print(gamma,A,delta)
    for n in [16,64,256]:
        t=n*np.pi
        def k(e):
            s1,c1=sici(t*(1-e));s2,c2=sici(t*(1+e))
            w=.5+b*np.cos(t*e)
            m=m0(e)+b*(np.cos(t*e)*(c1-c2)-np.sin(t*e)*(s1+s2)+1j*np.pi*np.cos(t*e))
            return w/abs(1-1j*h*m)**2
        An=1-quad(k,-1,1,points=np.linspace(-1,1,2*n+1)[1:-1],limit=8*n+100,epsabs=1e-9)[0]
        print(n,An-A,abs(An-A-delta))
```

## Audit, priority and disposition
Same-agent analytical derivation, no independent proof. Check Hilbert sign via H cos=sin, m=-pi Hw+i*pi w, modulation exponent +i tau E. Approximate boundary stays upper half-plane; full R L2 comparison avoids ignoring off-band tails. Denominator strictly separated, geometric expansion absolutely summable. Exact moment projection fixed before frequency; finite time vs unlimited sup limits separated. A50/A51 are explicit internal antecedents; standard Fourier multiplier shift, weak convergence/weak lower semicontinuity, rank-one resolvent, and phase averaging are not novelty. Initial web search (indexed snippets only) found related weak spectral/Weyl convergence and rank-one perturbation literature, e.g. Direct and Inverse Spectral Continuity for Dirac Operators DOI 10.1007/s00039-026-00735-3, Rank one perturbations and singular integral operators arXiv:0810.2750; no theorem-level new comparison completed, no originality clearance. R5 prior audit retained. Candidate M3/N1, conditional S2–S3 (explicit quantitative defect, strengthened physical calibration interpretation but largely follows existing framework), achieved unknown. No S4 promotion, no manuscript. Next: compare a genuinely quantitative positive stability theorem under resource and measurement norms versus distinct eligible portfolio/fresh-frontier work; only continue this line if material leverage, not more oscillatory variants. No new expenditure/VPS.