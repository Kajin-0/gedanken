#!/usr/bin/env python3
"""Exact arithmetic receipts for the fine-gap inequalities; finite diagnostics.
No external libraries, model calls or file writes. Energies dimensionless.
"""
import hashlib,json,math,pathlib,platform
from fractions import Fraction


def gap_certificates():
    rows=[];power=[]
    for j in [6,8,10,12,14,16,18]:
        b=1<<(1<<j);g=b//(1<<j);w=g*g//(16*b)
        assert 0<w<g and Fraction(g,b)<=Fraction(1,8)
        assert (1+Fraction(g,b))**3<Fraction(16,9)
        deficit_log2=(1<<(j-1))-2*j-4
        deficit=1<<deficit_log2
        assert Fraction(g*g,16*b*math.isqrt(b))==deficit
        for k in [2,3,4,8,16,64]:
            e0=k*b
            # N_new/N_old <= (E0+w+1)^k * 2^(k-deficit).
            # Replace integer base by 2^bit_length, obtaining an exact upper bound.
            positive=k*((e0+w+1).bit_length()+1)
            assert deficit>positive+1
            rows.append({'j':j,'copies':k,'b_log2':1<<j,'w_log2_floor':w.bit_length()-1,
                         'entropy_deficit_log2':deficit_log2,
                         'polynomial_prefactor_log2_upper':positive,
                         'certified_new_count_fraction_less_than_half':True})
            for p,q in [(1,2),(3,4),(9,10),(99,100),(999,1000)]:
                lower=Fraction(w.bit_length()-1)-Fraction(p,q)*(e0+1).bit_length()
                power.append({'j':j,'copies':k,'alpha':f'{p}/{q}',
                              'log2_gap_over_Ealpha_certified_lower':str(lower),
                              'greater_than_2_to_20':lower>20})
    assert all(x['greater_than_2_to_20'] for x in power if x['j']==18)
    return {'exact_count_plateau_inequalities':len(rows),'exact_power_comparisons':len(power),
            'rows':rows,'power_rows':power,
            'scope':'Exact rational/integer checks of explicit proof bounds; no fabricated full huge-spectrum data.'}


def budget_counterexample():
    rows=[]
    for n in [2,4,16,64,256,1024,10**4,10**6]:
        a=float(n);b=float(n**8);theta=b**-.5
        u=(b-a)*math.sin(theta)**2
        v=(b-a)*math.sin(theta)*math.cos(theta)
        # Ground/high superposition with comparable two contributions to mean energy.
        p=a/b;energy=(1-p)*a+p*b
        delta=u*(1-2*p)+2*v*math.sqrt(p*(1-p))
        assert abs(delta)<=3*math.sqrt(energy+1)+1e-10
        aa=u/math.sqrt(a+1);bb=-u/math.sqrt(b+1)
        off=v/((a+1)*(b+1))**.25
        required=(aa+bb+math.sqrt((aa-bb)**2+4*off*off))/2
        rows.append({'n':n,'u':u,'v_over_sqrt_b':v/math.sqrt(b),
                     'mean_sqrt_budget_ratio':delta/math.sqrt(energy+1),
                     'minimum_resolved_moment_constant_for_pair':required})
    assert rows[-1]['minimum_resolved_moment_constant_for_pair']>10**9
    return {'noncommuting_pair_diagnostics':rows,
            'scope':'Floating finite tests of strict operation-class counterexample; asymptotic proof is separate.'}


def critical_exponents():
    rows=[]
    for r in [2,3,4]:
        alpha=1-1/r
        for digits in [2,8,32,128,512]:
            logn=digits*math.log(10)
            energy=logn**r
            gap=(logn+math.log(2))**r-energy
            rows.append({'r':r,'rank_decimal_power':digits,'alpha_critical':alpha,
                         'critical_scaled_gap':gap/(energy+1)**alpha,
                         'limiting_constant':r*math.log(2)})
    return rows


if __name__=='__main__':
    print(json.dumps({'status':'PASS','python':platform.python_version(),
                      'code_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),
                      'fine_gap_certificates':gap_certificates(),
                      'mean_vs_moment':budget_counterexample(),
                      'critical_exponent_diagnostics':critical_exponents()},indent=2,sort_keys=True))
