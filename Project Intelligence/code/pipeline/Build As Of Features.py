"""Post-protocol sensitivity (29 November 2026): point-in-time availability audit and a
strict as-of feature specification.

Strict rule: a predictor enters only if its value at decision date D can be reconstructed
from records dated on or before D. Evaluation-time classifications (region, practice group,
lending group, FCS status), current commitment amounts and the single 2026 WGI vintage are
excluded. Commitment is rebuilt as of D from monthly IBRD and IDA statements. Projects whose
original closing date comes from an ISR disclosed after D are excluded.

Outputs: datasets/processed/Features Strict D1.csv, Features Strict D2.csv;
results/strict/Availability Audit.csv; results/strict/Audit Evidence.json.
Run: python "code/pipeline/Build As Of Features.py"
"""
import json
from pathlib import Path
import numpy as np, pandas as pd

P = Path(__file__).resolve().parents[2]
I, PR, OUT = P / "datasets" / "interim", P / "datasets" / "processed", P / "results" / "strict"
OUT.mkdir(parents=True, exist_ok=True)

def main():
    m = pd.read_csv(I / "Project Master.csv", parse_dates=["approval_date", "closing_date_current", "original_closing"], low_memory=False)
    pan = pd.read_csv(I / "ISR Panel.csv.gz", parse_dates=["report_date"], low_memory=False)
    pan["archived_date"] = pd.to_datetime(pan.archived_date, errors="coerce")
    fin = pd.read_csv(I / "Finance Snapshots.csv.gz", parse_dates=["snapshot_date"])
    ieg = pd.read_csv(P / "datasets" / "raw" / "IEG Project Ratings" / "IEG Project Performance Ratings.csv", encoding="utf-8-sig")
    ev = {}
    # ISR timestamps
    both = pan.dropna(subset=["archived_date", "report_date"])
    lag = (both.report_date - both.archived_date).dt.days
    ev["isr_disclosure_minus_archive_days"] = {"n": int(len(lag)), "median": float(lag.median()), "share_negative": float((lag < 0).mean()),
                                               "share_over_365": float((lag > 365).mean())}
    # source ISR of the original closing date
    oc = pan.dropna(subset=["original_closing_date"]).sort_values(["project_id", "seq_no"]).groupby("project_id").head(1)
    oc = oc.set_index("project_id")[["report_date", "original_closing_date"]].rename(columns={"report_date": "oc_source_date"})
    vals = pan.dropna(subset=["original_closing_date"]).groupby("project_id").original_closing_date.nunique()
    ev["original_closing_date_values_per_project"] = {"projects": int(len(vals)), "share_single_value": float((vals == 1).mean())}
    # evaluation-time classifications
    first = ieg[ieg["Evaluation Type"].isin(["ICRR", "EVM", "PCR"])]
    for col in ["WB Region", "Country / Economy FCS Status", "Country / Economy Lending Group", "Practice Group"]:
        g = first.groupby("Country / Economy")[col].nunique()
        ev[f"{col}: countries with more than one value"] = [int((g > 1).sum()), int(len(g))]
    early = first[first["Approval FY"] <= 2014]
    ev["approvals FY2011-2014 labelled with post-2020 region names"] = int(early[early["Approval FY"] >= 2011]["WB Region"].isin(
        ["Western and Central Africa", "Eastern and Southern Africa", "Middle East, North Africa, Afghanistan, and Pakistan"]).sum())
    ev["approvals FY2011-2013 labelled practice group Digital"] = int(first[(first["Approval FY"] >= 2011) & (first["Approval FY"] <= 2013)]["Practice Group"].eq("Digital").sum())
    ev["IEG dataset as-of date"] = str(first["As of Date"].iloc[0])

    rows = []
    for dp in ["D1", "D2"]:
        F = pd.read_csv(PR / f"Features {dp}.csv", parse_dates=["decision_date"])
        F = F.merge(oc, left_on="project_id", right_index=True, how="left")
        n0 = len(F); late_oc = F.oc_source_date > F.decision_date
        ev[f"{dp}: projects whose original closing date source ISR was disclosed after D"] = int(late_oc.sum())
        F = F[~late_oc & F.oc_source_date.notna()].copy()
        # commitment as of D from monthly statements
        fg = fin.sort_values("snapshot_date")
        asof = pd.merge_asof(F.sort_values("decision_date")[["project_id", "decision_date"]], fg.rename(columns={"snapshot_date": "decision_date"})[["project_id", "decision_date", "original", "cancelled"]],
                             on="decision_date", by="project_id", direction="backward")
        F = F.merge(asof[["project_id", "original", "cancelled"]], on="project_id", how="left")
        F["log_commitment_asof"] = np.log1p((F.original - F.cancelled).clip(lower=0))
        cur = F.log_commitment; ok = F.log_commitment_asof.notna() & cur.notna() & (F.original > 0)
        ratio = np.expm1(cur[ok]) / np.expm1(F.log_commitment_asof[ok]).replace(0, np.nan)
        ev[f"{dp}: current commitment relative to as-of net commitment"] = {"n": int(ok.sum()), "median_ratio": float(ratio.median()),
                                                                           "share_differs_more_than_10pct": float(((ratio - 1).abs() > 0.10).mean())}
        # label availability under the chronological split
        evalfy = m.set_index("project_id").eval_fy_first
        tr = F[F.split == "train"]; te = F[F.split == "test"]
        lab_end = pd.to_datetime((evalfy.reindex(tr.project_id).dropna().astype(int)).astype(str) + "-06-30")
        share_unavail = [float((lab_end > d).mean()) for d in te.decision_date]
        ev[f"{dp}: share of training labels not yet available at test decision dates (median over test projects)"] = float(np.median(share_unavail))
        F = F.merge(evalfy.rename("eval_fy_first"), left_on="project_id", right_index=True, how="left")
        keep = ["project_id", "decision_date", "split", "y1", "y2", "y3", "approval_fy", "closing_fy", "eval_fy_first", "ieg_region", "wgi_ge",
                "n_isr", "pdo_last", "ip_last", "risk_last", "pdo_min", "ip_min", "share_warning", "n_downgrades", "risk_rose", "max_gap_months",
                "months_since_last_isr", "n_restructurings", "n_af", "disbursed_share", "log_commitment_asof"]
        F[keep].to_csv(PR / f"Features Strict {dp}.csv", index=False)
        rows.append({"decision": dp, "projects_protocol": n0, "projects_strict": len(F), "train": int((F.split == "train").sum()), "test": int((F.split == "test").sum()),
                     "train_events": int(F[F.split == "train"].y1.sum()), "test_events": int(F[F.split == "test"].y1.sum())})
    audit = pd.DataFrame([
        ["Latest PDO, IP and risk ratings", "ISR text", "WDS disclosure date on or before D", "Available as of D", "Retain"],
        ["Rating trajectory, downgrades, share at warning level", "ISR text", "Only ISRs disclosed on or before D", "Available as of D", "Retain"],
        ["Reporting cadence (number of ISRs, longest gap, months since last)", "WDS metadata", "Disclosure dates on or before D", "Available as of D", "Retain"],
        ["Restructurings and additional financings to date", "Project Papers", "Disclosure date on or before D", "Available as of D (conservative)", "Retain"],
        ["Disbursed share of net commitment", "IBRD and IDA monthly statements", "Latest statement month on or before D", "Available as of D for IBRD and IDA finance", "Retain; missing otherwise"],
        ["Commitment size", "Projects API current amount", "Snapshot of 29 November 2026", "Not as of D: reflects later cancellations and additional financing", "Replace with net commitment as of D from statements"],
        ["Region", "IEG dataset", "Classification as of 27 November 2026", "Current labels applied retroactively", "Exclude"],
        ["Practice group", "IEG dataset", "Classification as of 27 November 2026", "Current scheme applied to earlier approvals", "Exclude"],
        ["Lending group", "IEG dataset", "Classification as of 27 November 2026", "Current country classification", "Exclude"],
        ["FCS status", "IEG dataset", "Recorded at evaluation", "Post-decision classification", "Exclude"],
        ["Government effectiveness (WGI)", "WGI API", "Single vintage of 25 September 2026", "Revised back-series, not the historically available vintage", "Exclude from prediction; retain in H3 with caveat"],
        ["Original closing date (defines D1 and D2)", "First ISR reporting it", "ISR disclosure date", "Known at approval; public record may postdate D", "Exclude projects whose source ISR was disclosed after D"],
        ["Training outcomes", "IEG first evaluation", "Evaluation fiscal year", "Many training labels unavailable at test decision dates", "Add rolling-origin design using only labels evaluated before each test year"],
    ], columns=["Predictor or design element", "Source", "Timestamp used", "Point-in-time status", "Strict specification"])
    audit.to_csv(OUT / "Availability Audit.csv", index=False)
    pd.DataFrame(rows).to_csv(OUT / "Strict Sample Sizes.csv", index=False)
    (OUT / "Audit Evidence.json").write_text(json.dumps(ev, indent=1, default=str), encoding="utf-8")
    print(json.dumps(ev, indent=1, default=str)); print(pd.DataFrame(rows).to_string())

if __name__ == "__main__":
    main()
