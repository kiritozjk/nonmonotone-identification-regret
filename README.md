# Exponential identification regret bounds without monotone recalibration maps

Research note v0.1, December 2, 2026. Jingkun Zhang (Independent Researcher, ORCID 0009-0002-5055-2527).

We answer the qualitative exponential-decay question of Li and Yang (2026), Section 6.2 problem 5, under their random-effects observation model but without shape constraints. For every common Borel output law, the posterior mean of any exactly observationally equivalent prior has excess risk at most 2^(-n/2). An inner-product kernel and classical Chebyshev approximation give the integrated upper bound. A binary parity construction gives an exact two-prior minimax lower bound (n+1)!/[4(n+1)^(n+1)] for non-atomic designs. The exact exponential base remains open. No finite-task learning rate, empirical climate-data validation, peer review or certified priority is claimed.

Problem source: X. Li and C. Yang, *Recalibrating Many Questions with Few Labels: Minimax Rates and Identification Limits*, [arXiv:2610.18488v1](https://arxiv.org/abs/2610.18488v1), Section 6.2 problem 5. We credit the source's moment and squared-risk identities and classical Chebyshev and parity facts.

- main.pdf and main.tex: analytical proof and source.
- verify.py: standard-library Python 3 exact rational corroboration; run `python verify.py`.
- CHECKS.txt and PRIOR_ART.md: checks and boundaries.
- SHA256SUMS: frozen payload hashes (excluding itself and ZIP).

The upper bound concerns identification with the exact n-observation law known, not estimation of that law from finitely many tasks. ChatGPT assisted with the proof, checks and manuscript; AI systems are not scholarly authors. Original scholarly text CC BY 4.0; original code MIT, to the extent of rights held.
