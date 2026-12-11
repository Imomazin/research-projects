"""Study III extensions for the final revision: re-verification register for mandatory entries, policy wording register,
20-day versus 60-day reconciliation, grouped-announcement sensitivity and the full-history (pre-June 2024) sensitivity.

Inputs: outputs/study3/lifecycle-event-register.csv and primary-events.csv (from study3_lifecycle.py) and
data/official-lifecycle-transcription-pre-june-2024.csv. The register describes notice periods; it does not assess
whether any provider complied with its own policy.
"""
import os
import numpy as np, pandas as pd
OUT = os.path.join(os.environ.get("OUT", "outputs"), "study3"); os.makedirs(OUT, exist_ok=True)
PRE = os.environ.get("PRE", "data/official-lifecycle-transcription-pre-june-2024.csv")
SEED = 20261211; rng = np.random.default_rng(SEED)
reg = pd.read_csv(f"{OUT}/lifecycle-event-register.csv", parse_dates=["announcement_or_notice_date", "scheduled_retirement_date"])
prim = pd.read_csv(f"{OUT}/primary-events.csv", parse_dates=["announcement_or_notice_date", "scheduled_retirement_date"])
assert len(prim) == 108, "primary population changed"

# ---------- policy wording register (retrieved 2026-12-11) ----------
pd.DataFrame([
    dict(provider="OpenAI", source="https://developers.openai.com/api/docs/deprecations.md (section: Model deprecation notice periods)",
         wording="Generally available models: 'At least 6 months'. Specialized variants and image generation models: at least 3 months. Preview models may be retired with much shorter notice (example given: 2 weeks). The minimum periods apply unless safety or compliance concerns require a faster timeline.",
         wording_status="'At least 6 months' quoted exactly; remainder rendered by the retrieval tool, not verbatim",
         date_policy_first_published="Not stated on the page; not established",
         use_in_paper="Descriptive benchmark only. The page does not classify individual entries or state whether the exception was invoked, so no entry is described as non-compliant."),
    dict(provider="Anthropic", source="https://platform.claude.com/docs/en/about-claude/model-deprecations.md (section: Notifications)",
         wording="For publicly released models, Anthropic gives at least 60 days' notice before retirement.",
         wording_status="Quoted exactly", date_policy_first_published="Not stated on the page; not established",
         use_in_paper="Descriptive benchmark only."),
]).to_csv(f"{OUT}/provider-policy-wording.csv", index=False)

# ---------- mandatory entries: transcription versus second retrieval ----------
def row(ids):
    x = reg[reg.model_identifiers.str.contains(ids, regex=False)]
    return x.iloc[0] if len(x) else None
