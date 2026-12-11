"""Study III. Documented withdrawal of commercially supplied AI models.

Primary source: official provider deprecation pages (OpenAI, Anthropic, Mistral, Cohere), transcribed on 11 December 2026
into data/official-lifecycle-transcription.csv. Secondary: the ai-model-watch and modelradar catalogues, used only to test
catalogue agreement with the official record. A row is one official deprecation entry (a model and its aliases).
"""
import os, re
import numpy as np, pandas as pd, yaml
OUT = os.path.join(os.environ.get("OUT", "outputs"), "study3"); os.makedirs(OUT, exist_ok=True)
REG = os.environ.get("REG", "data/official-lifecycle-transcription.csv")
RAW = os.environ.get("RAW", "/home/claude/src/research-projects/Strategy & Leadership/SSI - Strategic Intelligence Sovereignty/02 - Raw Datasets")
ASOF = pd.Timestamp("2026-12-11")

r = pd.read_csv(REG)
for c in ["announcement_or_notice_date", "deprecation_date", "scheduled_retirement_date"]:
    r[c] = pd.to_datetime(r[c], errors="coerce")
SPECIAL = r"audio|tts|transcribe|realtime|live|whisper|image|dall-e|sora|embed|moderation|ocr|voxtral|rerank|cyber|search|computer-use|deep-research|codex|codestral|devstral|leanstral|aya"
def classify(x):
    ids = x.model_identifiers.lower()
    if x.row_kind != "model": return x.row_kind
    if "preview" in ids or "-exp" in ids or "labs-" in ids: return "preview or experimental"
    if re.search(r"-latest\b", ids) and ";" not in ids: return "alias"
    if re.search(SPECIAL, ids): return "specialised model"
    return "general-purpose model"
r["event_class"] = r.apply(classify, axis=1)
r["notice_basis"] = np.where(r.announcement_or_notice_date.notna(), "announcement to scheduled retirement",
                     np.where(r.deprecation_date.notna(), "deprecation date to scheduled retirement", "none"))
start = r.announcement_or_notice_date.fillna(r.deprecation_date)
r["notice_days"] = (r.scheduled_retirement_date - start).dt.days
r["retirement_status"] = np.where(r.scheduled_retirement_date.isna(), "retirement date not set",
                          np.where(r.scheduled_retirement_date <= ASOF, "scheduled date passed (actual cut-off not observed)", "scheduled, future"))
r["replacement_named"] = ~r.replacement.str.contains("no one-to-one|none listed|not listed|guide", case=False, na=True)
def inclusion(x):
    if x.provider == "Cohere": return "Excluded: announcement and shutdown dates coincide or are missing in three of five entries"
    if x.row_kind != "model": return "Excluded from model analysis: feature, endpoint or fine-tuned model"
    if pd.isna(x.notice_days): return "Excluded: no announcement or retirement date"
    if x.notice_basis.startswith("deprecation"): return "Secondary: Mistral publishes deprecation, not announcement, dates"
    return "Primary"
r["inclusion"] = r.apply(inclusion, axis=1)
r["verification_status"] = "Official provider page, machine-transcribed on 2026-12-11; OpenAI and Anthropic mandatory entries re-checked against a second retrieval (see official-source-reverification.csv); not re-read by a second person"
r.to_csv(f"{OUT}/lifecycle-event-register.csv", index=False)

# Policy minimums stated on the same pages
def meets(x):
    if x.provider == "OpenAI":
        if x.event_class == "preview or experimental": return np.nan
        months = 3 if x.event_class in ("specialised model",) or "image" in x.model_identifiers else 6
        return x.scheduled_retirement_date >= x.announcement_or_notice_date + pd.DateOffset(months=months)
    if x.provider == "Anthropic": return x.notice_days >= 60
    return np.nan
