#!/usr/bin/env python3
"""Build standalone neutral proof packets and content-bound manual requests.
No network calls, external dispatch, inference, compilation or model launches.
"""
from pathlib import Path
import hashlib,json,datetime

BASE=Path(__file__).resolve().parent
def read(name):return (BASE/name).read_text()
def digest(name):return hashlib.sha256((BASE/name).read_bytes()).hexdigest()
def from_model(name):return '## 1.'+read(name).split('## 1.',1)[1]
def relabel(text):
    changes={'D01':'Theorem A','D02':'the projection construction','D03':'the symmetric-mean lemma below',
             'D04':'Theorem B','D05':'the noncommuting-bath example','D06':'the complex-mode test',
             'D07':'Theorem C','D08':'the inverse argument','D09':'the revival argument'}
    for old,new in changes.items():text=text.replace(old,new)
    return text.replace('Theorem Theorem ','Theorem ').replace('the companion construction realizes it','Theorem B below realizes it')

def main():
    stable_header='''# Positive-energy autonomous quantum laws
Revision SL-R1. Provisional standalone proof packet for adversarial review.

Units hbar=1. The question concerns exact **one-time** CPTP semigroups on a finite system, with one fixed normal product-environment state and one self-adjoint Hamiltonian bounded below. Infinite initial mean energy is allowed. This is not a process-tensor Markovianity claim, a local/efficient microscopic bath theory, or a finite-energy realization. The proofs are supplied in full; priority and correctness remain open to challenge.

Central claims: a generator-level necessary noise-span condition (A); a constructive sufficiency theorem for primitive real-diagonalizable generators with strictly positive conditional Choi noise (B); and a different sufficiency route for primitive Poisson-channel generators with commensurate real spectrum, allowing degenerate first-order noise (C). These are not asserted to classify all quantum semigroups.

The established positive-H scalar Cauchy mechanism is due to Burgarth--Facchi, https://arxiv.org/html/1705.01878v2. Related boundaries include https://arxiv.org/html/2309.03625v1, https://arxiv.org/html/2606.19510v1 and https://arxiv.org/html/2211.08351v3. Essentially commutative stochastic dilations are a different model: https://arxiv.org/html/1811.11784v2 and https://www.math.ru.nl/~maassen/papers/EssComDil.pdf. No priority for the standard Fourier, Choi, GKLS, Stinespring or polynomial ingredients is claimed.

'''
    stable_header+='''Davies1972, https://link.springer.com/content/pdf/10.1007/BF00532512.pdf, Sec.3/Proposition2/Theorem3 and Sec.4/Theorem5, gives the outgoing-isometry route and unitary extension. Retaining a genuinely proper forward-invariant isometry cannot give a semibounded unitary generator: for H>=0 and a forward-invariant closed M, matrix elements from M to M^perp are bounded analytic in the lower half-plane and zero on a positive boundary interval. Schwarz reflection and the identity theorem make them zero for the whole group, so M reduces the group and its restriction is unitary. This standard analytic observation distinguishes that particular route; it does not certify originality or assert a no-go for all multitime processes.\n\n'''
    stable=stable_header
    for title,name in [('A. A local necessary obstruction','D01_LOCAL_NOISE_OBSTRUCTION.md'),
                       ('B. Real-spectrum sufficiency','D04_REAL_SPECTRUM_SUFFICIENCY.md'),
                       ('C. A noise-boundary factorization','D07_NOISE_BOUNDARY_VIA_POSITIVE_FACTORS.md')]:
        stable+='\n# '+title+'\n\n'+relabel(from_model(name))
    stable+='''
# Symmetric-mean lemma and its complete error estimate

For signs z_i in{+1,-1}, let r=m^-1 sum z_i, v=1-r^2, and s_j=binom(m,j)^-1 sum_(|A|=j) product_(i in A)z_i. Then s_0=1,s_1=r, |s_j|<=1 and

    s_(j+1)=[m r s_j-j s_(j-1)]/(m-j).

This follows by multiplying the elementary symmetric sum by sum z_i and counting terms with/without a repeated index, using z_i^2=1. The binomial expression also shows hypergeometric duality s_k(w)=s_w(k), where w is Hamming weight: count pairs of subsets with an intersection of size l in the two possible orders.

For m>=2s and j<=s, |s_j-r^j|<=3^j v/m. Indeed, put e_j=s_j-r^j. Subtracting the power recurrence gives

    e_(j+1)=[m r e_j-j e_(j-1)-j r^(j-1)v]/(m-j).

If |e_j|<=A_j v/m, this is bounded by [2A_j+A_(j-1)+2j]v/m. With e_0=e_1=0, A_j=3^j works because 2*3^j+3^(j-1)+2j<=3^(j+1) for j>=1. At v=0 the errors vanish exactly. For independent signs of common mean u, expectation s_j=u^j exactly. This proves every symmetric-mean fact used in B and C, including endpoint control.

No finite numerical fixture proves a universal theorem here. The open cases include complex/Jordan spectra, irrational rates on a degenerate noise face, and general noncommuting coherent drift. The noisy-boundary nonclosedness consequence in B is an exact-law distinction, not a robust experimental exclusion.
'''
    (BASE/'STABILITY_PROOF_R1.md').write_text(stable)

    a=read('D08_OBSERVABLE_QUOTIENT_AND_FINITE_WITNESS.md')
    a='## 1.'+a.split('## 1.',1)[1]
    a=a.split('## 6. A finite robust certificate',1)[0]
    b=read('D09_REVIVAL_SLICE_AND_SMALL_FINITE_BATH.md')
    b='## 1.'+b.split('## 1.',1)[1]
    b=b.split('## 5. What remains',1)[0]
    b=b.replace('As proved in D08,','By the rounding lemma below,')
    inverse='''# What dephasing data identify about static Hamiltonian ensembles
Revision ID-R1. Provisional standalone proof packet for bounded adversarial review.

A static Hamiltonian ensemble means one positive probability law of Hermitian system Hamiltonians, independent of the input state, with the same sampled Hamiltonian used throughout each realization. Excluding this class does not exclude time-dependent classical noise, all classical models with backaction, or all definitions of nonclassicality. Every model and claim below uses this exact scope.

Part A constructs explicit nonunique positive L1 ensembles for the same complete one-time qutrit semigroup, with signed representatives of unbounded negativity. Part B characterizes a different, oscillatory revival family and supplies a bounded positive-H nine-dimensional quantum model violating a finite static-ensemble inequality. The revival law is **not** a dissipative semigroup. The proofs have not received independent review, and no experimental data or implementation claim is supplied.

The inverse counterexample should be compared directly with Chen et al., https://arxiv.org/html/1811.09053v4 (current version22Aug2019), main uniqueness discussion and Supplementary Note8/Lemma4, especially the step following Eq105; and Supplementary Eq77. Its model uses real normalized L1 densities of diagonal Hamiltonians. General finite-direction tomography kernels are established mathematics; the proposed conflict concerns the stated identification claim. The original static-HE notion and non-HE unital examples predate this packet: https://arxiv.org/html/1703.09428v4. Sign-correlation polytope geometry and the familiar3/2 bound are established; compare https://arxiv.org/pdf/1309.3678 for a different temporal-measurement setting. No broad priority claim or conduct allegation is made.

'''
    inverse+='\n# A. The observable quotient\n\n'+relabel(a)
    inverse+='\n# B. Revival slices and a small finite bath\n\n'+relabel(b)
    inverse+='''
# Rounding lemma used in the population-leakage bound

For any finite unitary V, choose the diagonal unitary W whose jth phase is that of V_jj, arbitrarily if V_jj=0. Write ell(V)=sum_(j!=k)|V_jk|^2. Unitarity gives sum_j(1-|V_jj|^2)=ell(V), and (1-r)^2<=1-r^2 for0<=r<=1. Hence ||V-W||_F^2<=2ell(V). For a static positive ensemble, eta=E ell(V) implies E||V-W||_op<=sqrt(2eta). The telescoping sum V^n-W^n=sum_(l=0)^(n-1)V^l(V-W)W^(n-1-l) gives ||V^n-W^n||_op<=n||V-W||_op. Therefore

    |E[(V^n)_jj conjugate((V^n)_kk)]-E[W_jj^n conjugate(W_kk^n)]|
        <=2n sqrt(2eta).

The expression on the first side is exactly the process matrix coefficient <j|Phi_(n tau)(|j><k|)|k>. This proves the correction for arbitrary static member Hamiltonians; diagonal Hamiltonians were not assumed in the leakage-tolerant data test. Population-calibration uncertainty must be included in eta_upper. The raw data certificate and the distance-to-target certificate have different error accounting, as stated explicitly in Part B.
'''
    (BASE/'INVERSE_PROOF_R1.md').write_text(inverse)
    requests=[]
    common='''Use only the supplied material and public primary sources actually available to you. Do not contact authors, submit, spend, launch other models or request private repository access. This is a bounded adversarial proof review, not a discovery campaign. Return PASS / MAJOR REVISION / REJECT, with exact fatal/material/editorial objections, a decisive counterexample or repair for each material objection, checked and unchecked obligations, exact primary-source comparisons and actual access level. State your model/method, prior exposure and independence honestly. Stop after the report. Agreement or simulation is not proof.\n'''
    for key,rev,packet,promptname,scope in [
      ('sixth-stability-r1','SL-R1','STABILITY_PROOF_R1.md','STABILITY_REVIEW_PROMPT_R1.txt',
       'Attempt to falsify A and B, then C if resources permit. Check the one-sided half-line Fourier lemma without moment assumptions; the Choi-null derivative extraction; gauge invariance; uniform Choi margins; exact positive interpolation of incommensurate rates; finite selection versus a limit Hamiltonian; code partial traces; normality, positivity and self-adjoint domains. For C check Jacobi-root factorization and endpoint reflection. Compare exact scope with known semibounded/finite-energy no-gos and existing autonomous dilations. Do not infer a classification of all generators.'),
      ('sixth-inverse-r1','ID-R1','INVERSE_PROOF_R1.md','INVERSE_REVIEW_PROMPT_R1.txt',
       'Attempt to falsify the smooth positive L1 kernel counterexample within the exact stated Cartan parameterization; compare it directly to current arXiv1811.09053v4 Supplementary Note8/Lemma4 and Eq77. Check whether additional source hypotheses actually exclude it. Then verify the revival-slice iff criterion, the nine-dimensional positive finite-energy model, the linear nonnegative trigonometric certificate, and the arbitrary-static-H population-leakage correction. Keep the static/time-dependent distinction and the two forms of uncertainty accounting explicit. Assess the actual residual versus established correlation-polytope/Leggett--Garg and HE results; no universal-quantumness claim.')]:
        sha=digest(packet)
        prompt=f'Act as a rigorous adversarial referee. Review the attached standalone packet, revision {rev}, SHA256 {sha}. No project history is required.\n\nScope: {scope}\n\n'+common
        (BASE/promptname).write_text(prompt)
        requests.append({'task_key':key,'neutral_revision':rev,'packet':packet,'packet_sha256':sha,
            'prompt':promptname,'prompt_sha256':digest(promptname),'status':'prepared_only_not_dispatched',
            'mode':'manual_owner_relay_bounded_proof_review','reviewer':None,'report':None})
    sources=['D01_LOCAL_NOISE_OBSTRUCTION.md','D03_THERMAL_QUBIT_CLASSIFICATION.md','D04_REAL_SPECTRUM_SUFFICIENCY.md',
             'D07_NOISE_BOUNDARY_VIA_POSITIVE_FACTORS.md','D08_OBSERVABLE_QUOTIENT_AND_FINITE_WITNESS.md','D09_REVIVAL_SLICE_AND_SMALL_FINITE_BATH.md']
    manifest={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
       'requests':requests,'source_artifacts':{x:digest(x) for x in sources},
       'transport':'No dispatch. Owner may relay actual packet and its copy-ready prompt manually.',
       'independence':'All proofs/checks currently from one exposed campaign context; no external or formal validation.',
       'resource_boundary':'No additional workers, spending, paid fallback, scheduling or external submission.'}
    (BASE/'REVIEW_MANIFEST_R1.json').write_text(json.dumps(manifest,indent=2)+'\n')
    for r in requests:print(r['neutral_revision'],r['packet_sha256'],(BASE/r['packet']).stat().st_size)

if __name__=='__main__':main()
