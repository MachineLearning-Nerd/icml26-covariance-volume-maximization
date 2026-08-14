# CVM: claim-by-claim reproduction audit

This repository is a clean-room audit of **[Covariance Volume Maximization for
Embodied Latent Exploration in Deep Reinforcement Learning](https://openreview.net/forum?id=nfxxgHgWiL)**
by Yiming Wang, Yiheng Zhang, Kaiyan Zhao, Xingjie Zuo, Xingyu Liu, Xuetao Li,
Furui Liu, Bo An, and Leong Hou U.

The paper proposes CVM, an exploration method for embodied deep reinforcement
learning. It combines a policy-mixture behavioral encoder with an intrinsic
bonus based on the increase in the log-determinant of the covariance of recent
latent displacements. The paper connects cumulative log-determinant growth to
D-optimal experimental design and reports navigation and manipulation results.

Repository: <https://github.com/MachineLearning-Nerd/icml26-covariance-volume-maximization>

This is a scoped reproduction audit. The checked-in code verifies the
rank-one reward identity and its negative control. It does **not** claim to
reproduce the paper's encoder training, embodied simulators, policies,
checkpoints, or benchmark tables.

## Claim status

| Paper claim | Status in this repository | How the status is produced |
| --- | --- | --- |
| C1 — the CVM bonus is the exact rank-one log-determinant gain | `VERIFIED — mechanism only` | `repro/src/run_cvm.py`, `repro/src/cvm.py`, and the tests compare `log1p(uᵀΣ⁻¹u)` with a direct `slogdet` difference over 10 deterministic SPD cases. The current maximum error is `3.9968e-15`; an EMA-update negative control differs in all 10 cases. |
| C2 — cumulative CVM optimizes the stated covariance-volume/D-optimal objective | `NOT_REPRODUCED` | This checkout checks the one-step matrix identity only. It does not implement the paper's full history-dependent proof or an end-to-end covariance campaign. |
| C3 — a policy-mixture behavioral encoder reduces representation drift | `NOT_REPRODUCED` | No encoder, training data, trained weights, or representation-drift evaluation is present here. |
| C4 — CVM improves embodied exploration efficiency and robustness | `NOT_REPRODUCED` | No Habitat, robot, navigation/manipulation environment, policy training, checkpoint, or paper-scale benchmark result is present here. |

`VERIFIED` is deliberately limited to the algebraic mechanism. It must not be
read as verification of the paper's empirical headline claims.

## How the evidence is produced

The local evidence path is intentionally small and deterministic:

1. `repro/src/run_cvm.py` seeds NumPy with `0`, creates 10 positive-definite
   covariance matrices with dimensions 3–7, and compares the closed form with
   the direct log-determinant difference. It writes
   `outputs/cvm_summary.json`.
2. `repro/tests/test_cvm.py` checks the identity and confirms that the EMA
   update is a negative control rather than the rank-one gain.
3. `repro/src/verify_results.py` independently recomputes the same contract
   with a different seed and direct reference formulas. It writes
   `outputs/verification.json`.
4. `repro/src/publication_gate.py --skip-producers` checks the checked-in
   outputs, documentation, source record, hygiene, and evidence boundaries.

Run the local checks with:

```bash
python3 -m pip install -e '.[test]'
python3 repro/src/run_cvm.py
python3 repro/src/verify_results.py
python3 -m pytest -q
python3 repro/src/publication_gate.py --skip-producers
```

The code is CPU-only and uses no dataset, simulator, remote service, private
checkpoint, or paid compute.

## Repository contents

| Path | Purpose |
| --- | --- |
| `repro/src/cvm.py` | Closed-form reward, direct log-determinant comparison, and EMA negative control. |
| `repro/src/run_cvm.py` | Deterministic 10-case producer for the checked-in summary. |
| `repro/src/verify_results.py` | Independent reference-formula verifier. |
| `repro/tests/test_cvm.py` | Unit tests for the identity and negative control. |
| `outputs/` | Small, regenerated JSON evidence records. |
| `sources.json` | Paper metadata, provenance URLs, and retrieval limitations. |
| `docs/` | Claim, branch, source, research-log, and publication-gate records. |

The linked [Hugging Face companion logbook](https://huggingface.co/spaces/DineshAI/nfxxgHgWiL)
contains a later, separate reproduction artifact with a 20,000-transition
mechanism audit and a small four-rooms Q-learning pilot. That artifact is
recorded as external provenance only; its code and results are not checked into
this repository and are not promoted as outputs of this audit.

## Branch map

The original repository had one branch, `master`. It is normalized to the
canonical `main` branch; there were no `orx/*` branches or parallel experiment
lineages to preserve. See [`docs/BRANCH_AUDIT.md`](docs/BRANCH_AUDIT.md).

## Source and evidence boundaries

- The authoritative paper record is OpenReview `nfxxgHgWiL`; the source URLs
  and authors are recorded in [`sources.json`](sources.json).
- The OpenReview PDF is linked but not vendored: the public endpoint returned a
  browser-verification response during this audit, so no unverified mirror is
  presented as the paper source.
- The external Hugging Face logbook is a separate artifact at commit
  [`eddc623e838c`](https://huggingface.co/spaces/DineshAI/nfxxgHgWiL/commit/eddc623e838c8d80f5ef4105a1be930b7a9fd0af).
- No author implementation repository was identified or claimed for this
  paper. The local code is an independent mechanism audit.

See [`docs/CLAIM_EVIDENCE.md`](docs/CLAIM_EVIDENCE.md) for the claim-to-file
matrix, [`docs/SOURCE_AUDIT.md`](docs/SOURCE_AUDIT.md) for provenance and
limitations, and [`docs/PUBLICATION_GATE.md`](docs/PUBLICATION_GATE.md) for
the publication checks.

## Citation

```bibtex
@inproceedings{wang2026cvm,
  title     = {Covariance Volume Maximization for Embodied Latent Exploration in Deep Reinforcement Learning},
  author    = {Yiming Wang and Yiheng Zhang and Kaiyan Zhao and Xingjie Zuo and Xingyu Liu and Xuetao Li and Furui Liu and Bo An and Leong Hou U},
  booktitle = {Proceedings of the 43rd International Conference on Machine Learning},
  year      = {2026},
  url       = {https://openreview.net/forum?id=nfxxgHgWiL}
}
```

## Thank you

Thank you to Yiming Wang, Yiheng Zhang, Kaiyan Zhao, Xingjie Zuo, Xingyu Liu,
Xuetao Li, Furui Liu, Bo An, and Leong Hou U for sharing this work and its
ideas with the research community. This audit is intended as a respectful,
reproducible companion: its narrow verified result and its untested boundaries
are both stated explicitly rather than turning a small algebra check into a
claim about the full paper.

## License and attribution

The audit scripts and documentation are maintained by
`MachineLearning-Nerd`. The paper, its text, and any external companion
artifact remain the authors' work and are cited above.
