"""Study II extensions for the final revision: sample reconciliation, assignment mechanism, unconditional (intention-to-
treat) contrasts of the randomised advice label, transition register with neutral-response sensitivity, marginal effects
of the label on adoption of correct and incorrect advice, dermatologist zero-event bounds and confidence verification.

Input: ORIGINAL (kailas-v/human-ai-interactions at commit 24881cc7586180a9c9742a7dd838aea97d008235, MIT licence).
No reidentification is attempted. Seeds fixed below.
"""
import os, warnings
import numpy as np, pandas as pd
import statsmodels.api as sm, statsmodels.formula.api as smf
from scipy import stats
warnings.filterwarnings("ignore")
W = os.path.expandvars("$CS_WORKDIR/.cache")
ORIGINAL = os.environ.get("ORIGINAL", f"{W}/haiid-original/haiid_dataset.csv")
OUT = os.path.join(os.environ.get("OUT", "outputs"), "study2"); os.makedirs(OUT, exist_ok=True)
SEED = 20261211; rng = np.random.default_rng(SEED); B = 2000

d = pd.read_csv(ORIGINAL, dtype={"job_title": str, "years_of_experience": str})
assert len(d) == 35670 and d.participant_id.nunique() == 1125, "HAIID sample changed"
def sgn(x): return np.where(x > 0, "correct", np.where(x < 0, "incorrect", "neutral"))
d["init"], d["adv"], d["final"] = sgn(d.response_1), sgn(d.advice), sgn(d.response_2)
d["expert"] = d.task_name.eq("dermatology"); d["ai"] = (d.advice_source == "ai").astype(int)
d["conf1"], d["conf2"] = d.response_1.abs(), d.response_2.abs()

# ---------- 1. sample reconciliation ----------
rec = [("Records in source file", len(d), "haiid_dataset.csv"), ("Unique participants", d.participant_id.nunique(), ""),
       ("Records with a missing response", int(d[["response_1", "response_2", "advice"]].isna().any(axis=1).sum()), "none removed")]
for grp, s in [("Crowdworkers", d[~d.expert]), ("Dermatologists", d[d.expert])]:
    for src in ["ai", "human"]:
        x = s[s.advice_source == src]
        rec.append((f"{grp}, {src}-labelled: participants / records", f"{x.participant_id.nunique()} / {len(x)}", ""))
src_per_p = d.groupby("participant_id").advice_source.nunique()
rec.append(("Participants seeing more than one advice label", int((src_per_p > 1).sum()), "label is a between-participant assignment"))
rec.append(("Records with initial response exactly 0", int((d.response_1 == 0).sum()), "neutral initial"))
rec.append(("Records with final response exactly 0", int((d.response_2 == 0).sum()), "neutral final"))
rec.append(("Records with advice exactly 0", int((d.advice == 0).sum()), "neutral advice"))
rec.append(("Records involving any neutral value", int(((d.init == "neutral") | (d.adv == "neutral") | (d.final == "neutral")).sum()), "transition category 9"))
pd.DataFrame(rec, columns=["Item", "Value", "Note"]).to_csv(f"{OUT}/sample-reconciliation.csv", index=False)

# ---------- 2. assignment mechanism (from the source paper; see workbook for citations) ----------
pd.DataFrame([
    ("Unit of assignment", "Participant", "Participants were randomly assigned to a human-advice group or an AI-advice group (Vodrahalli et al., 2022)"),
    ("Timing of label disclosure", "Before the first task", "The advice source is described in the instructions shown before the example tasks"),
    ("Order within each task", "Initial response, then advice, then final response", "Response 1 is given before advice is displayed"),
    ("Advice content", "Identical across labels", "Advice derived from earlier unaided labellers, randomly perturbed; stated accuracy 80% in main experiments"),
    ("Implication", "Initial correctness is a post-assignment variable", "Conditioning on initial correctness can bias label contrasts unless the label left initial responses unchanged; unconditional contrasts reported"),
], columns=["Element", "Finding", "Basis"]).to_csv(f"{OUT}/assignment-mechanism.csv", index=False)

