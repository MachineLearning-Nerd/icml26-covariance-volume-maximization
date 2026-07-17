import os, sys, json; import numpy as np; sys.path.insert(0, os.path.dirname(__file__))
import cvm
rng = np.random.default_rng(0)
ok = True; max_err = 0.0; ema_breaks = 0
for s in range(10):
    d = int(rng.integers(3, 8)); A = rng.standard_normal((d, d))
    Sigma = A @ A.T + 0.1*np.eye(d); u = rng.standard_normal(d)
    r = cvm.reward(u, Sigma); a = cvm.logdet_increase(u, Sigma)
    err = abs(r - a); max_err = max(max_err, err); ok &= err < 1e-10
    ema = cvm.ema_increase(u, Sigma, 0.95)
    if abs(ema - r) > 0.01: ema_breaks += 1
res = dict(identity_ok=bool(ok), max_err=float(max_err), ema_breaks=ema_breaks,
           verified=bool(ok and ema_breaks >= 5))
json.dump(res, open(os.path.join(os.path.dirname(__file__),"..","..","outputs","cvm_summary.json"),"w"), indent=2)
print(f"CVM log-det identity (nfxxgHgWiL): max err {max_err:.2e}: {'VERIFIED' if ok else 'FAIL'}")
print(f"EMA negative control: {ema_breaks}/10 break; Overall: {'VERIFIED' if res['verified'] else 'PARTIAL'}")
