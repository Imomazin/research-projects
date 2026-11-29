"""Tests for extraction rules, table integrity, temporal order and leakage.
Run from the Project Intelligence folder: python -m pytest -q code/tests"""
import sys
from pathlib import Path
import numpy as np, pandas as pd, pytest

P = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(P / "code" / "pipeline"))
import piextract as e

NEW = """CENTRALIZED EMERGENCY RESPONSE SYSTEM PROJECT (P170658)
LATIN AMERICA AND CARIBBEAN | Peru | IBRD/IDA | Investment Project Financing (IPF) | FY 2020 | Seq No: 12 | Archived
on 13-Jan-2026 | ISR06320
3. OVERALL RATINGS
 Name                                            Previous                            Current
 Progress towards achievement of PDO             Moderately Satisfactory            Moderately Satisfactory
 Overall Implementation Progress (IP)            Satisfactory                       Moderately Satisfactory
 Overall Risk Rating                             Moderate                           Substantial
"""
OLD = """                             Public Disclosure Copy
 Operation Name: India Orissa State Roads Project (P096023)   Project Stage:   Implementation   Seq.No: 4   Status: ARCHIVED    Last Modified Date: 10-Nov-2010
 Key Dates
 Board Approval Date      30-Sep-2008         Original Closing Date 31-Dec-2014            Planned Mid Term Review Date    Last Archived ISR Date 20-May-2010
 Effectiveness Date       15-Apr-2009         Revised Closing Date 31-Dec-2014
 Overall Ratings
                                                  Previous Rating Current Rating
                                                  Moderately Satisfactory              Moderately Satisfactory
 Progress towards achievement of PDO
 Overall Implementation Progress (IP)   Moderately Unsatisfactory            Moderately Unsatisfactory
 Overall Risk Rating
 Implementation Status Overview
"""

def test_new_layout():
    x = e.isr(NEW)
    assert (x["pdo_prev"], x["pdo_cur"], x["ip_prev"], x["ip_cur"]) == (4, 4, 5, 4)
    assert (x["risk_prev"], x["risk_cur"]) == (2, 3)
    assert x["archived_date"] == "2026-01-13" and x["seq_no"] == 12 and x["layout"] == "new"

def test_old_layout_flattened_table():
    x = e.isr(OLD)
    assert x["layout"] == "old"
    assert (x["pdo_prev"], x["pdo_cur"]) == (4, 4), "PDO values print above the label in the old layout"
    assert (x["ip_prev"], x["ip_cur"]) == (3, 3)
    assert x["original_closing_date"] == "2014-12-31" and x["archived_date"] == "2010-11-10"
    assert x["last_archived_isr_date"] == "2010-05-20"

def test_moderate_not_confused_with_moderately():
    x = e.isr(NEW.replace("Moderate                           Substantial", "Low                                High"))
    assert (x["risk_prev"], x["risk_cur"]) == (1, 4)

def test_restructuring_classifier():
    assert e.restructuring("Disclosable Restructuring Paper - X - P1", "")["pp_kind"] == "restructuring"
    assert e.restructuring("Data sheet", "Restructuring Status: Archived Restructuring Type: Level two")["level"] == "2"
    assert e.restructuring("Mali - Additional Financing for the X Project", "")["pp_kind"] == "additional financing"
    assert e.restructuring("Data sheet", "Restructuring Type: Level two extension of the closing date")["chg_closing_date"]

PROC = P / "datasets" / "processed"; INTERIM = P / "datasets" / "interim"
built = pytest.mark.skipif(not (PROC / "Features D1.csv").exists(), reason="tables not built")

@built
def test_unique_keys():
    pan = pd.read_csv(INTERIM / "ISR Panel.csv.gz")
    assert not pan.duplicated(["project_id", "seq_no"]).any()
    m = pd.read_csv(INTERIM / "Project Master.csv")
    assert m.project_id.is_unique
    for dp in ["D1", "D2"]:
        F = pd.read_csv(PROC / f"Features {dp}.csv"); assert F.project_id.is_unique

@built
def test_no_records_after_decision_date():
    pan = pd.read_csv(INTERIM / "ISR Panel.csv.gz", parse_dates=["report_date"])
    ev = pd.read_csv(INTERIM / "Response Events.csv", parse_dates=["event_date"])
    F = pd.read_csv(PROC / "Features D1.csv", parse_dates=["decision_date"]).sample(200, random_state=1)
    for _, r in F.iterrows():
        n = ((pan.project_id == r.project_id) & (pan.report_date <= r.decision_date)).sum()
        assert n == r.n_isr
        k = ((ev.project_id == r.project_id) & (ev.pp_kind == "restructuring") & (ev.event_date <= r.decision_date)).sum()
        assert k == r.n_restructurings

@built
def test_split_is_project_disjoint_and_chronological():
    F = pd.read_csv(PROC / "Features D1.csv")
    assert set(F[F.split == "train"].project_id).isdisjoint(F[F.split == "test"].project_id)
    assert F[F.split == "train"].approval_fy.max() <= 2015 < F[F.split == "test"].approval_fy.min()

@built
def test_post_outcome_fields_excluded():
    F = pd.read_csv(PROC / "Features D1.csv")
    banned = {"Quality at Entry", "Quality of Supervision", "Bank Performance", "M&E Quality", "outcome_first", "api_latest_pdo"}
    assert banned.isdisjoint(F.columns)

@built
def test_ratings_in_range():
    pan = pd.read_csv(INTERIM / "ISR Panel.csv.gz")
    for c in ["pdo_cur", "ip_cur", "pdo_prev", "ip_prev"]:
        assert pan[c].dropna().between(1, 6).all()
    for c in ["risk_cur", "risk_prev"]:
        assert pan[c].dropna().between(1, 4).all()
