# A stable qutrit law beyond commuting static energy disorder

Provisional exact countermodel, 2026-12-10. It resolves a specific possible overgeneralization of the stable-law obstruction, not every dephasing classification. Primary Hamiltonian-ensemble and classical stochastic dilation literature remains relevant; no first/unique or independent validation claim.

## 1. Target and its ordinary complete positivity

Keep all qutrit populations fixed, and multiply rho_01 and rho_12 by exp(-t), rho_02 by exp(-3t), with conjugate factors on reversed coherences. This is a CPTP semigroup. For example, U=diag(1,exp(i pi/3),exp(2i pi/3)) gives generator

    L=Ad_U+Ad_(U^dag)-2Id,

whose rates are 2(1-cos(pi/3))=1 and 2(1-cos(2pi/3))=3. This standard finite-rate Poisson representation does not itself supply a semibounded autonomous Hamiltonian.

## 2. Why commuting conditional Hamiltonians cannot realize it

Suppose the population-preserving dilation has H=sum_j |j><j| tensor H_j and all conditional H_j strongly commute, with a common normal initial state. The joint spectral theorem gives real random energies E_j with a positive probability law. Pure exponential real coherence implies E_j-E_k has the centered Cauchy distribution of scale gamma_jk. For any real X,Y and R>0,

    min(|X+Y|,R)<=min(|X|,R)+min(|Y|,R).

A Cauchy variable of scale gamma has truncated first absolute moment (2gamma/pi)log R+O(1) as R grows. Applying the inequality to E_0-E_2=(E_0-E_1)+(E_1-E_2) gives the necessary rate triangle inequality

    gamma_02<=gamma_01+gamma_12.

The target violates it:3>1+1. This argument does not require independent energy differences or finite first moments. It does not apply to arbitrary noncommuting conditional H_j, or to externally prescribed time-dependent classical noise. Thus it is not a universal stable-dilation no-go.

## 3. Exact positive realization using a noncommuting conditional bath

Use the Boolean channel lift with m=8. For each bit string g, let a=s_2(g), b=s_6(g), and let Psi_g be the Schur channel with correlation matrix

    C_g=[[1,a,b],[a,1,a],[b,a,1]].

All nine distinct Hamming-weight matrices are positive semidefinite; exact principal minors are supplied in the companion executable receipt. This is a finite exhaustive CP certificate because every g has one of those weights. At g=0, C_g is all ones and Psi_0=Id. With independent bit flip rates1/4, character means of degrees2 and6 are exp(-t) and exp(-3t), respectively. Hence their channel mixture is exactly the target for every t>=0.

Each Psi_g has diagonal Kraus operators. Write its Stinespring isometry as V_g|j>=|j> tensor b_(g,j), placing distinct g in orthogonal bath flags; the vectors b_(g,j) are unit vectors with inner products given by C_g. For each fixed j, {b_(g,j)}_g is orthonormal. Define on their span the bath involution R_i^(j)b_(g,j)=b_(g+e_i,j), extended by identity on its orthogonal complement. For each j these eight involutions commute. The global controlled involutions R_i=sum_j |j><j| tensor R_i^(j) also commute. With independent Cauchy x_i of scale1/4,

    H(x)=sum_i [x_i R_i+|x_i|I]>=0

and the normal square-root product density at bath flag0 give the exact positive-H realization as in the general lift. It has a fixed environment, finite matrix fibers, a dense self-adjoint multiplication domain and infinite initial mean total energy. No bath reset or time-dependent random field is imposed.

The conditional bath operators really do fail to commute. At a weight-one flag, a=1/2. For two system labels j,k with c=<b_(ei,j),b_(ei,k)>=1/2, their conditional involutions satisfy

    ||[R_i^(j),R_i^(k)]b_0||^2=2(1+c)^2(1-c)=9/4.

To check, apply the two shifts and the identity extensions to the common initial vector b_0. Their difference is (1+c)[b_(ei,k)-b_(ei,j)]. For a fiber with only x_i nonzero, the same commutator appears in the positive conditional Hamiltonians. Continuity gives noncommutation on an open set of continuous labels, not only at a measure-zero point.

## 4. Parent implication and scope

The rate triangle is a correct obstruction for commuting static energies and an incorrect universal obstruction for stable quantum Hamiltonians. The countermodel shows exactly which enlarged object escapes it. Classical **time-dependent** Poisson noise still represents this one-time law, so the example does not certify quantum noise from data without the autonomous/static assumptions. It also makes no process-tensor Markovianity claim. It constrains the next parent formulation: use the full quantum bath, not only joint classical energy measures or phenomenological static Cauchy fits.
