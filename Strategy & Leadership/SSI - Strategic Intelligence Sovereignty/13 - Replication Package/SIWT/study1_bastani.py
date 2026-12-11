"""Study I. Bastani et al. (2025) replication, inference verification, predictive and equivalence analyses.

Inputs: the public replication repository obastani/GenAICanHarmLearning at commit 2f63dae1a01d51453826fe07ef5cf6678e339588
(cloned to BASTANI_DIR). Participant-level data are read, never redistributed.
Outputs: CSV tables in OUT/study1. Seeds fixed below.
"""
import os, hashlib, warnings
import numpy as np, pandas as pd, patsy
import statsmodels.formula.api as smf
from scipy import stats

warnings.filterwarnings("ignore")
BASTANI_DIR = os.environ.get("BASTANI_DIR", os.path.expandvars("$CS_WORKDIR/.cache/bastani"))
OUT = os.path.join(os.environ.get("OUT", "outputs"), "study1"); os.makedirs(OUT, exist_ok=True)
SEED = 20261211
FE = "gpa_prev + C(teacher) + C(Session) + C(Grader) + C(Year)"
F = "~ GPTBase + GPTTutor + " + FE

raw = pd.read_csv(f"{BASTANI_DIR}/main_regressions/final_data.csv")
sha = hashlib.sha256(open(f"{BASTANI_DIR}/main_regressions/final_data.csv", "rb").read()).hexdigest()
full = raw.copy()
df = full[full.Honors == 0].copy()
d0 = df.dropna(subset=["gpa_prev", "Part2Tot", "Part3Tot", "teacher", "Session", "Grader", "Year"]).reset_index(drop=True)
cls = pd.factorize(d0["Class"])[0]; G = cls.max() + 1

# 1. Sample reconciliation and design
rec = [
    ("Rows in final_data.csv (sha256 " + sha[:12] + ")", len(full)),
    ("Rows after excluding honours classes", len(df)),
    ("Rows missing prior GPA (dropped by the published lm call)", int(df.gpa_prev.isna().sum())),
    ("Rows missing another model variable", int(len(df.dropna(subset=["gpa_prev"])) - len(d0))),
    ("Analysis rows (student by session)", len(d0)),
    ("Students in analysis rows", d0["Student ID"].nunique()),
    ("Classes (unit of assignment)", G),
    ("Teachers", d0.teacher.nunique()),
    ("Sessions", d0.Session.nunique()),
]
for a in ["control", "vanilla", "augmented"]:
    s = d0[d0["Treatment arm"] == a]
    rec.append((f"Arm {a}: classes / students / rows", f"{s.Class.nunique()} / {s['Student ID'].nunique()} / {len(s)}"))
cs = df.groupby(["Class", "Session"])["Treatment arm"].nunique()
rec.append(("Class-sessions with more than one arm", int((cs > 1).sum())))
rec.append(("Classes with more than one arm across sessions", int((df.groupby("Class")["Treatment arm"].nunique() > 1).sum())))
spr = d0.groupby("Student ID").size().value_counts().sort_index()
rec.append(("Students observed in 1/2/3/4 sessions", " / ".join(str(spr.get(k, 0)) for k in [1, 2, 3, 4])))
pd.DataFrame(rec, columns=["Item", "Value"]).to_csv(f"{OUT}/sample-reconciliation.csv", index=False)
alloc = df.groupby(["teacher", "Treatment arm"]).Class.nunique().unstack(fill_value=0)
alloc.to_csv(f"{OUT}/class-allocation-by-teacher.csv")

# design matrices
def design(y, data):
    Y, X = patsy.dmatrices(y + F, data, return_type="dataframe")
    return Y.values.ravel(), X

def cr1(X, u, gid):
    XtXi = np.linalg.pinv(X.T @ X); n, k = X.shape; Gn = gid.max() + 1
    S = np.zeros((Gn, k)); np.add.at(S, gid, X * u[:, None])
    c = Gn / (Gn - 1) * (n - 1) / (n - k)
    return c * XtXi @ (S.T @ S) @ XtXi

