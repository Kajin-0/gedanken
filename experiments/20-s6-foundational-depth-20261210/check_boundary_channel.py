#!/usr/bin/env python3
"""Exact exhaustive Hamming profiles for the D07 primitive boundary fixture."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import hashlib,json

def sym(m,w,k):
    a,b=F(1),F(m-2*w,m)
    for j in range(1,k):a,b=b,((m-2*w)*b-j*a)/(m-j)
    return b

def profile(m,w):
    f,g,h=sym(m,w,2),sym(m,w,6),sym(m,w,8)
    v=[1,0,-1];u=[1,-2,1]
    P=[[F(1,3)+f*v[i]*v[j]/2+g*u[i]*u[j]/6 for j in range(3)] for i in range(3)]
    assert all(sum(P[i][j] for i in range(3))==1 for j in range(3))
    d=[P[i][i] for i in range(3)]
    minors=d+[d[i]*d[j]-h*h for i in range(3) for j in range(i)]+[d[0]*d[1]*d[2]+2*h**3-h*h*sum(d)]
    off=[P[i][j] for i in range(3) for j in range(3) if i!=j]
    return {'weight':w,'multiplicity':comb(m,w),'population_matrix':[[str(x) for x in row] for row in P],
        'coherence_multiplier':str(h),'central_Choi_principal_minors':[str(x) for x in minors],
        'minimum_Choi_test':str(min(minors+off))}

def main():
    failed=[p for w in range(9) if F((p:=profile(8,w))['minimum_Choi_test'])<0]
    good=[profile(16,w) for w in range(17)]
    assert failed and all(F(p['minimum_Choi_test'])>=0 for p in good)
    o={'status':'PASS exact CP of all17 distinct Hamming profiles at m16; m8 fails',
       'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
       'generator':'Psi-Id with path transition matrix in D07; conditional noise has missing E02,E20 directions',
       'n':8,'degrees':[2,6,8],'m':16,'exact_CP_profiles':good,
       'failed_m8_weights':[p['weight'] for p in failed],
       'group_size':2**16,'not_allocated':'Full finite Stinespring code; no numerical test replaces the universal analytic proof.'}
    Path(__file__).with_name('boundary_channel_receipt.json').write_text(json.dumps(o,indent=2)+'\n')
    print(o['status'])

if __name__=='__main__':main()
