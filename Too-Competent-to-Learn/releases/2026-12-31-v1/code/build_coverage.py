import csv,pathlib,collections
ROOT=pathlib.Path(__file__).resolve().parents[1];D=ROOT/'data'
def read(n):return list(csv.DictReader((D/n).open()))
def write(n,r):
 with (D/n).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(r[0]));w.writeheader();w.writerows(r)
deals=read('deal_register.csv');evi=read('reviewed_evidence.csv');fore=read('forecast_values.csv');actual=read('forecast_actual_comparison.csv');trans=read('capability_transfer_candidates.csv');docs=read('deal_document_candidates.csv');rows=[]
for d in deals:
 k=d['deal_id'];e=[r for r in evi if r['deal_id']==k];types=collections.Counter(r['evidence_type'] for r in e)
 rows.append(dict(deal_id=k,terminal_kind=d['terminal_kind'],reviewed_claims=len(e),forecast_values=sum(r['deal_id']==k for r in fore),forecast_actual_candidates=sum(r['deal_id']==k and r['match_status'].startswith('candidate') for r in actual),screened_document_candidates=sum(r['deal_id']==k for r in docs),documented_change_or_recovery_candidates=sum(types[t] for t in ('scope_reconfiguration','amendment','standalone_restructuring','integration_restructuring','regulatory_remedy','scope_reversal','liquidity_support','financing_unwind','capital_redeployment')),attributed_operating_outcomes=types['attributed_operating_outcome'],standalone_outcomes=types['standalone_outcome'],repeat_history_prior_candidates=sum(r['focal_deal_id']==k and r['timing_eligible']=='yes' for r in trans),verified_initial_choice_quality='unobserved',verified_compensatory_causal_effect='unobserved',verified_economic_success='unobserved',verified_transfer_failure='unobserved',interpretation='coverage_not_prevalence_or_theory_confirmation'))
write('deal_evidence_coverage.csv',rows)