prim = r[r.inclusion == "Primary"].copy(); prim["at_or_above_current_stated_minimum_inferred_class"] = prim.apply(meets, axis=1)
def summ(df, by):
    g = df.groupby(by) if by else [("All", df)]
    rows = []
    for k, s in g:
        d = s.notice_days
        rows.append(dict(group=k if isinstance(k, str) else " / ".join(map(str, k)), entries=len(s), median_days=d.median(), q1=d.quantile(.25), q3=d.quantile(.75),
                         min_days=d.min(), max_days=d.max(), share_under_90=(d < 90).mean(), share_180_plus=(d >= 180).mean(),
                         replacement_named=s.replacement_named.mean(),
                         at_or_above_current_stated_minimum_inferred_class=pd.to_numeric(s.get("at_or_above_current_stated_minimum_inferred_class"), errors="coerce").mean() if "at_or_above_current_stated_minimum_inferred_class" in s else np.nan))
    return pd.DataFrame(rows)
tabs = [summ(prim, None).assign(population="Primary (OpenAI and Anthropic)"),
        summ(prim, "provider").assign(population="Primary by provider"),
        summ(prim, ["provider", "event_class"]).assign(population="Primary by provider and event class"),
        summ(r[r.inclusion.str.startswith("Secondary")], None).assign(population="Secondary (Mistral, deprecation-date basis)"),
        summ(r[r.inclusion.str.startswith("Secondary")], "event_class").assign(population="Secondary by event class")]
# Sensitivity: exclude previews; exclude scheduled future retirements; one row per announcement batch
sens = [("Excluding previews and aliases", prim[~prim.event_class.isin(["preview or experimental", "alias"])]),
        ("Retirement date already passed", prim[prim.retirement_status.str.startswith("scheduled date passed")]),
        ("One row per provider-announcement-retirement batch", prim.drop_duplicates(["provider", "announcement_or_notice_date", "scheduled_retirement_date"]))]
for lab, s in sens:
    tabs.append(summ(s, None).assign(population="Sensitivity: " + lab))
summary = pd.concat(tabs, ignore_index=True); summary.to_csv(f"{OUT}/notice-window-summary.csv", index=False)
prim.to_csv(f"{OUT}/primary-events.csv", index=False)

# Catalogue agreement with the official record
mw = pd.read_csv(f"{RAW}/ai-model-watch.csv")
mr = pd.DataFrame(yaml.safe_load(open(f"{RAW}/modelradar-models.yaml"))["models"])
idmap = {}
for i, x in r.iterrows():
    for t in [s.strip().lower() for s in x.model_identifiers.split(";")]: idmap[t] = i
agree = []
for name, cat, idcol in [("ai-model-watch", mw, "api_string"), ("modelradar", mr, "api_id")]:
    c = cat.copy(); c["dep"] = pd.to_datetime(c.deprecated_on, errors="coerce"); c["ret"] = pd.to_datetime(c.retires_on, errors="coerce")
    c = c[c.dep.notna() & c.ret.notna()]
    for _, x in c.iterrows():
        key = str(x[idcol]).lower().split("/")[-1]
        i = idmap.get(key)
        if i is None:
            agree.append(dict(catalogue=name, model=key, provider=x.provider, matched=False)); continue
        o = r.loc[i]; ostart = o.announcement_or_notice_date if pd.notna(o.announcement_or_notice_date) else o.deprecation_date
        agree.append(dict(catalogue=name, model=key, provider=x.provider, matched=True, catalogue_deprecated=x.dep.date(), official_start=ostart.date() if pd.notna(ostart) else None,
                          catalogue_retires=x.ret.date(), official_retirement=o.scheduled_retirement_date.date() if pd.notna(o.scheduled_retirement_date) else None,
                          start_agrees=pd.notna(ostart) and x.dep == ostart, retirement_agrees=x.ret == o.scheduled_retirement_date))
agree = pd.DataFrame(agree); agree.to_csv(f"{OUT}/catalogue-agreement.csv", index=False)
ag = agree.groupby("catalogue").agg(records=("matched", "size"), matched=("matched", "sum"),
                                    start_agrees=("start_agrees", lambda s: s.fillna(False).astype(bool).sum()), retirement_agrees=("retirement_agrees", lambda s: s.fillna(False).astype(bool).sum())).reset_index()
ag.to_csv(f"{OUT}/catalogue-agreement-summary.csv", index=False)
print(summary.head(12).to_string()); print(ag.to_string())
