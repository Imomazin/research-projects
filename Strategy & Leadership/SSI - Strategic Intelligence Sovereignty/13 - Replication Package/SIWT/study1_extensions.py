"""Study I extensions for the final revision: design checks, distributions, pooled interaction models, common-support,
rank, nonlinear and extreme-observation sensitivity, leakage audit, teacher-grouped validation and uncertainty on
differences in predictive performance, and the equivalence sensitivity range.

Inputs: Bastani et al. replication repository (BASTANI_DIR) and outputs/study1/treatment-effects-inference.csv written by
study1_bastani.py. Participant-level data are read, never redistributed. Seeds fixed below.
"""
import os, warnings
import numpy as np, pandas as pd, patsy
import statsmodels.formula.api as smf

warnings.filterwarnings("ignore")
BASTANI_DIR = os.environ.get("BASTANI_DIR", os.path.expandvars("$CS_WORKDIR/.cache/bastani"))
OUT = os.path.join(os.environ.get("OUT", "outputs"), "study1"); os.makedirs(OUT, exist_ok=True)
SEED = 20261211
ARMS = [("control", "Control"), ("vanilla", "Unrestricted"), ("augmented", "Safeguarded")]

raw = pd.read_csv(f"{BASTANI_DIR}/main_regressions/final_data.csv")
df = raw[raw.Honors == 0].copy()
d0 = df.dropna(subset=["gpa_prev", "Part2Tot", "Part3Tot", "teacher", "Session", "Grader", "Year"]).reset_index(drop=True)
d0["arm"] = d0["Treatment arm"].map(dict(ARMS))
assert len(d0) == 2848 and d0.Class.nunique() == 44, "analysis sample changed"

# ---------- shared estimators ----------
def cr2_bm(X, u, gid, cvec):
    """CR2 (Bell and McCaffrey 2002) variance of c'b with Imbens and Kolesar (2016) degrees of freedom."""
    n, k = X.shape; XtXi = np.linalg.pinv(X.T @ X); Gn = gid.max() + 1
    H = X @ XtXi @ X.T; M = np.eye(n) - H; a = X @ XtXi @ cvec
    V = 0.0; Gm = np.zeros((n, Gn))
    for g in range(Gn):
        idx = np.where(gid == g)[0]
        w, Q = np.linalg.eigh(np.eye(len(idx)) - H[np.ix_(idx, idx)])
        v = (Q @ np.diag(1 / np.sqrt(np.clip(w, 1e-12, None))) @ Q.T) @ a[idx]
        V += (v @ u[idx]) ** 2; Gm[:, g] = M[:, idx] @ v
    lam = np.linalg.eigvalsh(Gm.T @ Gm)
    return V, lam.sum() ** 2 / (lam ** 2).sum()

