import numpy as np, json,re
from pathlib import Path
exec(Path(__file__).with_name('analyze_npt_anchored.py').read_text().split('def work(')[0])
res={}; raw={}; refs=[.9758,1.07611]
for m in range(2):
 for f in range(2):
  xs=[]; cpu=0; chains=[]
  for r in range(2):
   p=Path(f'hb_{m}_{f}_{r}.csv'); a=np.loadtxt(p,delimiter=',',skiprows=1); assert a.shape==(600,6) and np.array_equal(a[:,0],np.arange(40,24001,40)); x=a[:,1:]; xs.append(x); log=Path(f'log_{m}_{f}_{r}.txt').read_text().strip(); c=float(re.search(r'cpu=([\d.]+)',log)[1]); cpu+=c
   chains.append(dict(r=r,means=x.mean(0).tolist(),drift_pct=float(100*(x[-200:,1].mean()-x[:200,1].mean())/refs[f]),log=log))
  x=np.array(xs); raw[m,f]=x; v=x[:,:,1]; vmin=x[:,:,4]; excess=v-vmin; rhat,ess=split_stats(v); res[f'{m}{f}']=dict(chains=chains,mean_v=float(v.mean()),error_pct=float(100*(v.mean()/refs[f]-1)),volume_Rhat=rhat,volume_ESS=ess,ESS_per_CPU_s=ess/cpu,cpu_s=cpu,W_Rhat_ESS=split_stats(x[:,:,0]),Q6_Rhat_ESS=split_stats(x[:,:,2]),Vmin_Rhat_ESS=split_stats(vmin),Q6_range=[float(x[:,:,2].min()),float(x[:,:,2].max())],variance_v=float(v.var(ddof=1)),variance_vmin=float(vmin.var(ddof=1)),variance_excess=float(excess.var(ddof=1)),corr_v_vmin=float(np.corrcoef(v.ravel(),vmin.ravel())[0,1]),excess_mean=float(excess.mean()),excess_var_fraction=float(excess.var(ddof=1)/v.var(ddof=1)))
ratios=[res[f'1{f}']['ESS_per_CPU_s']/res[f'0{f}']['ESS_per_CPU_s'] for f in range(2)]
sep=[res[f'{m}0']['Q6_range'][0]>res[f'{m}1']['Q6_range'][1] for m in range(2)]
result=dict(groups=res,efficiency_ratios=ratios,separation=sep,gate=bool(min(ratios)>=2 and max(abs(g['error_pct']) for g in res.values())<=1 and all(sep)))
print(json.dumps(result,indent=2)); Path('summary.json').write_text(json.dumps(result,indent=2)+'\n')
