"""Exact rational CP certificates for Boolean thermal-qubit lifts.
Failures retained. Exponentially large full dilations are not allocated.
Python stdlib only; expectation diagnostics use ordinary floats, clearly scoped.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,math


def means(m,w,s):
    a=[F(1),F(m-2*w,m)]
    for j in range(1,s):a.append(((m-2*w)*a[j]-j*a[j-1])/(m-j))
    return a


def profile(m,k,l,p):
    q=1-p;vertices=[];failed=[]
    for w in range(m+1):
        s=means(m,w,max(k,l));beta,c=s[k],s[l]
        a=p+q*beta;d=q+p*beta;det=a*d-c*c
        ok=min(a,d,det,1-beta)>=0
        if not ok:failed.append(w)
        vertices.append({'weight':w,'multiplicity':math.comb(m,w),'beta':str(beta),'c':str(c),
            'diagonal_a':str(a),'diagonal_d':str(d),'Choi_determinant':str(det),'CP':ok})
    return vertices,failed


def main():
    reports=[]
    cases=[(F(1,4),4,3,[4,8]),(F(1,10),4,3,[4,8,16]),(F(1,100),4,3,[4,8,16,32]),
        (F(1,4),6,4,[6,8,16]),(F(1,4),10,6,[10,16,32]),(F(1,2),2,1,[2])]
    for p,k,l,dimensions in cases:
        attempts=[];success=None
        for m in dimensions:
            rows,bad=profile(m,k,l,p)
            attempts.append({'m':m,'failed_Hamming_weights':bad,'all_vertices_CP':not bad})
            if not bad:success=(m,rows);break
        assert success is not None
        m,rows=success
        # Exact check of the Krawtchouk expectation polynomial, all coefficients.
        for degree,field in [(k,'beta'),(l,'c')]:
            coeff=[F(0)]*(m+1)
            for row in rows:
                w=row['weight'];weight=F(row['multiplicity'],2**m)*F(row[field])
                for a in range(m-w+1):
                    for b in range(w+1):coeff[a+b]+=weight*math.comb(m-w,a)*math.comb(w,b)*(-1)**b
            assert coeff[degree]==1 and all(v==0 for j,v in enumerate(coeff) if j!=degree)
        numerical=[]
        for t in [.001,.1,1.,3.]:
            r=math.exp(-t/k)
            average=lambda field:sum(float(F(row[field]))*row['multiplicity']*((1+r)/2)**(m-row['weight'])*((1-r)/2)**row['weight'] for row in rows)
            eb,ec=average('beta'),average('c')
            assert abs(eb-math.exp(-t))<1e-12 and abs(ec-math.exp(-l*t/k))<1e-12
            numerical.append({'t_gamma':t,'population_error':eb-math.exp(-t),'coherence_error':ec-math.exp(-l*t/k)})
        reports.append({'p':str(p),'k':k,'l':l,'delta_over_gamma':str(F(l,k)),'attempts':attempts,
            'successful_m':m,'group_size':2**m,'finite_bath_dimension_upper_bound':1+4*(2**m-1),
            'exact_CP_profile':rows,'exact_expectation_polynomials_verified':True,'float_expectation_diagnostics':numerical})
    adverse=[]
    for m in [2,8,16,64,256]:
        p=F(1,4);v=means(m,1,2);b,c=v[2],v[1]
        det=b+p*(1-p)*(1-b)**2-c*c
        assert det==-4*(2*p-1)**2/m**2 < 0
        adverse.append({'m':m,'weight':1,'exact_negative_Choi_determinant':str(det)})
    print(json.dumps({'status':'PASS exact finite CP profiles and polynomial expectations; analytic all-parameter theorem separate',
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'reports':reports,'biased_boundary_adverse_checks':adverse,
        'limits':'No exponential-size full Hamiltonian allocated. Exact fractions certify all distinct Hamming-weight vertex channels in the listed finite lifts; universal asymptotic bounds, direct integral and covariance extension are analytic.'},indent=2))


if __name__=='__main__':main()
