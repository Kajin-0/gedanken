import math, sys

def lse(xs):
    m=max(xs)
    return m+math.log(sum(math.exp(x-m) for x in xs))

B=math.log(2.0)
ns=[16,64,256,1024,4096,16384]
checks=0; max_violation=0.0

def check(lhs,rhs):
    global checks,max_violation
    checks+=1
    max_violation=max(max_violation,lhs-rhs)
    assert lhs<=rhs+1e-11,(lhs,rhs)

def logweights(n,beta):
    return (0., n*(B-beta), (n/2+math.isqrt(n))*B-n*beta/2)

def phi(n,beta):return lse(logweights(n,beta))/n

def bulk(beta):return max(0.,B-beta)

print('Python',sys.version.split()[0])
for n in ns:
    err=(math.isqrt(n)*B+math.log(3))/n
    root=math.isqrt(n)
    at=logweights(n,B);z=lse(at)
    p=math.exp(-z)
    print(f'N={n} pure_weight={p:.12g} residual={-math.expm1(math.log(2)-z):.12g} minus_log_p_per_site={z/n:.12g} pressure_bound={err:.12g}')
    for j in [-1,0,1]:
        anchor=B+j/root
        w=logweights(n,anchor);z=lse(w); etaL=(z-w[0])/n; etaH=(z-w[1])/n
        # One-sided p <= p_N <= p+err, so loss <= err+eta.
        check(anchor-B,err+etaH)
        check(B-anchor,err+etaL)
        for k in range(-8,9):
            beta=B+k/16;dt=beta-anchor
            b=phi(n,beta);pinf=bulk(beta)
            check(pinf,b);check(b,pinf+err)
            if dt>=0:
                check(phi(n,anchor)-etaL,b)
                check(bulk(anchor)-etaL-err,pinf)
                check(logweights(n,beta)[2]-logweights(n,beta)[0],w[2]-w[0])
                check(w[0]-z,logweights(n,beta)[0]-n*b)
            if dt<=0:
                check(phi(n,anchor)-dt-etaH,b)
                check(bulk(anchor)-dt-etaH-err,pinf)
                check(logweights(n,beta)[2]-logweights(n,beta)[1],w[2]-w[1])
                check(w[1]-z,logweights(n,beta)[1]-n*b)
    # Independent copies of fixed cell: pressure phi(n,beta) for every repetition.
    # Extremal energy tails occur iff ALL cells have that energy. For m copies,
    # -log tail / (m*n) is constant z/n, not vanishing.
    for m in [1,2,8,32]:
        check(abs((m*z)/(m*n)-z/n),1e-14)
print('comparisons',checks,'max_positive_violation',format(max_violation,'.12g'))
