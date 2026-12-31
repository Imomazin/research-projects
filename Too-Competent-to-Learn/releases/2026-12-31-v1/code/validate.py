"""Strict integrity audit. This does not validate causal/semantic claims."""
import pathlib,csv,collections,json,hashlib,gzip,math,re
R=pathlib.Path(__file__).resolve().parents[1]; D=R/'data'
def table(name):
 p=D/name
 if not p.exists():p=p.with_suffix(p.suffix+'.gz')
 op=gzip.open if p.suffix=='.gz' else open
 with op(p,'rt',encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def check(label,ok,detail=''):
 checks.append(dict(check=label,passed=bool(ok),detail=str(detail)))
def key(rows,cols):return {tuple(r[k] for k in cols) for r in rows}
def unique(rows,cols):return len(key(rows,cols))==len(rows)
def belongs(rows,col,parents,pcol):return all(r[col] in {x[pcol] for x in parents} for r in rows)
def sha(v):return bool(re.fullmatch('[0-9a-f]{64}',v))
checks=[]
names=sorted({p.name.removesuffix('.gz') for p in D.glob('*.csv*')})
t={n:table(n) for n in names}
d=t['deal_register.csv'];c=t['cma_case_register.csv'];f=t['sec_companyfacts.csv'];fa=t['annual_facts_first_reported.csv'];forecast=t['forecast_values.csv'];cmp=t['forecast_actual_comparison.csv'];series=t['forecast_series.csv'];rev=t['forecast_revision_pairs.csv'];ev=t['reviewed_evidence.csv'];h=t['repeat_acquisition_history.csv'];transfer=t['capability_transfer_candidates.csv'];sources=t['reviewed_source_manifest.csv']
for n,cols in {
'deal_register.csv':['deal_id'],'cma_case_register.csv':['case_id'],'cma_analysis_frame.csv':['case_id'],'cma_enrichment_status.csv':['case_id'],'cma_document_manifest.csv':['case_id','document_id'],'cma_update_events.csv':['update_id'],'issuer_cohort.csv':['cik'],'sec_collection_status.csv':['cik'],'sec_companyfacts.csv':['fact_id'],'sec_filing_events.csv':['cik','accession'],'sec_fact_tags.csv':['cik','namespace','tag'],'annual_facts_first_reported.csv':['cik','namespace','tag','start','end'],'deal_annual_context.csv':['deal_id','role','fact_id'],'deal_cma_links.csv':['deal_id','case_id'],'deal_proxy_links.csv':['deal_id','accession'],'proxy_status.csv':['accession'],'proxy_candidates.csv':['candidate_id'],'deal_filing_selection.csv':['deal_id','role','accession'],'deal_document_status.csv':['accession'],'deal_document_candidates.csv':['deal_id','role','accession','block_ordinal'],'forecast_series.csv':['series_id'],'forecast_values.csv':['forecast_id'],'forecast_actual_comparison.csv':['forecast_id'],'forecast_revision_pairs.csv':['before_id','after_id'],'reviewed_evidence.csv':['evidence_id'],'reviewed_source_manifest.csv':['source_id'],'repeat_acquisition_history.csv':['history_id'],'capability_transfer_candidates.csv':['prior_history_id','focal_deal_id'],'deal_evidence_coverage.csv':['deal_id']}.items():check('unique '+n,unique(t[n],cols),len(t[n]))
check('all defined CMA cases enriched',len(t['cma_analysis_frame.csv'])==len(t['cma_enrichment_status.csv'])==683 and all(x['status']=='ok' for x in t['cma_enrichment_status.csv']) and key(t['cma_analysis_frame.csv'],['case_id'])==key(t['cma_enrichment_status.csv'],['case_id']))
check('CMA frame dates',all('2010-01-01'<=r['opened_date']<='2025-12-31' for r in t['cma_analysis_frame.csv']))
check('CMA attachments link',key(t['cma_document_manifest.csv'],['case_id'])<=key(t['cma_analysis_frame.csv'],['case_id']))
check('CMA updates link',key(t['cma_update_events.csv'],['case_id'])<=key(t['cma_analysis_frame.csv'],['case_id']))
check('29 issuer acquisitions',len(t['sec_collection_status.csv'])==29 and all(x['facts_status']=='ok' and x['filing_status']=='ok' and sha(x['facts_sha256']) for x in t['sec_collection_status.csv']))
check('company facts count exact',sum(int(r['fact_count']) for r in t['sec_collection_status.csv'])==len(f),len(f))
check('SEC filings count exact',sum(int(r['filings']) for r in t['sec_collection_status.csv'])==len(t['sec_filing_events.csv']))
check('issuer facts FK',key(f,['cik'])<=key(t['issuer_cohort.csv'],['cik']))
check('all annual facts raw FK',key(fa,['fact_id'])<=key(f,['fact_id']))
check('all context rows annual fact FK',key(t['deal_annual_context.csv'],['fact_id'])<=key(fa,['fact_id']))
check('deal linkage coverage',all(key(t[n],['deal_id'])<=key(d,['deal_id']) for n in ['deal_cma_links.csv','deal_proxy_links.csv','deal_annual_context.csv','deal_filing_selection.csv','deal_document_candidates.csv','forecast_series.csv','forecast_values.csv','reviewed_evidence.csv','deal_evidence_coverage.csv']))
check('deal CMA ID FK',key(t['deal_cma_links.csv'],['case_id'])<=key(c,['case_id']))
check('deal proxy FK',key(t['deal_proxy_links.csv'],['accession'])<=key(t['proxy_status.csv'],['accession']))
check('proxy complete',len(t['proxy_status.csv'])==18 and all(r['fetch_status']=='ok' and sha(r['document_sha256']) for r in t['proxy_status.csv']))
check('199 unique selected reports all fetched',len(t['deal_document_status.csv'])==199 and key(t['deal_document_status.csv'],['accession'])==key(t['deal_filing_selection.csv'],['accession']) and all(r['status']=='ok' and sha(r['document_sha256']) for r in t['deal_document_status.csv']))
check('doc candidate provenance',key(t['deal_document_candidates.csv'],['accession'])<=key(t['deal_document_status.csv'],['accession']) and all(sha(r['block_sha256']) for r in t['deal_document_candidates.csv']))
check('forecast series FK',key(forecast,['series_id'])==key(series,['series_id']) and sum(int(r['n_observations']) for r in series)==len(forecast))
check('forecast source provenance',key(forecast,['accession'])<=key(t['proxy_status.csv'],['accession']) and all(sha(r['block_sha256']) and math.isfinite(float(r['value_usd_million'])) for r in forecast))
check('comparison full ledger',key(cmp,['forecast_id'])==key(forecast,['forecast_id']))
actual={r['fact_id']:r for r in fa}
matches=[r for r in cmp if r['match_status'].startswith('candidate')]
check('no forced actual fills',all((r['actual_fact_id'] in actual) if r['match_status'].startswith('candidate') else not r['actual_fact_id'] and not r['actual_value_usd_million'] for r in cmp))
check('matches numeric and scope',all(r['metric']=='revenue' and r['forecast_cik']==actual[r['actual_fact_id']]['cik'] and abs(float(r['actual_value_usd_million'])-float(actual[r['actual_fact_id']]['value'])/1e6)<1e-8 and abs(float(r['forecast_minus_actual_usd_million'])-(float(r['value_usd_million'])-float(r['actual_value_usd_million'])))<1e-5 for r in matches))
ids={r['forecast_id']:r for r in forecast}
check('revision math and comparable labels',all(r['before_id'] in ids and r['after_id'] in ids and ids[r['before_id']]['period']==ids[r['after_id']]['period']==r['period'] and ids[r['before_id']]['metric']==ids[r['after_id']]['metric']==r['metric'] and abs(float(r['change_usd_million'])-(float(r['after_usd_million'])-float(r['before_usd_million'])))<1e-6 for r in rev))
check('reviewed source access all',all(int(r['bytes'])>0 and sha(r['sha256']) for r in sources),len(sources))
check('claim source coverage',key(ev,['source_url'])<=key(sources,['source_url']) and key(h,['source_url'])<=key(sources,['source_url']))
check('claim locators and limits',all(r['source_locator'] and r['inference_limit'] and r['evidence_status']=='single_analyst_reviewed_public_disclosure' for r in ev))
check('transfer linkage',key(transfer,['prior_history_id'])<={(r['history_id'],) for r in h} and {(r['focal_deal_id'],) for r in transfer}<=key(d,['deal_id']))
check('prior event temporality',all((int(r['days_before_signing'])>0)==(r['timing_eligible']=='yes') for r in transfer))
check('no false success assessments',all(r['economic_success']=='not_established' for r in d) and all(r['verified_economic_success']=='unobserved' and r['verified_initial_choice_quality']=='unobserved' for r in t['deal_evidence_coverage.csv']))
mp=R/'model'/'analytic_parameter_grid.csv'
if not mp.exists():mp=mp.with_suffix('.csv.gz')
with (gzip.open(mp,'rt') if mp.suffix=='.gz' else mp.open()) as ff:model=list(csv.DictReader(ff))
check('analytic data explicitly separate',all(r['data_class']=='THEORETICAL_NOT_EMPIRICAL' for r in model),len(model))
check('analytic probabilities and ranking',all(0<=float(r['train_success_high'])<=1 and 0<=float(r['train_success_low'])<=1 and float(r['terminal_information_bits'])>=0 and (int(r['terminal_rank_reversal'])==int(float(r['train_success_low'])>float(r['train_success_high'])+1e-12)) for r in model))
check('public data excludes private file names',all('private thesis' not in p.name.lower() and 'interview' not in p.name.lower() for p in D.iterdir()))
summary=dict(status='passed' if all(x['passed'] for x in checks) else 'failed',checks_passed=sum(x['passed'] for x in checks),checks_total=len(checks),checks=checks,table_counts={n:len(r) for n,r in t.items()},forecast_match_status=dict(collections.Counter(r['match_status'] for r in cmp)),model_rows=len(model),interpretation='integrity checks, not independent semantic or causal validation')
(R/'validation'/'integrity.json').write_text(json.dumps(summary,indent=2)+'\n')
print(summary['status'],summary['checks_passed'],summary['checks_total']);print([x for x in checks if not x['passed']])
if summary['status']!='passed':raise SystemExit(1)
