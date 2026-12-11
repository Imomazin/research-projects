"""Study II. Human-AI Interactions Dataset (Vodrahalli et al., 2022): integrity, structure, decision transitions,
reliance rates, participant-clustered models and confidence calibration.

Inputs: ASSEMBLED (output of the repository's assemble.py) and ORIGINAL (kailas-v/human-ai-interactions at commit
24881cc7586180a9c9742a7dd838aea97d008235). MIT licence; attribution preserved. No reidentification is attempted.
"""
import os, hashlib, warnings
import numpy as np, pandas as pd
import statsmodels.api as sm, statsmodels.formula.api as smf
from scipy import stats
warnings.filterwarnings("ignore")
W = os.path.expandvars("$CS_WORKDIR/.cache")
ASSEMBLED = os.environ.get("ASSEMBLED", f"{W}/haiid-assembly/haiid_dataset.csv")
ORIGINAL = os.environ.get("ORIGINAL", f"{W}/haiid-original/haiid_dataset.csv")
OUT = os.path.join(os.environ.get("OUT", "outputs"), "study2"); os.makedirs(OUT, exist_ok=True)
SEED = 20261211; rng = np.random.default_rng(SEED)

# 1. Integrity: content equivalence with the original
a = pd.read_csv(ASSEMBLED, dtype={"job_title": str, "years_of_experience": str})
o = pd.read_csv(ORIGINAL, dtype={"job_title": str, "years_of_experience": str})
integ = [("Records in assembled file", len(a)), ("Records in original file", len(o)),
         ("Columns identical and in order", list(a.columns) == list(o.columns)),
         ("Cell-by-cell equal (NaN treated as equal)", bool(a.equals(o))),
         ("Duplicate records in assembled file", int(a.duplicated().sum())),
         ("Duplicate records in original file", int(o.duplicated().sum())),
         ("Original sha256", hashlib.sha256(open(ORIGINAL, "rb").read()).hexdigest()),
         ("Assembled sha256 (differs by serialisation only)", hashlib.sha256(open(ASSEMBLED, "rb").read()).hexdigest())]
for c in a.columns:
    integ.append((f"dtype {c}", str(a[c].dtype)))
pd.DataFrame(integ, columns=["Check", "Result"]).to_csv(f"{OUT}/data-integrity.csv", index=False)
d = o.copy()

# 2. Structure
d["expert"] = d.task_name.eq("dermatology")
struct = []
g = d.groupby("participant_id")
struct += [("Interaction records", len(d)), ("Unique participant identifiers", d.participant_id.nunique()),
           ("Participants with more than one task", int((g.task_name.nunique() > 1).sum())),
           ("Participants seeing both advice sources", int((g.advice_source.nunique() > 1).sum())),
           ("Records per participant: min / median / max", f"{g.size().min()} / {int(g.size().median())} / {g.size().max()}"),
           ("Task instances", d.task_instance_id.nunique())]
for t, s in d.groupby("task_name"):
    struct.append((f"Task {t}: participants / records / instances / AI-labelled participants",
                   f"{s.participant_id.nunique()} / {len(s)} / {s.task_instance_id.nunique()} / {s[s.advice_source=='ai'].participant_id.nunique()}"))
for k, s in d.groupby(["perceived_accuracy"]):
    struct.append((f"Stated advice accuracy {k[0]}%: participants / tasks", f"{s.participant_id.nunique()} / {sorted(s.task_name.unique())}"))
for k, s in d.groupby(["geographic_region"], dropna=False):
    struct.append((f"Region {k[0]}: participants", s.participant_id.nunique()))
struct.append(("Zero-valued initial responses", int((d.response_1 == 0).sum())))
struct.append(("Zero-valued final responses", int((d.response_2 == 0).sum())))
struct.append(("Zero-valued advice", int((d.advice == 0).sum())))
struct.append(("Missing initial or final response", int(d[["response_1", "response_2"]].isna().any(axis=1).sum())))
pd.DataFrame(struct, columns=["Item", "Value"]).to_csv(f"{OUT}/sample-structure.csv", index=False)

# 3. Decision transitions (sign of slider: >0 correct label, <0 incorrect, 0 neutral)
def sgn(x): return np.where(x > 0, "correct", np.where(x < 0, "incorrect", "neutral"))
d["init"], d["adv"], d["final"] = sgn(d.response_1), sgn(d.advice), sgn(d.response_2)
tr = d.groupby(["init", "adv", "final"]).size().rename("records").reset_index()
labels = {("correct", "correct", "correct"): "1 Correct, kept after correct advice",
          ("incorrect", "correct", "correct"): "2 Corrected after correct advice",
          ("correct", "incorrect", "correct"): "3 Correct, kept despite incorrect advice",
          ("correct", "incorrect", "incorrect"): "4 Correct, abandoned after incorrect advice",
          ("incorrect", "correct", "incorrect"): "5 Incorrect, kept despite correct advice",
          ("incorrect", "incorrect", "incorrect"): "6 Incorrect, kept after incorrect advice",
          ("correct", "correct", "incorrect"): "7 Correct, abandoned despite correct advice",
          ("incorrect", "incorrect", "correct"): "8 Corrected despite incorrect advice"}
