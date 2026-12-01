# Exponential identification regret bounds without monotone recalibration maps

Research note v0.1, December 2, 2026. Jingkun Zhang (Independent Researcher, ORCID 0009-0002-5055-2527).

We answer the qualitative exponential-decay question of Li and Yang (2026), Section 6.2 problem 5, under their random-effects observation model but without shape constraints. For every common Borel output law, the posterior mean of any exactly observationally equivalent prior has excess risk at most 2^(-n/2). An inner-product kernel and classical Chebyshev approximation give the integrated upper bound. A binary parity construction gives an exact two-prior minimax lower bound (n+1)!/[4(n+1)^(n+1)] for non-atomic designs. The exact exponential base remains open. No finite-task learning rate, empirical climate-data validation, peer review or certified priority is claimed.

Problem source: X. Li and C. Yang, *Recalibrating Many Questions with Few Labels: Minimax Rates and Identification Limits*, [arXiv:2610.18488v1](https://arxiv.org/abs/2610.18488v1), Section 6.2 problem 5. We credit the source's moment and squared-risk identities and classical Chebyshev and parity facts.

- main.pdf and main.tex: analytical proof and source.
- verify.py: standard-library Python 3 exact rational corroboration; run `python verify.py`.
- CHECKS.txt and PRIOR_ART.md: checks and boundaries.
- SHA256SUMS: frozen payload hashes (excluding itself and ZIP).

The upper bound concerns identification with the exact n-observation law known, not estimation of that law from finitely many tasks. ChatGPT assisted with the proof, checks and manuscript; AI systems are not scholarly authors. Original scholarly text CC BY 4.0; original code MIT, to the extent of rights held.

## Published archive (2026-12-01)

- Version DOI: [10.5281/zenodo.24724157](https://doi.org/10.5281/zenodo.24724157)
- Concept DOI: 10.5281/zenodo.24724156
- [GitHub v0.1](https://github.com/kiritozjk/nonmonotone-identification-regret/releases/tag/v0.1), immutable commit `32fed8c157b553b1953bb6067625010917bacce1`.
- Actual Zenodo ZIP: 149591 bytes; MD5 `ec4795a4b5cf50581025a3475173d399`; SHA256 `c29ae3acae68ad109fa1163b4c9daf2c09251ae14bf0873bff002de7577ee2c9`; 12/12 exact tagged blob matches. No missing, extra or changed files.
- Post-release DOI entry only; tagged README and SHA256SUMS unchanged.
