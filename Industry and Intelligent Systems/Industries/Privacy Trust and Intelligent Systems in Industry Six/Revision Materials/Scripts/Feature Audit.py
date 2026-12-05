"""SC1: trace raw columns to model input for every task and seed; test train-only missingness filtering."""
import numpy as np, pandas as pd
from common import L, CONFIG, OUT

def designs(ds):
    return CONFIG["designs"][ds]
rows = []
for ds in ["maintenance", "steel", "semiconductor", "power", "gas", "iot", "bosch", "hai"]:
    task = L.load_task(ds)
    raw = task.X.shape[1]
    X = task.X.to_numpy(dtype=float)
    miss_all = np.isnan(X).mean(axis=0) <= 0.5
    out = len(task.class_names) if task.kind == "multiclass" else 1
    for de in designs(ds):
        for s in (range(1, 6) if ds == "iot" else range(1, 11)):
            prep = L.prepare(task, s, de, clients=CONFIG["clients"], alpha=CONFIG["dirichlet_alpha"])
            d = len(prep.feature_names)
            # recover training rows used by the scaler
            tr = np.concatenate([c["rows"]["train"] for c in prep.clients])
            miss_train = np.isnan(X[tr]).mean(axis=0) <= 0.5
            keep_train_only = miss_train.copy()
            Xt = X[tr][:, miss_train]
            sc = L.fit_scaler(Xt, task.signed_log)
            d_train_only = int(sc["keep"].sum())
            same_cols = bool((miss_all == miss_train).all())
            params = d * 64 + 64 + 64 * 32 + 32 + 32 * out + out
            rows.append({"dataset": ds, "design": de, "seed": s, "raw_columns": raw,
                         "removed_missing_over_half_all_rows": int((~miss_all).sum()),
                         "removed_missing_over_half_train_rows": int((~miss_train).sum()),
                         "removed_constant_train_rows": int(miss_all.sum() - d),
                         "model_input": d, "model_input_if_train_only_missing_filter": d_train_only,
                         "missing_filter_identical": same_cols, "parameters_64_32": params})
df = pd.DataFrame(rows)
df.to_csv(OUT / "Feature Audit.csv", index=False)
print(df.groupby(["dataset", "design"]).agg(raw=("raw_columns", "first"),
      miss_all=("removed_missing_over_half_all_rows", "first"),
      miss_tr_min=("removed_missing_over_half_train_rows", "min"), miss_tr_max=("removed_missing_over_half_train_rows", "max"),
      const_min=("removed_constant_train_rows", "min"), const_max=("removed_constant_train_rows", "max"),
      d_min=("model_input", "min"), d_max=("model_input", "max"),
      d_tr_min=("model_input_if_train_only_missing_filter", "min"), d_tr_max=("model_input_if_train_only_missing_filter", "max"),
      identical=("missing_filter_identical", "all"), p_min=("parameters_64_32", "min"), p_max=("parameters_64_32", "max")).to_string())