tr["transition"] = [labels.get((r.init, r.adv, r.final), "9 Involves a neutral (zero) response or advice") for r in tr.itertuples()]
tr["share_of_records"] = tr.records / len(d)
assert tr.records.sum() == len(d)
tr.to_csv(f"{OUT}/decision-transitions.csv", index=False)

# 4. Reliance rates with explicit denominators, participant-clustered bootstrap
d["crowd"] = ~d.expert
def rates(s):
    ib = (s.init == "incorrect") & (s.adv == "correct")   # eligible for beneficial acceptance
    hm = (s.init == "correct") & (s.adv == "incorrect")    # eligible for harmful acceptance
    return dict(n_eligible_correction=int(ib.sum()), beneficial_acceptance=(s.final[ib] == "correct").mean(),
                missed_correction=(s.final[ib] == "incorrect").mean(),
                n_eligible_harm=int(hm.sum()), harmful_acceptance=(s.final[hm] == "incorrect").mean(),
                appropriate_rejection=(s.final[hm] == "correct").mean(),
                acc_initial=(s.init == "correct").mean(), acc_final=(s.final == "correct").mean(),
                net_accuracy_change=(s.final == "correct").mean() - (s.init == "correct").mean(),
                advice_accuracy=(s.adv == "correct").mean(), records=len(s), participants=s.participant_id.nunique())
PCOLS = ["ib", "ib_fix", "ib_miss", "hm", "hm_harm", "hm_keep", "n", "c1", "c2"]
def pcounts(s):
    ib = (s.init == "incorrect") & (s.adv == "correct"); hm = (s.init == "correct") & (s.adv == "incorrect")
    t = pd.DataFrame(dict(pid=s.participant_id, ib=ib, ib_fix=ib & (s.final == "correct"), ib_miss=ib & (s.final == "incorrect"),
                          hm=hm, hm_harm=hm & (s.final == "incorrect"), hm_keep=hm & (s.final == "correct"), n=1,
                          c1=s.init == "correct", c2=s.final == "correct"))
    return t.groupby("pid")[PCOLS].sum().values.astype(float)
def boot(s, B=2000):
    C = pcounts(s); P = len(C)
    W = rng.multinomial(P, np.ones(P) / P, size=B).astype(float)
    T = W @ C
    ib, fix, miss, hm, harm, keep, n, c1, c2 = T.T
    return pd.DataFrame(dict(beneficial_acceptance=fix / ib, missed_correction=miss / ib, harmful_acceptance=harm / hm,
                             appropriate_rejection=keep / hm, net_accuracy_change=(c2 - c1) / n))
rel = []
subsets = [("Crowdworkers, all tasks", d[d.crowd]), ("Dermatologists (dermatology task)", d[d.expert])]
for t in ["art", "cities", "sarcasm", "census"]:
    subsets.append((f"Crowdworkers, {t}", d[d.task_name == t]))
for src in ["ai", "human"]:
    subsets.append((f"Crowdworkers, {src}-labelled advice", d[d.crowd & (d.advice_source == src)]))
    subsets.append((f"Dermatologists, {src}-labelled advice", d[d.expert & (d.advice_source == src)]))
for lab, s in subsets:
    r = rates(s); b = boot(s)
    row = dict(subset=lab, **r)
    for k in ["beneficial_acceptance", "missed_correction", "harmful_acceptance", "appropriate_rejection", "net_accuracy_change"]:
        row[k + "_ci_lo"], row[k + "_ci_hi"] = np.percentile(b[k], [2.5, 97.5])
    hb = b.harmful_acceptance / b.beneficial_acceptance
    row["harm_to_benefit_ratio"] = r["harmful_acceptance"] / r["beneficial_acceptance"]
    row["ratio_ci_lo"], row["ratio_ci_hi"] = np.percentile(hb, [2.5, 97.5])
    rel.append(row)
pd.DataFrame(rel).to_csv(f"{OUT}/reliance-rates.csv", index=False)

