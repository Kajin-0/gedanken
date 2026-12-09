# Rare-reference conversion: vanishing energy moments and local logarithmic accuracy
Session date 2026-12-08 EST; actual diagnostic UTC 2026-12-09T00:43:01.663181Z. GPT-6.2, $0 added spend, no VPS. Parent a003f7aed47005f3fa0ce00d9ab2cbd3dc6b43bd; observed main 259d7bb8757cd914d0f2b6deece89ba6370dd7bd. Read live governance, local AGENTS, phase obstruction, finite-width proof and prior universal coherent residual filter. Preserve all prior results; no manuscript.

## 1. Selection and precise claim
Compare global phase decoding (prior sufficient width r sqrt(log r)), sharp finite-width lower audit, and rare-reference resource counterexample (chosen: distinguishes hard width from every fixed energy moment). LOCAL model only: v in fixed real d-ball radius R>0, input coherent |v> (equivalently u=v/sqrt r), target ordered marked Poisson Pi_(F(v)/r), fixed finite PSD Hermitian homogeneous quadratic F. Joint global U(1) twirl with parameter-independent reference, arbitrary neutral-output CPTP receiver, reference consumed. Reference can be mixed with invariant flag, arbitrary invariant auxiliary systems allowed. Photon number N of reference is nonnegative integer; costs of preparation, apparatus and peak handling not included. Claim:
For each fixed 0<a<1 there are references with hard width W=O(log r), E N^k=O(r^-a(log r)^k) for EVERY fixed positive integer k, and uniform unconditional half trace error O(1/(r log r)). Thus every polynomial moment tends to zero for a single family (fixed a). Conversely for non-SOS F, any such successful family satisfies q_j=1-Pr(N=j)>=c/r for every j and E N>=c/r, even with arbitrary reference degeneracy or unbounded support. Constants may depend on F,R,d,a; no simultaneous uniform a->1. This brackets optimal polynomial exponent in mean reference number by 1 in the sense of supremum over successful families; not exact logarithmic order or a uniform prescribed error constant. No conflict with preceding hard width lower Omega(sqrt(log r)); proof extends to this local domain by rescaling the fixed t intervals. The global fixed-u-ball problem is OPEN. No claim of a vanishing-energy reusable clock, high-precision phase estimation on every trial, or total experimental cost.

## 2. Construct a reference with a weighted phase localization bound
Let L=ceil(log r), B²=beta log r/d with fixed 0<beta<1-a, K=ceil(c B²) for fixed c>0, e.g. 16. Use normalized sine amplitudes s_k=sqrt(2/(L+2)) sin(pi(k+1)/(L+2)), k=0..L. Convolve with binomial amplitudes 2^-K binom(K,k), k=0..K, then normalize in l² to f (support 0..L+K). Under the relational decoding of the preceding width proof the induced phase law p(phi) on [-pi,pi] is proportional to p_s(phi) cos^(2K)(phi/2), p_s the normalized squared sine Fourier amplitude, since convolution becomes multiplication and the binomial Fourier amplitude has modulus |cos(phi/2)|^K. Even density. Let Z=E_s cos^(2K)(phi/2). E_s cos phi=cos(pi/(L+2)); E_s phi²<=pi²/2*(1-cos(pi/(L+2)))=O(L^-2). Bernoulli gives Z>=1-K E_s sin²(phi/2)=1-O(K/L²), hence Z>=1/2 eventually. Using cos^(2K)(phi/2)<=exp(-K phi²/4) on interval, for every fixed C>0,
E_p[phi² exp(C B |phi|)] <= Z^-1 exp(C² B²/K) E_s phi² = O_C(L^-2).
All constants independent r. For each trial supply flagged reference state (1-q)|0,flag0><...|+q |f,flag1><...|, q=r^-a; flags charge neutral. Hard width W=L+K, moments <=q W^k. Trace distance to vacuum with flag0 equals q. On flag0 always output vacuum; no postselected error criterion.

