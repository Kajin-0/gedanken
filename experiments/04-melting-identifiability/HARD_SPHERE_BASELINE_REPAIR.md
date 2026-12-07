# Hard-sphere baseline repair — executed, strict screening gate failed

2026-12-07 UTC. Baseline-only repair frozen before sampling in HARD_SPHERE_PILOT_RESULT.md (b748fcf338890ffa4284d650b8a1eccf0a8fdb46). No model changes or post hoc relaxation. Six fresh independent chains at beta lambda=0, p*=10.92, N=108. Each 30,000 equilibration and 30,000 production sweeps; 6,000 sweeps each at p*=3,7 for fluid preparation. 18,000 recorded production configurations. All sampled energy consistency and non-overlap assertions passed (18,000). No perturbation runs in this repair because baseline gate failed.

## Exact repair transformation and replay

The following generates the actual executed source from calculations/hard_sphere_pilot.cpp. Original local source SHA256 538cc82158991a75cb288d20aa35fea8ab107727a0d201a3bcd14eda64e1327a; repaired local source SHA256 75ae5ca0b8655511ccbe0f5abe564d3e95e3e4aef91a40ca1d9d5a41367626f7. GCC 14.2.0; RNG offset fixed. In a scratch directory copy source and run:

```python
from pathlib import Path
s=Path('hard_sphere_pilot.cpp').read_text()
for a,b in [('double dl=.035','double dl=.004'),
            ('20261207+3000*a','20361207+3000*a'),
            ('3,3000,.2','3,6000,.2'),('7,3000,.2','7,6000,.2'),
            ('10.92,4000,.12','10.92,30000,.12'),
            ('10.92,8000,.12','10.92,30000,.12')]:
    assert s.count(a)==1
    s=s.replace(a,b)
Path('hard_sphere_repair.cpp').write_text(s)
```

Build g++ -O3 -std=c++17 hard_sphere_repair.cpp -o pilot; for f in 0 1; do for r in 0 1 2; do ./pilot 0 $f $r; done; done. Analyze each CSV using arithmetic mean of columns W/N,v,B, and first/last 1000-frame block means of v. Compare absolute block difference to published reference volume. Do not discard unfavorable replicates.

## Complete results

|phase|rep|mean W/N|mean v|mean B|first third v|last third v|drift %|local accept|volume accept|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|solid|0|1.5323229489|.9797954856|.6809702987|.9831405505|.9734171871|.996450|.176214|.232733|
|solid|1|1.5529113599|.9778133194|.6921933257|.9866990308|.9771498800|.978597|.175908|.237900|
|solid|2|1.5365143523|.9791869481|.6818405207|.9879528650|.9760046452|1.224454|.175141|.237467|
|fluid|0|1.3641348973|1.0755613843|.0112111355|1.0749953681|1.0647936237|.948021|.180432|.213667|
|fluid|1|1.3593690158|1.0738711005|.0132500585|1.0635174442|1.0711946821|.713425|.180040|.211800|
|fluid|2|1.3433332213|1.0737898953|.0113742832|1.0819501866|1.0687081797|1.230544|.180932|.215033|

Pooled solid volume .9789319177 vs benchmark .97580 (+.320959%); pooled fluid volume 1.0744074600 vs 1.07611 (-.158212%). Both pass 1% mean gate. Volume acceptance .2118-.2379 compared with .022375-.03175 in initial pilot. Bragg min solid .4693444981, max fluid .0551590915, no sampled overlap; diagnostic is orientation-specific and not exhaustive. Descriptive pooled W/N: solid 1.5405828870, fluid 1.3556123781, difference -.1849705089; similar sign and size to initial pilot, but not an equilibrium estimate. Chain SDs .01088051 (solid), .01089778 (fluid); these are not calibrated equilibrium uncertainty. Drift criterion fails for solid rep2 and fluid rep2. All three solid chains trend toward lower volume between first/last thirds; two of three fluid chains do so. This may reflect slow relaxation and/or fluctuations; this screening does not establish the cause. No claim of equilibrium slope or melting shift. No endpoint perturbation simulations performed under repair protocol.

## Preservation

Raw CSV SHA256 by phase/rep:
```
0 0 bd361d1716e50f3c15b50048225d58dfb89e43746cb8024522c886c0db73fb26
0 1 044d5c181433c0c84642d583f0a685ee18b9577b3605f52334cbf905b90495ed
0 2 297a6bb2d05ab54f391920b54dca6a68f6f699a8b1606bb1eaf6414d216dedcb
1 0 4e23193a036ec25401eebc640299849a453189922587fc15672798072528e4f9
1 1 3b20ae8a44bde5cef7b31bf124a76c483631b53c39a2b2f287c8a7567751b282
1 2 fabe62dece87b7d312a4266a4a562c193768b030d6f6beda6322954dcd87bf9e
```
Full local archive hard_sphere_full_reproduction.zip SHA256 e68338538ccf75514229c67875db0f4dbbee0139b7b7d5a3919bbd3dcaae568e, includes both protocols' source, all 24 raw CSVs, analysis outputs and chain summaries; available as conversation download, not committed raw bytes. Repository stores source, reconstruction procedure, checksums and complete chain-level results; raw archive persistence outside repo not guaranteed.

## Scientific decision

GO for improved physical witness, NO-GO for equilibrium melting claim. Do not tune the original interaction based on sampled contrast or discard failed chains. Next route: phase-specific NVT sampling at independently benchmarked densities, improved convergence analysis and rotationally invariant structural order, plus independently calibrated free-energy differences at p,T using a validated phase-switch, tethered or Einstein-crystal/fluid thermodynamic integration method. Pressure reweighting requires overlap and verified equilibrium. Treat time-series autocorrelation, replica convergence and finite-size effects explicitly; use N=108 as a diagnostic only, then N=256 and larger for extrapolation. Preserve pre-specified holdout tests. Do not spend more time on extending broad conditional inequalities before demonstrating a reliable physical effect. Standard hard-sphere perturbation theory and Gibbs-Duhem sensitivity are prior art. No novelty clearance, manuscript, CI or actual melting prediction.
