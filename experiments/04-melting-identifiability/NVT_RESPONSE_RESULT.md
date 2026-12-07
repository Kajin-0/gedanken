# Benchmark-density NVT response — results

2026-12-07 UTC. Protocol precommitted in NVT_RESPONSE_PROTOCOL.md at cc9a1535f6669398382c47e8cd3ecde5cd99cb19. Same hard-sphere plus nonnegative inter-shell bump as previous failed NPT trials; no tuning. N=108, fixed reference volumes .97580 (solid), 1.07611 (fluid), in sigma^3/particle, published Fernandez et al., PRL 108 165701 (2012), https://doi.org/10.1103/PhysRevLett.108.165701. Reference p*=10.9216(18). No claim of rigorous continuum crystallization. Simulations at beta lambda=0,.06, three seeds per state. Each chain 20000 equilibration and 40000 production sweeps, every 20 sampled. 480000 production sweeps, 24000 frames. All sampled overlap checks passed; at nonzero lambda incremental W also checked against full recomputation at every frame. Baseline lambda=0 uses full recomputation, not incremental tracking. Compiler GCC 14.2.0. No new spending.

## Complete chain metrics

Rows a,f,r denote amplitude index, phase (0 crystal,1 fluid), replicate. Columns W/N,Q6,Bragg,first/last third W/N, first/last third Q6, Q6 min/max, fluid compression sweeps and move acceptance. Means and block summaries rounded; no samples excluded.

|a f r|W/N|Q6|Bragg|W first|W last|Q6 first|Q6 last|Q6 min|Q6 max|prep|accept|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|000|1.55044036|.45920078|.69067202|1.55063423|1.54702319|.45884655|.45934196|.40645159|.49450404|0|.172539|
|001|1.55803326|.45851230|.68982232|1.55941993|1.55524950|.45869641|.45760725|.40433116|.49849818|0|.172223|
|002|1.55615395|.45936732|.69279282|1.56062890|1.55473775|.46069678|.45810115|.39686546|.49795979|0|.172814|
|010|1.35305947|.08781681|.01162087|1.35214256|1.33766690|.08750700|.08879526|.02722222|.14576911|1793|.182859|
|011|1.36103978|.08143332|.01289961|1.36828793|1.36211799|.08196616|.08290879|.03340849|.13983179|2056|.180445|
|012|1.35507636|.08366447|.01122837|1.35754830|1.35060583|.08453879|.08206163|.03195754|.14589970|1805|.182213|
|100|1.50998418|.45477896|.68153586|1.52013404|1.51335978|.45576721|.45579826|.40092406|.49894120|0|.165253|
|101|1.51066109|.45454585|.68172999|1.51193269|1.51471293|.45473866|.45502063|.38925375|.49347026|0|.165086|
|102|1.50584320|.45366538|.67963616|1.51319454|1.50090321|.45542810|.45298287|.37091556|.49785544|0|.165184|
|110|1.30935632|.08905112|.01173122|1.31492891|1.29782760|.08739958|.08894797|.03481468|.16197905|1555|.179923|
|111|1.29618655|.09435725|.01301584|1.29925536|1.29708005|.10170322|.08538109|.03629310|.22684330|2092|.180952|
|112|1.29725922|.08468698|.01096489|1.28680050|1.30167082|.08186870|.08552935|.03596781|.14477745|1719|.181990|

All four groups pass precommitted split Rhat<=1.05 and approximate ESS>=100 for W/N and Q6, using classical split Rhat and pooled Geyer initial-positive monotone sequence, not rank-normalized or tail ESS. All chains reached target density. Q6 global ranges disjoint (solid min .37091556, fluid max .22684330). Global Q6 is rotationally invariant for the set of minimum-image bonds; fixed cutoff 1.4 sigma. No exhaustive phase identification, rare-event or infinite-volume proof. Fluid endpoint Q6 ESS barely above threshold; one fluid endpoint chain has appreciable order fluctuation. Do not promote to a stronger gate post hoc.