# ---------- 3. unconditional randomised contrasts (AI label minus human label) ----------
d["acc1"] = (d.init == "correct").astype(float); d["acc2"] = (d.final == "correct").astype(float); d["dacc"] = d.acc2 - d.acc1
d["follows_advice_final"] = ((d.final == d.adv) & (d.adv != "neutral")).astype(float)
d["moved_towards_advice"] = (np.sign(d.advice - d.response_1) * (d.response_2 - d.response_1) > 0).astype(float)
d["beneficial"] = ((d.init == "incorrect") & (d.adv == "correct") & (d.final == "correct")).astype(float)
d["harmful"] = ((d.init == "correct") & (d.adv == "incorrect") & (d.final == "incorrect")).astype(float)
d["neutral_any"] = ((d.init == "neutral") | (d.adv == "neutral") | (d.final == "neutral")).astype(float)
d["dconf"] = d.conf2 - d.conf1
OUTC = [("acc1", "Initial accuracy"), ("acc2", "Final accuracy"), ("dacc", "Change in accuracy"),
        ("follows_advice_final", "Final answer on the advice side"), ("moved_towards_advice", "Response moved towards the advice"),
        ("beneficial", "Beneficial transition (incorrect to correct after correct advice), all records"),
        ("harmful", "Harmful transition (correct to incorrect after incorrect advice), all records"),
        ("neutral_any", "Record involves a neutral value"), ("conf1", "Initial confidence"), ("conf2", "Final confidence"), ("dconf", "Change in confidence")]
itt = []
for grp, s in [("Crowdworkers", d[~d.expert]), ("Dermatologists", d[d.expert])]:
    s = s.copy(); s["pidc"] = pd.factorize(s.participant_id)[0]
    pm = s.groupby(["participant_id", "ai", "task_name", "perceived_accuracy"])[[c for c, _ in OUTC]].mean().reset_index()
    for c, lab in OUTC:
        # interaction-weighted: record-level OLS, participant-clustered, task and stated-accuracy adjusted
        ctl = " + C(task_name) + C(perceived_accuracy)" if grp == "Crowdworkers" else ""
        mi = smf.ols(f"{c} ~ ai{ctl}", s).fit(cov_type="cluster", cov_kwds={"groups": s.pidc})
        mp = smf.ols(f"{c} ~ ai{ctl}", pm).fit(cov_type="HC2")
        for wt, m, n in [("interaction-weighted", mi, len(s)), ("participant-weighted", mp, len(pm))]:
            itt.append(dict(group=grp, outcome=lab, weighting=wt, mean_ai=(s if wt.startswith("i") else pm).loc[lambda x: x.ai == 1, c].mean(),
                            mean_human=(s if wt.startswith("i") else pm).loc[lambda x: x.ai == 0, c].mean(), adjusted_difference=m.params["ai"],
                            ci_lo=m.conf_int().loc["ai", 0], ci_hi=m.conf_int().loc["ai", 1], p=m.pvalues["ai"], units=n,
                            participants=s.participant_id.nunique()))
pd.DataFrame(itt).to_csv(f"{OUT}/itt-label-contrasts.csv", index=False)

# ---------- 4. transition register by label and neutral-response sensitivity ----------
labels = {("correct", "correct", "correct"): "1", ("incorrect", "correct", "correct"): "2", ("correct", "incorrect", "correct"): "3",
          ("correct", "incorrect", "incorrect"): "4", ("incorrect", "correct", "incorrect"): "5", ("incorrect", "incorrect", "incorrect"): "6",
          ("correct", "correct", "incorrect"): "7", ("incorrect", "incorrect", "correct"): "8"}
d["cat"] = [labels.get(k, "9") for k in zip(d.init, d.adv, d.final)]
reg = d.assign(group=np.where(d.expert, "Dermatologists", "Crowdworkers")).groupby(["group", "advice_source", "cat"]).size().unstack("cat", fill_value=0)
reg["total"] = reg.sum(axis=1); assert reg.total.sum() == len(d)
reg.reset_index().to_csv(f"{OUT}/transition-register-by-label.csv", index=False)
sens = []
cw = d[~d.expert]
for rule, f in [("Main: neutral final counted in the denominator as not adopted", lambda s: s),
                ("Records with a neutral final response excluded", lambda s: s[s.final != "neutral"]),
                ("Neutral final counted as following the advice (upper bound)", lambda s: s.assign(final=np.where(s.final == "neutral", s.adv, s.final))),
                ("Neutral final counted as rejecting the advice (lower bound)", lambda s: s.assign(final=np.where(s.final == "neutral", s.init, s.final))),
                ("Neutral initial responses re-signed by final-response side (eligibility widened)", lambda s: s.assign(init=np.where(s.init == "neutral", np.where(s.adv == "correct", "incorrect", "correct"), s.init)))]:
    for src in ["all", "ai", "human"]:
        s = f(cw if src == "all" else cw[cw.advice_source == src])
        ib = (s.init == "incorrect") & (s.adv == "correct"); hm = (s.init == "correct") & (s.adv == "incorrect")
        sens.append(dict(rule=rule, label=src, eligible_correction=int(ib.sum()), corrected=int((ib & (s.final == "correct")).sum()),
                         beneficial_acceptance=(s.final[ib] == "correct").mean(), eligible_harm=int(hm.sum()),
                         abandoned=int((hm & (s.final == "incorrect")).sum()), harmful_acceptance=(s.final[hm] == "incorrect").mean()))
