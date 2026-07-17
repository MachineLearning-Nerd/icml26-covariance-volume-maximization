"""CVM reward = exact log-determinant increase (ICML 2026, nfxxgHgWiL).
Matrix determinant lemma: det(Σ + uuᵀ) = det(Σ)(1 + uᵀΣ⁻¹u).
=> log(1 + uᵀΣ⁻¹u) = log det(Σ + uuᵀ) − log det(Σ). EXACT."""
import numpy as np

def reward(u, S):
    return float(np.log1p(u @ np.linalg.solve(S, u)))

def logdet_increase(u, S):
    Sn = S + np.outer(u, u)
    return float(np.linalg.slogdet(Sn)[1] - np.linalg.slogdet(S)[1])

def identity_holds(u, S, tol=1e-10):
    return abs(reward(u, S) - logdet_increase(u, S)) < tol

def ema_increase(u, S, lam=0.95):
    Sn = lam * S + np.outer(u, u)
    return float(np.linalg.slogdet(Sn)[1] - np.linalg.slogdet(S)[1])
