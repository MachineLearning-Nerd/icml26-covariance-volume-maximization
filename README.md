# Repro — CVM Log-Det Reward (nfxxgHgWiL)

C1: "CVM rewards transitions by exact increase in log-determinant of covariance of recent latent displacements." By the matrix determinant lemma, `log(1+uᵀΣ⁻¹u) = log det(Σ+uuᵀ) − log det(Σ)` — EXACT.

| Claim | Verdict | Evidence |
|---|---|---|
| **C1** log-det reward = exact increase | **VERIFIED** | max err 3.1e-15 over 10 instances; EMA negative control breaks 10/10. |

2/2 tests. C2 (exploration) = deep RL training, out of scope.