|group|mean W/N|mean Q6|W Rhat|W ESS|Q6 Rhat|Q6 ESS|
|---|---:|---:|---:|---:|---:|---:|
|00|1.5548758581742161|.45902679851059563|1.001018062|2099.03|1.001890069|1394.59|
|01|1.3563918692401564|.08430486980640041|1.002269840|592.36|1.013666355|276.37|
|10|1.5088294900202632|.45433006174327645|1.000125273|1917.67|1.001097808|1398.41|
|11|1.300934030726515|.08936511481591626|1.003352867|534.60|1.032094696|107.28|

## Held-out finite-amplitude response

At fixed volume, for a common phase-restricted canonical distribution (or adequately isolated metastable branch), define a_alpha=beta F_alpha/N and x=beta lambda. Then d a_alpha/dx=<W>/N. Exact forward free energy perturbation for the same basin is -log <exp(-xW)>_0/N; reverse is log <exp(xW)>_x/N. Equal-count BAR solves mean_0 logistic(D-xW)=mean_x logistic(xW-D), D=N Delta a. Our production samples are phase-initialized rather than strictly basin-restricted; applicability to common-basin branches is supported by separation and convergence screen, not independently proved.

Baseline contrast fluid-solid = -.19848398893406194, independent-chain descriptive SE .0033094525735555577. First-order prediction at .06 = -.011909039336043715. Endpoint contrast -.2078954592937482. All dimensionless.

|estimate|solid Delta a|fluid Delta a|fluid-solid DeltaDelta a|
|---|---:|---:|---:|
|forward FEP|.09185568129854163|.0798424019984214|-.012013279300120236|
|reverse FEP|.0919579941123953|.07961636528772564|-.01234162882466966|
|BAR|.0919076264748772|.07970975647690144|-.012197869997975758|
|group jackknife SE|.00008002779749914726|.00014588736023572095|.00016639582401343952|

First-order relative discrepancy from BAR 2.36787785%. Forward-reverse differential spread .0003283495245494. Weight-only ESSs solid 4405.13/4383.77, fluid 4308.28/4203.66 of 6000, not time-series ESS. Jackknife deletes one entire chain at a time within one of four independent groups, reweights groups equally, sums independent group variance estimates. Three chains/group is limited; uncertainties descriptive, not calibrated coverage or evidence of 73-sigma significance. No adjusted estimates or exclusions.

## Why this does not establish melting; next exact relation

NVT fixed-density response is not NPT Gibbs free energy. At finite N the published tethered pressure and phase volumes also have different phase conventions. In a differentiable thermodynamic pure phase at fixed T, let a(v,x)=beta Helmholtz free energy per particle and p=beta P sigma^3, v in sigma^3/particle. At an isolated mechanically stable local minimum v_*(p,x), a_v=-p and a_vv>0. Local Gibbs branch g(p,x)=a(v_*,x)+p v_*. Implicit differentiation yields g_x=a_x, g_p=v_*, g_xx=a_xx-a_xv^2/a_vv. The latter correction is nonpositive in each phase, but its difference can have either sign. At coexistence p'(x)=-Delta g_x/Delta v, hence a provisional dimensional-pressure derivative from NVT baseline at reference volumes is +1.97870590105 using Delta v=.10031. If one naively uses fixed-volume BAR with frozen Delta v, delta p≈+.1216017, fractional shift at fixed physical pressure≈-1.11%; this is a linearized planning scale, NOT a validated shift (fixed physical lambda entails varying x as temperature varies). A direct anchored NPT reweighting of joint W,V at p0,x0 is appropriate only with independently equilibrated baseline and held-out endpoints plus compatible common phase basins. Need a calibrated phase-free-energy method and multiple N, other crystal structures (e.g. HCP). No finite-size extrapolation or actual equilibrium shift. Known Gibbs-Duhem/coexistence integration, FEP and BAR (Bennett 1976, DOI 10.1016/0021-9991(76)90078-4) are prior art; shell-invisible static-preserving construction and information-theoretic obstruction remain candidate contributions, no originality established.