def cr2_bm(X, u, gid, cvec):
    """CR2 (Bell and McCaffrey 2002) variance for c'b with the Imbens and Kolesar (2016) degrees of freedom."""
    n, k = X.shape; XtXi = np.linalg.pinv(X.T @ X); Gn = gid.max() + 1
    H = X @ XtXi @ X.T; M = np.eye(n) - H
    a = X @ XtXi @ cvec  # n
    V = 0.0; Gm = np.zeros((n, Gn))
    for g in range(Gn):
        idx = np.where(gid == g)[0]
        Hgg = H[np.ix_(idx, idx)]
        w, Q = np.linalg.eigh(np.eye(len(idx)) - Hgg)
        A = Q @ np.diag(1 / np.sqrt(np.clip(w, 1e-12, None))) @ Q.T
        v = A @ a[idx]
        V += (v @ u[idx]) ** 2
        Gm[:, g] = M[:, idx] @ v
    lam = np.linalg.eigvalsh(Gm.T @ Gm)
    dfbm = lam.sum() ** 2 / (lam ** 2).sum()
    return V, dfbm

WEBB = np.array([-np.sqrt(1.5), -1, -np.sqrt(0.5), np.sqrt(0.5), 1, np.sqrt(1.5)])

def wcr_t(yv, Xv, j, gid, b0=0.0, B=9999, seed=SEED, weights="webb", chunk=1000):
    """Wild cluster restricted (WCR-C) bootstrap of the CR1 t statistic for H0: beta_j = b0."""
    rng = np.random.default_rng(seed); Gn = gid.max() + 1; n, k = Xv.shape
    P = np.linalg.pinv(Xv); a = P[j]; kk = np.linalg.matrix_rank(Xv)
    c = Gn / (Gn - 1) * (n - 1) / (n - kk)
    def tst(Ym):
        Bm = P @ Ym; U = Ym - Xv @ Bm
        S = np.zeros((Gn, Ym.shape[1])); np.add.at(S, gid, a[:, None] * U)
        return (Bm[j] - b0) / np.sqrt(c * (S ** 2).sum(0))
    t0 = tst(yv[:, None])[0]
    Xr = np.delete(Xv, j, axis=1); yo = yv - b0 * Xv[:, j]
    br = np.linalg.lstsq(Xr, yo, rcond=None)[0]; yr = Xr @ br + b0 * Xv[:, j]; ur = yo - Xr @ br
    ts = []
    for s in range(0, B, chunk):
        m = min(chunk, B - s)
        W = WEBB[rng.integers(0, 6, size=(Gn, m))] if weights == "webb" else rng.choice([-1.0, 1.0], size=(Gn, m))
        ts.append(tst(yr[:, None] + ur[:, None] * W[gid]))
    ts = np.concatenate(ts)
    return t0, float(np.mean(np.abs(ts) >= abs(t0)))

def wcr_ci(yv, Xv, j, gid, est, se, B=4999, level=0.95, seed=SEED):
    """Confidence interval by inverting the WCR test (bisection on each side)."""
    alpha = 1 - level
    def p(b): return wcr_t(yv, Xv, j, gid, b0=b, B=B, seed=seed)[1]
    out = []
    for side in (-1, 1):
        inside, outside = est, est + side * 6 * se
        for _ in range(14):
            mid = (inside + outside) / 2
            if p(mid) > alpha: inside = mid
            else: outside = mid
        out.append((inside + outside) / 2)
    return out

