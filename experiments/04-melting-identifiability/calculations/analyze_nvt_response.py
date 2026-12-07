from pathlib import Path
import json,numpy as np
from scipy.special import expit,logsumexp
from scipy.optimize import brentq
N=108; L=.06

def split_stats(x):
    m,n=x.shape; n=n//2; x=np.concatenate([x[:,:n],x[:,-n:]])
    m=len(x); means=x.mean(1); W=x.var(1,ddof=1).mean(); B=n*means.var(ddof=1); vp=(n-1)/n*W+B/n
    rhat=np.sqrt(vp/W)
    # Geyer initial-positive, monotone paired sequence based on pooled autocovariance.
    xc=x-x.mean(1,keepdims=True); ac=np.fft.irfft(abs(np.fft.rfft(xc,n=2*n,axis=1))**2,n=2*n,axis=1)[:,:n]/n
    rho=1-(W-ac.mean(0))/vp; rho[0]=1
    pairs=[]
    for k in range(0,n-1,2):
        p=rho[k]+rho[k+1]
        if p<=0:break
        pairs.append(min(p,pairs[-1]) if pairs else p)
    tau=max(1,-1+2*sum(pairs)); return [float(rhat),float(m*n/tau)]

def bar(x,y):
    dx=L*N*x.ravel();dy=L*N*y.ravel()
    return brentq(lambda d:expit(d-dx).mean()-expit(dy-d).mean(), min(dx.min(),dy.min())-20,max(dx.max(),dy.max())+20)/N

def fep(x,sign):
    z=sign*L*N*x.ravel(); logmean=logsumexp(z)-np.log(z.size)
    return float(sign*logmean/N),float(np.exp(2*logsumexp(z)-logsumexp(2*z)))

groups={}; report={'groups':{},'chains':{}}
for a in range(2):
 for f in range(2):
    arr=[]
    for r in range(3):
        p=Path(f'nvt_{a}_{f}_{r}.csv'); x=np.loadtxt(p,delimiter=',',skiprows=1); assert x.shape==(2000,4), (p,x.shape)
        arr.append(x[:,1:]); report['chains'][f'{a}{f}{r}']={'mean':x[:,1:].mean(0).tolist(),'first_third':x[:666,1:].mean(0).tolist(),'last_third':x[-666:,1:].mean(0).tolist(),'q6_range':[float(x[:,2].min()),float(x[:,2].max())],'log':Path(f'log_{a}_{f}_{r}.txt').read_text().strip()}
    x=np.array(arr); groups[a,f]=x
    report['groups'][f'{a}{f}']={'means':x.mean((0,1)).tolist(),'q6_range':[float(x[:,:,1].min()),float(x[:,:,1].max())],'W_Rhat_ESS':split_stats(x[:,:,0]),'Q6_Rhat_ESS':split_stats(x[:,:,1])}

def est(g):
    s=bar(g[0,0][:,:,0],g[1,0][:,:,0]); f=bar(g[0,1][:,:,0],g[1,1][:,:,0]); return np.array([s,f,f-s])
base=np.array([groups[0,f][:,:,0].mean() for f in range(2)])
report['baseline_contrast']=float(base[1]-base[0]);report['linear_prediction']=float(L*(base[1]-base[0]));report['BAR']=est(groups).tolist()
for f in range(2):
    report[f'phase_{f}_FEP']={'forward':fep(groups[0,f][:,:,0],-1),'reverse':fep(groups[1,f][:,:,0],1)}
# Jackknife each independent group of three replicates, sum variance contributions.
v=np.zeros(3)
for key,x in groups.items():
    y=[]
    for r in range(3):
        g=groups.copy();g[key]=np.delete(x,r,axis=0);y.append(est(g))
    y=np.array(y);v+=2/3*((y-y.mean(0))**2).sum(0)
report['BAR_jackknife_se']=np.sqrt(v).tolist()
report['baseline_contrast_chain_se']=float(np.sqrt(sum(groups[0,f][:,:,0].mean(1).var(ddof=1)/3 for f in range(2))))
report['separation']=min(groups[a,0][:,:,1].min() for a in range(2))>max(groups[a,1][:,:,1].max() for a in range(2))
report['diagnostic_pass']=bool(report['separation'] and all(max(g['W_Rhat_ESS'][0],g['Q6_Rhat_ESS'][0])<=1.05 and min(g['W_Rhat_ESS'][1],g['Q6_Rhat_ESS'][1])>=100 for g in report['groups'].values()))
print(json.dumps(report,indent=2,default=lambda x:bool(x) if isinstance(x,np.bool_) else float(x)))