pd.DataFrame(sens).to_csv(f"{OUT}/neutral-response-sensitivity.csv", index=False)

# ---------- 5. marginal effects of the label on adoption of correct and incorrect advice ----------
dis = cw[(cw.init != "neutral") & (cw.adv != "neutral") & (cw.init != cw.adv)].copy()
dis["switched"] = (dis.final == dis.adv).astype(int); dis["advice_correct"] = (dis.adv == "correct").astype(int)
dis["init_conf"] = dis.conf1; dis["adv_conf"] = dis.advice.abs(); dis["order_z"] = (dis.order_appearing_in_survey - 16) / 10
CNT = dis.assign(sc=dis.switched * dis.advice_correct, nc=dis.advice_correct, si=dis.switched * (1 - dis.advice_correct), ni=1 - dis.advice_correct
              ).groupby(["participant_id", "ai"])[["sc", "nc", "si", "ni"]].sum().reset_index()
CA, CH = CNT[CNT.ai == 1][["sc", "nc", "si", "ni"]].values.astype(float), CNT[CNT.ai == 0][["sc", "nc", "si", "ni"]].values.astype(float)
def cell(T): return T[..., 0] / T[..., 1], T[..., 2] / T[..., 3]
pa_c, pa_i = cell(CA.sum(0)); ph_c, ph_i = cell(CH.sum(0))
WA = rng.multinomial(len(CA), np.ones(len(CA)) / len(CA), size=B) @ CA; WH = rng.multinomial(len(CH), np.ones(len(CH)) / len(CH), size=B) @ CH
ba_c, ba_i = cell(WA); bh_c, bh_i = cell(WH)
me = []
for lab, est, bd in [("AI minus human label: adoption of correct advice (percentage points)", pa_c - ph_c, ba_c - bh_c),
                     ("AI minus human label: adoption of incorrect advice (percentage points)", pa_i - ph_i, ba_i - bh_i),
                     ("Difference between the two label effects (correct minus incorrect)", (pa_c - ph_c) - (pa_i - ph_i), (ba_c - bh_c) - (ba_i - bh_i)),
                     ("Ratio of label effects (incorrect over correct)", (pa_i - ph_i) / (pa_c - ph_c), (ba_i - bh_i) / (ba_c - bh_c))]:
    me.append(dict(quantity=lab, scale="probability (cell means)", estimate=est, ci_lo=np.percentile(bd, 2.5), ci_hi=np.percentile(bd, 97.5),
                   method="participant bootstrap within label group, B=2000"))
# model-based average marginal effects (logit with task effects and covariates), participant cluster bootstrap
form = "switched ~ advice_correct * ai + init_conf + adv_conf + order_z + C(task_name)"
def ame(data):
    m = smf.glm(form, data, family=sm.families.Binomial()).fit()
    out = []
    for ac in [1, 0]:
        x1, x0 = data.assign(ai=1, advice_correct=ac), data.assign(ai=0, advice_correct=ac)
        out.append((m.predict(x1) - m.predict(x0)).mean())
    return out[0], out[1], m.params["advice_correct:ai"]
e_c, e_i, inter = ame(dis)
pids = dis.participant_id.unique(); grp = {p: g for p, g in dis.groupby("participant_id")}; bb = []
r2 = np.random.default_rng(SEED + 1)
for _ in range(300):
    samp = pd.concat([grp[p] for p in r2.choice(pids, len(pids))], ignore_index=True); bb.append(ame(samp))
bb = np.array(bb)
for lab, est, col in [("AME of AI label when advice is correct", e_c, bb[:, 0]), ("AME of AI label when advice is incorrect", e_i, bb[:, 1]),
                      ("Difference in AMEs (correct minus incorrect)", e_c - e_i, bb[:, 0] - bb[:, 1])]:
    me.append(dict(quantity=lab, scale="probability (logit average marginal effect)", estimate=est, ci_lo=np.percentile(col, 2.5),
                   ci_hi=np.percentile(col, 97.5), method="participant cluster bootstrap, B=300"))
