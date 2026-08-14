"""Independently verify the CVM mechanism contract."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[2]


def reference_reward(u: np.ndarray, sigma: np.ndarray) -> float:
    return float(np.log1p(u @ np.linalg.solve(sigma, u)))


def reference_logdet_gain(u: np.ndarray, sigma: np.ndarray) -> float:
    updated = sigma + np.outer(u, u)
    return float(np.linalg.slogdet(updated)[1] - np.linalg.slogdet(sigma)[1])


def main() -> int:
    rng = np.random.default_rng(92)
    errors: list[float] = []
    ema_breaks = 0

    for _ in range(20):
        dimension = int(rng.integers(2, 9))
        matrix = rng.standard_normal((dimension, dimension))
        sigma = matrix @ matrix.T + 0.2 * np.eye(dimension)
        displacement = rng.standard_normal(dimension)
        closed_form = reference_reward(displacement, sigma)
        direct = reference_logdet_gain(displacement, sigma)
        errors.append(abs(closed_form - direct))

        ema = 0.95 * sigma + np.outer(displacement, displacement)
        ema_gain = float(np.linalg.slogdet(ema)[1] - np.linalg.slogdet(sigma)[1])
        if abs(ema_gain - closed_form) > 0.01:
            ema_breaks += 1

    report = {
        "seed": 92,
        "cases": len(errors),
        "max_error": float(max(errors)),
        "mean_error": float(np.mean(errors)),
        "ema_breaks": ema_breaks,
        "checks": {
            "identity_error_below_1e-10": max(errors) < 1e-10,
            "ema_negative_control_breaks": ema_breaks == len(errors),
        },
    }
    report["all_checks_pass"] = all(report["checks"].values())

    destination = ROOT / "outputs" / "verification.json"
    destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0 if report["all_checks_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
