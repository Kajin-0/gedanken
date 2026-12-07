from pathlib import Path
import json,numpy as np
from scipy.special import expit,logsumexp
from scipy.optimize import brentq
N=108; P0=10.9216; P1=11.0432; X=.06; REF=[.97580,1.07611]

def split_stats(x):
    n=x.shape[1]//2; x=np.concatenate([x[:,:n],x[:,-n:]])
    m=len(x); means=x.mean(1); W=x.var(1,ddof=1).mean(); B=n*means.var(ddof=1); vp=(n-1)/n*W+B/n
    rhat=np.sqrt(vp/W)
    xc=x-x.mean(1,keepdims=True); ac=np.fft.irfft(abs(np.fft.rfft(xc,n=2*n,axis=1))**2,n=2*n,axis=1)[:,:n]/n
    rho=1-(W-ac.mean(0))/vp; rho[0]=1
    pairs=[]
    for k in range(0,n-1,2):
        p=rho[k]+rho[k+1]
        if p<=0:break
        pairs.append(min(p,pairs[-1]) if pairs else p)
    tau=max(1,-1+2*sum(pairs)); return [float(rhat),float(m*n/tau)]
def work(x,p):return N*(X*x[:,:,0]+(p-P0)*x[:,:,1]).ravel()
def free(z,sgn):
    lw=sgn*z; return sgn*(logsumexp(lw)-np.log(len(lw)))/N, float(np.exp(2*logsumexp(lw)-logsumexp(2*lw)))
def bar(dx,dy):
    # Correct unequal-count BAR for delete-one-replicate jackknife.
    m=np.log(len(dx)/len(dy))
    return brentq(lambda d:expit(d-dx-m).sum()-expit(dy-d+m).sum(), min(dx.min(),dy.min())-50,max(dx.max(),dy.max())+50)/N

def baseline(g,p):return free(work(g[0,1],p),-1)[0]-free(work(g[0,0],p),-1)[0]
def root(g):return brentq(lambda p:baseline(g,p),P0,11.25)
def estim(g):
    b=[bar(work(g[0,f],P1),work(g[1,f],P1)) for f in range(2)]
    return np.array([root(g),b[1]-b[0],baseline(g,P1)])
groups={}; report={'groups':{},'chains':{}}
for a in range(2):
 for f in range(2):
    arr=[]
    for r in range(3):
        p=Path(f'npt_{a}_{f}_{r}.csv'); x=np.loadtxt(p,delimiter=',',skiprows=1); assert x.shape==(2000,5),(p,x.shape)
        assert np.array_equal(x[:,0],np.arange(40,80001,40))
        x=x[:,1:]; arr.append(x); report['chains'][f'{a}{f}{r}']={'mean':x.mean(0).tolist(),'first_third':x[:666].mean(0).tolist(),'last_third':x[-666:].mean(0).tolist(),'volume_drift_pct':float(100*(x[-666:,1].mean()-x[:666,1].mean())/REF[f]),'q6_range':[float(x[:,2].min()),float(x[:,2].max())],'log':Path(f'log_{a}_{f}_{r}.txt').read_text().strip()}
    x=np.array(arr);groups[a,f]=x
    report['groups'][f'{a}{f}']={'means':x.mean((0,1)).tolist(),'q6_range':[float(x[:,:,2].min()),float(x[:,:,2].max())],**{f'{key}_Rhat_ESS':split_stats(x[:,:,i]) for i,key in enumerate(['W','V','Q6'])}}
for f in range(2):
    report[f'phase_{f}']={'forward':free(work(groups[0,f],P1),-1),'reverse':free(work(groups[1,f],P1),1),'BAR':bar(work(groups[0,f],P1),work(groups[1,f],P1))}
values=estim(groups); v=np.zeros(3)
for key,x in groups.items():
    vals=[]
    for r in range(3):
        g=groups.copy();g[key]=np.delete(x,r,axis=0);vals.append(estim(g))
    vals=np.array(vals);v+=2/3*((vals-vals.mean(0))**2).sum(0)
report['root_BAR_forward_diff']=values.tolist();report['jackknife_se']=np.sqrt(v).tolist()
report['root_weight_ESS']=[free(work(groups[0,f],values[0]),-1)[1] for f in range(2)]
report['baseline_v_error_pct']=[float(100*(groups[0,f][:,:,1].mean()/REF[f]-1)) for f in range(2)]
report['separation']=bool(min(groups[a,0][:,:,2].min() for a in range(2))>max(groups[a,1][:,:,2].max() for a in range(2)))
report['drift_pass']=all(abs(c['volume_drift_pct'])<=1 for c in report['chains'].values())
report['diagnostic_pass']=all(all(g[key][0]<=1.05 and g[key][1]>=100 for key in ['W_Rhat_ESS','V_Rhat_ESS','Q6_Rhat_ESS']) for g in report['groups'].values())
report['overlap_pass']=min(report['root_weight_ESS']+[report[f'phase_{f}'][d][1] for f in range(2) for d in ('forward','reverse')])>=600
report['mean_pass']=max(map(abs,report['baseline_v_error_pct']))<=1
report['response_pass']=abs(values[1])<=.001 and abs(values[1]-values[2])<=.001
report['all_pass']=all(report[k] for k in ['separation','drift_pass','diagnostic_pass','overlap_pass','mean_pass','response_pass'])
report['temperature_ratio_planning']=P0/values[0]
print(json.dumps(report,indent=2,default=lambda x:bool(x) if isinstance(x,np.bool_) else float(x)))
