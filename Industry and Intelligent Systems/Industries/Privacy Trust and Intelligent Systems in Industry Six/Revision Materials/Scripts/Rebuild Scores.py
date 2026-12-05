"""Retrain the frozen FedAvg and DP-FedAvg models for every binary run and cache their calibration and test scores.

The models are retrained from the frozen library, tuned hyperparameters and seeds, so the cached scores in
Revision Materials/Scores can be regenerated from the repository alone. Usage: python "Rebuild Scores.py" [--dp]"""
import sys, time
from common import fedavg_scores, dp_scores
from core import BINARY_JOBS, seeds

t0 = time.time()
for ds, de in BINARY_JOBS:
    for s in seeds(ds):
        fedavg_scores(ds, de, s, force=True)
        if "--dp" in sys.argv:
            for eps in (1, 2, 4, 8):
                dp_scores(ds, de, s, eps, force=True)
    print(ds, de, f"{time.time() - t0:.0f}s", flush=True)
