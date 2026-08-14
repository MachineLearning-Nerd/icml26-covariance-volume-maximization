# Claim-to-evidence map

Each status below is scoped to the files in this repository. A `VERIFIED`
result means that the stated mechanism contract passes; it does not promote a
missing end-to-end experiment.

| Claim | Paper target | Producer and checked-in evidence | Independent check / boundary | Status |
| --- | --- | --- | --- | --- |
| C1 | CVM's intrinsic bonus is `log(1 + uᵀΣ⁻¹u)`, the exact rank-one log-det gain | `repro/src/run_cvm.py` produces `outputs/cvm_summary.json` from 10 seeded SPD matrices; `repro/src/cvm.py` contains the closed form and direct `slogdet` calculation. | `repro/tests/test_cvm.py` checks the identity; `repro/src/verify_results.py` uses a separate seed and direct reference formulas. Current maximum producer error is `3.9968028886505635e-15`; the EMA control differs in 10/10 cases. | `VERIFIED — mechanism only` |
| C2 | Cumulative CVM reward follows a covariance-volume / D-optimal objective | No sequence-level covariance campaign or proof checker is present in this checkout. | The one-step determinant lemma is not treated as a complete validation of the paper's history-dependent objective. | `NOT_REPRODUCED` |
| C3 | A policy-mixture behavioral encoder provides stable, behaviorally meaningful latent displacements | No encoder, data, training procedure, weights, or representation-drift metric is present. | No proxy encoder is substituted for the paper's method. | `NOT_REPRODUCED` |
| C4 | CVM improves embodied exploration efficiency and robustness | No embodied simulator, robot environment, policy-training campaign, checkpoint, or paper-scale result is present. | The companion Hugging Face logbook is external and is not counted as local evidence. | `NOT_REPRODUCED` |

## Formula under audit

For an SPD covariance `Σ` and displacement `u`, the local contract is:

```text
log(1 + uᵀΣ⁻¹u) = log det(Σ + uuᵀ) − log det(Σ)
```

The EMA update is intentionally treated as a negative control. It changes the
covariance by a smoothing factor and therefore must not be labeled as the
rank-one gain under test.

## Producer sequence

1. `run_cvm.py` writes the primary summary.
2. `verify_results.py` recomputes an independent reference contract and writes
   `outputs/verification.json`.
3. The tests exercise the implementation-level helpers.
4. `publication_gate.py` checks the evidence records and publication surface.

No result in this map is a paper-scale navigation or manipulation result.
