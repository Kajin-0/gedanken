#!/usr/bin/env python3
"""Exact basis routing and exact integer spectral convolution checks.
No installed libraries. Infinite claims still require the written proofs.
"""
import hashlib,itertools,json,math,pathlib,platform,random


def onsite_matched(a,x,y,d):
    return [z%d for z in y],[z//d for z in y],[d*u+v for u,v in zip(x,a)]


def cross_matched(a,x,y,d,parity):
    a,x,y=list(a),list(x),list(y); length=len(a)
    for j in range(parity,length,2):
        nxt=(j+1)%length
        a[nxt],x[nxt],y[j]=y[j]%d,y[j]//d,d*x[nxt]+a[nxt]
    return a,x,y


def cancel_aux(x,y,parity):
    x,y=list(x),list(y); length=len(x)
    for j in range(parity,length,2):
        nxt=(j+1)%length
        x[j],y[nxt]=y[nxt],x[j]
    return x,y


def route(a,x,y,d):
    a,x,y=onsite_matched(a,x,y,d)
    a,x,y=cross_matched(a,x,y,d,0)
    a,x,y=cross_matched(a,x,y,d,1)
    x,y=y,x  # onsite ordinary swap of two identical auxiliary channels
    x,y=cancel_aux(x,y,0)
    x,y=cancel_aux(x,y,1)
    return a,x,y


def routing_checks():
    cases=0
    for d in [2,3]:
        for state in itertools.product(*([range(d)]*4+[range(2)]*8)):
            a,x,y=list(state[:4]),list(state[4:8]),list(state[8:])
            out=route(a,x,y,d)
            assert out==([a[-1]]+a[:-1],x,y)
            cases+=1
    rng=random.Random(20261211)
    for _ in range(500):
        length=rng.choice([4,6,8]);d=rng.randrange(2,10)
        a=[rng.randrange(d) for _ in range(length)]
        x=[rng.randrange(10**30) for _ in range(length)]
        y=[rng.randrange(10**30) for _ in range(length)]
        assert route(a,x,y,d)==([a[-1]]+a[:-1],x,y)
        cases+=1
    block_rotation_cases=0
    for length in [2,4,6,8]:
        for blocks in [4,6]:
            original=list(range(length*blocks))
            slots=[original[j*length:(j+1)*length] for j in range(blocks)]
            rotated=[[row[-1]]+row[:-1] for row in slots]
            out=[list(row) for row in rotated]
            for j in range(blocks):out[j][0]=rotated[(j-1)%blocks][0]
            assert sum(out,[])==[original[-1]]+original[:-1]
            block_rotation_cases+=1
    return {'exact_basis_cases':cases,'exact_original_site_block_rotation_cases':block_rotation_cases,'scope':'Even finite periodic routing algebra, including both physical bond colors. Proof establishes infinite/entangled endpoint.'}


def allowed(e):
    if e==0:return True
    a=1
    while 4*a<=e:a*=4
    return a<=e<=2*a


def activation_checks():
    maximum=4**8
    degeneracy=[0]*(maximum+1); degeneracy[0]=1
    cumulative=[];total=0
    for e in range(maximum+1):
        if e and allowed(e): degeneracy[e]=1<<(e//e.bit_length())
        total+=degeneracy[e];cumulative.append(total)
    levels=[e for e in range(maximum+1) if degeneracy[e]]
    rows=[];witnesses=0
    for j in range(1,8):
        a=4**j
        assert cumulative[3*a]==cumulative[2*a]
        assert not any(degeneracy[e] for e in range(2*a+1,4*a))
        assert degeneracy[4*a]>0
        witnesses+=1
        for energy in [2*a,5*a//2,3*a,7*a//2,4*a]:
            n2=sum(degeneracy[e]*cumulative[energy-e] for e in levels if e<=energy)
            if allowed(energy):
                lower=degeneracy[energy]
            else:
                e1=max(a,energy-2*a);e2=energy-e1
                assert allowed(e1) and allowed(e2) and e1+e2==energy
                lower=degeneracy[e1]*degeneracy[e2]
            assert n2>=lower>0
            logn=math.log(n2)
            rows.append({'energy':energy,'one_copy_count_bits':cumulative[energy].bit_length(),
                         'two_copy_count_bits':n2.bit_length(),
                         'two_copy_count_sha256':hashlib.sha256(str(n2).encode()).hexdigest(),
                         'logN2_over_AE_logE':logn/(math.log(2)**2*energy/math.log(energy)),
                         'constructive_lower_log_slack':logn-math.log(lower)})
    return {'exact_gap_witnesses':witnesses,'exact_two_copy_counts':len(rows),
            'maximum_energy':maximum,'rows':rows,
            'scope':'Integer multiplicities and cumulative convolutions exact; logarithms/asymptotic ratios floating diagnostics.'}


def intermediate_spectrum():
    rows=[]
    for power in [1,2,4,8,16,32,64,128,256,512]:
        n=10**power
        e=math.expm1(math.sqrt(math.log(n+1)))
        for d in [2,3,7]:
            top=math.expm1(math.sqrt(math.log(d*n+d)))
            rows.append({'decimal_rank_power':power,'d':d,'relative_absorption_excess':top/e-1,
                         'absolute_absorption_excess':top-e})
    return rows


if __name__=='__main__':
    print(json.dumps({'status':'PASS','python':platform.python_version(),
                      'code_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),
                      'routing':routing_checks(),'activation':activation_checks(),
                      'intermediate_spectrum_diagnostics':intermediate_spectrum(),
                      'scope':'Exact finite deterministic checks; no independent/infinite-dimensional validation.'},indent=2,sort_keys=True))