## 3. Rare momentum filter with controlled phase sensitivity
On flag1 use relational decoding (isometry in each total-number sector retaining all signal degeneracy, then discard charge label), yielding phase-smeared coherent |e^(i phi)v>. Intermediate absolute state is mathematical representation, composite on joint twirled source invariant with neutral output; no separate reference supplied. In d modes, canonical momentum wavefunction gauge chosen with p0=sqrt(2)v sin phi, x0=sqrt(2)v cos phi, exp[-||p-p0||²/2-i x0·p] times pi^-d/4. Filter product h_B(p_i)=exp((p_i²-B²)/2) w(p_i/B) on |p_i|<=B, zero outside, w(x)=(1-x²)^3. Positive contraction. At zero phase, filter success P_B=(I0 B/sqrt(pi))^d exp(-dB²), I0=int_-1^1 w². Let g_phi be filtered wavefunction divided by sqrt(P_B), including no success renormalization. Relative to g_0, multiplication by exp[p0·p-||p0||²/2-i(x0-x0(0))·p]. On support, exponent real part <=C_R B |phi|. First and second derivatives of exponent uniformly <=C_R(1+B) from bounded v; thus ||g_phi||<=exp(C_R B |phi|), ||g'_phi||<=C_R(1+B)exp(C_R B |phi|), ||g''_phi||<=C_R(1+B)^2 exp(C_R B |phi|). Rank-one G_phi=|g_phi><g_phi| has trace-norm second derivative bounded by C_R(1+B)^2 exp(C'_R B |phi|). Taylor along phase, even p cancels first-order term, weighted moment bound yields
||E_p G_phi - G_0||_1 <= C_R(1+B)^2/L²=O(1/log r).
These are UNNORMALIZED filtered states relative to P_B; the large success-ratio sensitivity is retained, not approximated by fixed success. At phi=0, position readout divided by sqrt(2) gives Y=v+xi, centered, covariance I * I1/(2 B² I0), I1=int (w')², I1/(2 I0)=39/20 by polynomial integration/Plancherel. No parameter oracle.

## 4. All-outcome Poisson synthesis
Choose nonnegative compact smooth cutoff chi equal one on ||v||<=R; F_e(y)=chi(y) F(y), PSD, globally bounded derivatives through second order. T_y=Pi_(F_e(y)/r); Q_y=1-exp(-Tr F_e(y)/r)<=C/r, M_y=T_y-(1-Q_y)vac supported on all positive counts. Since q P_B~r^(-a-beta)(log r)^(d/2), eventually q P_B>=sup Q_y. On flag1 and filter success, position measurement y followed by preparation (1-Q_y/(q P_B))vac+M_y/(q P_B). This is physical trace one. All other paths yield vacuum. For fixed v, total channel output exactly vac+D_r(E_p G_phi), where D_r(X)=int tr(E(dy)X)(M_y-Q_y vac), E position POVM. For Hermitian trace-class X, ||D_r(X)||_1<=2 sup Q_y ||X||_1<=C/r||X||_1, by measurement trace norm contraction. Identity follows because unnormalized filtered state is P_B G_phi, flag probability q cancels amplifier denominator; probability of failure contributes vacuum. This explicitly counts every trial, no conditioning on success. Phase replacement by G_0 costs O(1/(r log r)). At zero phase, vac+D_r(G_0)=E T_Y. The Poisson map first and second derivatives in bounded PSD intensity segments follow by differentiated factorial sums (norm bounds 2||H||_1 and 4||H||_1² along segment); chain with globally bounded F_e derivatives divided by r gives uniform second derivative O(1/r) on y. Centered Y-v and covariance O(1/B²) yield ||E T_Y - Pi_(F(v)/r)||_1<=C/(r B²)=O(1/(r log r)). All marks and counts preserved in target, no truncation or clipping. The construction is measure/prepare on decoded relational signal; no claim about EB across signal alone in original joint model or conversion of a finite iid source.

## 5. Converse: rare-reference probability cannot be o(1/r)
A charge-fixed reference cannot improve on phase-twirled signal; even the one-mark block alone has uniform trace-norm approximation error >=g/r for some g(F,R)>0 when F non-SOS. Reconstruct prior proof: write v=t w, real unit w and 0<=t<=T=min(1,R). For any CP trace-nonincreasing one-mark map from number-dephased signal, scaled block after multiplying r exp(t²) is sum_n t^(2n) A_n(w), PSD coefficients A_n=r T_n(|w^tensor n><...|)/n!. If uniform block error <=d0/r, t=0 bounds Tr A0<=d0; t=T bounds weighted sum of traces <=C(F,T) for d0<=1. Hence tail n>=2 at t<=T bounded C(t/T)^4, and t^-2 rescaled target differs from F(w) by O(t²) for r>=1. Thus r T_1(ww^T) CP approximates F within C[d0/t²+t²] uniformly; choose fixed t small then d0 small contradict positive CP Gram cone separation. Therefore g>0. This uses only one-mark accuracy, not total output distance.
Now purify arbitrary reference into neutral auxiliary degeneracy, grant receiver access, write unit vector f and normalized projection f_j into any chosen reference charge j with probability 1-q_j>0. For q_j=1 lower trivial. Joint signal-reference twirl represented by vector in direct sum of total charge sectors, projection preserving squared sum norm; carry orthogonal charge labels in environment. Apply given converter's Stinespring contraction projected to one-mark, obtaining vectors A(v), B(v) for f, f_j respectively. Their partial-trace rank-one Grams are actual and fixed-charge replacement one-mark blocks. ||A-B||<=||f-f_j||=sqrt(2(1-sqrt(1-q_j)))<=sqrt(2q_j), uniformly v. If uniform full half trace error eps<=1/r, ||A||² <= (max Tr F(v)+1)/r by event probability. Hence fixed-charge replacement block differs from actual by trace norm <= (2||A||+sqrt(2q_j))*sqrt(2q_j)<=C sqrt(q_j/r)+2q_j (partial trace contractive). Combining with fixed-charge obstruction:
g <= 2 r eps + C sqrt(r q_j) + 2 r q_j.
For r eps=o(1) this forces q_j>=c/r uniformly j. In particular E N>=Pr(N>=1)=q_0>=c/r. No support, variance, purity or degeneracy assumptions beyond number charge nonnegative integers and parameter independence. Not a bound on reference energy if Hamiltonian unrelated to number or preparation cost. Stronger than naive full trace distance comparison (which only gives q>=Omega(r^-2)). In our rare flagged family mean bound O(r^-a log r), any fixed a<1, so polynomial exponent can approach one, while exact log factors remain open.

## 6. Diagnostics, actual receipt
Executed OPENBLAS_NUM_THREADS=1 python /mnt/data/verify_rare_reference.py | tee /mnt/data/rare_reference_stdout.txt with pipefail; exit 0. UTC 2026-12-09T00:43:01.663181Z, Python 3.13.5 NumPy 2.3.5 SciPy 1.17.0. SHA256 source d404f5875538989454be67cd5cb493deeec08d7b8b770830f13c1572a0284f9d, stdout 58a2f31f865d2dcfd7b4702ef03dd2874370a5cd511ea44d4f9761693235edf3. Exact stdout below; code recipe below (equivalent algebra, not independent verifier). Tested 7 phase windows via 65536-point FFT; exact discrete convolution vs product density, Z inequality, weighted moment bound; 80 one-mode success ratios via quadrature; filter variance integral. No full channel simulation or interval certification, no independent audit, analytical proof load-bearing.
```
UTC 2026-12-09T00:43:01.663181+00:00 python 3.13.5 numpy 2.3.5 scipy 1.17.0
logr=  8 W= 19 Z=0.810785231 weighted_moment=0.25232752 scaled_moment=16.148961 meanN_bound=0.34799714
logr= 16 W= 38 Z=0.872891320 weighted_moment=0.069186563 scaled_moment=17.71176 meanN_bound=0.01274758
logr= 32 W= 75 Z=0.924334755 weighted_moment=0.01712766 scaled_moment=17.538724 meanN_bound=8.4401381e-06
logr= 64 W=150 Z=0.957337930 weighted_moment=0.0039963543 scaled_moment=16.369067 meanN_bound=1.8996248e-12
logr=128 W=299 Z=0.977182190 weighted_moment=0.00092063995 scaled_moment=15.083765 meanN_bound=4.7953946e-26
logr=256 W=598 Z=0.988077108 weighted_moment=0.00021239795 scaled_moment=13.919712 meanN_bound=1.5381812e-53
logr=512 W=1195 Z=0.993883895 weighted_moment=4.9479041e-05 scaled_moment=12.970634 meanN_bound=7.906432e-109
filter I0,I1,variance coefficient 0.681984681984682 2.6597402597402597 1.95
80 one-mode success-ratio checks pass; 7 phase-window cases pass
```
Source recipe:
```python
import numpy as np
from scipy.special import gammaln
from scipy.integrate import quad
from datetime import datetime, timezone
import sys
import scipy
print('UTC',datetime.now(timezone.utc).isoformat(),'python',sys.version.split()[0],'numpy',np.__version__,'scipy',scipy.__version__)
phi=np.linspace(-np.pi,np.pi,65536,endpoint=False)
for logr in [8,16,32,64,128,256,512]:
    B=np.sqrt(logr/12); L=int(np.ceil(logr)); K=int(np.ceil(16*B*B))
    k=np.arange(L+1)
    f=np.sqrt(2/(L+2))*np.sin(np.pi*(k+1)/(L+2))
    p=np.abs(np.fft.fftshift(np.fft.fft(f,n=len(phi))))**2; p/=p.sum()
    taper=np.cos(phi/2)**(2*K); Z=np.dot(p,taper)
    ref=p*taper/Z
    k2=np.arange(K+1); g=np.exp(gammaln(K+1)-gammaln(k2+1)-gammaln(K-k2+1)-K*np.log(2))
    a=np.convolve(f,g); a/=np.linalg.norm(a)
    p2=np.abs(np.fft.fftshift(np.fft.fft(a,n=len(phi))))**2; p2/=p2.sum()
    assert np.max(np.abs(p2-ref))<1e-12
    lower=1-K/2*(1-np.cos(np.pi/(L+2)))
    assert Z>=lower-1e-12
    C=4.; m=np.dot(ref,phi**2*np.exp(C*B*np.abs(phi)))
    upper=np.exp(C*C*B*B/K)/Z*np.dot(p,phi**2)
    assert m<=upper+1e-12
    print(f'logr={logr:3d} W={L+K:3d} Z={Z:.9f} weighted_moment={m:.8g} scaled_moment={m*logr**2:.8g} meanN_bound={np.exp(-logr/2)*(L+K):.8g}')
w=lambda x:(1-x*x)**3
I0=quad(lambda x:w(x)**2,-1,1)[0]; I1=quad(lambda x:36*x*x*(1-x*x)**4,-1,1)[0]
assert abs(I1/(2*I0)-39/20)<1e-12
print('filter I0,I1,variance coefficient',I0,I1,I1/(2*I0))
for B in [1,2,4,8]:
    for t in [0,.1,.8,2.]:
        for ph in [-1,-.1,0,.1,1]:
            p0=np.sqrt(2)*t*np.sin(ph)
            ratio=np.exp(-p0*p0)*quad(lambda x:w(x)**2*np.exp(2*p0*B*x),-1,1)[0]/I0
            bound=np.exp(2*np.sqrt(2)*abs(t)*B*abs(ph))
            assert ratio<=bound+1e-10*max(1,bound)
            if ph==0: assert abs(ratio-1)<1e-12
print('80 one-mode success-ratio checks pass; 7 phase-window cases pass')
```

## 7. Literature and next decisive test
Primary indexed/abstract search: Marvian/Spekkens NJP 15 013057 DOI10.1088/1367-2630/15/1/013057 (WAY/asymmetry), Gour/Spekkens arXiv:0711.0043 (reference frame resource theory), Loveridge et al. DOI10.1007/s10701-018-0138-3 (relational approximation), Gendra et al. PRL110 100501 DOI10.1103/PhysRevLett.110.100501 (metrology with abstention), Tsang Quantum5 527 DOI10.22331/q-2021-08-19-527 (Poisson quantum information), arXiv:2107.14181 (infinitesimal frames for determining asymmetry properties). These establish substantial adjacent prior art; no priority clearance. Distinct candidate is unconditional non-SOS rare-output conversion with all reference moments vanishing and a matching polynomial-exponent converse. Conditional scoped S4 potential M3/N1 achieved unknown; not general S5 yet. Next: hostile audit, global extension via signal self-reference plus local chart / nonvacuum factory (do not assume local result extends to fixed u ball), sharpen width sqrt(log r) vs log r or mean exponent logarithmic factors. Test whether a growing local parameter ball can be handled by refined phase filter/control rather than demanding whole-signal reconstruction. No frozen edits, publication, extra expenditure.
