# Joint pressure/interaction response: failed validation and exact volume-update route

2026-12-07 UTC. Protocol NPT_ANCHORED_PROTOCOL.md precommitted at aabb50292a73b8107bc820cc1349644f50ba6ac4. Same original hard-sphere inter-shell bump, N=108, (p0,x0)=(10.9216,0), held-out (p1,x1)=(11.0432,.06). External anchor Fernandez et al. PRL 108 165701 (2012), DOI 10.1103/PhysRevLett.108.165701. Phase normalization not independently calibrated. 12 chains completed, 60000 equilibration and 80000 production sweeps each, 2000 frames/chain, all sampled overlap and nonzero-x incremental energy checks passed. No new spending. Initial streaming call did not start; ordinary execution timed out after eight complete chains, then exact seed replays of four unfinished runs completed. Two interrupted CSV prefixes (49208 and 16412 bytes) are byte-identical to complete replay prefixes; remaining two had no CSV. No model/protocol changes or sample exclusions.

## 1. Complete chain results
a=0,1 endpoints; f=0 solid,1 fluid; r replicate. W/N, V/N, Q6, volume first-to-last-third signed difference as percent of published phase v, move acceptance and volume acceptance:
| afr | W/N | V/N | Q6 | drift % | local acc | vol acc |
|---|---:|---:|---:|---:|---:|---:|
|000|1.54928934|.97645987|.45809332|.86814147|.172657|.234387|
|001|1.50159719|.98633721|.44936582|-1.02537405|.182076|.236088|
|002|1.53344935|.97993886|.45535213|.33414024|.175913|.237625|
|010|1.35507355|1.07275938|.08679872|-.07003867|.178367|.210262|
|011|1.36548953|1.08397757|.08753450|-.79848887|.187550|.212825|
|012|1.36564424|1.07553695|.08716152|.27187381|.179127|.214562|
|100|1.47701607|.98245838|.44747946|-.28317971|.170319|.232675|
|101|1.49763203|.97745526|.45265664|.92823209|.166652|.231187|
|102|1.47386833|.98395152|.44754525|-.25299209|.172518|.235088|
|110|1.31618571|1.07459333|.08598602|.44559738|.177726|.214150|
|111|1.31012421|1.07283637|.08638201|-.72704075|.176931|.214375|
|112|1.30711170|1.07009590|.09341614|.27028275|.174766|.214250|

| group | mean W/N | mean V/N | mean Q6 | W Rhat/ESS | V Rhat/ESS | Q6 Rhat/ESS |
|---|---:|---:|---:|---|---|---|
|00|1.5281119573|.9809119822|.4542704218|1.03104/107.49|1.07449/56.38|1.03378/110.74|
|01|1.3620691058|1.0774246352|.0871649164|1.00504/1094.70|1.09222/59.02|1.00735/307.85|
|10|1.4828388101|.9812883862|.4492271148|1.01906/120.75|1.05286/47.87|1.02299/108.27|
|11|1.3111405418|1.0725085325|.0885947218|1.00242/1264.42|1.06105/77.12|1.03092/246.78|

Pooled baseline volume error +.523876% solid,+.122166% fluid (pass). Sampled Q6 ranges separated, solid minimum .3528222462, fluid maximum .1853080550 (pass). One baseline solid chain violates drift gate (1.025374% >1%). All four volume diagnostics fail both Rhat and ESS threshold; W and Q6 diagnostics pass. Weight ESS passes but does not measure serial correlation. Thus NO-GO for equilibrium interpretation.

## 2. Joint-work endpoint and anchored estimate (exploratory only)

For common fixed phase basins, dimensionless free energies per particle g(p,x), joint reduced work U=(p1-p0)V+(x1-x0)W, forward increment -log E_0 exp(-U)/N, reverse log E_1 exp(U)/N. Equal-count BAR solves the usual logistic equation; unequal-count jackknife uses count ratio explicitly.
| estimate | solid increment | fluid increment | fluid-solid |
|---|---:|---:|---:|
| forward | .20915701138246712 | .211052237112723 | .001895225730255884 |
| reverse | .21009486303485528 | .21079354807722683 | .00069868504237155 |
| BAR | .20962293367186502 | .2109018038794273 | .0012788702075622882 |
Forward/reverse weight ESS solid 4097.52/4024.04, fluid 4211.14/4056.78 of 6000; not time-series ESS. BAR differential descriptive group jackknife SE .0003494176467035622; forward differential SE .0007898796128214756. Residual tolerance .001 fails (BAR residual .00127887); FEP vs BAR difference .00061636 passes its separate tolerance. No criterion adjustment. Baseline sampled W/N contrast -.1660428514801018, vs NVT -.19848398893406194; baseline volume contrast .0965126529505687. Different estimands and insufficient NPT convergence, so do not ascribe all discrepancy to physical relaxation.

