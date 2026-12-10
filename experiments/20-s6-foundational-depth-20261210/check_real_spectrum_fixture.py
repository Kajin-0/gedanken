"""Exact finite qutrit fixture for D04 with incommensurate algebraic rates.
Only stdlib. The exponentially large group/code is not allocated.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,math


def means(m,w,s):
    v=[F(1),F(m-2*w,m)]
    for j in range(1,s):v.append(((m-2*w)*v[j]-j*v[j-1])/(m-j))
    return v


def det3(A):
    return (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])
          -A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
          +A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))


def invert(A):
    n=len(A);rows=[list(row)+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        pivot=next(i for i in range(j,n) if rows[i][j])
        rows[j],rows[pivot]=rows[pivot],rows[j]
        z=rows[j][j];rows[j]=[x/z for x in rows[j]]
        for i in range(n):
            if i!=j:
                z=rows[i][j];rows[i]=[a-z*b for a,b in zip(rows[i],rows[j])]
    return [r[n:] for r in rows]


def main():
    m,n,degrees=32,10,[2,4,8]
    sigma=[F(1,5),F(3,10),F(1,2)]
    profiles=[]
    for w in range(m+1):
        v=means(m,w,max(degrees));beta,u,z=[v[k] for k in degrees]
        D=[beta+(1-beta)*p for p in sigma]
        block=[[D[0],u,z],[u,D[1],u],[z,u,D[2]]]
        minors=D+[D[0]*D[1]-u*u,D[1]*D[2]-u*u,D[0]*D[2]-z*z,det3(block)]
        assert min(minors)>=0 and 1-beta>=0
        profiles.append({'weight':w,'multiplicity':math.comb(m,w),'beta':str(beta),
            'near_coherence':str(u),'outer_coherence':str(z),'principal_minors':[str(x) for x in minors]})
    radii=[2,3,5]
    B=[[1-means(m,r,max(degrees))[k] for r in radii] for k in degrees]
    determinant=det3(B);assert determinant==F(-1458,863939)
    inv=invert(B)
    # Rates q_s=sqrt(2),sqrt(3),sqrt(5) divided by10000 are positive.
    # lambda_j=k_j/n+sum_s B_js q_s, exact in the Q-basis1,sqrt2,sqrt3,sqrt5.
    coefficient_rows=[[F(k,n)]+[b/F(10000) for b in row] for k,row in zip(degrees,B)]
    recovered=[]
    for i in range(3):
        row=[sum(inv[i][j]*(coefficient_rows[j][a]-(F(degrees[j],n) if a==0 else 0)) for j in range(3)) for a in range(4)]
        assert row==[F(0)]+[F(a==i,10000) for a in range(3)]
        recovered.append([str(x) for x in row])
    # Rational independence of1,sqrt2,sqrt3,sqrt5 is standard. These rational
    # coefficient tests then exclude rational pairwise lambda ratios.
    irrational_pairs=[]
    for i in range(3):
        for j in range(i+1,3):
            ratio=F(degrees[i],degrees[j])
            assert any(coefficient_rows[i][a]!=ratio*coefficient_rows[j][a] for a in range(1,4))
            irrational_pairs.append([i,j])
    rate_floats=[float(row[0])+sum(float(a)*math.sqrt(b) for a,b in zip(row[1:],[2,3,5])) for row in coefficient_rows]
    print(json.dumps({'status':'PASS exact rational CP and rate interpolation fixture; not independent validation',
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'm':m,'n':n,'selected_degrees':degrees,'walk_Hamming_radii':radii,
        'sigma':[str(p) for p in sigma],'exact_CP_profiles':profiles,
        'B':[[str(x) for x in row] for row in B],'exact_det_B':str(determinant),
        'rate_Q_basis':['1','sqrt2','sqrt3','sqrt5'],
        'target_lambda_coefficients':[[str(x) for x in row] for row in coefficient_rows],
        'recovered_q_coefficients':recovered,'lambda_float_diagnostics':rate_floats,
        'pairwise_irrational_ratios_by_coefficient_test':irrational_pairs,
        'group_size':2**m,'finite_bath_dimension_upper_bound':1+9*(2**m-1),
        'limits':'All33 distinct Hamming-weight Choi blocks certified by exact principal minors. No full2^32 code allocated; the universal theorem, self-adjointness and Fourier average are analytic.'},indent=2))


if __name__=='__main__':main()
