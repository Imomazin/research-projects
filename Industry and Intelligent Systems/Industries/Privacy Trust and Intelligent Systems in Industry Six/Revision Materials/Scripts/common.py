"""Revision-stage helpers: load the frozen PARC library and run script without modifying them.

Paths are relative to this folder: the frozen code is read from Experiments/Private Risk Control, cached model
scores are kept in Revision Materials/Scores and outputs are written to Revision Materials/Outputs. The
environment variables PARC_EXPERIMENTS, PARC_SCORES and PARC_OUTPUTS override these locations."""
import importlib.util, json, os, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
EXP = Path(os.environ.get("PARC_EXPERIMENTS", HERE.parents[1] / "Experiments" / "Private Risk Control"))
CACHE = Path(os.environ.get("PARC_SCORES", HERE.parent / "Scores"))
OUT = Path(os.environ.get("PARC_OUTPUTS", HERE.parent / "Outputs"))
CACHE.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)

def _load(name, file):
    spec = importlib.util.spec_from_file_location(name, EXP / file)
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m

R = _load("run_study", "Run Confirmatory Study.py")
L = R.L
CONFIG = R.CONFIG

def saved(dataset, design, seed, stage="Main"):
    p = EXP / "Results" / stage / f"{dataset.title()} {design.title()}" / f"Seed {seed}.json"
    return json.loads(p.read_text())

def fedavg_scores(dataset, design, seed, force=False):
    """Retrain the non-private FedAvg model exactly as the frozen run did and cache its scores."""
    f = CACHE / f"{dataset} {design} {seed}.npz"
    if f.exists() and not force:
        z = np.load(f, allow_pickle=True)
        return z["obj"].item()
    task = L.load_task(dataset)
    prep = L.prepare(task, seed, design, clients=CONFIG["clients"], alpha=CONFIG["dirichlet_alpha"])
    hp = R.tuned().get(dataset, {})
    d = prep.clients[0]["Xtr"].shape[1]
    classes = len(task.class_names) if task.kind == "multiclass" else 1
    cfg = R.make_cfg(task, "fedavg", hp)
    model, log = L.federated_train(prep.clients, cfg, d, classes, seed)
    pr = lambda X: R.predict(model, X, task.kind)
    obj = {"kind": task.kind, "d": d, "parameter_count": log["parameter_count"],
           "features": len(prep.feature_names),
           "cal_scores": [pr(c["Xcal"]) for c in prep.clients],
           "cal_labels": [c["ycal"] for c in prep.clients],
           "test_scores": pr(prep.Xte), "test_labels": prep.yte, "test_client": prep.test_client,
           "extra": {k: (pr(v[0]), v[1]) for k, v in prep.extra_tests.items()}}
    np.savez_compressed(f, obj=np.array(obj, dtype=object))
    return obj

def dp_scores(dataset, design, seed, eps, force=False):
    """Retrain DP-FedAvg (secure aggregation on) exactly as the frozen run and cache its scores."""
    f = CACHE / f"{dataset} {design} {seed} dp{eps:g}.npz"
    if f.exists() and not force:
        return np.load(f, allow_pickle=True)["obj"].item()
    task = L.load_task(dataset)
    prep = L.prepare(task, seed, design, clients=CONFIG["clients"], alpha=CONFIG["dirichlet_alpha"])
    hp = R.tuned().get(dataset, {})
    d = prep.clients[0]["Xtr"].shape[1]
    classes = len(task.class_names) if task.kind == "multiclass" else 1
    cfg = R.make_cfg(task, "dp", hp, target_epsilon=float(eps), secure=True)
    model, log = L.federated_train(prep.clients, cfg, d, classes, seed)
    pr = lambda X: R.predict(model, X, task.kind)
    obj = {"kind": task.kind, "epsilon_max": log["epsilon_max"],
           "cal_scores": [pr(c["Xcal"]) for c in prep.clients],
           "cal_labels": [c["ycal"] for c in prep.clients],
           "test_scores": pr(prep.Xte), "test_labels": prep.yte, "test_client": prep.test_client,
           "extra": {k: (pr(v[0]), v[1]) for k, v in prep.extra_tests.items()}}
    np.savez_compressed(f, obj=np.array(obj, dtype=object))
    return obj