checks = [
    ("Shortest primary notice (20 days)", "gpt-5.4-cyber", "2026-09-11", "2026-10-01", "Past deprecations: notice Sep 11, 2026; shutdown Oct 1, 2026; replacement 'the most capable cyber model available to you'"),
    ("92-day entry", "gpt-4o-2024-08-06", "2026-10-14", "2027-01-14", "Upcoming deprecations: GPT-4o (gpt-4o-2024-08-06, gpt-4o-2024-11-20); shutdown Jan 14, 2027; replacement gpt-6-luna; notice Oct 14, 2026"),
    ("92-day entry", "gpt-4o-mini-2024-07-18", "2026-10-14", "2027-01-14", "Upcoming deprecations: GPT-4o mini (gpt-4o-mini-2024-07-18); shutdown Jan 14, 2027; replacement gpt-6-luna; notice Oct 14, 2026"),
    ("92-day entry", "gpt-4.1-2025-04-14", "2026-10-14", "2027-01-14", "Upcoming deprecations: GPT-4.1 (gpt-4.1-2025-04-14); shutdown Jan 14, 2027; replacement gpt-6-luna; notice Oct 14, 2026"),
    ("92-day entry", "gpt-4.1-mini-2025-04-14", "2026-10-14", "2027-01-14", "Upcoming deprecations: GPT-4.1 mini (gpt-4.1-mini-2025-04-14); shutdown Jan 14, 2027; replacement gpt-6-luna; notice Oct 14, 2026"),
    ("Under 90 days", "gpt-5.5-cyber-preview", "2026-11-05", "2027-02-01", "Upcoming deprecations: shutdown Feb 1, 2027 (88 days)"),
    ("Under 90 days (alias)", "codex-mini-latest", "2025-11-17", "2026-02-12", "Past deprecations: shutdown Feb 12, 2026 (87 days)"),
    ("Longest notice", "babbage-002", "2025-09-26", "2026-09-28", "Past deprecations: notice 2025-09-26, shutdown 2026-09-28 (367 days)"),
    ("Anthropic entry (61 days)", "claude-sonnet-4-5-20250929", "2026-09-30", "2026-11-30", "2026-09-30 section: retirement November 30, 2026; replacement claude-sonnet-5-5; includes alias claude-sonnet-4-5"),
    ("Anthropic shortest and future retirement (60 days)", "claude-opus-4-5-20251101", "2026-11-23", "2027-01-22", "2026-11-23 section: retirement January 22, 2027; replacement claude-opus-5-5; includes alias claude-opus-4-5"),
    ("Anthropic longest (189 days)", "claude-3-opus-20240229", "2025-06-30", "2026-01-05", "2025-06-30 section: retirement January 5, 2026; replacement claude-opus-4-8"),
]
ver = []
for item, ids, a, s, src in checks:
    x = row(ids)
    ta = x.announcement_or_notice_date.date().isoformat() if x is not None else "not in transcription"
    ts = x.scheduled_retirement_date.date().isoformat() if x is not None else "not in transcription"
    ver.append(dict(item=item, entry=ids, transcribed_notice=ta, transcribed_retirement=ts, second_retrieval_notice=a, second_retrieval_retirement=s,
                    days=(pd.Timestamp(s) - pd.Timestamp(a)).days, agrees=(ta == a and ts == s), second_retrieval_text=src))
pre = pd.read_csv(PRE, parse_dates=["announcement_or_notice_date", "scheduled_retirement_date"])
ver.append(dict(item="Coverage gap found on re-verification", entry="OpenAI entries with notice before 2024-06-06", transcribed_notice="not in transcription",
                transcribed_retirement="", second_retrieval_notice="2022-06-03 to 2023-11-06", second_retrieval_retirement="", days=np.nan, agrees=False,
                second_retrieval_text=f"{len(pre)} rows ({int((pre.row_kind == 'model').sum())} model rows) in Past deprecations; shortest model notice 3 days (Codex models, notice Mar 20, 2023, shutdown Mar 23, 2023)"))
ver.append(dict(item="Feature withdrawals under 90 days (excluded from model analysis)", entry="EU data residency with fast or priority tier; OpenAI-Beta assistants=v1; fine-tuning training on babbage-002 and davinci-002",
                transcribed_notice="partly transcribed", transcribed_retirement="", second_retrieval_notice="", second_retrieval_retirement="", days=np.nan, agrees=np.nan,
                second_retrieval_text="Second retrieval lists 54, 77 and 60 days respectively; features and endpoints are outside the model population"))
pd.DataFrame(ver).to_csv(f"{OUT}/official-source-reverification.csv", index=False)

# ---------- 20 days versus 60 days ----------
pd.DataFrame([
    dict(figure="20 days", what_it_is="Shortest primary notice in the OpenAI and Anthropic window from June 2024 (gpt-5.4-cyber, a specialised cyber model)",
         population="108 primary model entries announced 2024-06-06 to 2026-12-01", relation_to_policy="Below OpenAI's currently stated three-month minimum for specialised variants; the page states an exception for safety or compliance concerns and does not say whether it applied"),
    dict(figure="60 days", what_it_is="Anthropic's stated minimum notice for publicly released models, and the shortest Anthropic notice observed",
         population="16 Anthropic entries", relation_to_policy="Every Anthropic entry is at or above 60 days"),
    dict(figure="3 days", what_it_is="Shortest OpenAI model notice in the full page history (Codex models, March 2023)",
         population="Pre-June 2024 rows found on re-verification", relation_to_policy="Before the present policy wording; date of the policy wording not established"),
]).to_csv(f"{OUT}/notice-figure-reconciliation.csv", index=False)