# Initial accuracy by randomised source (source was known before the initial response)
bal = []
for grp_lab, s in [("Crowdworkers", d[d.crowd]), ("Dermatologists", d[d.expert])]:
    pa = s.groupby(["participant_id", "advice_source"]).apply(lambda x: (x.init == "correct").mean()).reset_index(name="acc")
    x, y = pa[pa.advice_source == "ai"].acc, pa[pa.advice_source == "human"].acc
    r = stats.ttest_ind(x, y, equal_var=False)
    bal.append(dict(group=grp_lab, initial_accuracy_ai=x.mean(), initial_accuracy_human=y.mean(), participants_ai=len(x), participants_human=len(y), welch_t=r.statistic, p=r.pvalue))
pd.DataFrame(bal).to_csv(f"{OUT}/initial-accuracy-by-source.csv", index=False)

# 5. Participant-clustered models among disagreement cases (initial response and advice on opposite sides)
dis = d[(d.init != "neutral") & (d.adv != "neutral") & (d.init != d.adv)].copy()
dis["switched"] = (dis.final == dis.adv).astype(int)
dis["advice_correct"] = (dis.adv == "correct").astype(int)
dis["ai"] = (dis.advice_source == "ai").astype(int)
dis["init_conf"] = dis.response_1.abs(); dis["adv_conf"] = dis.advice.abs()
dis["order_z"] = (dis.order_appearing_in_survey - 16) / 10
models = []
def gee(form, data, label):
    data = data.sort_values("participant_id")
    m = smf.gee(form, groups="participant_id", data=data, family=sm.families.Binomial(), cov_struct=sm.cov_struct.Exchangeable()).fit()
    for term in m.params.index:
        models.append(dict(model=label, term=term, log_odds=m.params[term], se_robust=m.bse[term], p=m.pvalues[term],
                           odds_ratio=np.exp(m.params[term]), or_ci_lo=np.exp(m.conf_int().loc[term, 0]), or_ci_hi=np.exp(m.conf_int().loc[term, 1]),
                           n_records=int(m.nobs), participants=data.participant_id.nunique()))
    return m
cw = dis[~dis.expert.astype(bool)]
gee("switched ~ advice_correct * ai + init_conf + adv_conf + order_z + C(task_name)", cw, "M1 Crowdworkers: switching towards advice")
m2 = smf.glm("switched ~ advice_correct * ai + init_conf + adv_conf + order_z + C(task_instance_id)", cw, family=sm.families.Binomial()).fit(
    cov_type="cluster", cov_kwds={"groups": pd.factorize(cw.participant_id)[0]})
for term in [t for t in m2.params.index if not t.startswith("C(")]:
    models.append(dict(model="M2 Crowdworkers: logit with task-instance fixed effects, participant-clustered", term=term, log_odds=m2.params[term], se_robust=m2.bse[term],
                       p=m2.pvalues[term], odds_ratio=np.exp(m2.params[term]), or_ci_lo=np.exp(m2.conf_int().loc[term, 0]), or_ci_hi=np.exp(m2.conf_int().loc[term, 1]),
                       n_records=int(m2.nobs), participants=cw.participant_id.nunique()))
# Dermatologists: no switch towards incorrect advice occurred, so a logit is not identified (complete separation); report counts only
dz = dis[dis.expert.astype(bool)]
models.append(dict(model="M3 Dermatologists: not estimated (complete separation)", term="switches towards incorrect advice / eligible",
                   log_odds=np.nan, n_records=int((dz.advice_correct == 0).sum()), participants=dz.participant_id.nunique(),
                   p=np.nan, odds_ratio=np.nan, se_robust=float(dz[dz.advice_correct == 0].switched.sum())))
art = cw[cw.task_name == "art"].copy(); art["stated_acc"] = art.perceived_accuracy.astype(str)
gee("switched ~ advice_correct * C(stated_acc) + ai + init_conf + adv_conf", art, "M4 Art task: stated advice accuracy")
pd.DataFrame(models).to_csv(f"{OUT}/statistical-models.csv", index=False)

# Marginal switching probabilities and discrimination (cell means with participant bootstrap)
disc = []
for lab, s in [("Crowdworkers", cw), ("Dermatologists", dis[dis.expert.astype(bool)])]:
    for src in ["ai", "human", "both"]:
        ss = s if src == "both" else s[s.advice_source == src]
        def f(x): return x[x.advice_correct == 1].switched.mean() - x[x.advice_correct == 0].switched.mean()
        ids = ss.participant_id.unique()
        C = ss.assign(sc=ss.switched * ss.advice_correct, nc=ss.advice_correct, si=ss.switched * (1 - ss.advice_correct), ni=1 - ss.advice_correct).groupby("participant_id")[["sc", "nc", "si", "ni"]].sum().values.astype(float)
        Wb = rng.multinomial(len(C), np.ones(len(C)) / len(C), size=2000).astype(float); T = Wb @ C
        bs = T[:, 0] / T[:, 1] - T[:, 2] / T[:, 3]
        disc.append(dict(group=lab, source=src, p_switch_correct_advice=ss[ss.advice_correct == 1].switched.mean(),
                         n_correct_advice=int((ss.advice_correct == 1).sum()), p_switch_incorrect_advice=ss[ss.advice_correct == 0].switched.mean(),
                         n_incorrect_advice=int((ss.advice_correct == 0).sum()), discrimination=f(ss), ci_lo=np.percentile(bs, 2.5), ci_hi=np.percentile(bs, 97.5),
                         participants=len(ids)))
