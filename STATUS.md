# CVM reproduction status

This file describes the evidence checked into the canonical `main` branch.

- Repository: `MachineLearning-Nerd/icml26-covariance-volume-maximization`
- Former repository: `MachineLearning-Nerd/icml26-repro-nfxxgHgWiL-cvm-logdet-reward`
- Paper: *Covariance Volume Maximization for Embodied Latent Exploration in Deep Reinforcement Learning*
- Paper identifier: OpenReview `nfxxgHgWiL`
- Overall status: `SCOPED_PASS` for the mechanism audit; not a full paper reproduction.
- Claim status: C1 `VERIFIED — mechanism only`; C2–C4 `NOT_REPRODUCED` in this checkout.
- Evidence: 10 deterministic SPD cases, current maximum identity error `3.9968028886505635e-15`, and 10/10 EMA negative-control mismatches.
- Compute boundary: local CPU and NumPy only; no simulator, dataset, checkpoint, GPU, or paid remote compute.
- Canonical commands: `python3 repro/src/run_cvm.py`, `python3 repro/src/verify_results.py`, and `python3 repro/src/publication_gate.py --skip-producers`.
- External companion: the later Hugging Face logbook is linked in the README but is not canonical local evidence.

The exact claim boundaries and provenance limitations are in
[`docs/CLAIM_EVIDENCE.md`](docs/CLAIM_EVIDENCE.md) and
[`docs/SOURCE_AUDIT.md`](docs/SOURCE_AUDIT.md).