Baseline-only anchored root at x=.06 is 11.021837832149354, descriptive jackknife SE .008932133931854205, weight ESS 3995.69 and 4247.54. Shift .100237832149354 (17.57% smaller than frozen NVT-based .1216). Conditional temperature ratio at fixed physical P with x=.06 at shifted point is p0/p_root=.9909055246796525 (planning reduction .90945%, not validated); lambda/(kBT0)=.06*p0/p_root. If .06 is specified at baseline, solve x=.06*p/p0 instead. No actual coexistence point. Neither the baseline calibration nor endpoint full phase weights have been independently obtained.

## 3. Exact finite-N identity and calibration sensitivity

For fixed parameter-independent phase domains, g_alpha=-(1/N)log Z_alpha where Z_alpha=integral V^N exp(-pV-xW) times fractional-coordinate allowed measure. At positive p and differentiability, g_p=<V>/N, g_x=<W>/N, Hessian is negative covariance matrix of (V,W)/N. On a phase-equality curve p(x) with Delta v!=0:
    p'=-Delta w/Delta v
    p''=Delta Var(W+p' V)/(N Delta v).
These are standard statistical response/implicit differentiation, not priority claims. If the anchored model incorrectly sets the baseline phase difference to zero but the true value in the SAME phase convention is delta, then true crossing solves anchored response=-delta. If Delta v>=v_min>0 throughout the bracket, root error <= |delta|/v_min by mean value theorem (provided both roots exist there). Thus an unknown .001 kBT/particle offset at v_min=.09 causes up to .01111 reduced pressure uncertainty, material relative to .10 signal. Do not confuse published pressure statistical error with unknown phase-convention offset. This motivates independent absolute phase normalization or explicit common basin matching.

## 4. New exact volume heat-bath proposal (not yet a particle-level mixing test)

At fixed fractional positions s in cubic box, allowed hard-sphere configurations satisfy V>=Vmin(s), where Vmin=(minimum fractional pair distance)^(-3) in sigma^3 units, enlarged if needed by minimum-box geometry cutoff. NPT measure at x=0 has conditional density proportional to V^N exp(-pV) on [Vmin,infinity), i.e. Gamma(shape N+1, rate p) truncated below Vmin. Exact Gibbs resampling needs no log-volume step width. For Vmin>N/p, write y=V-Vmin, a=p-N/Vmin>0, propose Exp(a), accept with
    exp{N[log(1+y/Vmin)-y/Vmin]}<=1.
This follows from concavity of log and gives exactly the truncated gamma law by rejection sampling. For Vmin<=N/p, directly reject ordinary gamma draws below Vmin. At x>0 use the baseline conditional as an independence MH proposal at fixed s, accept min(1,exp[-x(W(s,V')-W(s,V))]); detailed balance follows from cancellation of gamma factors. Exact for common fractional domain and cutoff as above; if imposing phase restriction dependent on V, must reject prohibited values or incorporate restriction. At x=0 even exact conditional resampling does not guarantee fast relaxation of s or Vmin(s). Do not claim improved integrated ESS until tested. Near dense Vmin values the conditional proposal acceptance is high, but that is not a measure of mixing or the perturbed acceptance rate.

Alternative collapsed coupled proposal: symmetric fractional-coordinate move s->s', draw V' from q0(V'|s'), accept min(1,Z0(s')/Z0(s) exp[-x(W(s',V')-W(s,V))]), where Z0(s)=integral_{Vmin(s)}^infty V^N exp(-pV)dV = p^(-N-1) Gamma(N+1,pVmin). This removes fixed-volume hard-overlap rejection as a strict proposal barrier, but large compression penalties remain and evaluating min distance/energy may cost more. No implemented particle test yet. Known Gibbs/independence MH and truncated gamma methods are standard. Check existing NPT accelerated algorithms before originality claims.

Numerical scalar sampler test actually executed with 200000 independent accepted volumes for each of six fixed Vmin at p=10.9216,N=108. Analytic moments from upper incomplete gamma ratios. All absolute mean z errors <=1.15. Dense-range rejection proposal acceptance >.9990 for Vmin>=40; Vmin=10 acceptance .140272, revealing a possible near-mode inefficiency. Results (Vmin, sampled mean, exact mean, z, acceptance):
8 10.014085391 10.012602147 .71880 .986047
10 10.774004730 10.775567454 -1.14927 .140272
40 40.121564599 40.121391267 .63919 .999046
90 90.102849747 90.102834822 .06492 .999870
100 100.101569377 100.101586916 -.07722 .999905
115 115.100191485 115.100159243 .14397 .999935
This checks scalar sampling only, not molecular equilibration or thermodynamics. Replay:
```python
import numpy as np
from scipy.special import gammaln,logsumexp
N=108; p=10.9216; rng=np.random.default_rng(20261207)
def logQ(k,z):
    j=np.arange(k); return -z+logsumexp(j*np.log(z)-gammaln(j+1))
def exact(vmin):
    z=p*vmin
    mu=(N+1)/p*np.exp(logQ(N+2,z)-logQ(N+1,z))
    sec=(N+1)*(N+2)/p**2*np.exp(logQ(N+3,z)-logQ(N+1,z))
    return mu,sec-mu*mu
def sample(vmin,n=200000):
    out=[]; got=0; tried=0; a=p-N/vmin
    while got<n:
        batch=min(100000,n-got)
        if a>0:
            y=rng.exponential(1/a,batch); u=rng.random(batch)
            take=y[np.log(u)<N*(np.log1p(y/vmin)-y/vmin)]+vmin
        else:
            cand=rng.gamma(N+1,1/p,batch);take=cand[cand>=vmin]
        out.append(take);got+=len(take);tried+=batch
    return np.concatenate(out),got/tried
for vmin in [8.,10.,40.,90.,100.,115.]:
    x,ac=sample(vmin);mu,var=exact(vmin); se=np.sqrt(var/len(x)); print(vmin,x.mean(),mu,(x.mean()-mu)/se,ac,x.var(ddof=1),var)
```

## 5. Reproduction and provenance

Build calculations/npt_anchored.cpp via g++ -O3 -std=c++17 npt_anchored.cpp -o npt; run all 12 combinations a=0,1; f=0,1; r=0,1,2 with ./npt $a $f $r >log_${a}_${f}_${r}.txt 2>&1 in scratch; run calculations/analyze_npt_anchored.py using NumPy/SciPy. Executed source Git blob 3eb07ff28ae5629f65580f7d890f117ce2cb3975; analysis local Git blob 61f4867d2a56d3d5c27d6bd4d528aca0670cae15. Full archive npt_anchored_reproduction.zip SHA256 50e6a829bbf713aed9150f6f1b5d54cb418a174774c5ef391692b8957a7d62f4, supplied as separate conversation download, not committed raw bytes. Full chain JSON, raw files, interrupted prefixes, logs, checksums and scalar sampler code/output in archive. Summary JSON SHA256 6d6db90a3efc3152eb0cfb38ba85ba53e8a49430b2d5bc8fc7fe564311418650. Source and chain-level results retained in repo. Raw CSV checksums:
```
396acb92cabd114fba39f0c2be6becd1d6a9e32298caa940574dc09075d04e07 npt_0_0_0.csv
f8b7a443beacce2e1de73f12355fceaf3462957c259c50019f15619d9c4ed497 npt_0_0_1.csv
b9964ae1f0fa2a731812912760b9f052b23052c6df796eef949fd28a38961b69 npt_0_0_2.csv
95f45f9aaed3fcdd41a38bf5605db90c288fa350d340c41b21c8b25754b2bc6e npt_0_1_0.csv
54f6807efb42600d82da249ec02eb3e48fb04257d4c52c8861fa35fb23a8f918 npt_0_1_1.csv
9691bcff278867c37fdea8ceabf848f5135d847322b079835e9f9bf6bc45724d npt_0_1_2.csv
6285a9d7797d35e13bed5108d33b8c5631f593bc8ef33eeb3437012de7001e96 npt_1_0_0.csv
c08d5117cdc574d388c0583b96ed06027b1a90736fbb1b5d2cf98281d55d0896 npt_1_0_1.csv
c61fefbf7ce8fe2fc62f7dd6da495423fc19ed7979c80a0c1166215b322bab51 npt_1_0_2.csv
0a90dca4bf8b0baf3c89a34df07ae3534406a60199ac63f68934194dae68c848 npt_1_1_0.csv
2be069a62e89fe6c0f1d682ce4a3445954cfc1ea48e2130c8e86c4b630a0635f npt_1_1_1.csv
0a7c2abcdf988519a42d94a58c7b434175c6cd7a51ff61370519ff0cdb2fdd29 npt_1_1_2.csv
```

Decision: NPT gate FAILED. GO for NVT response and exact volume update pilot, NO-GO for equilibrium shift or manuscript. Stop repeating the same log-volume algorithm. Freeze particle-level matched-cost sampler comparison, include an independent normalization strategy (phase switch, Einstein crystal/fluid TI, tethered free energy or validated NVT volume ladder), and prioritize N>=256 and alternative close-packed structures only after reliable calibration/mixing. Wilding and Bruce, PRL 85,5138 (2000), DOI 10.1103/PhysRevLett.85.5138, established phase-switch methodology; no novelty claim for routine coexistence integration or accelerated sampling. No CI certification, actual material validation, or originality clearance.
