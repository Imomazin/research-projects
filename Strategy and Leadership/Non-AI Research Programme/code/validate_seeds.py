"""Structural validation only; does not adjudicate transcription or constructs."""
import csv
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def check(relative, keys, expected, percent=(), delta=()):
    with (ROOT / relative).open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == expected, (relative, len(rows))
    assert len({tuple(r[k] for k in keys) for r in rows}) == expected, relative
    for r in rows:
        assert None not in r and all(r[k] for k in keys), r
        assert r["source_url"].startswith("https://www.gov.uk/") and r["source_locator"], r
        for k in percent:
            assert 0 <= float(r[k]) <= 100, (k, r[k])
        for k in delta:
            assert -100 <= float(r[k]) <= 100, (k, r[k])
    print(f"PASS {relative}: {len(rows)} records")
    return rows
def main():
    p = check("01 Strategic Rehearsal/data/project_seed.csv", ["gmpp_id","snapshot_date"], 8)
    assert all(r["ipa_dca_reported"] in {"Not set","AMBER","RED","GREEN"} and r["sro_dca_reported"] in {"Not set","AMBER","RED","GREEN"} for r in p)
    for r in p:
        for k in ["baseline_gbp_m","forecast_gbp_m","whole_life_cost_gbp_m"]:
            if r[k]: assert float(r[k]) >= 0
    metrics = ["engagement","my_work","organisational_objectives","my_manager","my_team","learning_development","inclusion_fair_treatment","resources_workload","pay_b36","leadership_managing_change"]
    check("02 Transformation Trust Paradox/data/csps_2025_seed.csv", ["organisation_code","survey_year"], 19, [x+"_pct" for x in metrics], [x+"_change_pp_vs_2024" for x in metrics])
    innovation = ["innovation_active_pct","broader_innovator_pct","innovation_investment_pct","product_innovator_pct","abandoned_pct","ongoing_pct"]
    s = check("03 Strategic Experimentation Advantage/data/ukis_size_period_seed.csv", ["size_group","period_start","period_end"], 10, innovation)
    g = check("03 Strategic Experimentation Advantage/data/ukis_country_period_seed.csv", ["country","period_start","period_end"], 8, ["innovation_active_pct"])
    assert all(int(r["period_end"])-int(r["period_start"]) == 2 for r in s+g)
    assert all(float(r["broader_innovator_pct"]) >= float(r["innovation_active_pct"]) for r in s)
    print("PASS 45 public-source seed records; separate units, not a pooled sample.")
if __name__ == "__main__":
    main()