## Reproduction / provenance

Build calculations/nvt_response.cpp using g++ -O3 -std=c++17 nvt_response.cpp -o nvt. In scratch directory, run all combinations a=0,1; f=0,1; r=0,1,2 with ./nvt $a $f $r >log_${a}_${f}_${r}.txt 2>&1. Run calculations/analyze_nvt_response.py from same directory with NumPy/SciPy. Source and analysis exact Git blob hashes 7353fa1371a3935fa4fd72bd221f30f3b3168ea1 and a9da751b0ef157d7c0f9ef62823a2ba438a91027. Runtime initial streaming session did not start; ordinary compiled C++ process executed all 12. A mid-run file snapshot of 100 was truncated (98390 bytes); replayed same seed and code, prefix byte-identical, complete 2000 frames (110832 bytes). No change to model or sample design; retain partial snapshot in archive. All runs ended successfully. Archive nvt_response_reproduction.zip SHA256 4f5fa0eaa3a4cfef10d3643002c25ea6fa5067582af97cd36ec9e63ac828ae03 contains source, analysis, full JSON, raw CSVs, logs, partial snapshot and SHA256SUMS. Raw bytes not committed in repo; downloadable conversation archive; permanence outside repo not guaranteed. Raw SHA256:
```
f1540f50031150877bbbb779c28f5acc1645eacd14834484dd185658a6e8b653 nvt.cpp
b398a003eb82598af581350b5f8b4da844099fb65023d86ef750039938c0ec91 analyze.py
bfbd1be3a13261a48b9272835caba1c235b4d0bd3b8bc1639d1ca64f45266dde summary.json
0e9a330330533b35a6db7668dbb0fbb87cf67614f11734c5482f5597196f1185 nvt_0_0_0.csv
01c6832671b5ea03e38b97036672a167c319d0ee172fec29dc5232cf8a547778 nvt_0_0_1.csv
c5eb4acab8b0052504db288394a169c08da9492f34f20f41546437de2e69e5be nvt_0_0_2.csv
79abbfe45e0ff19feda548b78ec274b1c11fc877d7b04ee47e8c36783a1f6701 nvt_0_1_0.csv
e5c9d38090e1eb7c53f06e2dddb9b9f1d0bdd8e2e398c4514bb8e00d1e3c03e4 nvt_0_1_1.csv
e2a8fd658cc5d8e783450ba57f690825425d288a44daf452cf096a88c5415c56 nvt_0_1_2.csv
c7544f74509ed8b0750b2870c207dbae9887bdeb24b4b2a8b1edeadb579ac992 nvt_1_0_0.csv
30479f93922624d3229ad691e98e29d71ef7a5528de8ba0dbdfc3d006a7b7504 nvt_1_0_1.csv
cfd585e43d6a6c0b37c04126954120523b23257b84c60d8c0b78fee819eca1d9 nvt_1_0_2.csv
ba3da500095295347ef397929c53229935923f64c06a87a890f47372236c35ce nvt_1_1_0.csv
394caf3611fb0916d2febc62c816e3bf51ede902b2c59b4fa84ca4a7bef652f6 nvt_1_1_1.csv
1adaf4751e7c78759a2810c1d2f193d693b2ad07fbb54538897df3279cbd0b28 nvt_1_1_2.csv
```

Decision: GO for fixed-volume finite-range response within diagnostic scope. NO-GO for equilibrium melting, publication, CI certification. Next: phase-calibrated NPT joint W,V response and independently sampled shifted crossing at N=108 (use compatible basin definition), then N>=256 and finite-size/control crystal-structure studies. Freeze validation before sampling. Don't relax previous failed NPT gates or relabel conditional response as equilibrium.