rows, wild_rows, ci_rows = [], [], []
contr = {"GPTBase": "Unrestricted (GPT Base) vs control", "GPTTutor": "Safeguarded (GPT Tutor) vs control", "Tutor-Base": "Safeguarded vs unrestricted"}
fits = {}
for y in ["Part2Tot", "Part3Tot"]:
    yv, X = design(y, d0); Xv = X.values; cols = list(X.columns)
    bhat = np.linalg.pinv(Xv) @ yv; u = yv - Xv @ bhat
    V1 = cr1(Xv, u, cls)
    ctrl = d0.loc[d0["Treatment arm"] == "control", y].mean(); sdc = d0.loc[d0["Treatment arm"] == "control", y].std()
    fits[y] = (yv, Xv, cols, bhat, u)
    for name in contr:
        cvec = np.zeros(len(cols))
        if name == "Tutor-Base": cvec[cols.index("GPTTutor")] = 1; cvec[cols.index("GPTBase")] = -1
        else: cvec[cols.index(name)] = 1
        b = cvec @ bhat; se1 = np.sqrt(cvec @ V1 @ cvec)
        V2, dfbm = cr2_bm(Xv, u, cls, cvec); se2 = np.sqrt(V2)
        r = dict(outcome=y, contrast=contr[name], term=name, n=len(yv), classes=G, control_mean=ctrl, control_sd=sdc,
                 estimate=b, pct_of_control=100 * b / ctrl if name != "Tutor-Base" else np.nan,
                 se_cr1=se1, p_cr1_normal=2 * stats.norm.sf(abs(b / se1)), p_cr1_t43=2 * stats.t.sf(abs(b / se1), G - 1),
                 ci_cr1_t43_lo=b - stats.t.ppf(.975, G - 1) * se1, ci_cr1_t43_hi=b + stats.t.ppf(.975, G - 1) * se1,
                 se_cr2=se2, df_bm=dfbm, p_cr2_bm=2 * stats.t.sf(abs(b / se2), dfbm),
                 ci_cr2_lo=b - stats.t.ppf(.975, dfbm) * se2, ci_cr2_hi=b + stats.t.ppf(.975, dfbm) * se2,
                 ci90_cr2_lo=b - stats.t.ppf(.95, dfbm) * se2, ci90_cr2_hi=b + stats.t.ppf(.95, dfbm) * se2)
        rows.append(r)
    for name in ["GPTBase", "GPTTutor"]:
        j = cols.index(name)
        for wt in ["webb", "rademacher"]:
            for s in range(5):
                t0, p = wcr_t(yv, Xv, j, cls, B=9999, seed=SEED + s, weights=wt)
                wild_rows.append(dict(outcome=y, term=name, weights=wt, seed=SEED + s, B=9999, t_cr1=t0, p_wcr=p,
                                      mc_se=np.sqrt(p * (1 - p) / 9999)))
res = pd.DataFrame(rows); res.to_csv(f"{OUT}/treatment-effects-inference.csv", index=False)
wild = pd.DataFrame(wild_rows); wild.to_csv(f"{OUT}/wild-bootstrap-own-implementation.csv", index=False)

# WCR confidence intervals by test inversion for the two unaided-exam effects
for y in ["Part3Tot"]:
    yv, Xv, cols, bhat, u = fits[y]
    for name in ["GPTBase", "GPTTutor"]:
        j = cols.index(name); r = res[(res.outcome == y) & (res.term == name)].iloc[0]
        lo, hi = wcr_ci(yv, Xv, j, cls, r.estimate, r.se_cr1)
        ci_rows.append(dict(outcome=y, term=name, estimate=r.estimate, wcr_ci_lo=lo, wcr_ci_hi=hi, B=4999, weights="webb", seed=SEED))
pd.DataFrame(ci_rows).to_csv(f"{OUT}/wild-bootstrap-ci.csv", index=False)

# Second implementation: wildboottest package (Fischer and Roodman port)
second = []
try:
    import statsmodels.api as sm
    from wildboottest.wildboottest import wildboottest
    for y in ["Part2Tot", "Part3Tot"]:
        yv, Xv, cols, bhat, u = fits[y]
        model = sm.OLS(yv, pd.DataFrame(Xv, columns=cols))
        for name in ["GPTBase", "GPTTutor"]:
            r = wildboottest(model, param=name, cluster=cls, B=9999, weights_type="webb", impose_null=True,
                             bootstrap_type="11", seed=SEED, show=False)
            second.append(dict(outcome=y, term=name, package="wildboottest 0.3.2", output=str(r.to_dict("records") if hasattr(r, "to_dict") else r)))
except Exception as e:
    second.append(dict(outcome="all", term="all", package="wildboottest", output="failed: " + repr(e)[:300]))
pd.DataFrame(second).to_csv(f"{OUT}/wild-bootstrap-second-implementation.csv", index=False)