WEBB = np.array([-np.sqrt(1.5), -1, -np.sqrt(0.5), np.sqrt(0.5), 1, np.sqrt(1.5)])
def wcr_p(yv, Xv, j, gid, B=9999, seed=SEED):
    """Wild cluster restricted bootstrap p-value (Webb weights) for H0: beta_j = 0, CR1 t statistic."""
    rng = np.random.default_rng(seed); Gn = gid.max() + 1; n = len(yv)
    P = np.linalg.pinv(Xv); a = P[j]; c = Gn / (Gn - 1) * (n - 1) / (n - np.linalg.matrix_rank(Xv))
    def tst(Ym):
        Bm = P @ Ym; U = Ym - Xv @ Bm; S = np.zeros((Gn, Ym.shape[1])); np.add.at(S, gid, a[:, None] * U)
        return Bm[j] / np.sqrt(c * (S ** 2).sum(0))
    t0 = tst(yv[:, None])[0]
    Xr = np.delete(Xv, j, axis=1); br = np.linalg.lstsq(Xr, yv, rcond=None)[0]; yr = Xr @ br; ur = yv - yr
    ts = np.concatenate([tst(yr[:, None] + ur[:, None] * WEBB[rng.integers(0, 6, size=(Gn, m))][gid])
                         for m in [1000] * (B // 1000) + ([B % 1000] if B % 1000 else [])])
    return float(np.mean(np.abs(ts) >= abs(t0)))

def cr2_test(formula, data, terms, wild=True):
    Y, X = patsy.dmatrices(formula, data, return_type="dataframe"); yv = Y.values.ravel(); Xv = X.values
    gid = pd.factorize(data.loc[X.index, "Class"])[0]
    b = np.linalg.pinv(Xv) @ yv; u = yv - Xv @ b; out = []
    from scipy import stats
    for t in terms:
        j = list(X.columns).index(t); c = np.zeros(Xv.shape[1]); c[j] = 1
        V, dfb = cr2_bm(Xv, u, gid, c); se = np.sqrt(V); tc = stats.t.ppf(0.975, dfb)
        out.append(dict(term=t, estimate=b[j], se_cr2=se, df_bm=dfb, ci_lo=b[j] - tc * se, ci_hi=b[j] + tc * se,
                        p_cr2_bm=2 * stats.t.sf(abs(b[j] / se), dfb), p_wild_webb=wcr_p(yv, Xv, j, gid) if wild else np.nan,
                        n=len(yv), classes=gid.max() + 1))
    return out

# ---------- 1. design assumptions ----------
des = []
cls_arm = df.groupby("Class")["Treatment arm"].nunique()
des.append(("Each class observed in one arm only", "Yes" if (cls_arm == 1).all() else "No", f"{int((cls_arm > 1).sum())} classes in more than one arm"))
stu_cls = d0.groupby("Student ID").Class.nunique()
des.append(("Each student observed in one class only", "Yes" if (stu_cls == 1).all() else "No", f"{int((stu_cls > 1).sum())} students in more than one class"))
t_arms = d0.groupby("teacher").arm.nunique()
des.append(("Teachers with classes in more than one arm", int((t_arms > 1).sum()), f"of {d0.teacher.nunique()} teachers"))
cg = d0.groupby("Class").agg(arm=("arm", "first"), gpa=("gpa_prev", "mean"), grade=("Year", "first"), teacher=("teacher", "first"))
for a in ["Control", "Unrestricted", "Safeguarded"]:
    s = cg[cg.arm == a]
    des.append((f"{a}: classes; mean class prior GPA (SD)", f"{len(s)}; {s.gpa.mean():.3f} ({s.gpa.std():.3f})", "class-level balance descriptive"))
m = smf.ols("gpa ~ C(arm)", cg).fit(); des.append(("Class-level prior GPA by arm, F test p", round(float(m.f_pvalue), 3), "44 classes"))
gx = pd.crosstab(cg.grade, cg.arm); des.append(("Classes by grade and arm", "; ".join(f"grade {g}: " + "/".join(str(gx.loc[g, a]) for a in ["Control", "Unrestricted", "Safeguarded"]) for g in gx.index), "control/unrestricted/safeguarded"))
des.append(("Documented assignment procedure", "Not documented beyond class-level assignment to three arms", "Bastani et al. (2025) state classes were assigned to arms; no stratification or randomisation list is published"))
des.append(("Consequence for permutation results", "Reported as sensitivity analyses", "exact randomisation inference requires the actual assignment mechanism"))
pd.DataFrame(des, columns=["Check", "Result", "Note"]).to_csv(f"{OUT}/design-assumptions.csv", index=False)

# ---------- 2. distributional diagnostics ----------
drows = []
for a in ["Control", "Unrestricted", "Safeguarded"]:
    s = d0[d0.arm == a]
    for y, lab in [("Part2Tot", "Practice (assisted)"), ("Part3Tot", "Exam (unaided)")]:
        v = s[y]; q = v.quantile([0.05, 0.10, 0.25, 0.5, 0.75, 0.90, 0.95])
        cm = s.groupby("Class")[y].mean(); within = s[y] - s.Class.map(cm)
        an = smf.ols(f"{y} ~ C(Class)", s).fit(); msb = an.mse_model; msw = an.mse_resid; n0 = len(s) / s.Class.nunique()
        icc = max(0.0, (msb - msw) / (msb + (n0 - 1) * msw))
        drows.append(dict(arm=a, measure=lab, rows=len(v), classes=s.Class.nunique(), mean=v.mean(), sd=v.std(), median=q[0.5],
                          iqr=q[0.75] - q[0.25], min=v.min(), max=v.max(), p05=q[0.05], p10=q[0.10], p25=q[0.25], p75=q[0.75],
                          p90=q[0.90], p95=q[0.95], share_at_zero=(v == 0).mean(), share_at_one=(v == 1).mean(),
                          between_class_sd=cm.std(), within_class_sd=within.std(), icc_oneway=icc))
dist = pd.DataFrame(drows); dist.to_csv(f"{OUT}/distribution-by-arm.csv", index=False)

# ---------- 3. pooled interaction models ----------
FE = " + gpa_prev + C(teacher) + C(Session) + C(Grader) + C(Year)"
d0["base"] = (d0.arm == "Unrestricted").astype(int); d0["tutor"] = (d0.arm == "Safeguarded").astype(int)
d0["z2w"] = d0.groupby("arm").Part2Tot.transform(lambda v: (v - v.mean()) / v.std())
d0["z3w"] = d0.groupby("arm").Part3Tot.transform(lambda v: (v - v.mean()) / v.std())
d0["r2w"] = d0.groupby("arm").Part2Tot.rank(pct=True); d0["r3w"] = d0.groupby("arm").Part3Tot.rank(pct=True)
TERMS = ["Part2Tot", "Part2Tot:base", "Part2Tot:tutor"]
def interaction(data, scale, label):
    if scale == "raw": f = "Part3Tot ~ Part2Tot * (base + tutor)" + FE; terms = TERMS
    elif scale == "within-arm standardised": f = "z3w ~ z2w * (base + tutor)" + FE; terms = ["z2w", "z2w:base", "z2w:tutor"]
    else: f = "r3w ~ r2w * (base + tutor)" + FE; terms = ["r2w", "r2w:base", "r2w:tutor"]
    rows = cr2_test(f, data, terms)
    names = ["Slope in control", "Unrestricted minus control slope", "Safeguarded minus control slope"]
    return [dict(specification=label, scale=scale, quantity=nm, **r) for nm, r in zip(names, rows)]
ints = []
ints += interaction(d0, "raw", "All analysis rows")
ints += interaction(d0, "within-arm standardised", "All analysis rows")
ints += interaction(d0, "within-arm percentile rank", "All analysis rows (rank-based)")
# common support and extreme-observation sensitivity (within-arm standardised scale)
lo = d0.groupby("arm").Part2Tot.quantile(0.05).max(); hi = d0.groupby("arm").Part2Tot.quantile(0.95).min()
subsets = {
    "Excluding practice score at 0 or 1 (floor and ceiling)": d0[(d0.Part2Tot > 0) & (d0.Part2Tot < 1)],
    f"Common support: practice score {lo:.2f} to {hi:.2f} (overlap of arm 5th-95th percentiles)": d0[(d0.Part2Tot >= lo) & (d0.Part2Tot <= hi)],
    "Excluding top practice category (score 1.0)": d0[d0.Part2Tot < 1],
}
fz = smf.ols("z3w ~ z2w * (base + tutor)" + FE, d0).fit(); cook = fz.get_influence().cooks_distance[0]
subsets["Excluding influential rows (Cook's distance above 4/n)"] = d0[cook <= 4 / len(d0)]
for lab, s in subsets.items():
    s = s.copy()
    s["z2w"] = s.groupby("arm").Part2Tot.transform(lambda v: (v - v.mean()) / v.std())
    s["z3w"] = s.groupby("arm").Part3Tot.transform(lambda v: (v - v.mean()) / v.std())
    ints += interaction(s.reset_index(drop=True), "within-arm standardised", lab)
pd.DataFrame(ints).to_csv(f"{OUT}/pooled-interaction-models.csv", index=False)

# ---------- 4. predictive validity: class- and teacher-grouped, linear and spline, leakage audit ----------
base_f = "Part3Tot ~ gpa_prev + C(Session) + C(Year)"
forms = {"linear": base_f + " + Part2Tot", "spline": base_f + " + bs(Part2Tot, df=4, lower_bound=0, upper_bound=1)"}
leak = []
def grouped_preds(s, group, form):
    p_b, p_f, p_m = (np.full(len(s), np.nan) for _ in range(3))
    for g in s[group].unique():
        tr, te = s[s[group] != g], s[s[group] == g]
        miss = set(te.Session) - set(tr.Session) | set(te.Year) - set(tr.Year)
        if miss: leak.append(dict(arm=s.arm.iloc[0], grouping=group, held_out=g, issue=f"levels absent from training: {miss}"))
        p_b[te.index] = smf.ols(base_f, tr).fit().predict(te); p_f[te.index] = smf.ols(form, tr).fit().predict(te)
        p_m[te.index] = tr.Part3Tot.mean()
    return p_b, p_f, p_m
rng = np.random.default_rng(SEED); B = 2000
pv, draws = [], {}
for a in ["Control", "Unrestricted", "Safeguarded"]:
    s = d0[d0.arm == a].reset_index(drop=True); y = s.Part3Tot.values
    for group in ["Class", "teacher"]:
        for fn, form in forms.items():
            if group == "teacher" and fn == "spline": continue
            pb, pf, pm = grouped_preds(s, group, form)
            sst = ((y - pm) ** 2).sum(); gain = ((y - pb) ** 2).sum() / sst - ((y - pf) ** 2).sum() / sst
            units = s[group].unique(); idx = {g: np.where(s[group].values == g)[0] for g in units}; bsd = np.empty(B)
            for b in range(B):
                dr = np.concatenate([idx[g] for g in rng.choice(units, len(units))])
                st = ((y[dr] - pm[dr]) ** 2).sum(); bsd[b] = (((y[dr] - pb[dr]) ** 2).sum() - ((y[dr] - pf[dr]) ** 2).sum()) / st
            draws[(a, group, fn)] = bsd
            pv.append(dict(arm=a, grouping=("leave-one-class-out" if group == "Class" else "leave-one-teacher-out"), practice_term=fn,
                           groups=len(units), rows=len(s), r2_oos_base=1 - ((y - pb) ** 2).sum() / sst, r2_oos_full=1 - ((y - pf) ** 2).sum() / sst,
                           r2_gain=gain, ci_lo=np.percentile(bsd, 2.5), ci_hi=np.percentile(bsd, 97.5)))
    stu = s.groupby("Student ID").Class.nunique()
    leak.append(dict(arm=a, grouping="Class", held_out="all", issue=f"students appearing in more than one class: {int((stu > 1).sum())}"))
pd.DataFrame(pv).to_csv(f"{OUT}/predictive-validity-extended.csv", index=False)
leak.append(dict(arm="all", grouping="all", held_out="all", issue="model fitted on training groups only; no standardisation or tuning uses test rows; outcome never enters predictors"))
pd.DataFrame(leak).to_csv(f"{OUT}/leakage-audit.csv", index=False)
diff = []
for grouping in ["Class", "teacher"]:
    for fn in ["linear", "spline"]:
        if grouping == "teacher" and fn == "spline": continue
        c = draws[("Control", grouping, fn)]; pc = [r for r in pv if r["arm"] == "Control" and r["practice_term"] == fn and r["grouping"].endswith(grouping.lower() + "-out")][0]["r2_gain"]
        for a in ["Unrestricted", "Safeguarded"]:
            t = draws[(a, grouping, fn)]; pt = [r for r in pv if r["arm"] == a and r["practice_term"] == fn and r["grouping"].endswith(grouping.lower() + "-out")][0]["r2_gain"]
            dd = c - t
            diff.append(dict(comparison=f"Control minus {a}", grouping=grouping, practice_term=fn, difference_in_r2_gain=pc - pt,
                             ci_lo=np.percentile(dd, 2.5), ci_hi=np.percentile(dd, 97.5), share_of_draws_above_zero=float((dd > 0).mean())))
pd.DataFrame(diff).to_csv(f"{OUT}/predictive-difference-uncertainty.csv", index=False)

# ---------- 5. equivalence sensitivity range ----------
te_ = pd.read_csv(f"{OUT}/treatment-effects-inference.csv")
csd = d0[d0.arm == "Control"].Part3Tot.std()
eqr = []
for _, r in te_[te_.outcome == "Part3Tot"].iterrows():
    mmin = max(abs(r.ci90_cr2_lo), abs(r.ci90_cr2_hi))
    eqr.append(dict(contrast=r.contrast, estimate=r.estimate, ci90_lo=r.ci90_cr2_lo, ci90_hi=r.ci90_cr2_hi,
                    smallest_margin_for_equivalence_points=mmin, smallest_margin_sd_units=mmin / csd,
                    smallest_margin_pct_control_mean=mmin / d0[d0.arm == "Control"].Part3Tot.mean() * 100))
pd.DataFrame(eqr).to_csv(f"{OUT}/equivalence-sensitivity-range.csv", index=False)
print("Study I extensions complete")
