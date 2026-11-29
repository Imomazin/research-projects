"""Checks on the post-protocol strict as-of feature tables."""
from pathlib import Path
import pandas as pd
import pytest

P = Path(__file__).resolve().parents[2]
EXCLUDED = {"region", "practice_group", "global_practice", "lending_group", "fcs", "wgi_ge_pred", "log_commitment", "commitment_total"}


@pytest.mark.parametrize("d", ["D1", "D2"])
def test_strict_tables_exclude_evaluation_time_fields(d):
    f = pd.read_csv(P / "datasets" / "processed" / f"Features Strict {d}.csv")
    assert not EXCLUDED & set(f.columns)
    assert "log_commitment_asof" in f.columns
    assert f.project_id.is_unique


@pytest.mark.parametrize("d", ["D1", "D2"])
def test_strict_sample_matches_reported_counts(d):
    f = pd.read_csv(P / "datasets" / "processed" / f"Features Strict {d}.csv")
    s = pd.read_csv(P / "results" / "strict" / "Strict Sample Sizes.csv").set_index("decision").loc[d]
    assert len(f) == s.projects_strict
    assert (f.split == "train").sum() == s.train and (f.split == "test").sum() == s.test