# Randomisation inference: permute arm labels across classes
cl_arm = d0.groupby("Class").agg(arm=("Treatment arm", "first"), teacher=("teacher", "first"))
def ri(y, term, scheme, R=4999, seed=SEED):
    rng = np.random.default_rng(seed)
    other = "vanilla" if term == "GPTBase" else "augmented"
    pool = cl_arm[cl_arm.arm.isin(["control", other])]
    yv, Xv, cols, bhat, u = fits[y]; j = cols.index(term)
    jb, jt = cols.index("GPTBase"), cols.index("GPTTutor"); rowcls = d0["Class"].values; arm0 = d0["Treatment arm"].values
    def stat(lbl):
        a = np.array([lbl.get(c, a0) for c, a0 in zip(rowcls, arm0)])
        XX = Xv.copy(); XX[:, jb] = (a == "vanilla"); XX[:, jt] = (a == "augmented")
        return np.linalg.lstsq(XX, yv, rcond=None)[0][j]
    obs = stat(pool.arm.to_dict())
    draws = []
    for _ in range(R):
        if scheme == "complete":
            perm = pd.Series(rng.permutation(pool.arm.values), index=pool.index)
        else:
            perm = pool.groupby("teacher").arm.transform(lambda s: rng.permutation(s.values))
        draws.append(stat(perm.to_dict()))
    draws = np.array(draws)
    return obs, float((np.sum(np.abs(draws) >= abs(obs)) + 1) / (R + 1))
ri_rows = []
for y in ["Part2Tot", "Part3Tot"]:
    for term in ["GPTBase", "GPTTutor"]:
        for scheme in ["complete", "within-teacher"]:
            obs, p = ri(y, term, scheme, R=1999)
            ri_rows.append(dict(outcome=y, term=term, scheme=scheme, permutations=1999, estimate=obs, p_ri=p))
pd.DataFrame(ri_rows).to_csv(f"{OUT}/randomisation-inference.csv", index=False)

# Leave-one-class-out sensitivity
loo = []
for y in ["Part2Tot", "Part3Tot"]:
    for c in d0.Class.unique():
        dd = d0[d0.Class != c]
        m = smf.ols(y + F, dd).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(dd.Class)[0]})
        for term in ["GPTBase", "GPTTutor"]:
            loo.append(dict(outcome=y, dropped_class=c, arm_of_dropped=cl_arm.loc[c, "arm"], term=term,
                            estimate=m.params[term], p_cr1_t42=2 * stats.t.sf(abs(m.tvalues[term]), 42)))
loo = pd.DataFrame(loo); loo.to_csv(f"{OUT}/leave-one-class-out.csv", index=False)
loo_sum = loo.groupby(["outcome", "term"]).agg(min_est=("estimate", "min"), max_est=("estimate", "max"),
                                                max_p=("p_cr1_t42", "max"), share_p_below_05=("p_cr1_t42", lambda s: (s < .05).mean())).reset_index()
loo_sum.to_csv(f"{OUT}/leave-one-class-out-summary.csv", index=False)

# Published robustness specifications
nc = ((df.Class == "11S") & (df.Session.isin([2, 4]))) | ((df.Class == "10A") & (df.Session == 2)) | ((df.Class == "9J") & (df.Session == 1)) | ((df.Class == "10B") & (df.Session == 3))
surv = " + education_parent + n_household_members + n_household_children + class_enjoyment + class_participation_likelihood + n_weekday_study_hours + n_weekend_study_hours + math_hw_completion + hw_help + private_tutorship + visit_training_center + female"
rob = []
for tag, data, extra in [("Published main specification", df, ""), ("Teacher-reported non-compliers removed", df[~nc], ""),
                         ("Survey covariates added", df, surv), ("Honours classes included", full, ""),
                         ("No fixed effects or GPA (difference in means)", df, None)]:
    for y in ["Part2Tot", "Part3Tot"]:
        form = y + " ~ GPTBase + GPTTutor" if extra is None else y + F + extra
        need = [y, "Class"] + ([] if extra is None else ["gpa_prev", "teacher", "Session", "Grader", "Year"] + [v.strip() for v in extra.split("+") if v.strip()])
        dd = data.dropna(subset=need)
        m = smf.ols(form, dd).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(dd.Class)[0]})
        g = dd.Class.nunique()
        for term in ["GPTBase", "GPTTutor"]:
            rob.append(dict(specification=tag, outcome=y, term=term, n=int(m.nobs), classes=g, estimate=m.params[term], se_cr1=m.bse[term],
                            p_cr1_t=2 * stats.t.sf(abs(m.tvalues[term]), g - 1)))
