#!/usr/bin/env python3
"""Exact Q(sqrt3) certificate of the finite qutrit-bath construction and robust gap."""
from fractions import Fraction as F
from pathlib import Path
import json,hashlib

def q(a=0,b=0):return (F(a),F(b))
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[0],-a[1])
def mul(a,b):return (a[0]*b[0]+3*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def sm(a,c):return (a[0]*c,a[1]*c)
def dot(a,b):
    o=q()
    for x,y in zip(a,b):o=add(o,mul(x,y))
    return o
def matmul(A,B):return [[dot(row,col) for col in zip(*B)] for row in A]
def eye(n):return [[q(int(i==j)) for j in range(n)] for i in range(n)]
def subtract(A,B):return [[add(x,neg(y)) for x,y in zip(a,b)] for a,b in zip(A,B)]

def main():
    z=q();one=q(1);half=q(F(1,2));rt=q(0,F(1,2))
    b=[[z,one,z],[z,half,rt],[z,neg(half),rt]]
    e=[one,z,z];I=eye(3);Rs=[];As=[]
    for bj in b:
        # R=I-2 vv^T; v=(e0-b)/sqrt2, hence no sqrt2 arithmetic needed.
        w=[add(x,neg(y)) for x,y in zip(e,bj)]
        A=[[mul(x,y) for y in w] for x in w]
        R=subtract(I,A)
        assert matmul(R,R)==I
        assert [dot(row,e) for row in R]==bj
        assert matmul(A,A)==[[sm(x,2) for x in row] for row in A]
        assert sum(A[j][j][0] for j in range(3))==2
        assert dot(e,[dot(row,e) for row in A])==one
        Rs.append(R);As.append(A)
    C=[[dot(x,y) for y in b] for x in b]
    expect=[[q(1),half,neg(half)],[half,q(1),half],[neg(half),half,q(1)]]
    assert C==expect
    comm=subtract(matmul(As[0],As[1]),matmul(As[1],As[0]))
    exact_norm2=q()
    for row in comm:
        for x in row:exact_norm2=add(exact_norm2,mul(x,x))
    assert exact_norm2[1]==0
    norm2=exact_norm2[0]
    assert norm2>0
    signs=[(a,b,c) for a in [-1,1] for b in [-1,1] for c in [-1,1]]
    maximum=max(a*b+b*c-a*c for a,b,c in signs)
    assert maximum==1
    S=F(3,2);eps=F(1,16);eta=F(1,2048);sqrt2eta=F(1,32)
    assert sqrt2eta**2==2*eta
    rhs=F(7,2)*eps+8*sqrt2eta
    assert rhs==F(15,32)<F(1,2)
    # The trigonometric identity is proved analytically; arithmetic here checks
    # the instantiated witness and its uncertainty budget, rather than mirroring it.
    assert 4*S+2==8 and 14*eps+32*sqrt2eta==F(15,8)<2
    serialize=lambda A:[[[str(a),str(b)] for a,b in row] for row in A]
    out={'status':'PASS exact finite positive-H model, involutions and rational robust witness',
      'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'field':'Q(sqrt3), entries represented by rational coefficient pairs',
      'system_dimension':3,'bath_dimension':3,'scaled_conditional_H_equals_H_over_kappa':[serialize(A) for A in As],
      'scaled_H_satisfies_A2_equals_2A':True,'scaled_initial_energy':1,
      'scaled_conditional_commutator_Frobenius_norm2':str(norm2),
      'target_tau_real_coherences':['1/2','1/2','-1/2'],'target_2tau_real_coherences':[1,1,1],
      'classical_sign_bound':maximum,'target_S':str(S),
      'epsilon':str(eps),'population_leakage_eta':str(eta),'static_consistency_RHS':str(rhs),'robust_gap':str(F(1,2)-rhs),
      'linear_witness':{'static_diagonal_bound':6,'quantum_target':8,'error_plus_leakage_budget':str(14*eps+32*sqrt2eta),'gap_to_target':str(2-14*eps-32*sqrt2eta),'pointwise_nonnegative_remainder':'4(1-cos x)(1-cos y)+2(sin x-sin y)^2'},
      'analytic_imports':'H=kappa(I-R), R^2=I imply U_tau=R,U_2tau=I. Sine identity and Cauchy--Schwarz give the universal inequality; no simulation proves it.',
      'limits':'No laboratory data, independent review, full classicality theorem or novelty clearance.'}
    Path(__file__).with_name('revival_slice_receipt.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out['status']);print('robust gap:',out['robust_gap'],'bath dimension:',3)

if __name__=='__main__':main()