pd.DataFrame(disc).to_csv(f"{OUT}/discrimination.csv", index=False)

# Repeated interactions: switching by position in the survey
rep = cw.assign(block=pd.cut(cw.order_appearing_in_survey, [-1, 7, 15, 23, 31], labels=["1-8", "9-16", "17-24", "25-32"]))
rep.groupby(["block", "advice_correct"]).switched.agg(["mean", "size"]).reset_index().to_csv(f"{OUT}/switching-by-position.csv", index=False)

# 6. Confidence (slider distance from the midpoint, not a probability)
d["conf1"], d["conf2"] = d.response_1.abs(), d.response_2.abs()
bins = [0, .2, .4, .6, .8, 1.0001]; lab = ["0-0.2", "0.2-0.4", "0.4-0.6", "0.6-0.8", "0.8-1.0"]
cal = []
for grp_lab, s in [("Crowdworkers", d[d.crowd]), ("Dermatologists", d[d.expert])]:
    for stage, c, r in [("Initial", "conf1", "init"), ("Final", "conf2", "final")]:
        ss = s[s[r] != "neutral"]
        for k, x in ss.groupby(pd.cut(ss[c], bins, right=False, labels=lab)):
            cal.append(dict(group=grp_lab, stage=stage, confidence_bin=k, accuracy=(x[r] == "correct").mean(), records=len(x)))
pd.DataFrame(cal).to_csv(f"{OUT}/confidence-calibration.csv", index=False)
cc = []
for grp_lab, s in [("Crowdworkers", d[d.crowd]), ("Dermatologists", d[d.expert])]:
    for t_lab, mask in [("Corrected after correct advice", (s.init == "incorrect") & (s.adv == "correct") & (s.final == "correct")),
                        ("Abandoned correct answer after incorrect advice", (s.init == "correct") & (s.adv == "incorrect") & (s.final == "incorrect")),
                        ("Kept correct answer despite incorrect advice", (s.init == "correct") & (s.adv == "incorrect") & (s.final == "correct")),
                        ("Kept correct answer after correct advice", (s.init == "correct") & (s.adv == "correct") & (s.final == "correct")),
                        ("Incorrect, kept after incorrect advice", (s.init == "incorrect") & (s.adv == "incorrect") & (s.final == "incorrect"))]:
        x = s[mask]
        cc.append(dict(group=grp_lab, transition=t_lab, records=len(x), mean_initial_confidence=x.conf1.mean(), mean_final_confidence=x.conf2.mean(),
                       share_final_confidence_ge_0_6=(x.conf2 >= 0.6).mean()))
pd.DataFrame(cc).to_csv(f"{OUT}/confidence-by-transition.csv", index=False)
# Wrong final answers held with high confidence: share that were induced by incorrect advice
cw_all = d[d.crowd]; wrong_hi = cw_all[(cw_all.final == "incorrect") & (cw_all.conf2 >= 0.6)]
pd.DataFrame([dict(group="Crowdworkers", wrong_final_conf_ge_0_6=len(wrong_hi),
                   of_which_switched_from_correct_after_incorrect_advice=int(((wrong_hi.init == "correct") & (wrong_hi.adv == "incorrect")).sum()))]).to_csv(f"{OUT}/confident-wrong.csv", index=False)

# 7. Expertise within dermatologists: descriptive only (no switch towards incorrect advice occurred)
ex = dis[dis.expert.astype(bool)].copy(); ex["yoe"] = pd.to_numeric(ex.years_of_experience, errors="coerce")
ex["experience_band"] = pd.cut(ex.yoe, [-0.1, 5, 15, 40], labels=["0-5 years", "6-15 years", "16 or more years"])
ex.groupby(["experience_band", "advice_correct"], observed=True).agg(records=("switched", "size"), switches=("switched", "sum"), participants=("participant_id", "nunique")).reset_index().to_csv(f"{OUT}/expertise-experience-descriptive.csv", index=False)
print("Study II complete:", OUT)