# ---------- grouped-announcement sensitivity ----------
p = prim.copy(); p["batch"] = p.provider + " " + p.announcement_or_notice_date.dt.date.astype(str)
bt = p.groupby("batch").agg(provider=("provider", "first"), entries=("notice_days", "size"), median_days=("notice_days", "median"),
                            min_days=("notice_days", "min"), max_days=("notice_days", "max")).reset_index()
bt.to_csv(f"{OUT}/announcement-batches.csv", index=False)
w = 1 / p.groupby("batch").notice_days.transform("size")
def wmedian(v, wt):
    o = np.argsort(v); v, wt = np.asarray(v)[o], np.asarray(wt)[o]; c = np.cumsum(wt) / wt.sum(); return v[np.searchsorted(c, 0.5)]
batches = bt.batch.values; bidx = {b: np.where(p.batch.values == b)[0] for b in batches}; bm = []
for _ in range(2000):
    dr = rng.choice(batches, len(batches)); ix = np.concatenate([bidx[b] for b in dr]); bm.append(np.median(p.notice_days.values[ix]))
gs = [dict(analysis="Entry level (main)", units=len(p), median_days=p.notice_days.median(), share_under_90=(p.notice_days < 90).mean(),
           note="108 entries treated as separate events"),
      dict(analysis="Announcement batches: median of batch medians", units=len(bt), median_days=bt.median_days.median(),
           share_under_90=(bt.min_days < 90).mean(), note="share_under_90 = share of announcements containing any entry under 90 days"),
      dict(analysis="Entries weighted by 1 / batch size", units=len(p), median_days=wmedian(p.notice_days.values, w.values),
           share_under_90=float((w * (p.notice_days < 90)).sum() / w.sum()), note="each announcement carries equal total weight"),
      dict(analysis="Entry-level median with announcement-cluster bootstrap 95% interval", units=len(bt), median_days=p.notice_days.median(),
           share_under_90=np.nan, note=f"interval {np.percentile(bm, 2.5):.0f} to {np.percentile(bm, 97.5):.0f} days (B=2000, batches resampled)")]
for prov in ["OpenAI", "Anthropic"]:
    b = bt[bt.provider == prov]; gs.append(dict(analysis=f"Announcement batches, {prov}", units=len(b), median_days=b.median_days.median(),
                                                 share_under_90=(b.min_days < 90).mean(), note=""))
pd.DataFrame(gs).to_csv(f"{OUT}/grouped-announcement-sensitivity.csv", index=False)

# ---------- full-history sensitivity (adds pre-June 2024 OpenAI model rows) ----------
pm = pre[pre.row_kind == "model"].copy(); pm["notice_days"] = (pm.scheduled_retirement_date - pm.announcement_or_notice_date).dt.days
full = pd.concat([prim[["provider", "model_identifiers", "announcement_or_notice_date", "notice_days"]],
                  pm[["provider", "model_identifiers", "announcement_or_notice_date", "notice_days"]]], ignore_index=True)
fb = full.assign(batch=full.provider + " " + full.announcement_or_notice_date.dt.date.astype(str)).groupby("batch").notice_days.median()
pd.DataFrame([dict(population="Primary window (June 2024 to December 2026)", entries=len(prim), median_days=prim.notice_days.median(), min_days=prim.notice_days.min(),
                   share_under_90=(prim.notice_days < 90).mean(), announcements=prim.announcement_or_notice_date.nunique()),
              dict(population="Full OpenAI history plus Anthropic", entries=len(full), median_days=full.notice_days.median(), min_days=full.notice_days.min(),
                   share_under_90=(full.notice_days < 90).mean(), announcements=len(fb)),
              dict(population="Full history, announcement-batch medians", entries=len(fb), median_days=fb.median(), min_days=fb.min(),
                   share_under_90=(fb < 90).mean(), announcements=len(fb))]).to_csv(f"{OUT}/full-history-sensitivity.csv", index=False)
print("Study III extensions complete")
