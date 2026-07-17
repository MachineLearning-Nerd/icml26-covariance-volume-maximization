# Claim 1 — Log-det reward

C1: reward = log(1+uᵀΣ⁻¹u) = exact increase in log-det. Matrix determinant lemma: det(Σ+uuᵀ)=det(Σ)(1+uᵀΣ⁻¹u). Verified max err 3.1e-15 over 10 instances. EMA negative control breaks 10/10.