pd.DataFrame(rob).to_csv(f"{OUT}/robustness.csv", index=False)

# Pre-registered Welch t-tests (as in main_analysis.R, row level)
tt = []
arm = df["Treatment arm"]
for y in ["Part2Tot", "Part3Tot"]:
    for a, b in [("control", "vanilla"), ("control", "augmented"), ("vanilla", "augmented")]:
        r = stats.ttest_ind(df.loc[arm == a, y], df.loc[arm == b, y], equal_var=False)
        tt.append(dict(outcome=y, comparison=f"{a} vs {b}", mean_a=df.loc[arm == a, y].mean(), mean_b=df.loc[arm == b, y].mean(), t=r.statistic, p=r.pvalue))
pd.DataFrame(tt).to_csv(f"{OUT}/preregistered-welch-tests.csv", index=False)

# Holm adjustment over the four primary arm-versus-control contrasts (CR2-BM p values)
prim = res[res.term != "Tutor-Base"].copy().sort_values("p_cr2_bm")
m = len(prim); adj = []; run = 0
for i, p in enumerate(prim.p_cr2_bm):
    run = max(run, min(1, (m - i) * p)); adj.append(run)
prim["p_holm_cr2"] = adj
prim[["outcome", "term", "p_cr2_bm", "p_holm_cr2"]].to_csv(f"{OUT}/holm-adjustment.csv", index=False)

# Equivalence of unaided performance (two one-sided tests via 90% CR2 interval)
eq = []
for _, r in res[res.outcome == "Part3Tot"].iterrows():
    for label, margin in [("0.10 SD of control unaided score", 0.10 * r.control_sd), ("0.20 SD of control unaided score", 0.20 * r.control_sd),
                          ("0.03 points (about 9% of control mean)", 0.03), ("0.05 points (about 15% of control mean)", 0.05)]:
        inside = (r.ci90_cr2_lo > -margin) and (r.ci90_cr2_hi < margin)
        eq.append(dict(contrast=r.contrast, estimate=r.estimate, ci90_lo=r.ci90_cr2_lo, ci90_hi=r.ci90_cr2_hi, margin_label=label,
                       margin=margin, equivalent_at_5pct=inside,
                       verdict="Equivalence shown" if inside else ("Difference shown" if (r.ci_cr2_lo > 0 or r.ci_cr2_hi < 0) else "Inconclusive")))
pd.DataFrame(eq).to_csv(f"{OUT}/equivalence.csv", index=False)

