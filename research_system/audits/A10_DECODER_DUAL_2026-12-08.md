# A10 optimal final decoder — scoped hostile reconstruction

Date: 2026-12-08 EST (diagnostic receipt recorded 2026-12-09T01:06:16Z). GPT-6.2, same-model fresh-session mathematical reconstruction; not independent replication. Zero incremental expenditure. Question Q-PRED-001; evidence delta: proof closure of a scoped foundational obligation, not closure of the central question. Selection: dependency queue identified A10 with 27 active indexed S4+ descendants at main 37037c0984439571ca9c91088e64aa8a023e496d; chose exact decoder rather than more specialized extension or priority review. Source proof: experiments/06-arithmetic-physical-predictability/A10_QUANTUM_RECOVERY_AND_ECHO.md, commit a2226e0ba06888da4a9ec2ddbd45d2fc9dec0a50, blob 6f9c21e4f19d3dc9feec3d4ed14f7672bd1a19c5, section 2 only. No registered logical dependencies. Do not infer verification of the separate Fourier converse or echo claims.

## Exact proof via semidefinite certificates

Let K=H0 direct sum H1, with H0=Q, H1=C^ell tensor Q, ell>=1. In the cq record model independent of the input, define rho=E sigma_y, D=E[(1-||v_y||^2)sigma_y], C=E[|v_y><v_y| tensor sigma_y], X=E[v_y tensor sigma_y]: H0->H1. Thus rho>=D>=0, C>=0, Tr rho=1, Tr C=q. Tracing the discarded excitations gives N00=rho direct sum 0, N11=D direct sum C, N10=embedded X from H0 to H1; N01=N10*. This follows because only retained excitations have discarded vacuum in common with input vacuum. Mixed/nonorthogonal label records are included; no purity assumption.

For the adjoint of a deterministic CPTP decoder R, form its Choi matrix J=[R*(|a><b|)]_{a,b=0,1} acting on C² tensor K. J>=0 and J00+J11=I_K characterize complete positivity and unitality; conversely these constraints define an admissible decoder. Set H=[N00,N10*;N10,N11]. Direct expansion of the normalized Bell overlap gives 4 F_e=Tr(J H). In particular J01 pairs with N10 (no mistaken transpose of a complex record). For every Hermitian Y on K with I_2 tensor Y-H>=0, Tr(JH)<=Tr(Y) by positivity and the unital constraint.

Take a polar decomposition X=W|X|, with W a partial isometry; extend to an isometry H0->H1 if desired (ell>=1). Choose
- Y=(rho+|X|) direct sum (C+|X*|), where |X*|=(XX*)^(1/2).
- J00=P_H0, J11=P_H1, J01=embedded W* from H1 to H0, J10=J01*.

Dual slack decomposes into the coupled block on (output 0,H0) and (output 1,H1),
[|X|,-X*;-X,|X*|], plus uncoupled PSD blocks C+|X*| on (output 0,H1) and rho-D+|X| on (output 1,H0). The coupled block is PSD by the singular-value decomposition, equivalently [I;-W]|X|[I,-W*]. Primal J is PSD because its coupled block [I,W*;W,I] is PSD for any contraction W and other blocks vanish. Partial polar W suffices, including X=0; a rectangular/rank-deficient record causes no difficulty. Thus primal and dual feasible, and both objectives equal Tr rho+Tr C+2 Tr|X|=1+q+2||X||_1. The exact optimum follows by weak duality alone, without needing strong duality, inverse rho, numerical optimizer or random-decoder coverage. The decoder can be extended arbitrarily CPTP to unused orthogonal sectors.

Hostile boundary checks: X=0 yields (1+q)/4; q=0 forces X=0 and F=1/4; q=1 can yield F=1/2 if label-averaged coherence vanishes; pure known label gives (1+sqrt(q))²/4. ||X||_1<=E||v_y||<=sqrt(q), so F<=1. The proof does not establish diamond-distance optimality, success under postselection, arbitrary coherent environment access, active controls, or record input-dependence. The inequality D<=rho is essential for the stated dual certificate. No mathematical defect found in the scoped statement.

## Actual finite diagnostics

Executed in chat sandbox, Python 3.13.5, NumPy 2.3.5, OPENBLAS_NUM_THREADS=1, seed 20261208, command python check_a10_dual.py, exit 0. Archived exact source research_system/audits/check_a10_dual.py at abbec9d25a51986fc2990196ab40cb571b4e77fe, git blob 6703cca5cf9fdad8f86c8f9cedcbc8221c8b39c7 verified against executed local file; SHA256 feb6f8be3f9aafdf9a7ed80b16305c34e31cfb1684ce45ccf1c0472f0df5bdc5.

1200 cases, d and ell from 1 through 4, every record support rank 1 through d, zero/full/random capture, ten independent random cq mixtures per combination. Minimum primal eigenvalue -1.4988010832439613e-15; minimum dual slack eigenvalue -7.651844411334325e-16; maximum objective gap 1.3322676295501878e-15; unital residual 0. Tolerance 1e-10. All PASS; floating-point checks not proof, no external SDP solver or independent reviewer.

## Disposition

Scoped same-model hostile reconstruction PASS; propose M4 for predictability.a10-optimal-final-decoder only. N2 unchanged, potential S3 unchanged, achieved unknown, candidate unchanged. Known optimal-recovery SDP/polar ingredients; no new priority claim. This certificate supplies an alternative mathematical proof, not a separate discovery. Downstream claims retain their own audits and maturity; no automatic propagation of support. Next high-leverage candidate A19 weak capture / A8 concentration, resolve live branch and closest source dependencies before reuse. No frozen science touched. Reopen only on concrete scope/proof/dependency objection.
