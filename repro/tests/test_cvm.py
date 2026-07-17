import os, sys; import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import cvm
def test_identity():
    rng = np.random.default_rng(0)
    for _ in range(10):
        d = int(rng.integers(3, 8)); A = rng.standard_normal((d,d))
        S = A@A.T + 0.1*np.eye(d); u = rng.standard_normal(d)
        assert cvm.identity_holds(u, S)
def test_ema_breaks():
    rng = np.random.default_rng(1); b = 0
    for _ in range(10):
        d = int(rng.integers(3,8)); A = rng.standard_normal((d,d))
        S = A@A.T + 0.1*np.eye(d); u = rng.standard_normal(d)
        if abs(cvm.ema_increase(u, S, 0.95) - cvm.reward(u, S)) > 0.01: b += 1
    assert b >= 5
if __name__ == "__main__": import pytest; sys.exit(pytest.main([__file__, "-v"]))