# Predictive analysis: does assisted performance (Part 2) predict unaided performance (Part 3)?
base_f = "Part3Tot ~ gpa_prev + C(Session) + C(Year)"
full_f = base_f + " + Part2Tot"
pred_rows, calib_rows, transfer_rows, assoc_rows, bin_rows = [], [], [], [], []
rng = np.random.default_rng(SEED)
for a, lab in [("control", "Control"), ("vanilla", "Unrestricted"), ("augmented", "Safeguarded")]:
    s = d0[d0["Treatment arm"] == a].reset_index(drop=True)
    preds = {"base": np.full(len(s), np.nan), "full": np.full(len(s), np.nan), "mean": np.full(len(s), np.nan)}
    for c in s.Class.unique():
        tr, te = s[s.Class != c], s[s.Class == c]
        for key, form in [("base", base_f), ("full", full_f)]:
            m = smf.ols(form, tr).fit(); preds[key][te.index] = m.predict(te)
        preds["mean"][te.index] = tr.Part3Tot.mean()
    y = s.Part3Tot.values; sst = ((y - preds["mean"]) ** 2).sum()
    out = {}
    for key in ["base", "full"]:
        e = y - preds[key]
        out[key] = dict(mae=np.abs(e).mean(), rmse=np.sqrt((e ** 2).mean()), r2_oos=1 - (e ** 2).sum() / sst)
        cm = smf.ols("y ~ p", pd.DataFrame(dict(y=y, p=preds[key]))).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(s.Class)[0]})
        calib_rows.append(dict(arm=lab, model="Baseline (prior GPA, session, grade)" if key == "base" else "Baseline plus assisted score",
                               calibration_intercept=cm.params["Intercept"], calibration_slope=cm.params["p"],
                               slope_ci_lo=cm.conf_int().loc["p", 0], slope_ci_hi=cm.conf_int().loc["p", 1]))
    # class-bootstrap CI for the improvement in RMSE and R2
    classes = s.Class.unique(); idx = {c: np.where(s.Class.values == c)[0] for c in classes}; dr, dq = [], []
    for _ in range(2000):
        draw = np.concatenate([idx[c] for c in rng.choice(classes, len(classes))])
        e0, e1 = y[draw] - preds["base"][draw], y[draw] - preds["full"][draw]; st = ((y[draw] - preds["mean"][draw]) ** 2).sum()
        dr.append(np.sqrt((e0 ** 2).mean()) - np.sqrt((e1 ** 2).mean())); dq.append(((e0 ** 2).sum() - (e1 ** 2).sum()) / st)
    pred_rows.append(dict(arm=lab, rows=len(s), classes=len(classes), students=s["Student ID"].nunique(),
                          mae_base=out["base"]["mae"], mae_full=out["full"]["mae"], rmse_base=out["base"]["rmse"], rmse_full=out["full"]["rmse"],
                          r2_oos_base=out["base"]["r2_oos"], r2_oos_full=out["full"]["r2_oos"],
                          r2_gain=out["full"]["r2_oos"] - out["base"]["r2_oos"], r2_gain_ci_lo=np.percentile(dq, 2.5), r2_gain_ci_hi=np.percentile(dq, 97.5),
                          rmse_reduction=out["base"]["rmse"] - out["full"]["rmse"], rmse_red_ci_lo=np.percentile(dr, 2.5), rmse_red_ci_hi=np.percentile(dr, 97.5)))
    # association: coefficient on assisted score, in SD units, class-clustered
    ss = s.assign(z2=(s.Part2Tot - s.Part2Tot.mean()) / s.Part2Tot.std(), z3=(s.Part3Tot - s.Part3Tot.mean()) / s.Part3Tot.std())
    m = smf.ols("z3 ~ z2 + gpa_prev + C(Session) + C(Year)", ss).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(ss.Class)[0]})
    assoc_rows.append(dict(arm=lab, beta_sd=m.params["z2"], ci_lo=m.conf_int().loc["z2", 0], ci_hi=m.conf_int().loc["z2", 1],
                           raw_corr=np.corrcoef(s.Part2Tot, s.Part3Tot)[0, 1], n=int(m.nobs), classes=s.Class.nunique()))
    # unaided score by assisted-score quintile within arm
    q = pd.qcut(s.Part2Tot.rank(method="first"), 5, labels=[1, 2, 3, 4, 5])
    for k, g in s.groupby(q):
        bin_rows.append(dict(arm=lab, assisted_quintile=int(k), assisted_mean=g.Part2Tot.mean(), unaided_mean=g.Part3Tot.mean(), rows=len(g)))
# cross-condition transfer: a model fitted in one arm applied to another
for tr_a, te_a in [("control", "vanilla"), ("control", "augmented"), ("vanilla", "control"), ("augmented", "control"), ("augmented", "vanilla")]:
    m = smf.ols(full_f, d0[d0["Treatment arm"] == tr_a]).fit(); te = d0[d0["Treatment arm"] == te_a]
    p = m.predict(te); e = te.Part3Tot - p
    cm = smf.ols("y ~ p", pd.DataFrame(dict(y=te.Part3Tot.values, p=p.values))).fit()
    transfer_rows.append(dict(trained_on=tr_a, tested_on=te_a, rmse=np.sqrt((e ** 2).mean()), mean_bias_observed_minus_predicted=e.mean(),
                              calibration_slope=cm.params["p"], rows=len(te)))
pd.DataFrame(pred_rows).to_csv(f"{OUT}/predictive-grouped-validation.csv", index=False)
pd.DataFrame(calib_rows).to_csv(f"{OUT}/predictive-calibration.csv", index=False)
pd.DataFrame(transfer_rows).to_csv(f"{OUT}/predictive-transfer.csv", index=False)
pd.DataFrame(assoc_rows).to_csv(f"{OUT}/assisted-unaided-association.csv", index=False)
pd.DataFrame(bin_rows).to_csv(f"{OUT}/unaided-by-assisted-quintile.csv", index=False)
print("Study I complete:", OUT)
