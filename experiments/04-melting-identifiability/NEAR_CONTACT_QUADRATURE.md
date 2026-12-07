# Near-contact theorem numerical sanity check

2026-12-07 UTC. Frozen test and proof in NEAR_CONTACT_THEOREM.md, a3f8362fd709cd45937f628f731ccaadd050ea6a. Executed Python/NumPy/SciPy locally. Two artificial relative-coordinate basins with N=2, not crystal/liquid, no physical coexistence or thermodynamic-limit test. All 12 frozen combinations executed with 96 and 192 Gauss-Legendre nodes in both variables; baseline equality p0=.06904804097135936, maximum across-table discrepancy 5.551115123125783e-14 (floating-point quadrature cross-check, not interval certification).

|x|epsilon|I(x)|crossing p|width slope|exact limiting slope|abs slope residual|p minus effective-diameter p|
|---:|---:|---:|---:|---:|---:|---:|---:|
|.5|.01|.124127021308|.0687930344292|-.0255006542159|-.0257121829589|.000211528742959|1.47829017511e-6|
|.5|.005|.124127021308|.0689200068529|-.0256068236889|-.0257121829589|.000105359269988|3.67382429325e-7|
|.5|.0025|.124127021308|.0689838919595|-.0256596047304|-.0257121829589|.0000525782284671|9.15714864214e-8|
|.5|.00125|.124127021308|.0690159335723|-.0256859192135|-.0257121829589|.0000262637453357|2.28585830958e-8|
|2|.01|.30427562819|.0684243785472|-.0623662424176|-.0630289081256|.000662665707926|2.81038804346e-6|
|2|.005|.30427562819|.0687345596992|-.0626962544223|-.0630289081256|.000332653703271|7.0678638496e-7|
|2|.0025|.30427562819|.0688908853538|-.0628622470282|-.0630289081256|.000166661097335|1.77229318749e-7|
|2|.00125|.30427562819|.0689693591045|-.0629454935056|-.0630289081256|.0000834146199569|4.43744925527e-8|
|5|.01|.393286209786|.0682428673726|-.0805173598711|-.0814669269803|.00094956710922|3.12946360581e-6|
|5|.005|.393286209786|.0686430949145|-.0809892113734|-.0814669269803|.000477715606909|7.91821984925e-7|
|5|.0025|.393286209786|.0688449726543|-.0812273268248|-.0814669269803|.000239600155444|1.9915797797e-7|
|5|.00125|.393286209786|.0689463572962|-.0813469401292|-.0814669269803|.000119986851105|4.9941105848e-8|

All three residual sequences decrease monotonically, approximately halving as width halves. Effective-diameter residuals approximately quarter. This observed behavior is NOT a general proof of an O(epsilon^2) remainder. At epsilon=.00125 relative slope errors approximately .102%, .132%, .147% respectively. These checks support finite-N algebra only.

Replay (executed):
```python
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import brentq
from math import pi

def grid(lo,hi,n):
    z,w=roots_legendre(n);return (hi+lo)/2+(hi-lo)/2*z,w*(hi-lo)/2

def run(n):
    t,wt=grid(.25,.75,n)
    q=np.exp(1-1/(1-((t-.5)/.25)**2))
    basins=[]
    for lo,hi in [(.4,.45),(.15,.38)]:
        s,ws=grid(lo,hi,n);basins.append((s**-3,4*pi*s*s*ws))
    def Z(p,x,e,basin):
        d,w=basin
        z=np.exp(-p*d)*(d*d/p+2*d/p**2+2/p**3)
        if e:
            v=d[:,None]*(1+e*t[None,:])**3
            lost=3*e*d[:,None]**3*(1+e*t[None,:])**8*np.exp(-p*v)*(-np.expm1(-x*q))[None,:]
            z-=lost@wt
        return w@z
    def diff(p,x,e): return np.log(Z(p,x,e,basins[1]))-np.log(Z(p,x,e,basins[0]))
    p0=brentq(lambda p:diff(p,0,0),1e-5,2,xtol=1e-15)
    rows=[]
    for x in [.5,2.,5.]:
        I=wt@(-np.expm1(-x*q)); exact=-3*p0*I
        for e in [.01,.005,.0025,.00125]:
            p=brentq(lambda p:diff(p,x,e),1e-5,2,xtol=1e-15)
            slope=(p-p0)/e; pd=p0/(1+e*I)**3
            rows.append((x,e,I,p,slope,exact,abs(slope-exact),p-pd))
    return p0, np.array(rows)
p0,a=run(96); p1,b=run(192)
print('p0=',format(p1,'.16g'),'max quadrature discrepancy',np.max(abs(a-b)))
print('x,epsilon,I,p,slope,exact slope,abs residual,p-p_diameter')
for row in b:print(','.join(f'{v:.12g}' for v in row))
assert abs(p0-p1)<1e-11 and np.max(abs(a-b))<1e-9
for x in [.5,2.,5.]:
    r=b[b[:,0]==x];assert np.all(np.diff(r[:,6])<0)
```

## Hostile scope audit

- The exact finite-N derivative requires fixed fractional-coordinate basins, not the physical-length bond cutoff used in previous pilots. A crossing is a basin-weight equality, not evidence of thermodynamic nonanalyticity. No claim of baseline absolute normalization or independently calibrated perturbed physical melting.
- The closest-pair uniqueness proof is pointwise for finite N. The gap to the second closest pair can shrink with N, and the dominated-convergence bound is N-dependent. Cannot exchange the thermodynamic and width limits. The thermodynamic-first response result at x=0 uses independent contact regularity, virial identity and phase persistence.
- The collar is smooth and nonnegative for each fixed width, but force and curvature scales grow as epsilon^-1 and epsilon^-2 at fixed amplitude; it is not a uniform-C2 small perturbation. Do not conflate it with the long-range Kac theorem. Hard-sphere core and close-packed reference are idealizations.
- The integral I(x) is the standard effective-diameter/Barker-Henderson integral for this repulsive collar. Existing repulsive perturbation theory and hard-sphere melting mapping are strong prior-art collisions (Rowlinson review https://doi.org/10.1021/je9009464; https://doi.org/10.1039/C2SM26245B; https://doi.org/10.1063/5.0288082). No claim of new diameter formula, first-order virial identity, or new phase-switch method. Targeted combined novelty audit remains unresolved.
- Distinct positive candidate: finite-width derivative at arbitrary finite amplitude with exact preservation of every static reference perturbation jet, under fixed basin hypothesis; thermodynamic-first x=0 result explicitly obtains nonzero contact-slope witness without numerical RDF data. Not sufficient by itself for a high-significance manuscript.

Decision: GO for the near-contact conditional theory, NO-GO for publication. Continue on uniform-in-N finite-amplitude width control, possibly through cavity/contact cluster bounds or comparison to a sharp diameter perturbation. If not feasible, delimit the order-of-limits obstruction and seek a physically realistic bounded-force variant or a stronger distinct theorem. Keep original bump and failed numerical gates unchanged. No new particle simulation, CI certification or physical material validation this session. No new spending.