me.append(dict(quantity="Interaction (advice correct x AI label)", scale="odds ratio", estimate=np.exp(inter), ci_lo=np.exp(np.percentile(bb[:, 2], 2.5)),
               ci_hi=np.exp(np.percentile(bb[:, 2], 97.5)), method="participant cluster bootstrap, B=300"))
for nm, v in [("p_switch_correct_ai", pa_c), ("p_switch_correct_human", ph_c), ("p_switch_incorrect_ai", pa_i), ("p_switch_incorrect_human", ph_i)]:
    me.append(dict(quantity=nm, scale="probability (cell mean)", estimate=v, ci_lo=np.nan, ci_hi=np.nan, method="disagreement records"))
me.append(dict(quantity="Disagreement records / participants", scale="count", estimate=len(dis), ci_lo=np.nan, ci_hi=np.nan, method=f"{dis.participant_id.nunique()} participants"))
pd.DataFrame(me).to_csv(f"{OUT}/label-marginal-effects.csv", index=False)

# ---------- 6. dermatologist zero-event bounds ----------
dz = d[d.expert & (d.init == "correct") & (d.adv == "incorrect")]
k = int((dz.final == "incorrect").sum()); n = len(dz); P = dz.participant_id.nunique()
per_p = dz.groupby("participant_id").size()
hm_cw = cw[(cw.init == "correct") & (cw.adv == "incorrect")].assign(y=lambda x: (x.final == "incorrect").astype(float))
an = smf.ols("y ~ C(participant_id)", hm_cw).fit(); m0 = hm_cw.groupby("participant_id").size().mean()
icc_cw = max(0.0, (an.mse_model - an.mse_resid) / (an.mse_model + (m0 - 1) * an.mse_resid))
zb = [dict(bound="Observed", value=k / n, assumption=f"{k} of {n} eligible records; {P} dermatologists contributed eligible records (median {int(per_p.median())} each)"),
      dict(bound="Rule of three (record level)", value=3 / n, assumption="records independent"),
      dict(bound="Exact one-sided 95% upper bound (record level)", value=1 - 0.05 ** (1 / n), assumption="records independent, binomial"),
      dict(bound="Exact one-sided 95% upper bound (participant level)", value=1 - 0.05 ** (1 / P), assumption="each dermatologist one independent unit; bounds the share who would ever abandon"),
      dict(bound="Design-effect adjusted upper bound", value=1 - 0.05 ** (1 / (n / (1 + (n / P - 1) * icc_cw))),
           assumption=f"intra-participant correlation assumed equal to the crowdworker estimate ({icc_cw:.3f}); effective n {n / (1 + (n / P - 1) * icc_cw):.0f}"),
      dict(bound="Crowdworker comparison rate", value=hm_cw.y.mean(), assumption=f"{int(hm_cw.y.sum())} of {len(hm_cw)} eligible crowdworker records")]
pd.DataFrame(zb).to_csv(f"{OUT}/dermatologist-zero-event-bounds.csv", index=False)

# ---------- 7. confidence verification ----------
wrong_hi = cw[(cw.final == "incorrect") & (cw.conf2 >= 0.6)]
pd.DataFrame([dict(item="Crowdworker records with incorrect final answer and final confidence at least 0.6", value=len(wrong_hi)),
              dict(item="of which correct initially and switched after incorrect advice (category 4)", value=int(((wrong_hi.init == "correct") & (wrong_hi.adv == "incorrect")).sum())),
              dict(item="of which incorrect initially and kept after incorrect advice (category 6)", value=int(((wrong_hi.init == "incorrect") & (wrong_hi.adv == "incorrect")).sum())),
              dict(item="of which incorrect initially and kept despite correct advice (category 5)", value=int(((wrong_hi.init == "incorrect") & (wrong_hi.adv == "correct")).sum())),
              dict(item="of which other (neutral involvement or category 7)", value=int(len(wrong_hi) - ((wrong_hi.init != "neutral") & (wrong_hi.adv != "neutral") & ~((wrong_hi.init == "correct") & (wrong_hi.adv == "correct"))).sum())),
              dict(item="Confidence measure", value="absolute slider distance from midpoint (0 to 1); not a calibrated probability")]
             ).to_csv(f"{OUT}/confidence-verification.csv", index=False)
print("Study II extensions complete")
